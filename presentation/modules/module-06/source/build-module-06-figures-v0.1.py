#!/usr/bin/env python3
"""Read sealed exp-002 evidence and build two local, unarchived figure drafts."""
import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
from pathlib import Path
from statistics import mean, stdev

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

CAMPAIGN = 'exp-002-v0-2-20261118t170938z'
ORDER = ('bisort', 'em3d', 'mst', 'perimeter', 'treeadd', 'tsp')
W, H = 1200, 675
os.environ.setdefault('SOURCE_DATE_EPOCH', '1795737600')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def close(a, b):
    assert math.isclose(float(a), float(b), rel_tol=1e-12, abs_tol=1e-12), (a, b)


def read_data(root):
    sp = root / 'results' / CAMPAIGN / 'summary.json'
    plan = root / 'experiments/exp-002/PLAN.md'
    s = json.loads(sp.read_text())
    assert s['campaign_id'] == CAMPAIGN and s['experiment_id'] == 'exp-002'
    assert s['plan_sha256'] == sha(plan)
    assert not s['missing_valid_batch_slots'] and not s['unresolved_deviations']
    sources = {str(p.relative_to(root)): sha(p) for p in (sp, plan)}
    batches = sorted([a for a in s['attempts'] if a['included']], key=lambda a: a['batch_slot'])
    assert [a['batch_slot'] for a in batches] == [0, 1, 2]
    rows, batch_rows = [], []
    for a in batches:
        rid = a['run_id']
        assert a['vm_id'] == rid and a['status'] == 'passed_batch'
        guest = root / 'runs' / rid / 'guest-evidence/data' / rid
        rp = guest / 'metrics/records.json'
        assert sha(rp) == a['records_sha256']
        sources[str(rp.relative_to(root))] = sha(rp)
        records = json.loads(rp.read_text())
        assert len(records) == len({r['sample_id'] for r in records}) == 72
        assert sum(r['phase'] == 'warmup' for r in records) == 12
        assert sum(r['phase'] == 'measure' for r in records) == 60
        for r in records:
            assert r['experiment_id'] == 'exp-002' and r['batch_slot'] == a['batch_slot']
            assert r['valid'] and r['reference_match']
            assert r['exit_code'] == r['program_exit_code'] == 0
            assert not r['timed_out'] and not r['sanitizer_report']
            assert r['normalized_output_sha256'] == r['normalized_reference_sha256']
            raw = guest / 'raw-outputs' / (r['sample_id'] + '.time.txt')
            fields = dict(line.split() for line in raw.read_text().splitlines())
            assert int(fields['exit']) == 0
            for field in ('real', 'user', 'sys'):
                close(fields[field], r[field + '_seconds'])
        ratios = []
        for name in ORDER:
            group = [r for r in records if r['benchmark'] == name]
            assert len(group) == 12 and len({r['binary_sha256'] for r in group}) == 1
            opts = {}
            arm_means = {}
            for arm, val in [('rz32', '32'), ('rz64', '64')]:
                items = [r for r in group if r['arm'] == arm]
                assert len({r['asan_options'] for r in items}) == 1
                opts[arm] = dict(x.split('=', 1) for x in items[0]['asan_options'].split(':'))
                assert opts[arm]['redzone'] == opts[arm]['max_redzone'] == val
                v = [r['real_seconds'] for r in items if r['phase'] == 'measure']
                assert len(v) == 5 and all(t > 0 and math.isfinite(t) for t in v)
                arm_means[arm] = mean(v)
                close(mean(v), a['batch']['benchmarks'][name]['arms'][arm]['mean_seconds'])
            assert {k for k in opts['rz32'] if opts['rz32'][k] != opts['rz64'][k]} == {'redzone', 'max_redzone'}
            ratio = arm_means['rz64'] / arm_means['rz32']
            close(ratio, a['batch']['benchmarks'][name]['runtime_ratio'])
            ratios.append(ratio)
            rows.append({'program': name, 'batch': a['batch_slot'] + 1, 'run_id': rid,
                         'rz32_mean_seconds': arm_means['rz32'], 'rz64_mean_seconds': arm_means['rz64'],
                         'runtime_ratio': ratio, 'binary_sha256': group[0]['binary_sha256']})
        value = mean(ratios)
        close(value, a['batch']['arithmetic_mean_runtime_ratio'])
        batch_rows.append({'batch': a['batch_slot'] + 1, 'runtime_ratio': value, 'run_id': rid})
    plotted = []
    for name in ORDER:
        vals = [r['runtime_ratio'] for r in rows if r['program'] == name]
        expected = s['aggregate']['benchmarks'][name]
        assert expected['n'] == 3
        for x, y in zip(vals, expected['batch_values']):
            close(x, y)
        mu, sd = mean(vals), stdev(vals)
        close(mu, expected['mean']); close(sd, expected['sample_sd'])
        plotted.append({'program': name, 'mean': mu, 'sample_sd': sd, 'batch_values': vals,
                        'percent_change': 100 * (mu - 1), 'mixed_batch_directions': min(vals) < 1 < max(vals)})
    vals = [r['runtime_ratio'] for r in batch_rows]
    mu, sd = mean(vals), stdev(vals)
    close(mu, s['aggregate']['arithmetic_mean_runtime_ratio']['mean'])
    close(sd, s['aggregate']['arithmetic_mean_runtime_ratio']['sample_sd'])
    assert mu > 1 and all(v > 1 for v in vals)
    assert s['included_counts'] == {'warmups': 36, 'measurements': 180, 'measured_pairs': 90}
    return {'campaign': CAMPAIGN, 'source_hashes': sources, 'programs': plotted, 'per_batch_programs': rows,
            'batches': batch_rows, 'aggregate': {'mean': mu, 'sample_sd': sd, 'n': 3,
            'percent_change': 100 * (mu - 1)}, 'scope': 'Wall-clock timing of redzone configuration only; no memory, detection-rate or physical-padding measurement.'}


class Figure:
    def __init__(self, path, title):
        self.path = path
        self.c = canvas.Canvas(str(path), pagesize=(W, H), pageCompression=1, invariant=1)
        self.c.setTitle(title)
        self.c.setAuthor('OS-project; AI-assisted figure draft')
        self.texts = []

    def text(self, x, y, text, size=18, bold=False, anchor='start', gray=0):
        f = 'TNR-Bold' if bold else 'TNR'
        width = pdfmetrics.stringWidth(text, f, size)
        left = x - width if anchor == 'end' else x - width/2 if anchor == 'middle' else x
        assert left >= 33 and left + width <= W-33, (text, left, width)
        assert 16 <= y <= H-size-15, (text, y, size)
        self.c.setFillGray(gray); self.c.setFont(f, size)
        {'start': self.c.drawString, 'middle': self.c.drawCentredString, 'end': self.c.drawRightString}[anchor](x,y,text)
        self.texts.append({'text': text, 'bbox': [left, y, left+width, y+size]})

    def line(self, x1, y1, x2, y2, weight=1, gray=0, dash=None):
        self.c.setStrokeGray(gray); self.c.setLineWidth(weight); self.c.setDash(dash or [])
        self.c.line(x1,y1,x2,y2); self.c.setDash([])

    def dot(self, x, y, radius=5):
        self.c.setFillGray(0); self.c.circle(x,y,radius,stroke=0,fill=1)

    def save(self):
        for i,a in enumerate(self.texts):
            for b in self.texts[i+1:]:
                x0,y0,x1,y1 = a['bbox']; u0,v0,u1,v1 = b['bbox']
                assert min(x1,u1) <= max(x0,u0) or min(y1,v1) <= max(y0,v0), (a['text'], b['text'])
        self.c.showPage(); self.c.save()


def overview(out, d):
    f = Figure(out/'module-06-design-and-summary-preview-v0.1.pdf','Redzone extension: controlled comparison')
    f.text(36,630,'Redzone extension: controlled comparison',30,True)
    f.text(36,602,'One configuration factor changed; both arms use full read/write ASan instrumentation.',18)
    f.line(36,582,1164,582,1.2)
    for x,t,anchor in [(42,'Runtime option','start'),(688,'rz32 (reference)','middle'),(1010,'rz64 (treatment)','middle')]:
        f.text(x,552,t,21,True,anchor)
    f.line(36,536,1164,536,.6)
    for y,label in [(501,'redzone'),(465,'max_redzone')]:
        f.text(42,y,label,21);f.text(688,y,'32 B',21,anchor='middle');f.text(1010,y,'64 B',21,anchor='middle')
    f.line(36,449,1164,449,1.2)
    f.text(36,421,'Fixed: the same ASan executable (per program, within each batch), inputs and other runtime options.',18)
    f.text(36,396,'Same ARM64 VM configuration, LLVM 18.1.3, six Olden workloads, affinity and timing procedure.',18)
    f.line(36,377,1164,377,.6,.55)
    f.text(36,346,'Suite ratios by VM batch',23,True)
    f.text(660,346,'Per-program ratio within each batch',21,True)
    f.line(36,332,565,332,.8)
    for r,y in zip(d['batches'],[300,266,232]):
        f.text(42,y,f"Batch {r['batch']}",21)
        f.text(555,y,f"{r['runtime_ratio']:.4f}",23,anchor='end')
    f.line(36,218,565,218,.6)
    a=d['aggregate']
    f.text(42,187,'Mean ± SD',21,True)
    f.text(555,187,f"{a['mean']:.4f} ± {a['sample_sd']:.4f}",23,True,'end')
    f.text(660,302,'R = mean(T64) / mean(T32)',28)
    f.text(660,272,'R = 1.0 means equal wall-clock runtime.',18)
    f.text(660,218,f"+{a['percent_change']:.2f}%",40,True)
    f.text(660,187,'in the equal-weight mean runtime ratio',18)
    notes=[
        'Each batch: 6 programs × 2 arms × 5 timings = 60 timed executions.',
        'Three batches: 180 timings; 36 warmups excluded; independent n = 3 batch means.',
        'Within each batch, the six program ratios receive equal weight. SD is the between-batch sample SD.',
        'Sources: frozen exp-002 v0.2; paper motivation: Serebryany et al., USENIX ATC 2012, §4.3.'
    ]
    for y,t in zip([121,96,71,46],notes):f.text(36,y,t,16)
    f.save();return f


def program_plot(out,d):
    f=Figure(out/'module-06-program-effects-preview-v0.1.pdf','Redzone extension: workload-dependent effects')
    f.text(36,630,'Redzone extension: effects differ by workload',30,True)
    f.text(36,602,'ASan(64 B) / ASan(32 B); mean ± sample SD across three independent VM batches (n = 3)',18)
    left,right,xmin,xmax=190,810,.94,1.28
    x=lambda v:left+(v-xmin)/(xmax-xmin)*(right-left)
    f.text(36,560,'Program',20,True)
    f.text(1044,560,'Mean ± SD',20,True,'end')
    f.text(1164,560,'Change',20,True,'end')
    f.line(x(1),212,x(1),541,1.1,.2,[5,5])
    for r,y in zip(d['programs'],[522,466,410,354,298,242]):
        f.line(left,y,right,y,.4,.84)
        m,s=r['mean'],r['sample_sd']
        assert xmin<m-s<m+s<xmax
        f.line(x(m-s),y,x(m+s),y,1.6)
        f.line(x(m-s),y-5,x(m-s),y+5,1.6)
        f.line(x(m+s),y-5,x(m+s),y+5,1.6)
        f.dot(x(m),y)
        f.text(36,y-6,r['program'],23)
        f.text(1044,y-5,f'{m:.4f} ± {s:.4f}',19,anchor='end')
        f.text(1164,y-5,f"{r['percent_change']:+.2f}%",19,anchor='end')
    f.line(left,212,right,212,1.2)
    for t in [.95,1.,1.05,1.10,1.15,1.20,1.25]:
        f.line(x(t),212,x(t),204,.9)
        f.text(x(t),181,f'{t:.2f}',18,anchor='middle')
    f.text((left+right)/2,150,'Wall-clock runtime ratio (64 B / 32 B, ×)',21,anchor='middle')
    f.line(36,131,1164,131,.6,.55)
    a=d['aggregate']
    f.text(36,102,f"Equal-weight mean ratio: {a['mean']:.4f} ± {a['sample_sd']:.4f}×  (+{a['percent_change']:.2f}%)",22,True)
    f.text(36,76,'Error bars show ±1 sample SD of the three batch ratios, not confidence intervals. Reference line: ratio = 1.',16)
    f.text(36,52,'This extension measures runtime; physical padding, memory use and detection rate were not measured.',16)
    f.text(36,28,'Source: original frozen exp-002 v0.2; five timings per arm and program in each batch; warmups excluded.',15)
    f.save();return f


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--font-dir',type=Path,default=Path('/System/Library/Fonts/Supplemental'))
    args=ap.parse_args();root=args.root.resolve();out=args.out.resolve()
    assert not out.exists(), 'Refusing an existing preview directory'
    allowed = out.is_relative_to(root/'.local/presentation-build') or out.is_relative_to(Path('/private/tmp'))
    assert allowed,'Preview output must be in controlled local build storage or /private/tmp'
    fonts={}
    for name,file in [('TNR','Times New Roman.ttf'),('TNR-Bold','Times New Roman Bold.ttf')]:
        p=args.font_dir/file;pdfmetrics.registerFont(TTFont(name,str(p)));fonts[file]=sha(p)
    d=read_data(root)
    out.mkdir(parents=True)
    figs=[overview(out,d),program_plot(out,d)]
    renderer=shutil.which('pdftoppm');assert renderer
    generated=[]
    for f in figs:
        subprocess.run([renderer,'-singlefile','-scale-to-x','3200','-scale-to-y','-1','-png',str(f.path),str(f.path.with_suffix(''))],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        png=f.path.with_suffix('.png')
        generated.append({'pdf':f.path.name,'png':png.name,'pdf_sha256':sha(f.path),'png_sha256':sha(png),'text_marks':len(f.texts)})
    (out/'figure-values-v0.1.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    shutil.copy2(Path(__file__),out/'build-module-06-preview-v0.1.py')
    record={'date':'2026-11-27','status':'unarchived_preview','scientific_source':CAMPAIGN,'source_hashes':d['source_hashes'],'font_hashes':fonts,'builder_sha256':sha(Path(__file__)),'outputs':generated,'checks':{'raw_record_entries':216,'timed_observations':180,'excluded_warmups':36,'independent_vm_batches':3,'same_binary_within_program_batch':True,'only_requested_option_differences':['redzone','max_redzone'],'all_raw_times_and_aggregate_values_recomputed':True,'text_bounding_boxes_and_pairwise_overlap_checks':'passed'},'scope':'Local visual drafts; no new measurement, claim revision, formal module archive or Git operation.'}
    (out/'generation-v0.1.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'out':str(out),'aggregate':d['aggregate'],'outputs':generated},ensure_ascii=False))


if __name__=='__main__':main()
