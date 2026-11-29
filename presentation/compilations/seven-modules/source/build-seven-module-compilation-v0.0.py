#!/usr/bin/env python3
"""Build the two complete seven-module PDFs from a pinned source manifest.

Usage: python3 build-seven-module-compilation-v0.0.py --root <work-repository>
       --manifest <source-manifest.json> --out <fresh-output-directory>
Requires pypdf, ReportLab, Pillow and the recorded footer font. No experiment runs.
"""
import argparse,hashlib,io,json,os
from pathlib import Path
import pypdf,reportlab
from PIL import Image
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

os.environ.setdefault('SOURCE_DATE_EPOCH','1795737600')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
NARRATED='seven-modules-with-speaker-notes-en-v0.0.pdf'
FIGURES='seven-modules-figures-only-v0.0.pdf'

def number_overlay(width,height,number,total):
    stream=io.BytesIO();c=canvas.Canvas(stream,pagesize=(width,height),invariant=1,pageCompression=1)
    c.setFillGray(1/3);c.setFont('Footer',9);c.drawRightString(width-42,26,f'{number} / {total}')
    c.showPage();c.save();return PdfReader(io.BytesIO(stream.getvalue()))

def remove_local_page_counter(page,writer,expected):
    stream=ContentStream(page.get_contents(),writer);tm=None;operations=[];removed=[]
    width=float(page.mediabox.width)
    for operands,operator in stream.operations:
        if operator==b'Tm':tm=operands
        if operator in (b'Tj',b'TJ') and tm and abs(float(tm[5])-26)<.01 and float(tm[4])>width-150:
            if operator!=b'Tj' or len(operands)!=1 or str(operands[0])!=expected:
                raise ValueError('Unexpected local footer counter; refusing to change this page.')
            removed.append(str(operands[0]));continue
        operations.append((operands,operator))
    if removed!=[expected]:raise ValueError('Expected exactly one isolated local page counter.')
    stream.operations=operations;page.replace_contents(stream)
    return removed[0]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,required=True);ap.add_argument('--manifest',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--font-file',type=Path,default=Path('/System/Library/Fonts/Supplemental/Times New Roman.ttf'))
    args=ap.parse_args();root=args.root.resolve();out=args.out.resolve()
    if out.exists():raise ValueError('Output directory must be fresh; existing files are preserved.')
    data=json.loads(args.manifest.read_text());total=data['total_pages']
    if total!=16 or len(data['modules'])!=7 or len(data['pages'])!=total:raise ValueError('Expected seven modules and sixteen pages.')
    for record in data['inputs']:
        path=root/record['path']
        if sha(path)!=record['sha256']:raise ValueError(f'Source hash mismatch: {record["path"]}')
    if sha(args.font_file)!=data['footer_font']['sha256']:raise ValueError('Footer font differs from pinned font.')
    pdfmetrics.registerFont(TTFont('Footer',str(args.font_file)))
    out.mkdir(parents=True)
    reader_by_module={m['module_id']:PdfReader(root/m['notes_pdf']) for m in data['modules']}
    writer=PdfWriter();overlays=[];page_records=[]
    for record in data['pages']:
        n=record['global_page'];reader=reader_by_module[record['module_id']]
        source=reader.pages[record['local_page']-1]
        page=writer.add_page(source)
        old=f"{record['local_page']} / {record['module_pages']}"
        removed=remove_local_page_counter(page,writer,old)
        overlay=number_overlay(float(page.mediabox.width),float(page.mediabox.height),n,total)
        overlays.append(overlay);page.merge_page(overlay.pages[0])
        page_records.append({'global_page':n,'module_id':record['module_id'],'figure_id':record['figure_id'],'source_pdf':record['source_pdf'],'source_pdf_page':record['local_page'],'image':record['image'],'image_sha256':record['image_sha256'],'removed_local_footer':removed,'new_footer':f'{n} / {total}'})
    for m in data['modules']:
        parent=writer.add_outline_item(m['title_en'],m['first_page']-1)
        for p in data['pages']:
            if p['module_id']==m['module_id']:writer.add_outline_item(f"{p['global_page']}. {p['title_en']}",p['global_page']-1,parent=parent)
    writer.add_metadata({'/Title':'AddressSanitizer replication - complete figures and English narration','/Author':'CS340 paper replication project','/Subject':'All seven approved modules, with original figure/narration pages and continuous page numbering','/Creator':'OS-project compilation builder; AI-assisted document assembly'})
    writer.page_mode='/UseOutlines'
    writer.write(out/NARRATED)

    width,height=1200,675
    c=canvas.Canvas(str(out/FIGURES),pagesize=(width,height),invariant=1,pageCompression=1)
    c.setTitle('AddressSanitizer replication - complete figures only')
    c.setAuthor('CS340 paper replication project');c.setCreator('ReportLab; AI-assisted document assembly')
    c.setSubject('All sixteen approved figures in module order, with original pixels, no narration, and continuous page numbers')
    starts={m['first_page']:m for m in data['modules']};image_records=[]
    for p in data['pages']:
        n=p['global_page']
        if n in starts:
            m=starts[n];c.bookmarkPage(m['module_id']);c.addOutlineEntry(m['title_en'],m['module_id'],level=0,closed=False)
        key=f'figure-{n:02d}';c.bookmarkPage(key);c.addOutlineEntry(f"{n}. {p['title_en']}",key,level=1,closed=False)
        image=root/p['image']
        with Image.open(image) as im:iw,ih=im.size
        # Keep a separate footer strip. Scale uniformly inside the full image box.
        scale=min(1176/iw,637/ih);dw,dh=iw*scale,ih*scale
        x=12+(1176-dw)/2;y=26+(637-dh)/2
        c.drawImage(ImageReader(str(image)),x,y,dw,dh,preserveAspectRatio=True,mask='auto')
        c.setFillGray(1/3);c.setFont('Footer',9);c.drawRightString(width-24,10,f'{n} / {total}')
        image_records.append({'global_page':n,'module_id':p['module_id'],'figure_id':p['figure_id'],'image':p['image'],'image_sha256':p['image_sha256'],'source_dimensions_px':[iw,ih],'bounds_pt':[round(v,8) for v in (x,y,dw,dh)],'uniform_scale':scale,'new_footer':f'{n} / {total}'})
        c.showPage()
    c.save()
    generated={'date':'2026-11-27','exact_version':'v0.0','manifest_sha256':sha(args.manifest),'builder_sha256':sha(Path(__file__)),'dependencies':{'pypdf':pypdf.__version__,'reportlab':reportlab.Version},'footer_font':data['footer_font'],'output_pdfs':[{'file':name,'sha256':sha(out/name),'bytes':(out/name).stat().st_size,'pages':total} for name in [NARRATED,FIGURES]],'notes_pages':page_records,'figure_pages':image_records,'notes_numbering_policy':'Remove only the isolated original local footer text at y=26 pt, then add the continuous counter in the same reserved footer. All body text, original figure pixels and page layouts are retained.','figure_policy':'One original approved PNG per 16:9 page; uniform contain scaling without cropping or stretching. Only the global page counter is added.','bookmarks':'Seven module headings with sixteen figure entries in each PDF.'}
    (out/'generation-v0.0.json').write_text(json.dumps(generated,indent=2)+'\n')
    print(json.dumps({'outputs':generated['output_pdfs'],'module_start_pages':[m['first_page'] for m in data['modules']]}))

if __name__=='__main__':main()
