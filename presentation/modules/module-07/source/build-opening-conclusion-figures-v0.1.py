#!/usr/bin/env python3
"""Create two scientific-text/table previews with paired Chinese draft narration.

No experiment is run. Existing formal summaries are checked and rendered.
"""
import argparse,hashlib,json,math,os,shutil,statistics,subprocess
from pathlib import Path
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

VERSION='v0.1'
PAPER_SHA='adf8b68d3dfeb8fac172e16e4e985a806226a9f904708c12a101d2b765b758e7'
W,H=1200,675
os.environ.setdefault('SOURCE_DATE_EPOCH','1795737600')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

class Figure:
    def __init__(self,path,title):
        self.path=path;self.marks=[]
        self.c=canvas.Canvas(str(path),pagesize=(W,H),pageCompression=1,invariant=1)
        self.c.setTitle(title);self.c.setAuthor('OS-project; AI-assisted scientific table design')
        self.c.setSubject('Presentation discussion preview, not a final integrated slide deck')
    def text(self,x,y,t,size=20,bold=False):
        font='TNR-Bold' if bold else 'TNR';tw=pdfmetrics.stringWidth(t,font,size)
        assert 30<=x and x+tw<=W-30,(t,tw,x)
        assert 18<=y and y+size<=H-15,(t,y,size)
        self.c.setFillGray(0);self.c.setFont(font,size);self.c.drawString(x,y,t)
        self.marks.append((t,(x,y,x+tw,y+size)))
    def line(self,y,width=.65):
        self.c.setStrokeGray(0);self.c.setLineWidth(width);self.c.line(36,y,1164,y)
    def save(self):
        for i,(a,(x0,y0,x1,y1)) in enumerate(self.marks):
            for b,(u0,v0,u1,v1) in self.marks[i+1:]:
                assert min(x1,u1)<=max(x0,u0) or min(y1,v1)<=max(y0,v0),(a,b)
        self.c.showPage();self.c.save()

def build_intro(out):
    f=Figure(out/f'module-01-motivation-and-questions-{VERSION}.pdf','AddressSanitizer: motivation and study questions')
    f.text(36,630,'AddressSanitizer: motivation and study questions',30,True)
    f.text(36,601,'Serebryany et al., USENIX ATC 2012',18);f.line(581)
    f.text(36,532,'Problem',22,True)
    f.text(320,536,'Out-of-bounds accesses and heap use-after-free in C/C++ programs.',20)
    f.text(320,505,'Detection must balance error coverage and execution cost.',20)
    f.line(475)
    f.text(36,439,"Paper's contribution",22,True)
    f.text(320,444,'Compiler instrumentation with a specialized runtime library.',21)
    f.text(320,409,'Reported C/C++ SPEC CPU2006 mean: 73% slowdown (1.73x).',21,True)
    f.text(320,380,'Paper result: Figure 2. This motivates our runtime comparison.',17)
    f.line(353)
    f.text(36,315,'Our questions',22,True)
    for y,label,value in [(319,'Main','ASan / baseline wall-clock time'),(281,'Extension','Runtime: requested 64 B vs 32 B heap redzones'),(243,'Setting','Six Olden programs in an ARM64 Linux VM')]:
        f.text(320,y,label,20,True);f.text(460,y,value,20)
    f.line(211)
    f.text(36,172,'Replication scope',22,True)
    f.text(320,172,'Modern LLVM implementation; reduced workload and a different platform.',20)
    f.text(320,137,'We test the overhead direction under our settings.',19)
    f.text(36,87,'The 2012 SPEC result and our suite use different workloads and platforms.',18)
    f.text(36,43,'Sources: AddressSanitizer (2012), Abstract, section 1 and Figure 2; frozen exp-001/exp-002 plans.',15)
    f.save();return f

def build_conclusion(out,main,extension):
    a=main['aggregate']['arithmetic_mean_runtime_ratio'];b=extension['aggregate']['arithmetic_mean_runtime_ratio']
    pct=(b['mean']-1)*100
    f=Figure(out/f'module-07-conclusions-and-lessons-{VERSION}.pdf','Conclusions and lessons')
    f.text(36,630,'Conclusions and lessons',30,True)
    f.text(36,601,'Findings from the original formal experiments and separate diagnostics',18)
    f.line(580)
    for x,t in [(36,'Comparison'),(325,'Observed runtime ratio'),(685,'Interpretation')]:f.text(x,554,t,20,True)
    f.line(537)
    f.text(36,502,'ASan / baseline',22,True)
    f.text(325,502,f"{a['mean']:.4f} ± {a['sample_sd']:.4f}x",24,True)
    f.text(685,510,'Overhead increase supported',20)
    f.text(685,482,'under our prespecified local criterion.',19)
    f.line(454)
    f.text(36,425,'Requested redzones',18,True)
    f.text(36,394,'64 B / 32 B (ASan)',22,True)
    f.text(325,412,f"{b['mean']:.4f} ± {b['sample_sd']:.4f}x",24,True)
    f.text(685,421,f'+{pct:.2f}% in the equal-weight mean ratio.',20)
    f.text(685,393,'The response differs across workloads.',19)
    f.line(364)
    f.text(36,336,'Mean ± sample SD of three independent VM batch means; each batch equally weights the six program ratios.',16)
    f.text(36,289,'Diagnostic lesson',21,True)
    f.text(325,289,'treeadd: most extra time occurs during construction.',19)
    f.text(325,261,'The runtime-linked control combines several effects; individual causes remain unisolated.',19)
    f.line(236)
    f.text(36,203,'Limits',21,True)
    f.text(325,203,'One platform and six workloads. Numerical SPEC reproduction is not established.',19)
    f.text(325,176,'This study measures runtime; memory use and detection rates remain unmeasured.',19)
    f.text(36,131,'Proposed next steps',21,True)
    f.text(325,131,'Cross-machine replay; separate memory and detection evaluations.',19)
    f.text(36,84,'Report ASan cost together with the workload, runtime configuration and measurement scope.',21,True)
    f.text(36,43,'Sources: original formal exp-001/exp-002 summaries and the separate treeadd diagnostic.',15)
    f.save();return f

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True);ap.add_argument('--font-dir',type=Path,default=Path('/System/Library/Fonts/Supplemental'))
    args=ap.parse_args();root=args.root.resolve();out=args.out.resolve()
    assert not out.exists();assert out.is_relative_to(root/'.local/presentation-build') or out.is_relative_to(Path('/private/tmp'))
    sources=['.local/sources/papers/addresssanitizer-atc12-2012.pdf','.local/paper-reading/addresssanitizer-zh-v0.0/source-blocks.json','experiments/exp-001/PLAN.md','experiments/exp-002/PLAN.md','results/exp-001-v0-2-20261118t170938z/summary.json','results/exp-002-v0-2-20261118t170938z/summary.json','results/diagnostic-treeadd-001-20261126t131353z/interpretation.json','2609_CS340_Presentation_Instruction.pdf']
    hashes={p:sha(root/p) for p in sources};assert hashes[sources[0]]==PAPER_SHA
    data=[json.loads((root/p).read_text()) for p in sources[4:6]]
    for d in data:
        v=d['aggregate']['arithmetic_mean_runtime_ratio']
        assert v['n']==3 and len(v['batch_values'])==3 and all(x>1 for x in v['batch_values'])
        assert d['verdict']=='supported'
        assert math.isclose(statistics.mean(v['batch_values']),v['mean'],rel_tol=1e-12)
        assert math.isclose(statistics.stdev(v['batch_values']),v['sample_sd'],rel_tol=1e-12)
    fonts={}
    for alias,name in [('TNR','Times New Roman.ttf'),('TNR-Bold','Times New Roman Bold.ttf')]:
        p=args.font_dir/name;pdfmetrics.registerFont(TTFont(alias,str(p)));fonts[name]=sha(p)
    out.mkdir(parents=True)
    figs=[build_intro(out),build_conclusion(out,*data)]
    renderer=shutil.which('pdftoppm');assert renderer
    outputs=[]
    for f in figs:
        subprocess.run([renderer,'-singlefile','-scale-to-x','3200','-scale-to-y','-1','-png',str(f.path),str(f.path.with_suffix(''))],check=True,capture_output=True)
        outputs.append({'pdf':f.path.name,'pdf_sha256':sha(f.path),'png':f.path.with_suffix('.png').name,'png_sha256':sha(f.path.with_suffix('.png')),'text_marks':len(f.marks)})
    narration={
      'version':VERSION,'date':'2026-11-27','status':'unarchived_chinese_discussion_draft','modules':[
        {'module_id':'module-01','title_zh':'第一部分：研究问题、论文贡献与复现范围','image':outputs[0]['png'],'paragraphs_zh':[
          '我们研究的是2012年USENIX ATC论文AddressSanitizer。它关注C和C++程序中的越界访问与堆内存释放后使用。这些错误会影响系统软件的可靠性，并可能带来安全问题。检测工具需要在发现错误的能力与额外运行成本之间作出取舍。',
          'ASan把编译阶段的插桩与专门的运行时支持结合起来，目标是在检测这些错误的同时降低开销。论文Figure 2报告，SPEC CPU2006中C/C++基准程序的平均耗时增加约73%，也就是原来的1.73倍。这个结果为我们的时间开销研究提供了参照。',
          '我们的主实验使用现代LLVM中的ASan，在ARM64 Linux虚拟机和六个Olden程序上，比较启用ASan与普通版本的墙钟耗时，并观察程序之间的差异。扩展实验进一步比较两组都启用ASan、同一批次内每个程序使用同一份二进制时，32 B与64 B堆红区配置请求对耗时的影响。',
          '由于平台、工具链和工作负载都与2012年的实验存在差异，我们检验的是这些设置下的方法与开销方向，不预先要求得到相同的SPEC数值。接下来先解释ASan如何通过影子内存、插桩和运行时分配器完成检测，再介绍我们的实验设计与结果。'
        ]},
        {'module_id':'module-07','title_zh':'第七部分：结论、局限与经验','image':outputs[1]['png'],'paragraphs_zh':[
          '回到开头的主实验问题。在我们的ARM64虚拟机和六个Olden程序上，ASan与普通版本的套件耗时倍率为2.2705加减0.0151。这里是三个独立VM批次的均值与样本标准差，每批先对六个程序的倍率等权平均。三个批次都支持预设的开销增加方向；由于设置不同，这不能作为原论文SPEC平均数值已被复现的证据。',
          '扩展实验中，64 B配置相对32 B配置的套件耗时倍率为1.0799加减0.0035，六程序等权平均倍率对应增加约7.99%。这说明在当前受控设置下，红区配置会影响运行时间；逐程序响应不同，不能把这个平均值理解为每个程序都会增加同样的开销。',
          '差异分析也带来一个方法上的经验：需要通过分阶段计时和受控对照，把猜测逐步变成可检查的证据。例如，treeadd的额外耗时主要集中在构造阶段，复用相同普通目标文件、仅链接ASan运行时的对照已经出现了大部分增量。不过，这个对照仍然包含运行时、拦截器、分配与布局等多种影响，不能将结果归为某一个内部机制的纯成本。',
          '本次结论限于所测平台、六个工作负载和墙钟耗时。我们没有测量内存用量或错误检出率，跨机器复验也仍待完成。后续可以先由另一位组员按公开入口在不同机器复验，再把内存与检测能力作为独立问题设计实验。这些是后续建议，不属于已经完成的结果。',
          '最后，我们希望保留的结论是：评估ASan的性能成本时，应把工作负载、运行时配置和测量范围一起说明。套件平均值能够概括结果，逐程序数据与受控诊断则帮助我们理解这个平均值的适用边界。'
        ]}
      ]}
    (out/'narration-zh-v0.1.json').write_text(json.dumps(narration,ensure_ascii=False,indent=2)+'\n')
    values={'main':data[0]['aggregate']['arithmetic_mean_runtime_ratio'],'extension':data[1]['aggregate']['arithmetic_mean_runtime_ratio'],'extension_percent_from_equal_weight_mean_ratio':(data[1]['aggregate']['arithmetic_mean_runtime_ratio']['mean']-1)*100,'main_and_extension_verdict':'supported under their respective prespecified local-direction criteria','paper_reference':{'slowdown_percent':73,'runtime_ratio':1.73,'suite':'SPEC CPU2006','figure':'2'},'source_hashes':hashes}
    (out/'figure-values-v0.1.json').write_text(json.dumps(values,indent=2)+'\n')
    shutil.copy2(Path(__file__),out/Path(__file__).name)
    record={'date':'2026-11-27','status':'unarchived_preview','version':VERSION,'figure_count':2,'outputs':outputs,'dimensions_px':[3200,1800],'source_hashes':hashes,'font_hashes':fonts,'builder_sha256':sha(Path(__file__)),'narration_sha256':sha(out/'narration-zh-v0.1.json'),'checks':{'two_original_3_batch_means_and_sample_sds':'passed','ratio_denominators':'ASan/baseline and requested64/requested32 are kept separate','text_bounds_and_text_overlap':'passed'},'framework_basis':'Opening and conclusion roles inferred from the established module sequence and current user request; existing Modules2-6 are authoritative for their content. No standalone seven-module outline was found in the repository.','scope':'Two figure/table previews plus Chinese discussion drafts. No final module archive, English notes PDF, integrated deck, experiment, protocol change or Git operation.','ai_assistance':'AI-assisted evidence selection, conceptual design, narration and scientific text/table rendering.'}
    (out/'generation-v0.1.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'output':str(out),'figures':outputs,'narration_paragraphs':[4,5]}))

if __name__=='__main__':main()
