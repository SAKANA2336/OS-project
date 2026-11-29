#!/usr/bin/env python3
"""Verify report/PDF consistency without running an experiment or downloading data."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from pathlib import Path
from pypdf import PdfReader


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm(s):
    return re.sub(r"\s+", "", s).replace("\u00ad", "")


def visible(s):
    s=re.sub(r"\[([^\]]+)\]\(([^\s)]+)\)", r"\1", s)
    return s.replace("`", "").replace("*", "")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--report-dir",type=Path,default=Path(__file__).parent)
    ap.add_argument("--evidence-root",type=Path,
                    help="Optional original/extracted source root; verifies all six recorded source hashes")
    ap.add_argument("--output",type=Path,help="Write a validation receipt; default prints to stdout only")
    args=ap.parse_args()
    r=args.report_dir
    source=r/"report.md"
    pdf=r/"output/pdf/asan-replication-report-v0.2.pdf"
    reader=PdfReader(pdf)
    pages_text=[]
    for page in reader.pages:
        t=page.extract_text()
        t=re.sub(r"ADDRESSSANITIZER REPLICATION\s*\|\s*CS340", "", t)
        t=re.sub(r"Updated draft v0[.]2\s*\|\s*[0-9]+", "", t)
        pages_text.append(t)
    text="\n".join(pages_text)
    compact=norm(text)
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
    missing=[s for s in parts if norm(s) not in compact]
    assert not missing, f"Missing source segments: {missing}"
    assert len(reader.pages)==7, len(reader.pages)
    assert '\ufffd' not in text and '\x00' not in text
    assert source.read_bytes()==(r/'versions/report-v0.2.md.snapshot').read_bytes()
    assert digest(source) in (r/'VERSION_ARCHIVE.md').read_text().split('## v0.2',1)[1]
    assert 'updated English draft v0.2' in reader.metadata.title
    assert len(reader.outline)>=6
    fonts={}
    for page in reader.pages:
        for _,ref in page['/Resources']['/Font'].items():
            obj=ref.get_object();name=str(obj.get('/BaseFont'))
            if 'DejaVu' in name:
                desc=obj['/FontDescriptor'].get_object()
                assert '/FontFile2' in desc or '/FontFile3' in desc,name
                fonts[name]=True
    assert len(fonts)>=4,fonts
    index=json.loads((r/'source/evidence-index-v0.2.json').read_text())
    numeric_count=0
    for item in index['selected_statistics']['sensitivity']['leave_one_program_out']:
        for key in ['mean_runtime_ratio','between_batch_sample_sd']:
            assert f"{item[key]:.6f}" in text
            numeric_count+=1
    for item in index['selected_statistics']['mst_sizes']:
        for key in ['mean','sample_sd']:
            assert f"{item['runtime_ratio'][key]:.6f}" in text
            numeric_count+=1
        for arm in ['baseline_mean_seconds','asan_mean_seconds']:
            for key in ['mean','sample_sd']:
                assert f"{1000*item[arm][key]:.3f}" in text
                numeric_count+=1
    for item in index['selected_statistics']['treeadd_arm_stages']:
        for key in ['mean','sample_sd']:
            assert f"{1000*item['mean_seconds'][key]:.3f}" in text
            numeric_count+=1
    for item in index['selected_statistics']['treeadd_contrast_stages']:
        if item['stage']=='real_seconds':
            for key in ['mean','sample_sd']:
                assert f"{item['ratio'][key]:.6f}" in text
                numeric_count+=1
    evidence_count=0
    if args.evidence_root:
        for item in index['source_entries']:
            p=args.evidence_root/item['logical_source_path']
            assert p.stat().st_size==item['bytes'],str(p)
            assert digest(p)==item['sha256'],str(p)
            evidence_count+=1
    receipt={
        'report_version':'v0.2','status':'passed',
        'source_sha256':digest(source),'pdf_sha256':digest(pdf),
        'pdf_bytes':pdf.stat().st_size,'pages':len(reader.pages),
        'source_paragraph_heading_and_table_cell_segments_checked':len(parts),
        'formatted_supplementary_numeric_values_checked':numeric_count,
        'original_evidence_hashes_checked':evidence_count,
        'embedded_dejavu_fonts':sorted(fonts),
        'snapshot_and_archive_digest':'passed',
        'pdf_scope':'Updated English draft; final course submission review remains pending',
    }
    result=json.dumps(receipt,indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(result)
    print(result,end='')


if __name__=='__main__':
    main()
