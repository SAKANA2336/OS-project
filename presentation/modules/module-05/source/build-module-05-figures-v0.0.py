#!/usr/bin/env python3
"""Rebuild the two approved Module 05 figures from their recorded source data.

Requires reportlab, pypdf, licensed Times New Roman TrueType files and Poppler.
Pass --font-dir and --pdftoppm, or set MODULE05_FONT_DIR and PDFTOPPM. The
output directory must be new; approved PNG digests are checked before success.
"""
import argparse,csv,hashlib,json,math,os,subprocess,shutil,sys
import reportlab,pypdf
from pathlib import Path
from statistics import mean,stdev
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
W,H=1200,675
FONTS=(('TNR','Times New Roman.ttf'),('TNR-Bold','Times New Roman Bold.ttf'),('TNR-Italic','Times New Roman Italic.ttf'))
APPROVED_PNG_SHA256={
 'module-05-treeadd-evidence-preview-v0.2.png':'bce0ac9d1b710ee82f8f4aa7bf4c5b05c9bd8750f26ea5c1473e5b99f28c76b4',
 'module-05-hardware-compiler-preview-v0.1.png':'21af8017a8d0351ccb7bd44bf309cecfb53718dc8c9023bff71923e166bb85ca',
}
def configure_fonts(argument):
 candidate=argument or os.environ.get('MODULE05_FONT_DIR')
 if candidate:
  directory=Path(candidate).expanduser().resolve()
 else:
  choices=[Path('/System/Library/Fonts/Supplemental'),Path('/usr/share/fonts/truetype/msttcorefonts'),Path('/usr/local/share/fonts')]
  directory=next((p for p in choices if all((p/name).is_file() for _,name in FONTS)),None)
  if directory is None:raise ValueError('Use --font-dir or MODULE05_FONT_DIR for the three Times New Roman TTF files.')
 records={}
 for name,file in FONTS:
  path=directory/file
  if not path.is_file():raise ValueError('Required font is missing: '+file)
  pdfmetrics.registerFont(TTFont(name,str(path)))
  records[file]=sha(path)
 return records
def resolve_renderer(argument):
 candidate=argument or os.environ.get('PDFTOPPM') or shutil.which('pdftoppm')
 if not candidate:raise ValueError('Use --pdftoppm, PDFTOPPM, or put pdftoppm on PATH.')
 resolved=shutil.which(str(candidate))
 if not resolved:raise ValueError('The selected pdftoppm executable is unavailable.')
 return Path(resolved).resolve()

sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def close(a,b):assert math.isclose(float(a),float(b),rel_tol=1e-12,abs_tol=1e-12),(a,b)
def source_data(root):
 paths=['results/analysis-001-20261125t210036z-a02/prespecified.csv','results/analysis-001-20261125t210036z-a02/leave-one-out.csv','results/diagnostic-treeadd-001-20261126t131353z/summary.json','results/diagnostic-treeadd-001-20261126t131353z/arm-stage-summary.csv','results/diagnostic-treeadd-001-20261126t131353z/batch-arm-stages.csv','results/diagnostic-treeadd-001-20261126t131353z/contrast-stage-summary.csv','results/diagnostic-treeadd-001-20261126t131353z/acceptance.json','presentation/modules/module-03/speaker-notes/source-v0.0.json','presentation/modules/module-04/source/build-program-ratios-v0.0.py','presentation/modules/module-04/data/program-runtime-ratios-v0.0.json']
 hashes={n:sha(root/n) for n in paths}
 primary=list(csv.DictReader((root/paths[0]).open(newline='')))[0]
 assert primary['analysis_id']=='six-program-arithmetic'
 loo=list(csv.DictReader((root/paths[1]).open(newline='')));assert [x['excluded_program'] for x in loo]==['bisort','em3d','mst','perimeter','treeadd','tsp']
 for row in [primary]+loo:
  assert int(row['n_vm_batches'])==3
  vals=[float(row[f'batch_{b}_runtime_ratio']) for b in range(3)];close(mean(vals),row['mean_runtime_ratio']);close(stdev(vals),row['between_batch_sample_sd'])
 for row in loo:close(float(row['mean_runtime_ratio'])-float(primary['mean_runtime_ratio']),row['absolute_shift_from_primary'])
 diag=root/'results/diagnostic-treeadd-001-20261126t131353z'
 for line in (diag/'SHA256SUMS.txt').read_text().splitlines():
  h,n=line.split('  ',1);assert sha(diag/n)==h,n
 assert json.loads((diag/'acceptance.json').read_text())['status']=='pass'
 s=json.loads((diag/'summary.json').read_text());assert s['n_vm_batches']==3 and s['n_timed_executions_total']==45 and s['n_warmups_excluded_total']==9
 arms={(x['arm'],x['stage']):x['mean_seconds'] for x in s['arm_stages']}
 batches=list(csv.DictReader((diag/'batch-arm-stages.csv').open(newline='')));assert len(batches)==27
 for key,stat in arms.items():
  vals=[float(x['mean_seconds']) for x in batches if (x['arm'],x['stage'])==key];assert len(vals)==3;close(mean(vals),stat['mean']);close(stdev(vals),stat['sample_sd'])
 contrasts={(x['contrast'],x['stage']):x for x in s['contrast_stages']}
 for key,stat in contrasts.items():
  for metric in ['ratio','additional_seconds']:
   v=stat[metric]['batch_values'];close(mean(v),stat[metric]['mean']);close(stdev(v),stat[metric]['sample_sd'])
 return primary,loo,arms,contrasts,hashes
class Figure:
 def __init__(self,title):self.title=title;self.m=[];self.text_boxes=[]
 def txt(self,x,y,t,size=13,bold=False,italic=False,anchor='start',gray=0):
  font='TNR-Bold' if bold else 'TNR-Italic' if italic else 'TNR';tw=pdfmetrics.stringWidth(t,font,size);left=x-(tw if anchor=='end' else tw/2 if anchor=='middle' else 0)
  assert 25<=left and left+tw<=W-25,(t,left,tw)
  assert 20<=y and y+size<=H-20,(t,y,size)
  self.text_boxes.append({'text':t,'bbox':[left,y-size*.25,left+tw,y+size*.83]})
  self.m.append(dict(k='text',x=x,y=y,text=t,size=size,font=font,anchor=anchor,gray=gray))
 def line(self,x1,y1,x2,y2,lw=.7,gray=0,dash=None):self.m.append(dict(k='line',x1=x1,y1=y1,x2=x2,y2=y2,lw=lw,gray=gray,dash=dash or []))
 def rect(self,x,y,w,h,fill=None,stroke=0,lw=.7):self.m.append(dict(k='rect',x=x,y=y,w=w,h=h,fill=fill,stroke=stroke,lw=lw))
 def dot(self,x,y,r=2.8,gray=0,square=False):self.m.append(dict(k='dot',x=x,y=y,r=r,gray=gray,square=square))
 def err(self,x,y,e):
  self.line(x-e,y,x+e,y,1);self.line(x-e,y-3,x-e,y+3,1);self.line(x+e,y-3,x+e,y+3,1)
 def header(self,subtitle):
  self.txt(36,630,self.title,23.5,True);self.txt(36,604,subtitle,13);self.line(36,589,1164,589,.9)
 def export(self,out,stem,renderer):
  pdf=out/(stem+'.pdf');c=canvas.Canvas(str(pdf),pagesize=(W,H),invariant=1);c.setTitle(self.title);c.setAuthor('OS-project');c.setSubject('Temporary scientific figure preview')
  svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}">','<title>'+escape(self.title)+'</title>',f'<rect width="{W}" height="{H}" fill="white"/>']
  gray=lambda x:f'rgb({round(x*255)},{round(x*255)},{round(x*255)})'
  for m in self.m:
   k=m['k']
   if k=='text':
    c.setFillGray(m['gray']);c.setFont(m['font'],m['size']);getattr(c,{'start':'drawString','end':'drawRightString','middle':'drawCentredString'}[m['anchor']])(m['x'],m['y'],m['text'])
    svg.append(f'<text x="{m["x"]}" y="{H-m["y"]}" font-family="Times New Roman, Times, serif" font-size="{m["size"]}" font-weight="{"bold" if m["font"]=="TNR-Bold" else "normal"}" font-style="{"italic" if m["font"]=="TNR-Italic" else "normal"}" text-anchor="{m["anchor"]}" fill="{gray(m["gray"])}">{escape(m["text"])}</text>')
   elif k=='line':
    c.setStrokeGray(m['gray']);c.setLineWidth(m['lw']);c.setDash(m['dash']);c.line(m['x1'],m['y1'],m['x2'],m['y2']);dash=' stroke-dasharray="'+','.join(map(str,m['dash']))+'"' if m['dash'] else ''
    svg.append(f'<line x1="{m["x1"]}" y1="{H-m["y1"]}" x2="{m["x2"]}" y2="{H-m["y2"]}" stroke="{gray(m["gray"])}" stroke-width="{m["lw"]}"{dash}/>')
   elif k=='rect':
    c.setDash([]);c.setLineWidth(m['lw']);c.setStrokeGray(m['stroke']);
    if m['fill'] is not None:c.setFillGray(m['fill'])
    c.rect(m['x'],m['y'],m['w'],m['h'],stroke=1,fill=m['fill'] is not None)
    svg.append(f'<rect x="{m["x"]}" y="{H-m["y"]-m["h"]}" width="{m["w"]}" height="{m["h"]}" fill="{gray(m["fill"]) if m["fill"] is not None else "none"}" stroke="{gray(m["stroke"])}" stroke-width="{m["lw"]}"/>')
   else:
    c.setFillGray(m['gray']);c.setDash([])
    if m['square']:
     c.rect(m['x']-m['r'],m['y']-m['r'],m['r']*2,m['r']*2,stroke=0,fill=1);svg.append(f'<rect x="{m["x"]-m["r"]}" y="{H-m["y"]-m["r"]}" width="{2*m["r"]}" height="{2*m["r"]}" fill="{gray(m["gray"])}"/>')
    else:
     c.circle(m['x'],m['y'],m['r'],stroke=0,fill=1);svg.append(f'<circle cx="{m["x"]}" cy="{H-m["y"]}" r="{m["r"]}" fill="{gray(m["gray"])}"/>')
  c.showPage();c.save();svg.append('</svg>');(out/(stem+'.svg')).write_text('\n'.join(svg)+'\n')
  cache=out/'font-cache';cache.mkdir(exist_ok=True);fc=out/'fonts.conf'
  if not fc.exists():fc.write_text('<fontconfig><cachedir>'+escape(str(cache))+'</cachedir></fontconfig>')
  env=dict(os.environ,FONTCONFIG_FILE=str(fc),FONTCONFIG_PATH=str(out),XDG_CACHE_HOME=str(cache))
  p=subprocess.run([str(renderer),'-r','230.4','-singlefile','-png',str(pdf),str(out/stem)],capture_output=True,text=True,check=True,env=env)
  extracted=PdfReader(pdf).pages[0].extract_text()
  for b in self.text_boxes:assert b['text'] in extracted,b['text']
  return {'stem':stem,'page_points':[W,H],'pixels':[3840,2160],'text_objects':len(self.text_boxes),'geometry_bounds':'pass','pdf_text_roundtrip':'pass','renderer_stderr':p.stderr,'text_bounds':self.text_boxes}
def ratiofigure(primary,loo,arms,contrasts):
 f=Figure('treeadd: influence, phase costs and runtime control')
 f.header('Original main data (a) and independent diagnostic data (b-c). Mean ± sample SD across VM batches (n = 3).')
 for x in [399,793]:f.line(x,137,x,572,.5,.78)
 f.txt(36,558,'(a) Influence on the suite mean',16,True);f.txt(36,537,'Complete program-omission analysis',12.2)
 f.txt(382,510,'Mean ± SD',11.7,True,anchor='end')
 mu=float(primary['mean_runtime_ratio']);sd=float(primary['between_batch_sample_sd']);px=lambda v:129+(v-1.65)/(2.65-1.65)*118
 f.rect(px(mu-sd),255,px(mu+sd)-px(mu-sd),247,fill=.93,stroke=.93,lw=0)
 f.line(px(mu),255,px(mu),502,.8,.36,[3,3])
 rows=[dict(primary,excluded_program='All six')]+loo;ys=[485,450,415,380,345,310,275]
 for row,y in zip(rows,ys):
  name=row['excluded_program'];highlight=name=='treeadd';v=float(row['mean_runtime_ratio']);s=float(row['between_batch_sample_sd']);label=name if name=='All six' else 'Omit '+name
  f.txt(36,y-4,label,12.8,bold=highlight or name=='All six');f.line(129,y,247,y,.35,.86);f.err(px(v),y,s/1.*118);f.dot(px(v),y,3.1 if highlight else 2.7,gray=0 if highlight or name=='All six' else .35,square=highlight)
  f.txt(382,y-4,f'{v:.4f} ± {s:.4f}',11.9,bold=highlight,anchor='end')
 f.line(129,247,247,247,.8)
 for tick in [1.8,2.2,2.6]:
  x=px(tick);f.line(x,247,x,243,.8);f.txt(x,226,f'{tick:.1f}',11.5,anchor='middle')
 f.txt(188,208,'Arithmetic mean (ASan / baseline, ×)',12,anchor='middle')
 f.txt(36,182,'treeadd has the largest influence',14,True)
 drop=next(r for r in loo if r['excluded_program']=='treeadd')
 f.txt(36,160,f'{mu:.4f}× to {float(drop["mean_runtime_ratio"]):.4f}× ({float(drop["relative_shift_from_primary_percent"]):.1f}%)',12.9)
 f.txt(36,141,'Main result: all six programs retained.',11.7)
 # Phase timing: A = baseline, C = full ASan. All bars start at zero.
 f.txt(420,558,'(b) Where time increases',16,True);f.txt(420,537,'Independent phase-timed diagnostic',12.2);f.txt(420,519,'A: Baseline     C: Full ASan',11.7)
 xl,xr,zero,limit=452,765,247,700;xx=lambda v:xl+v/limit*(xr-xl)
 for tick in [0,200,400,600]:
  x=xx(tick);f.line(x,zero,x,492,.35,.89);f.line(x,zero,x,zero-4,.7);f.txt(x,226,str(tick),11.5,anchor='middle')
 f.line(xl,zero,xr,zero,.8);f.txt((xl+xr)/2,208,'Elapsed time (ms)',12,anchor='middle')
 f.txt(420,501,'Construction',13.2,True);f.txt(420,370,'Traversal',13.2,True)
 for arm,stage,y in [('baseline','build_seconds',465),('asan','build_seconds',422),('baseline','traverse_seconds',337),('asan','traverse_seconds',294)]:
  st=arms[arm,stage];v=st['mean']*1000;s=st['sample_sd']*1000
  f.txt(432,y-4,'A' if arm=='baseline' else 'C',12.5,True,anchor='middle');f.rect(xl,y-7,xx(v)-xl,14,fill=1 if arm=='baseline' else 0,stroke=0);f.err(xx(v),y,s/limit*(xr-xl));f.txt(xr,y+17,f'{v:.3f} ± {s:.3f}',12.1,anchor='end')
 f.txt(420,182,'Most added time is in construction',14,True)
 for stage,y,prefix in [('build_seconds',160,'Construction'),('real_seconds',141,'Whole process')]:
  x=contrasts['asan_vs_baseline',stage]['additional_seconds'];f.txt(420,y,f'{prefix}: +{x["mean"]*1000:.3f} ± {x["sample_sd"]*1000:.3f} ms',12.2)
 # Runtime-linked control: same baseline benchmark objects, new runtime link.
 f.txt(814,558,'(c) Runtime-linked control',16,True);f.txt(814,537,'Whole-process elapsed time',12.2)
 xl,xr,zero,limit=845,1164,247,700;xx=lambda v:xl+v/limit*(xr-xl)
 for tick in [0,200,400,600]:
  x=xx(tick);f.line(x,zero,x,492,.35,.89);f.line(x,zero,x,zero-4,.7);f.txt(x,226,str(tick),11.5,anchor='middle')
 f.line(xl,zero,xr,zero,.8);f.txt((xl+xr)/2,208,'Elapsed time (ms)',12,anchor='middle')
 for arm,code,y,fill in [('baseline','A',465,1),('runtime','B',385,.72),('asan','C',305,0)]:
  st=arms[arm,'real_seconds'];v=1000*st['mean'];s=1000*st['sample_sd'];f.txt(826,y-4,code,13,True,anchor='middle');f.rect(xl,y-10,xx(v)-xl,20,fill=fill,stroke=0);f.err(xx(v),y,s/limit*(xr-xl));f.txt(xr,y+21,f'{v:.3f} ± {s:.3f}',12.1,anchor='end')
 f.txt(814,185,'A  Baseline',11.7);f.txt(814,168,"B  A's benchmark objects + ASan runtime",11.7);f.txt(814,151,'C  Full ASan',11.7)
 # Additional runtime contrast is placed in the open gap between B and C.
 d=contrasts['asan_vs_runtime','real_seconds']['additional_seconds'];r=contrasts['asan_vs_runtime','real_seconds']['ratio']
 f.txt(1164,350,f'C - B: +{d["mean"]*1000:.3f} ± {d["sample_sd"]*1000:.3f} ms (+{(r["mean"]-1)*100:.1f}%)',11.7,True,anchor='end')
 f.line(36,125,1164,125,.8)
 footer=[(103,'Mean ± sample SD across three VM batches (n = 3). Error bars show ±1 SD. Five timed processes per arm per batch.'),(84,'(a) Original formal data. (b-c) Three new diagnostic batches; all arms retain one optimized full tree traversal.'),(65,'Runtime-linked contrasts include runtime, interception and allocation/layout effects; they do not isolate allocator or pure checking costs.'),(46,'Sources: original exp-001 and supplementary treeadd diagnostic. Omissions are post hoc except the prespecified mst omission.')]
 for y,t in footer:f.txt(36,y,t,11.7)
 return f

def settingsfigure():
 f=Figure('Hardware and compiler differences');f.header('Paper performance setup and our reproduction')
 xs=[36,300,718];f.line(36,555,1164,555,1);f.txt(xs[0],531,'Setting',16.5,True);f.txt(xs[1],531,'Paper (2012)',16.5,True);f.txt(xs[2],531,'Our reproduction',16.5,True);f.line(36,518,1164,518,.8)
 f.txt(36,493,'Hardware',14,True)
 rows=[('Platform',['HP Z600 workstation'],['Apple Silicon host','ARM64 Linux VM'],466),('CPU and ISA',['2 × quad-core Intel Xeon E5620','x86-64'],['2 vCPU','aarch64; measurements pinned to CPU 0'],419),('Memory',['24 GB system RAM'],['3 GiB VM RAM','2 GiB cgroup memory limit'],372),('Operating system',['64-bit Linux','Distribution / kernel not reported'],['Ubuntu 24.04.5 LTS','Linux 6.8.0-147-generic'],325)]
 for label,paper,local,y in rows:
  f.txt(xs[0],y,label,15.3)
  for col,lines in [(xs[1],paper),(xs[2],local)]:
   for i,line in enumerate(lines):f.txt(col,y-i*19,line,15.3)
 f.line(36,290,1164,290,.6,.5);f.txt(36,267,'Toolchain',14,True)
 for label,paper,local,y in [('Compiler / runtime',['LLVM/Clang','Evaluation version not reported'],['Clang / compiler-rt 18.1.3'],240),('Optimization',['-O2'],['-O2'],190)]:
  f.txt(xs[0],y,label,15.3)
  for col,lines in [(xs[1],paper),(xs[2],local)]:
   for i,line in enumerate(lines):f.txt(col,y-i*19,line,15.3)
 f.line(36,173,1164,173,1)
 f.txt(36,144,'Hardware and toolchain differ; their individual effects were not isolated.',15.2,True)
 f.txt(36,119,'Both setups use -O2. This shared flag does not imply identical generated code or runtime behavior.',12.5)
 f.txt(36,95,'Workloads also differ: SPEC CPU2006 in the paper and six Olden programs here (see experimental setup).',12.5)
 f.txt(36,71,'Other common local options: -g and -fno-omit-frame-pointer. C builds also use -std=gnu89.',11.7)
 f.txt(36,47,'Paper: Serebryany et al., USENIX ATC 2012, §4. Local: frozen main-experiment environment.',11.7)
 return f

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
 p.add_argument('--font-dir',type=Path,help='Directory containing the three required Times New Roman TTF files (or MODULE05_FONT_DIR).')
 p.add_argument('--pdftoppm',help='Poppler pdftoppm executable (or PDFTOPPM / PATH).')
 args=p.parse_args();root=args.root.resolve();out=args.out.resolve()
 if not root.is_dir():raise ValueError('The source repository root must exist.')
 if out.exists():raise FileExistsError('The output directory must be new.')
 font_hashes=configure_fonts(args.font_dir);renderer=resolve_renderer(args.pdftoppm)
 renderer_version=subprocess.run([str(renderer),'-v'],capture_output=True,text=True,check=True)
 out.mkdir(parents=True)
 primary,loo,arms,contrasts,hashes=source_data(root)
 data={'primary':primary,'omissions':loo,'arm_stages':[dict(arm=k[0],stage=k[1],**v) for k,v in arms.items()],'contrasts':[dict(key=list(k),**v) for k,v in contrasts.items()]}
 (out/'plotted-data.json').write_text(json.dumps(data,indent=2)+'\n')
 figures=[(ratiofigure(primary,loo,arms,contrasts),'module-05-treeadd-evidence-preview-v0.2'),(settingsfigure(),'module-05-hardware-compiler-preview-v0.1')]
 reviews=[f.export(out,stem,renderer) for f,stem in figures]
 assert all(sha(root/n)==h for n,h in hashes.items())
 png_hashes={name:sha(out/name) for name in APPROVED_PNG_SHA256}
 assert png_hashes==APPROVED_PNG_SHA256, 'Rendered PNG bytes differ from the approved figures; check pinned fonts and renderer.'
 (out/'generation.json').write_text(json.dumps({'status':'pass','role':'rebuild_of_approved_figures','writes':'explicit_new_output_directory_only','sources':hashes,'builder_sha256':sha(Path(__file__)),'approved_png_sha256':png_hashes,'fonts_sha256':font_hashes,'dependencies':{'python':sys.version.split()[0],'reportlab':reportlab.Version,'pypdf':pypdf.__version__,'pdftoppm_version':(renderer_version.stderr or renderer_version.stdout).strip(),'pdftoppm_sha256':sha(renderer)},'figures':reviews,'numeric_validation':'mean/sampleSD of source batch values checked; sealed diagnostic data hashes verified; original sources unchanged'},indent=2)+'\n')
 print(json.dumps({'output':'<output-directory>','figures':[stem+'.png' for _,stem in figures],'source_files_verified':len(hashes),'status':'pass'},indent=2))
if __name__=='__main__':main()
