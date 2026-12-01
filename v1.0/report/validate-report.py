#!/usr/bin/env python3
"""Validate the current English report/PDF without experiment or network access.

Optional --evidence-root checks original local evidence hashes, not translated
delivery counterparts. Public derivative integrity is checked by its own tools.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from pathlib import Path
from pypdf import PdfReader

VERSION = 'v0.4'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm(value):
    return re.sub(r'\s+', '', value).replace('\u00ad', '')


def contains_cjk(value):
    return any(0x3400 <= ord(char) <= 0x9fff for char in value)


def visible(value):
    value=re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)', r'\1', value)
    return value.replace('`','').replace('*','')


def check(report_dir, evidence_root=None):
    source=report_dir/'report.md'
    pdf=report_dir/'output/pdf/asan-replication-report-v0.4.pdf'
    reader=PdfReader(pdf)
    texts=[]
    for i,page in enumerate(reader.pages,1):
        value=page.extract_text()
        assert f'Integrated report {VERSION}  |  {i}' in value, ('footer',i)
        value=re.sub(r'ADDRESSSANITIZER REPLICATION\s*\|\s*CS340','',value)
        value=re.sub(r'Integrated report v0[.]4\s*\|\s*[0-9]+','',value)
        texts.append(value)
    text='\n'.join(texts);compact=norm(text)
    parts=[]
    for line in source.read_text().splitlines():
        line=line.strip()
        if not line:continue
        if line.startswith('|'):
            cells=[c.strip() for c in line.strip('|').split('|')]
            if all(re.fullmatch(r':?-+:?',c) for c in cells):continue
            parts.extend(visible(c) for c in cells)
        else:
            parts.append(visible(re.sub(r'^#{1,3}\s+','',line)))
    missing=[part for part in parts if norm(part) not in compact]
    assert not missing, ('Missing report segments',missing)
    assert len(reader.pages)==9, ('Unexpected pagination',len(reader.pages))
    assert '\ufffd' not in text and '\x00' not in text
    assert not contains_cjk(text)
    assert source.read_bytes()==(report_dir/'versions/report-v0.4.md.snapshot').read_bytes()
    assert digest(source) in (report_dir/'VERSION_ARCHIVE.md').read_text().split('## v0.4',1)[1]
    assert 'integrated English report v0.4' in reader.metadata.title
    assert len(reader.outline)>=10
    fonts={}
    for page in reader.pages:
        for _,ref in page['/Resources']['/Font'].items():
            obj=ref.get_object();name=str(obj.get('/BaseFont'))
            if 'DejaVu' in name:
                desc=obj['/FontDescriptor'].get_object()
                assert '/FontFile2' in desc or '/FontFile3' in desc,name
                fonts[name]=True
    assert len(fonts)>=4,fonts
    index=json.loads((report_dir/'source/evidence-index-v0.4.json').read_text())
    numeric=0
    for item in index['selected_statistics']['sensitivity']['leave_one_program_out']:
        for key in ['mean_runtime_ratio','between_batch_sample_sd']:
            assert f'{item[key]:.6f}' in text
            numeric+=1
    for item in index['selected_statistics']['mst_sizes']:
        for key in ['mean','sample_sd']:
            assert f"{item['runtime_ratio'][key]:.6f}" in text
            numeric+=1
        for arm in ['baseline_mean_seconds','asan_mean_seconds']:
            for key in ['mean','sample_sd']:
                assert f'{1000*item[arm][key]:.3f}' in text
                numeric+=1
    for item in index['selected_statistics']['treeadd_arm_stages']:
        for key in ['mean','sample_sd']:
            assert f"{1000*item['mean_seconds'][key]:.3f}" in text
            numeric+=1
    for item in index['selected_statistics']['treeadd_contrast_stages']:
        if item['stage']=='real_seconds':
            for key in ['mean','sample_sd']:
                assert f"{item['ratio'][key]:.6f}" in text
                numeric+=1
    for entry in index['displayed_exp003_values']:
        assert entry['formatted'] in text,entry['label']
        numeric+=1
    for token in ['270','54','36992','37120','1.083094','1.247833','1.273750','1.822781','1240036026','1240026080','1240026250','1240026110']:
        assert token in text,token
    assert 'derived or regenerated checksum inventory is not the original run seal' in norm(text).replace(' ','') or norm('derived or regenerated checksum inventory is not the original run seal') in compact
    evidence_count=0
    if evidence_root:
        for entry in index['source_entries']:
            path=evidence_root/entry['logical_source_path']
            assert path.stat().st_size==entry['bytes'],entry['logical_source_path']
            assert digest(path)==entry['sha256'],entry['logical_source_path']
            evidence_count+=1
    for name in ['report.md','README.md','VERSION_ARCHIVE.md','build-report.py','validate-report.py','source/evidence-index-v0.4.json','source/fonts-v0.4.json']:
        assert not contains_cjk((report_dir/name).read_text()),name
    return {'report_version':VERSION,'status':'passed','source_sha256':digest(source),
        'pdf_sha256':digest(pdf),'pdf_bytes':pdf.stat().st_size,'pages':len(reader.pages),
        'source_paragraph_heading_and_table_cell_segments_checked':len(parts),
        'formatted_source_bound_numeric_values_checked':numeric,
        'original_local_evidence_hashes_checked':evidence_count,
        'original_hash_scope':'Original local sources only; not an assertion that English-derived package bytes retain original seals.',
        'embedded_dejavu_fonts':sorted(fonts),'snapshot_and_archive_digest':'passed',
        'english_current_deliverables':'passed','pdf_scope':'Prepared integrated English report; no unrecorded human review or course submission asserted.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report-dir',type=Path,default=Path(__file__).parent)
    parser.add_argument('--evidence-root',type=Path)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=check(args.report_dir,args.evidence_root)
    data=json.dumps(result,indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(data)
    print(data,end='')


if __name__=='__main__':main()
