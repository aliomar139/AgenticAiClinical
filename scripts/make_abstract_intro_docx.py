#!/usr/bin/env python3
"""Convert docs/Clinical_AI_Abstract_and_Introduction.md to a professionally styled DOCX file."""
import re
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
MD_PATH = ROOT / "docs" / "Clinical_AI_Abstract_and_Introduction.md"
DOCX_PATH = ROOT / "docs" / "Clinical_AI_Abstract_and_Introduction.docx"

NAVY = RGBColor(0x19, 0x30, 0x4E)     # #19304E
STEEL = RGBColor(0x1F, 0x4E, 0x78)    # #1F4E78
DARK = RGBColor(0x1E, 0x29, 0x3B)     # #1E293B
SLATE = RGBColor(0x47, 0x55, 0x69)    # #475569
BLUE_LINK = RGBColor(0x25, 0x63, 0xEB)# #2563EB


def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def add_callout(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_ALIGN_PARAGRAPH.CENTER
    table.autofit = False
    table.columns[0].width = Inches(6.74)
    cell = table.cell(0, 0)
    
    # Background and border
    shading = parse_xml(r'<w:shd {} w:fill="F1F5F9"/>'.format(nsdecls('w')))
    cell._tc.get_or_add_tcPr().append(shading)
    
    borders = parse_xml(
        r'<w:tcBorders {} >'
        r'  <w:top w:val="none"/>'
        r'  <w:left w:val="single" w:sz="24" w:space="0" w:color="1F4E78"/>'
        r'  <w:bottom w:val="none"/>'
        r'  <w:right w:val="none"/>'
        r'</w:tcBorders>'.format(nsdecls('w'))
    )
    cell._tc.get_or_add_tcPr().append(borders)
    set_cell_margins(cell, top=120, bottom=120, left=180, right=140)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(9.5)
    run.font.italic = True
    run.font.color.rgb = SLATE


def build_docx():
    print(f"Reading markdown from: {MD_PATH}")
    content = MD_PATH.read_text(encoding="utf-8")

    doc = docx.Document()

    # Page Setup
    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11.0)
    sec.top_margin = Inches(0.75)
    sec.bottom_margin = Inches(0.70)
    sec.left_margin = Inches(0.88)
    sec.right_margin = Inches(0.88)

    # Style defaults
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = DARK

    lines = content.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue

        # Title: # ...
        if line.startswith("# "):
            title_text = line[2:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.line_spacing = 1.15
            run = p.add_run(title_text)
            run.font.name = "Calibri"
            run.font.size = Pt(20)
            run.font.bold = True
            run.font.color.rgb = NAVY
            i += 1
            continue

        # Working draft callout / note
        if line.startswith("*Working draft.") and line.endswith("*"):
            note_text = line[1:-1].strip()
            add_callout(doc, note_text)
            # Add subtle spacing after table
            p_space = doc.add_paragraph()
            p_space.paragraph_format.space_before = Pt(0)
            p_space.paragraph_format.space_after = Pt(6)
            i += 1
            continue

        # Headings: ## ...
        if line.startswith("## "):
            h_text = line[3:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(h_text)
            run.font.name = "Calibri"
            run.font.size = Pt(13.5)
            run.font.bold = True
            run.font.color.rgb = NAVY
            i += 1
            continue

        # Keywords
        if line.startswith("Keywords:"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(12)
            p.paragraph_format.line_spacing = 1.15
            run_lbl = p.add_run("Keywords: ")
            run_lbl.font.name = "Calibri"
            run_lbl.font.size = Pt(9.5)
            run_lbl.font.bold = True
            run_lbl.font.color.rgb = STEEL

            kw_text = line[len("Keywords:"):].strip()
            run_kw = p.add_run(kw_text)
            run_kw.font.name = "Calibri"
            run_kw.font.size = Pt(9.5)
            run_kw.font.italic = True
            run_kw.font.color.rgb = DARK
            i += 1
            continue

        # Research Questions (Numbered List 1., 2., 3., 4.)
        match_rq = re.match(r"^(\d+)\.\s+(.*)$", line)
        if match_rq and i < 35: # RQ section in introduction
            num = match_rq.group(1)
            rq_body = match_rq.group(2)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35)
            p.paragraph_format.first_line_indent = Inches(-0.25)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.15
            run_num = p.add_run(f"{num}.\t")
            run_num.font.name = "Calibri"
            run_num.font.size = Pt(10)
            run_num.font.bold = True
            run_num.font.color.rgb = STEEL

            run_body = p.add_run(rq_body)
            run_body.font.name = "Calibri"
            run_body.font.size = Pt(10)
            run_body.font.color.rgb = DARK
            i += 1
            continue

        # References list items (1., 2., etc.)
        match_ref = re.match(r"^(\d+)\.\s+(.*)$", line)
        if match_ref and i >= 35:
            num = match_ref.group(1)
            ref_body = match_ref.group(2)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.first_line_indent = Inches(-0.4)
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.line_spacing = 1.15

            run_num = p.add_run(f"[{num}]\t")
            run_num.font.name = "Calibri"
            run_num.font.size = Pt(9)
            run_num.font.bold = True
            run_num.font.color.rgb = STEEL

            # Parse markdown formatting inside reference (italics for journal, links)
            # Example: H. Hassan, ... *Applied Clinical Informatics*, ... [https://...](https://...)
            # We can split by '*' for italics
            parts = re.split(r"(\*[^*]+\*|\[https?://[^\]]+\]\(https?://[^\)]+\))", ref_body)
            for part in parts:
                if not part:
                    continue
                if part.startswith("*") and part.endswith("*"):
                    run = p.add_run(part[1:-1])
                    run.font.name = "Calibri"
                    run.font.size = Pt(9)
                    run.font.italic = True
                    run.font.color.rgb = DARK
                elif part.startswith("[") and "](" in part and part.endswith(")"):
                    m_link = re.match(r"\[(https?://[^\]]+)\]\((https?://[^\)]+)\)", part)
                    if m_link:
                        url = m_link.group(1)
                        run = p.add_run(url)
                        run.font.name = "Calibri"
                        run.font.size = Pt(9)
                        run.font.color.rgb = BLUE_LINK
                        run.font.underline = True
                else:
                    run = p.add_run(part)
                    run.font.name = "Calibri"
                    run.font.size = Pt(9)
                    run.font.color.rgb = DARK
            i += 1
            continue

        # Normal Paragraphs
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15

        # Check for inline italics or brackets
        parts = re.split(r"(\*[^*]+\*)", line)
        for part in parts:
            if not part:
                continue
            if part.startswith("*") and part.endswith("*"):
                run = p.add_run(part[1:-1])
                run.font.name = "Calibri"
                run.font.size = Pt(10)
                run.font.italic = True
                run.font.color.rgb = DARK
            else:
                run = p.add_run(part)
                run.font.name = "Calibri"
                run.font.size = Pt(10)
                run.font.color.rgb = DARK
        i += 1

    doc.save(str(DOCX_PATH))
    print(f"Successfully generated DOCX at: {DOCX_PATH}")


if __name__ == "__main__":
    build_docx()

