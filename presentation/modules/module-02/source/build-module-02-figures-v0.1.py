#!/usr/bin/env python3
"""Create three local background-figure drafts from the ASan 2012 design.

No program is compiled or executed. The examples below are checked by a
small mathematical model of the paper's aligned-access rules.
"""
import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
from pathlib import Path

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W,H=1200,675
VERSION='v0.1'
PAPER_SHA='adf8b68d3dfeb8fac172e16e4e985a806226a9f904708c12a101d2b765b758e7'
os.environ.setdefault('SOURCE_DATE_EPOCH','1795737600')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()


class Figure:
    def __init__(self,out,stem,title):
        self.path=out/(stem+'.pdf');self.texts=[]
        self.c=canvas.Canvas(str(self.path),pagesize=(W,H),pageCompression=1,invariant=1)
        self.c.setTitle(title);self.c.setAuthor('OS-project; AI-assisted conceptual diagram')
        self.c.setSubject('Own interpretation of ASan 2012 sections 3.1-3.3; conceptual, not measured data')

    def text(self,x,y,t,size=18,bold=False,anchor='start',gray=0):
        font='TNR-Bold' if bold else 'TNR'
        tw=pdfmetrics.stringWidth(t,font,size)
        x0=x-tw if anchor=='end' else x-tw/2 if anchor=='middle' else x
        assert 30<=x0 and x0+tw<=W-30,(t,x0,tw)
        assert 18<=y and y+size<=H-15,(t,y,size)
        self.c.setFillGray(gray);self.c.setFont(font,size)
        {'start':self.c.drawString,'middle':self.c.drawCentredString,'end':self.c.drawRightString}[anchor](x,y,t)
        self.texts.append({'text':t,'bbox':[x0,y,x0+tw,y+size]})

    def line(self,x1,y1,x2,y2,width=1,gray=0):
        self.c.setStrokeGray(gray);self.c.setLineWidth(width);self.c.line(x1,y1,x2,y2)

    def box(self,x,y,w,h,hatched=False,fill=1):
        self.c.setFillGray(fill);self.c.setStrokeGray(0);self.c.setLineWidth(.8)
        self.c.rect(x,y,w,h,stroke=1,fill=1)
        if hatched:
            self.c.saveState();p=self.c.beginPath();p.rect(x,y,w,h)
            self.c.clipPath(p,stroke=0,fill=0);self.c.setStrokeGray(.83);self.c.setLineWidth(.7)
            a=x-h
            while a<x+w:
                self.c.line(a,y,a+h,y+h);a+=9
            self.c.restoreState()
            self.c.setStrokeGray(0);self.c.rect(x,y,w,h,stroke=1,fill=0)

    def arrow(self,x1,y1,x2,y2,width=1.2):
        self.line(x1,y1,x2,y2,width)
        angle=math.atan2(y2-y1,x2-x1);size=7
        p=self.c.beginPath();p.moveTo(x2,y2)
        for side in [-1,1]:
            a=angle+math.pi+side*.43;p.lineTo(x2+size*math.cos(a),y2+size*math.sin(a))
        p.close();self.c.setFillGray(0);self.c.drawPath(p,stroke=0,fill=1)

    def diamond(self,cx,cy,w,h):
        p=self.c.beginPath();p.moveTo(cx,cy+h/2);p.lineTo(cx+w/2,cy);p.lineTo(cx,cy-h/2);p.lineTo(cx-w/2,cy);p.close()
        self.c.setStrokeGray(0);self.c.setLineWidth(1);self.c.setFillGray(1);self.c.drawPath(p,stroke=1,fill=1)

    def title(self,title,subtitle):
        self.text(36,630,title,30,True);self.text(36,602,subtitle,18)

    def save(self):
        for i,a in enumerate(self.texts):
            for b in self.texts[i+1:]:
                x0,y0,x1,y1=a['bbox'];u0,v0,u1,v1=b['bbox']
                assert min(x1,u1)<=max(x0,u0) or min(y1,v1)<=max(y0,v0),(a['text'],b['text'])
        self.c.showPage();self.c.save()


def shadow(out):
    f=Figure(out,'module-02-shadow-memory-preview-'+VERSION,'Shadow memory: a compact accessibility table')
    f.title('Shadow memory: a compact accessibility table','Example: a 10-byte object starts on an 8-byte boundary; shown trailing bytes are redzone.')
    f.text(36,575,'White cells are addressable; hatched cells are unaddressable. Numbers are byte offsets from the object start.',16)
    xs=[226,514,802];centers=[x+128 for x in xs]
    for g,(x,cx) in enumerate(zip(xs,centers)):
        f.text(cx,545,f'Bytes {8*g}-{8*g+7}',21,True,'middle')
        for j in range(8):
            index=8*g+j;f.box(x+32*j,477,32,48,hatched=index>=10)
            f.text(x+32*j+16,492,str(index),20,anchor='middle')
        f.arrow(cx,470,cx,409)
        f.box(cx-72,340,144,62)
    f.text(36,496,'Application',20,True);f.text(36,471,'memory',20,True)
    f.text(36,367,'Shadow memory',20,True)
    for cx,value,label in zip(centers,['0','2','< 0'],['all 8 bytes addressable','first 2 bytes addressable','all 8 bytes unaddressable']):
        f.text(cx,358,value,30,True,'middle');f.text(cx,310,label,19,anchor='middle')
    f.line(36,283,1164,283,.6,.6)
    f.text(36,242,'Direct mapping',22,True)
    f.text(300,242,'ShadowAddr = (Addr >> 3) + Offset',27)
    f.text(36,207,'Addr >> 3 identifies the 8-byte group; Offset locates its record in the shadow region.',19)
    f.text(36,157,'One shadow byte describes eight application bytes.',25,True)
    f.text(36,120,'0: all eight valid     |     k = 1...7: first k valid     |     negative: none valid',20)
    f.text(36,84,'8:1 is the shadow mapping ratio; total runtime memory costs also include redzones and other state.',17)
    f.text(36,43,'Source: Serebryany et al., AddressSanitizer, USENIX ATC 2012, §3.1. Conceptual example; not to scale.',15)
    f.save();return f


def instrumentation(out):
    f=Figure(out,'module-02-instrumentation-preview-'+VERSION,'Instrumentation: check before the memory access')
    f.title('Instrumentation: check before the memory access','The compiler inserts checks; those checks execute when the program runs.')
    f.box(80,514,440,60);f.text(300,536,'Pending read / write: N bytes at Addr',23,anchor='middle')
    f.arrow(300,514,300,490)
    f.box(80,425,440,65);f.text(300,462,'Compute ShadowAddr',22,anchor='middle');f.text(300,437,'Read signed shadow byte s',20,anchor='middle')
    f.arrow(300,425,300,395)
    f.diamond(300,340,350,110)
    f.text(300,346,'Does shadow allow',22,anchor='middle');f.text(300,320,'the full access range?',22,anchor='middle')
    f.line(300,285,300,273);f.line(170,273,450,273)
    f.arrow(170,273,170,248);f.arrow(450,273,450,248)
    f.text(125,257,'Yes',18,True);f.text(474,257,'No',18,True)
    f.box(60,184,220,64);f.text(170,221,'Execute original',20,anchor='middle');f.text(170,197,'load / store',20,anchor='middle')
    f.box(340,184,220,64);f.text(450,221,'Report error',20,True,'middle');f.text(450,197,'and stop',20,anchor='middle')
    f.text(650,551,"Access rule (paper's aligned case)",22,True)
    f.line(650,532,1164,532,.8)
    for y,a,b in [(497,'s = 0','Allow'),(454,'s < 0','Report error')]:
        f.text(660,y,a,23,True);f.text(840,y,b,22)
    f.text(660,411,'1 ≤ s ≤ 7',23,True)
    f.text(840,420,'Allow only if',20);f.text(840,391,'(Addr & 7) + N ≤ s',22)
    f.line(650,369,1164,369,.6,.5)
    f.text(650,336,'10-byte char buffer a; s = 2',22,True)
    f.text(660,295,'a[9], N = 1',22);f.text(1160,295,'1 + 1 ≤ 2: allow',22,anchor='end')
    f.text(660,252,'a[10], N = 1',22);f.text(1160,252,'2 + 1 > 2: report',22,anchor='end')
    f.text(650,217,'Group offsets are 1 and 2 in the second 8-byte group.',17)
    f.text(36,137,'Each check adds a shadow read plus address calculation, comparison and branching.',23,True)
    f.text(36,101,'Aligned 8-byte access: shadow must be 0. Partial-group checks handle 1-, 2- and 4-byte accesses.',18)
    f.text(36,75,'The paper assumes N-byte accesses are N-byte aligned; unaligned-crossing limitations are discussed in §3.5.',16.5)
    f.text(36,43,'Source: Serebryany et al., AddressSanitizer, USENIX ATC 2012, §3.2. Simplified control-flow diagram.',15)
    f.save();return f


def allocator(out):
    f=Figure(out,'module-02-runtime-allocator-preview-'+VERSION,'Runtime allocator: maintain the shadow state')
    f.title('Runtime allocator: maintain the shadow state','malloc / free manage heap accessibility; instrumentation consults the resulting shadow state.')
    f.text(36,523,'malloc(10)',24,True)
    for x,w,label,hatched in [(260,170,'Redzone',True),(430,300,'10-byte user object',False),(730,170,'Redzone',True)]:
        f.box(x,492,w,70,hatched=hatched);f.text(x+w/2,519,label,21,anchor='middle')
    for cx,label in [(345,'poisoned'),(580,'addressable'),(815,'poisoned')]:f.text(cx,462,label,20,anchor='middle')
    f.text(940,536,'Shadow update',20,True);f.text(940,507,'User range: allow',19);f.text(940,478,'Redzones: deny',19)
    f.arrow(580,432,580,402)
    f.text(36,350,'free(p)',24,True)
    f.box(260,326,640,70,hatched=True);f.text(580,352,'Freed region: poisoned',25,True,'middle')
    f.text(940,367,'User range: deny',19);f.text(940,338,'Old object invalid',19)
    f.line(580,326,580,291);f.line(580,291,218,291);f.arrow(218,291,218,265)
    for x,w,top,bottom in [(36,364,'Quarantine (FIFO)','poisoned; reuse delayed'),(440,320,'Reusable pool','still poisoned'),(800,364,'Later malloc (if reused)','new user range accessible')]:
        f.box(x,195,w,70);f.text(x+w/2,235,top,21,True,'middle');f.text(x+w/2,208,bottom,19,anchor='middle')
    f.arrow(400,230,438,230);f.arrow(760,230,798,230)
    f.text(36,164,'Leaving quarantine returns a block to the pool; a later allocation makes its new user range accessible.',18)
    f.text(36,122,'The quarantine is capacity-limited; it does not impose a fixed waiting time.',23,True)
    f.text(36,88,'Poisoning / unpoisoning update shadow bytes. Redzones remain inaccessible to instrumented application code.',17)
    f.text(36,64,'Conceptual layout; not to scale. Adjacent allocations may share a redzone.',16)
    f.text(36,35,'Source: Serebryany et al., AddressSanitizer, USENIX ATC 2012, §3.3. Heap-allocation lifecycle.',15)
    f.save();return f


def check_example():
    base=0x1000;assert base%8==0
    shadows=[0,2,-1]
    def allowed(offset,n):
        s=shadows[offset//8]
        return s==0 or (s>0 and (offset%8)+n<=s)
    expected=[(9,1,True),(10,1,False),(8,2,True),(8,4,False),(0,8,True),(8,8,False),(16,1,False)]
    for off,n,result in expected:
        assert (base+off)%n==0
        assert allowed(off,n)==result
    for group in range(3):assert len({(base+i)>>3 for i in range(group*8,group*8+8)})==1
    return {'allocation_bytes':10,'application_base':'0x1000 (illustrative)','start_alignment_bytes':8,'displayed_offsets':[0,23],'trailing_displayed_bytes':'redzone','shadow_classes':[0,2,'negative'],'aligned_access_examples':[{'object_offset':o,'bytes':n,'allowed':v} for o,n,v in expected],'private_note':'The illustrative negative marker -1 is used only in this verifier; diagrams label the class <0 and do not assign a real poison-tag value.'}


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--font-dir',type=Path,default=Path('/System/Library/Fonts/Supplemental'))
    args=ap.parse_args();root=args.root.resolve();out=args.out.resolve()
    assert not out.exists(),'Refusing existing output'
    assert out.is_relative_to(root/'.local/presentation-build') or out.is_relative_to(Path('/private/tmp'))
    paper=root/'.local/sources/papers/addresssanitizer-atc12-2012.pdf';assert sha(paper)==PAPER_SHA
    fonts={}
    for name,file in [('TNR','Times New Roman.ttf'),('TNR-Bold','Times New Roman Bold.ttf')]:
        p=args.font_dir/file;pdfmetrics.registerFont(TTFont(name,str(p)));fonts[file]=sha(p)
    example=check_example();out.mkdir(parents=True)
    figures=[shadow(out),instrumentation(out),allocator(out)]
    renderer=shutil.which('pdftoppm');assert renderer
    outputs=[]
    for f in figures:
        subprocess.run([renderer,'-singlefile','-scale-to-x','3200','-scale-to-y','-1','-png',str(f.path),str(f.path.with_suffix(''))],check=True,capture_output=True)
        outputs.append({'pdf':f.path.name,'pdf_sha256':sha(f.path),'png':f.path.with_suffix('.png').name,'png_sha256':sha(f.path.with_suffix('.png')),'text_marks':len(f.texts)})
    (out/'conceptual-example-v0.1.json').write_text(json.dumps(example,indent=2)+'\n')
    shutil.copy2(Path(__file__),out/'build-module-02-preview-v0.1.py')
    record={'date':'2026-11-27','status':'unarchived_preview','source_paper':{'logical_path':'.local/sources/papers/addresssanitizer-atc12-2012.pdf','sha256':PAPER_SHA,'sections':['3.1','3.2','3.3']},'output_size_px':[3200,1800],'font_hashes':fonts,'builder_sha256':sha(Path(__file__)),'outputs':outputs,'checks':{'model_examples':'seven aligned known-answer cases passed','shadow_group_mapping':'passed','text_bounds_and_pairwise_text_overlap':'passed'},'scope':'Background interpretation only; no experiment, new empirical claim, formal module archive or Git operation.','ai_assistance':'AI-assisted conceptual design, English labels, Chinese narration and deterministic vector rendering.'}
    (out/'generation-v0.1.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'out':str(out),'outputs':outputs}))


if __name__=='__main__':main()
