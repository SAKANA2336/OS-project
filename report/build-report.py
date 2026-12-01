#!/usr/bin/env python3
"""Build the English integrated-delivery PDF from report.md using ReportLab.

Requires Python 3.10+, ReportLab 4.4.9 and the DejaVu Sans TTF family.
No benchmark execution, network access or project-record mutation is performed.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from pathlib import Path
from urllib.parse import urljoin

import reportlab
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    KeepTogether,
)

BASE_URL = "https://github.com/SAKANA2336/OS-project/blob/main/report/"
INK = colors.HexColor("#18232f")
BLUE = colors.HexColor("#24435e")
PALE = colors.HexColor("#eef2f5")
RULE = colors.HexColor("#c7d1d9")


def inline(text: str) -> str:
    """Render the limited Markdown used by the report without interpreting HTML."""
    saved: list[str] = []

    def protect(value: str) -> str:
        saved.append(value)
        return f"ZZMARKUP{len(saved)-1}ZZ"

    def code(match: re.Match[str]) -> str:
        return protect('<font name="ReportMono" size="8.6">' + html.escape(match[1]) + '</font>')

    text = re.sub(r"`([^`]+)`", code, text)

    def link(match: re.Match[str]) -> str:
        label, uri = match[1], match[2]
        href = uri if uri.startswith(("https://", "http://")) else urljoin(BASE_URL, uri)
        return protect(f'<link href="{html.escape(href, quote=True)}" color="#244f75">{html.escape(label)}</link>')

    text = re.sub(r"\[([^\]]+)\]\(([^\s)]+)\)", link, text)
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    for i, value in reversed(list(enumerate(saved))):
        text = text.replace(f"ZZMARKUP{i}ZZ", value)
    return text


class ReportDocument(BaseDocTemplate):
    def __init__(self, filename: str):
        super().__init__(filename, pagesize=A4, leftMargin=19*mm,
                         rightMargin=19*mm, topMargin=20*mm, bottomMargin=20*mm,
                         title="Replicating AddressSanitizer - integrated English report v0.4",
                         author="CS340 OS-project group", pageCompression=1,
                         allowSplitting=1)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height,
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates(PageTemplate(id="report", frames=frame,
                                           onPage=self.decorate))
        self.heading_count = 0

    def decorate(self, canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(.5)
        canvas.line(doc.leftMargin, A4[1]-14*mm, A4[0]-doc.rightMargin, A4[1]-14*mm)
        canvas.setFillColor(BLUE)
        canvas.setFont("ReportSans", 7.3)
        canvas.drawString(doc.leftMargin, A4[1]-11*mm, "ADDRESSSANITIZER REPLICATION  |  CS340")
        canvas.drawRightString(A4[0]-doc.rightMargin, 12*mm, f"Integrated report v0.4  |  {doc.page}")
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name in ("Section", "Subsection"):
            self.heading_count += 1
            name = f"heading-{self.heading_count}"
            self.canv.bookmarkPage(name)
            self.canv.addOutlineEntry(flowable.getPlainText(), name,
                                     level=0 if flowable.style.name == "Section" else 1,
                                     closed=False)


def styles():
    base = {"fontName":"ReportSans", "fontSize":9.5, "leading":13.0,
            "textColor":INK, "spaceAfter":7.0, "splitLongWords":True}
    return {
        "body": ParagraphStyle("Body", **base),
        "title": ParagraphStyle("Title", fontName="ReportSansBold", fontSize=21,
                                 leading=26, textColor=INK, spaceAfter=15),
        "section": ParagraphStyle("Section", fontName="ReportSansBold", fontSize=13,
                                   leading=17, textColor=BLUE, spaceBefore=14,
                                   spaceAfter=7, keepWithNext=True),
        "subsection": ParagraphStyle("Subsection", fontName="ReportSansBold", fontSize=10.7,
                                      leading=14, textColor=INK, spaceBefore=11,
                                      spaceAfter=6, keepWithNext=True),
        "cell": ParagraphStyle("Cell", fontName="ReportSans", fontSize=8.25,
                                leading=11.1, textColor=INK, splitLongWords=True),
        "head": ParagraphStyle("Head", fontName="ReportSansBold", fontSize=8.25,
                                leading=11.1, textColor=INK, splitLongWords=True),
        "bullet": ParagraphStyle("Bullet", **{**base, "leftIndent":9,
                                                "firstLineIndent":-7, "spaceAfter":5}),
    }


def build_table(raw: list[str], width: float, sty: dict):
    rows = [[c.strip() for c in line.strip().strip('|').split('|')] for line in raw]
    rows = [row for row in rows if not all(re.fullmatch(r":?-+:?", c) for c in row)]
    header = rows[0]
    n = len(header)
    if n == 2:
        factors = [.25,.75]
    elif n == 3:
        factors = [.40,.30,.30]
    elif n == 4 and header[0] == "Setting":
        factors = [.17,.24,.29,.30]
    elif n == 4 and header[0] == "Factor":
        factors = [.14,.24,.30,.32]
    elif n == 4 and header[0] == "Member":
        factors = [.19,.17,.64] if n == 3 else [.18,.16,.20,.46]
    elif n == 4 and header[0] == "N":
        factors = [.14,.28,.28,.30]
    elif n == 4 and header[0] == "Program":
        factors = [.16,.28,.28,.28]
    elif n == 5:
        factors = [.14,.27,.13,.29,.17]
    elif n == 4 and header[0] == "Arm":
        factors = [.19,.27,.27,.27]
    elif n == 4:
        factors = [.23,.23,.20,.34]
    else:
        factors = [1/n]*n
    if header[:2] == ["Member", "Student ID"]:
        factors = [.21,.16,.63]
    data = [[Paragraph(inline(cell), sty["head"] if i==0 else sty["cell"])
             for cell in row] for i,row in enumerate(rows)]
    table = Table(data, colWidths=[width*f for f in factors], repeatRows=1,
                  hAlign="LEFT", spaceBefore=4, spaceAfter=11)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), PALE),
        ("LINEBELOW",(0,0),(-1,0),.7,BLUE),
        ("LINEBELOW",(0,-1),(-1,-1),.5,RULE),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),6),
        ("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),6),
        ("BOTTOMPADDING",(0,0),(-1,-1),6),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#f8f9fa")]),
    ]))
    if header[:2] == ["Member", "Student ID"]:
        table.setStyle(TableStyle([("TOPPADDING",(0,0),(-1,-1),3), ("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    return table


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--font-dir", type=Path, required=True,
                    help="Directory containing DejaVuSans.ttf, DejaVuSans-Bold.ttf, DejaVuSans-Oblique.ttf and DejaVuSansMono.ttf")
    ap.add_argument("--source", type=Path, default=Path(__file__).with_name("report.md"))
    ap.add_argument("--output", type=Path, default=Path(__file__).parent/"output/pdf/asan-replication-report-v0.4.pdf")
    args=ap.parse_args()
    for name, filename in [("ReportSans","DejaVuSans.ttf"),
                           ("ReportSansBold","DejaVuSans-Bold.ttf"),
                           ("ReportSansItalic","DejaVuSans-Oblique.ttf"),
                           ("ReportSansMono","DejaVuSansMono.ttf")]:
        pdfmetrics.registerFont(TTFont(name,args.font_dir/filename))
    # Alias the monospace face used in inline source fragments.
    pdfmetrics.registerFont(TTFont("ReportMono",args.font_dir/"DejaVuSansMono.ttf"))
    pdfmetrics.registerFontFamily("ReportSans",normal="ReportSans",bold="ReportSansBold",
                                  italic="ReportSansItalic",boldItalic="ReportSansBold")
    rl_config.invariant=1
    args.output.parent.mkdir(parents=True,exist_ok=True)
    doc=ReportDocument(str(args.output))
    sty=styles()
    story=[]
    lines=args.source.read_text(encoding="utf-8").splitlines()
    pos=0
    while pos < len(lines):
        line=lines[pos].strip()
        if not line:
            pos+=1; continue
        if line.startswith('|'):
            raw=[]
            while pos<len(lines) and lines[pos].strip().startswith('|'):
                raw.append(lines[pos]);pos+=1
            story.append(build_table(raw,doc.width,sty));continue
        if line.startswith('# '):
            story.append(Paragraph(inline(line[2:]),sty['title']));pos+=1;continue
        if line.startswith('## '):
            story.append(Paragraph(inline(line[3:]),sty['section']));pos+=1;continue
        if line.startswith('### '):
            story.append(Paragraph(inline(line[4:]),sty['subsection']));pos+=1;continue
        if line.startswith('- '):
            story.append(Paragraph("- "+inline(line[2:]),sty['bullet']));pos+=1;continue
        if re.match(r'^[0-9]+[.] ',line):
            story.append(Paragraph(inline(line),sty['body']));pos+=1;continue
        para=[line];pos+=1
        while pos<len(lines) and lines[pos].strip() and not re.match(r'^(#|\||- |[0-9]+[.] )',lines[pos].strip()):
            para.append(lines[pos].strip());pos+=1
        story.append(Paragraph(inline(' '.join(para)),sty['body']))
    doc.build(story)
    print(json.dumps({"output":args.output.name,
                      "sha256":hashlib.sha256(args.output.read_bytes()).hexdigest(),
                      "bytes":args.output.stat().st_size,
                      "reportlab_version":reportlab.Version}))


if __name__=="__main__":
    main()
