#!/usr/bin/env python3
"""Verify complete text, figure identity, order, geometry and PDF navigation."""
import argparse,hashlib,json,math
from pathlib import Path
from PIL import Image
from pypdf import PdfReader
from pypdf.generic import ContentStream

sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
canon=lambda t:' '.join(t.split())

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,required=True);ap.add_argument('--manifest',type=Path,required=True)
    ap.add_argument('--pdf-dir',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();root=args.root.resolve();data=json.loads(args.manifest.read_text())
    if args.output.exists():raise ValueError('Refusing to overwrite validation record.')
    files=['seven-modules-with-speaker-notes-en-v0.0.pdf','seven-modules-figures-only-v0.0.pdf']
    docs=[PdfReader(args.pdf_dir/name) for name in files];total=data['total_pages']
    assert all(len(r.pages)==total==16 for r in docs)
    source_readers={m['module_id']:PdfReader(root/m['notes_pdf']) for m in data['modules']}
    for record in data['inputs']:assert sha(root/record['path'])==record['sha256']
    navigation=[]
    for name,r in zip(files,docs):
        parents=[x for x in r.outline if not isinstance(x,list)]
        children=[d for x in r.outline if isinstance(x,list) for d in x]
        assert len(parents)==7 and len(children)==16
        assert [str(x['/Title']) for x in parents]==[m['title_en'] for m in data['modules']]
        assert [r.get_destination_page_number(x)+1 for x in parents]==[m['first_page'] for m in data['modules']]
        assert [r.get_destination_page_number(x)+1 for x in children]==list(range(1,17))
        navigation.append({'file':name,'module_bookmarks':7,'figure_bookmarks':16,'module_start_pages':[r.get_destination_page_number(x)+1 for x in parents]})
    records=[]
    for p in data['pages']:
        n=p['global_page'];note_page=docs[0].pages[n-1];figure_page=docs[1].pages[n-1]
        source_page=source_readers[p['module_id']].pages[p['local_page']-1]
        old=f"{p['local_page']} / {p['module_pages']}";new=f'{n} / {total}'
        old_text=source_page.extract_text().rstrip();new_text=note_page.extract_text().rstrip()
        assert old_text.endswith(old),(n,old_text[-100:]);assert new_text.endswith(new),(n,new_text[-100:])
        assert canon(old_text[:-len(old)])==canon(new_text[:-len(new)]),f'Original page text changed on page {n}'
        assert canon(figure_page.extract_text())==new,f'Unexpected narration/text in figures-only PDF page {n}'
        with Image.open(root/p['image']) as im:
            im=im.convert('RGB');original_pixels=im.tobytes();dimensions=im.size
        for page in [note_page,figure_page]:
            assert len(page.images)==1
            embedded=page.images[0].image.convert('RGB')
            assert embedded.size==dimensions and embedded.tobytes()==original_pixels,(n,'image pixels differ')
        assert math.isclose(float(note_page.mediabox.width),float(source_page.mediabox.width),abs_tol=.001)
        assert math.isclose(float(note_page.mediabox.height),float(source_page.mediabox.height),abs_tol=.001)
        assert float(figure_page.mediabox.width)==1200 and float(figure_page.mediabox.height)==675
        last_cm=None;placements=[]
        for operands,op in ContentStream(figure_page.get_contents(),docs[1]).operations:
            if op==b'cm':last_cm=[float(x) for x in operands]
            if op==b'Do':placements.append(last_cm)
        assert len(placements)==1
        a,b,c,d,e,f=placements[0];assert b==0 and c==0 and a>0 and d>0
        assert math.isclose(a/d,dimensions[0]/dimensions[1],rel_tol=1e-6)
        assert e>=11.999 and f>=25.999 and e+a<=1188.001 and f+d<=663.001
        records.append({'global_page':n,'module_id':p['module_id'],'figure_id':p['figure_id'],'all_original_notes_text_retained':True,'both_pdfs_image_pixels':'exact_match','image_sha256':p['image_sha256'],'source_dimensions_px':list(dimensions),'figures_only_has_no_narration':True,'aspect_ratio_and_page_bounds':'passed','global_footer':new})
    report={'date':'2026-11-27','status':'passed','manifest_sha256':sha(args.manifest),'pdfs':[{'file':f,'sha256':sha(args.pdf_dir/f),'pages':16} for f in files],'navigation':navigation,'pages':records,'scope':'All original source-page text except the replaced local footer counter is retained exactly after whitespace normalization. Both output PDFs embed the exact original image pixels. The figures-only PDF adds only the page counter, without narration.'}
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'status':'passed','pages_per_pdf':16,'original_notes_text':'complete','embedded_original_images_per_pdf':16,'bookmarks_per_pdf':23,'geometry':'passed'}))

if __name__=='__main__':main()
