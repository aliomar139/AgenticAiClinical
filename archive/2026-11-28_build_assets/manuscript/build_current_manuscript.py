"""Build the current selection flow and Word manuscript from repository sources."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

from reportlab.lib import colors
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[3]  # repository root (script lives in archive/2026-11-28_build_assets/manuscript)
ACTIVE = ROOT / 'Agentic_AI_Clinical'
LEDGER = ROOT / 'archive/2026-11-27_before_next_phase/working/phase4_2026-11-27/PRISMA_Record_Ledger.csv'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def selection():
    records = read_csv(LEDGER)
    stages = Counter(row['final_stage'] for row in records)
    databases = Counter(row['database'] for row in records)
    reasons = Counter(row['reason_code'] for row in records
                      if row['final_stage'] == 'Full-text exclusion')
    pool = {row['study_id'] for row in records if row['final_stage'] == 'Included report'}
    selected = {row['Paper ID'] for row in read_csv(ROOT / 'docs/research/Selected_Reports_40.csv')}
    assert len(records) == 542 and len(pool) == stages['Included report'] == 85
    assert len(selected) == 40 and selected <= pool
    assert sum(reasons.values()) == stages['Full-text exclusion']
    return stages, databases, reasons, len(selected), len(pool - selected)


def build_figure(output):
    stages, db, reasons, selected, remaining = selection()
    included = stages['Included report']
    assessed = included + stages['Full-text exclusion']
    sought = assessed + stages['Report not retrieved']
    abstract = sought + stages['Abstract exclusion']
    titles = abstract + stages['Title exclusion']
    identified = sum(db.values())
    assert titles + stages['Duplicate removed'] == identified
    pdf = canvas.Canvas(str(output), pagesize=(612, 792))
    pdf.setTitle('Selection of clinical agent reports')
    ink = colors.HexColor('#172735')
    line = colors.HexColor('#768a99')
    pale = colors.HexColor('#f4f7fa')
    teal = colors.HexColor('#0c625a')

    def text(x, y, value, size=10, bold=False, color=ink):
        pdf.setFillColor(color)
        pdf.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
        pdf.drawString(x, y, value)

    def box(x, top, width, height, heading, *body, focus=False):
        pdf.setStrokeColor(teal if focus else line)
        pdf.setFillColor(colors.HexColor('#e8f5ef') if focus else pale)
        pdf.roundRect(x, top-height, width, height, 5, fill=1)
        text(x+12, top-17, heading, 10.5, True)
        for i, row in enumerate(body):
            text(x+12, top-32-i*13, row, 9.5)

    def arrow(start, end):
        x, y = end
        pdf.setStrokeColor(line)
        pdf.setLineWidth(0.9)
        pdf.line(*start, *end)
        if start[0] == x:
            pdf.lines([(x-3, y+5, x, y), (x+3, y+5, x, y)])
        else:
            pdf.lines([(x-5, y-3, x, y), (x-5, y+3, x, y)])

    text(36, 747, 'Selection of clinical agent reports', 23, True)
    text(36, 727, 'Database search recorded 13 November 2026 | Screening closed 27 November 2026', 9.5)
    left, right, width, right_width, mid = 36, 331, 268, 245, 170
    text(left, 697, 'IDENTIFICATION AND SCREENING', 9, True, teal)
    nodes = [
        (684, 47, f'Database records identified (n = {identified})', f'PubMed: {db["PubMed"]}   |   IEEE Xplore: {db["IEEE"]}'),
        (621, 35, f'Records screened by title (n = {titles})'),
        (570, 35, f'Records screened by abstract (n = {abstract})'),
        (519, 35, f'Reports sought for retrieval (n = {sought})'),
        (468, 42, f'Reports at recorded assessment stage (n = {assessed})'),
        (410, 42, f'Reports retained in the extraction pool (n = {included})'),
    ]
    for i, (top, height, heading, *body) in enumerate(nodes):
        box(left, top, width, height, heading, *body)
        if i:
            prior_top, prior_height = nodes[i-1][:2]
            arrow((mid, prior_top-prior_height), (mid, top))
    sides = [
        (684, f'Duplicates removed (n = {stages["Duplicate removed"]})'),
        (621, f'Excluded at title (n = {stages["Title exclusion"]})'),
        (570, f'Excluded at abstract (n = {stages["Abstract exclusion"]})'),
        (519, f'Reports not retrieved (n = {stages["Report not retrieved"]})'),
    ]
    for top, heading in sides:
        box(right, top, right_width, 35, heading)
        arrow((left+width, top-17), (right, top-17))
    box(right, 468, right_width, 116,
        f'Reports excluded at assessment (n = {stages["Full-text exclusion"]})',
        f'Outside clinical-care scope: {reasons["E1"]}',
        f'Evaluated agent behaviour not established: {reasons["E3"]}',
        f'Not primary research: {reasons["E4"]}   |   No evaluation: {reasons["E5"]}',
        f'Real-data or clinician criterion: {reasons["E7"]}',
        f'Unresolved eligibility at closure: {reasons["C2"]}')
    arrow((left+width, 451), (right, 451))
    pdf.setStrokeColor(line)
    pdf.line(36, 332, 576, 332)
    text(69, 311, 'SELECTION FOR COMPARATIVE ANALYSIS', 9, True, teal)
    box(left, 298, width, 72, f'Reports analysed (n = {selected})',
        '31 retained from the earlier 38-report set',
        '9 additional reports ranked by field availability',
        'Current taxonomy: 13 dimensions', focus=True)
    box(right, 298, right_width, 60, f'Reports outside the comparison (n = {remaining})',
        'Retained in the extraction pool',
        'Additional eligibility exclusions: 0')
    # Branch the retained pool into its two analysis dispositions.
    pdf.setStrokeColor(line)
    pdf.line(mid, 368, mid, 345)
    pdf.line(53, 345, 453, 345)
    arrow((53, 345), (53, 298))
    arrow((453, 345), (453, 298))
    text(36, 189, 'Interpretation', 10, True)
    text(36, 172, 'Counts describe records and reports. The number of independent studies remains unresolved.', 9.5)
    text(36, 156, 'Of 48 assessment exclusions, 20 were criterion-based and 28 reflect unresolved eligibility at closure.', 9.5)
    text(36, 140, 'The assessment count reflects the screening ledger. Some decisions used abstracts or had limited locators.', 9.5)
    text(36, 104, 'Source: reconciled screening ledger and selected-report registry.', 9, color=line)
    text(36, 87, 'Adapted from PRISMA 2020 (Page et al., BMJ 2021, doi:10.1136/bmj.n71), CC BY 4.0.', 9, color=line)
    pdf.save()


def build_word(output, figure, layout='two-column', task_chart=None, myeloma_chart=None):
    from docx import Document
    from docx.enum.section import WD_SECTION
    from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    from docx.shared import Inches, Pt, RGBColor

    draft = (ROOT / 'docs/manuscript/Paper_Draft.md').read_text(encoding='utf-8')
    manuscript = draft.split('\n---\n', 1)[0]
    blocks = manuscript.split('\n\n')
    title_text = blocks[0].removeprefix('# ')
    subtitle_text = blocks[1].removeprefix('## ')
    authors_text = blocks[2]
    affiliation_text = blocks[3]
    supervisor_text = blocks[4]
    doc = Document()
    doc.core_properties.title = title_text
    doc.core_properties.subject = 'Systematic review of 40 selected reports using a 13-dimension taxonomy'
    doc.core_properties.author = authors_text
    doc.core_properties.keywords = 'clinical agents, large language models, systematic review, taxonomy'
    doc.core_properties.comments = 'Supervisor: Dr. Hussein Hazimeh, Lebanese University'
    chart_images = {1: figure, 2: task_chart, 3: myeloma_chart}
    title_section = doc.sections[0]
    for section in doc.sections:
        section.page_width = Inches(8.5)
        section.page_height = Inches(11)
        section.left_margin = section.right_margin = Inches(0.70)
        section.top_margin = Inches(0.68)
        section.bottom_margin = Inches(0.65)
        section.header_distance = Inches(0.34)
        section.footer_distance = Inches(0.34)
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Times New Roman'
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(3.5)
    normal.paragraph_format.line_spacing = 1.03
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for name, size in [('Title', 20), ('Subtitle', 10.5), ('Heading 1', 10.5), ('Heading 2', 9.5)]:
        style = styles[name]
        style.font.name = 'Times New Roman'
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        for border in style.element.findall('.//' + qn('w:pBdr')):
            border.getparent().remove(border)
    styles['Title'].font.bold = True
    styles['Title'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    styles['Title'].paragraph_format.space_after = Pt(8)
    styles['Title'].paragraph_format.line_spacing = 1.0
    styles['Subtitle'].font.italic = True
    styles['Subtitle'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    styles['Subtitle'].paragraph_format.space_after = Pt(11)
    styles['Heading 1'].font.bold = True
    styles['Heading 1'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    styles['Heading 1'].paragraph_format.space_before = Pt(10)
    styles['Heading 1'].paragraph_format.space_after = Pt(5)
    styles['Heading 1'].paragraph_format.keep_with_next = True
    styles['Heading 2'].font.bold = True
    styles['Heading 2'].font.italic = True
    styles['Heading 2'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    styles['Heading 2'].paragraph_format.space_before = Pt(7)
    styles['Heading 2'].paragraph_format.space_after = Pt(3)
    styles['Heading 2'].paragraph_format.keep_with_next = True

    bookmark_id = [0]

    def add_bookmark(paragraph, number):
        bookmark_id[0] += 1
        name = f'ref_{number}'
        start = OxmlElement('w:bookmarkStart')
        start.set(qn('w:id'), str(bookmark_id[0]))
        start.set(qn('w:name'), name)
        index = 1 if paragraph._p.pPr is not None else 0
        paragraph._p.insert(index, start)
        end = OxmlElement('w:bookmarkEnd')
        end.set(qn('w:id'), str(bookmark_id[0]))
        paragraph._p.append(end)

    def add_hyperlink(paragraph, label, *, url=None, anchor=None, size=None):
        hyperlink = OxmlElement('w:hyperlink')
        if url:
            relation = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
            hyperlink.set(qn('r:id'), relation)
        else:
            hyperlink.set(qn('w:anchor'), anchor)
        run = OxmlElement('w:r')
        properties = OxmlElement('w:rPr')
        fonts = OxmlElement('w:rFonts')
        fonts.set(qn('w:ascii'), 'Times New Roman')
        fonts.set(qn('w:hAnsi'), 'Times New Roman')
        properties.append(fonts)
        color = OxmlElement('w:color')
        color.set(qn('w:val'), '0563C1')
        properties.append(color)
        underline = OxmlElement('w:u')
        underline.set(qn('w:val'), 'single')
        properties.append(underline)
        if size:
            font_size = OxmlElement('w:sz')
            font_size.set(qn('w:val'), str(round(size * 2)))
            properties.append(font_size)
        run.append(properties)
        text_node = OxmlElement('w:t')
        text_node.text = label
        run.append(text_node)
        hyperlink.append(run)
        paragraph._p.append(hyperlink)

    rich_pattern = re.compile(r'(\*\*[^*]+\*\*|\*[^*]+\*|\[\d+(?:,\s*\d+)*\]|https?://[^\s]+)')

    def add_rich_text(paragraph, text, *, base_bold=False, reference_mode=False, size=None):
        for part in rich_pattern.split(text):
            if not part:
                continue
            if part.startswith('http://') or part.startswith('https://'):
                clean_url = part.rstrip('.,;:)')
                trailing = part[len(clean_url):]
                add_hyperlink(paragraph, clean_url, url=clean_url, size=size)
                if trailing:
                    run = paragraph.add_run(trailing)
                    run.font.name = 'Times New Roman'
                    if size:
                        run.font.size = Pt(size)
                continue
            if part.startswith('[') and part.endswith(']') and not reference_mode:
                numbers = re.findall(r'\d+', part)
                paragraph.add_run('[')
                for index, number in enumerate(numbers):
                    if index:
                        paragraph.add_run(', ')
                    add_hyperlink(paragraph, number, anchor=f'ref_{number}', size=size)
                paragraph.add_run(']')
                continue
            is_bold = part.startswith('**') and part.endswith('**')
            is_italic = part.startswith('*') and part.endswith('*') and not is_bold
            value = part[2:-2] if is_bold else part[1:-1] if is_italic else part
            run = paragraph.add_run(value)
            run.bold = base_bold or is_bold
            run.italic = is_italic
            run.font.name = 'Times New Roman'
            if size:
                run.font.size = Pt(size)

    def set_columns(section, count):
        cols = section._sectPr.find(qn('w:cols'))
        if cols is None:
            cols = OxmlElement('w:cols')
            section._sectPr.append(cols)
        cols.set(qn('w:num'), str(count))
        cols.set(qn('w:space'), '360')

    def start_one_column():
        if layout == 'one-column':
            return None
        section = doc.add_section(WD_SECTION.CONTINUOUS)
        set_columns(section, 1)
        return section

    def resume_two_columns():
        if layout == 'one-column':
            return None
        section = doc.add_section(WD_SECTION.CONTINUOUS)
        set_columns(section, 2)
        return section

    # A restrained running head and page number identify the draft without
    # borrowing IEEE journal branding or inventing a publication venue.
    header = title_section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    header.paragraph_format.space_after = Pt(2)
    run = header.add_run('CLINICAL LARGE LANGUAGE MODEL AGENTS  |  40-REPORT REVIEW')
    run.font.name = 'Times New Roman'
    run.font.size = Pt(7.5)
    run.font.color.rgb = RGBColor.from_string('555555')
    p_pr = header._p.get_or_add_pPr()
    p_borders = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '4')
    bottom.set(qn('w:space'), '4')
    bottom.set(qn('w:color'), 'A0A0A0')
    p_borders.append(bottom)
    p_pr.append(p_borders)
    footer = title_section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement('w:fldSimple')
    field.set(qn('w:instr'), 'PAGE')
    footer._p.append(field)
    for run in footer.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(8)

    title = doc.add_paragraph(title_text, style='Title')
    title.paragraph_format.keep_with_next = True
    subtitle = doc.add_paragraph(subtitle_text, style='Subtitle')
    subtitle.paragraph_format.keep_with_next = True
    authors = doc.add_paragraph(authors_text)
    authors.alignment = WD_ALIGN_PARAGRAPH.CENTER
    authors.paragraph_format.space_after = Pt(3)
    authors.paragraph_format.keep_with_next = True
    authors.runs[0].font.size = Pt(10.5)
    affiliation = doc.add_paragraph(affiliation_text)
    affiliation.alignment = WD_ALIGN_PARAGRAPH.CENTER
    affiliation.paragraph_format.space_after = Pt(2)
    affiliation.paragraph_format.keep_with_next = True
    affiliation.runs[0].italic = True
    affiliation.runs[0].font.size = Pt(9)
    supervisor = doc.add_paragraph(supervisor_text)
    supervisor.alignment = WD_ALIGN_PARAGRAPH.CENTER
    supervisor.paragraph_format.space_after = Pt(10)
    supervisor.runs[0].font.size = Pt(9)

    def add_table(block):
        lines = [line.strip('|').split('|') for line in block.splitlines()]
        rows = [lines[0], *lines[2:]]
        table = doc.add_table(rows=len(rows), cols=len(rows[0]))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        first_header = rows[0][0].strip()
        if first_header == 'Dimensions':
            widths = [0.9, 5.45, 0.65]
        elif first_header == 'ID':
            widths = [0.45, 1.35, 3.75, 1.45]
        elif first_header == 'Review':
            widths = [1.35, 2.45, 3.2]
        elif first_header == 'Report and task':
            widths = [1.45, 2.2, 3.35]
        elif len(rows[0]) == 4:
            widths = [2.0, 1.6, 1.8, 1.6]
        elif first_header == 'Evaluation setting':
            widths = [1.45, 1.25, 1.5, 1.5, 1.3]
        elif first_header == 'Baseline design':
            widths = [1.8, 1.2, 1.55, 1.1, 1.35]
        else:
            widths = [1.65, 1.35, 1.25, 1.0, 1.75]
        borders = OxmlElement('w:tblBorders')
        for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            element = OxmlElement('w:' + edge)
            if edge in ('top', 'bottom', 'insideH'):
                element.set(qn('w:val'), 'single')
                element.set(qn('w:sz'), '5' if edge == 'insideH' else '8')
                element.set(qn('w:color'), '777777' if edge == 'insideH' else '222222')
            else:
                element.set(qn('w:val'), 'nil')
            borders.append(element)
        table._tbl.tblPr.append(borders)
        margins = OxmlElement('w:tblCellMar')
        pad = '20' if first_header == 'ID' else '55'  # compact rows for the long appendix table
        for edge, value in [('top', pad), ('bottom', pad), ('start', '75'), ('end', '75')]:
            element = OxmlElement('w:' + edge)
            element.set(qn('w:w'), value)
            element.set(qn('w:type'), 'dxa')
            margins.append(element)
        table._tbl.tblPr.append(margins)
        for column, width in zip(table.columns, widths):
            column.width = Inches(width)
        for i, (row, values) in enumerate(zip(table.rows, rows)):
            properties = row._tr.get_or_add_trPr()
            properties.append(OxmlElement('w:cantSplit'))
            if i == 0:
                properties.append(OxmlElement('w:tblHeader'))
            for cell, value, width in zip(row.cells, values, widths):
                cell.width = Inches(width)
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                paragraph = cell.paragraphs[0]
                paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
                paragraph.paragraph_format.space_after = Pt(1)
                paragraph.paragraph_format.space_before = Pt(1)
                paragraph.paragraph_format.line_spacing = 1.0
                paragraph.paragraph_format.keep_with_next = i == 0
                add_rich_text(paragraph, value.strip(), base_bold=i == 0, size=8.2)
                if i == 0:
                    shade = OxmlElement('w:shd')
                    shade.set(qn('w:fill'), 'EEEEEE')
                    cell._tc.get_or_add_tcPr().append(shade)

    blocks = blocks[5:]
    body_started = False
    abstract_heading = False
    table_full_width_started = False
    in_references = False
    for block in blocks:
        block = block.strip()
        if block.startswith('## 1. Introduction') and not body_started:
            body_section = doc.add_section(WD_SECTION.CONTINUOUS)
            set_columns(body_section, 1 if layout == 'one-column' else 2)
            body_started = True
        if block == '## Abstract':
            abstract_heading = True
            continue
        if abstract_heading:
            paragraph = doc.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            paragraph.paragraph_format.first_line_indent = Inches(0)
            paragraph.paragraph_format.line_spacing = 1.0
            paragraph.paragraph_format.space_after = Pt(5)
            label = paragraph.add_run('Abstract—')
            label.bold = True
            label.font.size = Pt(9)
            text = paragraph.add_run(block)
            text.font.size = Pt(9)
            abstract_heading = False
            continue
        if block.startswith('Index Terms—'):
            paragraph = doc.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            paragraph.paragraph_format.first_line_indent = Inches(0)
            paragraph.paragraph_format.space_after = Pt(8)
            label, *terms = block.split('—', 1)
            term_label = paragraph.add_run(label + '—')
            term_label.bold = True
            term_label.font.size = Pt(8.5)
            term_text = paragraph.add_run(terms[0] if terms else '')
            term_text.font.size = Pt(8.5)
            continue
        if block.startswith('### '):
            heading_text = block[4:]
            if heading_text.startswith(tuple(f'{i}.' for i in range(1, 10))):
                heading_text = re.sub(r'^(\d+(?:\.\d+)*\.)\s*', r'\1 ', heading_text)
            heading = doc.add_heading(heading_text, level=2)
            heading.paragraph_format.keep_with_next = True
        elif block.startswith('## '):
            heading_text = block[3:]
            heading_text = re.sub(r'^(\d+(?:\.\d+)*\.)\s*', r'\1 ', heading_text)
            heading = doc.add_heading(heading_text.upper(), level=1)
            heading.paragraph_format.keep_with_next = True
            in_references = heading_text.lower() == 'references'
        elif block.startswith('|'):
            add_table(block)
            if body_started and table_full_width_started:
                resume_two_columns()
                table_full_width_started = False
        elif re.match(r'^Table \d+\. ', block):
            if body_started and layout == 'two-column':
                start_one_column()
                table_full_width_started = True
            caption = doc.add_paragraph(block, style='Caption')
            caption.paragraph_format.keep_with_next = True
            caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
            caption.paragraph_format.space_before = Pt(4)
            caption.paragraph_format.space_after = Pt(3)
            for run in caption.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(8.5)
                run.font.color.rgb = RGBColor(0, 0, 0)
        elif re.match(r'^\[Figure \d+\.', block):
            figure_number = int(re.match(r'^\[Figure (\d+)\.', block).group(1))
            figure_path = chart_images.get(figure_number)
            if figure_path is None:
                raise ValueError(f'Figure {figure_number} has no supplied image path')
            if body_started and layout == 'two-column':
                start_one_column()
            image_paragraph = doc.add_paragraph()
            image_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            image_paragraph.paragraph_format.space_before = Pt(4)
            image_paragraph.add_run().add_picture(
                str(figure_path), width=Inches(6.8 if layout == 'one-column' else 5.0))
            caption_text = re.sub(r'^\[(.*?)\](?:\([^)]+\))?$', r'\1', block)
            caption_text = caption_text.replace('Figure ', 'Fig. ', 1)
            caption = doc.add_paragraph(caption_text)
            caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
            caption.paragraph_format.space_after = Pt(6)
            caption.runs[0].font.size = Pt(8.5)
            if body_started and layout == 'two-column':
                resume_two_columns()
        else:
            for row in block.splitlines():
                paragraph = doc.add_paragraph()
                paragraph.paragraph_format.first_line_indent = Inches(0.13) if not in_references else Inches(0)
                if in_references:
                    paragraph.paragraph_format.left_indent = Inches(0.18)
                    paragraph.paragraph_format.first_line_indent = Inches(-0.18)
                    paragraph.paragraph_format.space_after = Pt(2)
                    paragraph.paragraph_format.line_spacing = 1.0
                    reference_number = re.match(r'^(\d+)\. ', row)
                    if reference_number:
                        add_bookmark(paragraph, reference_number.group(1))
                add_rich_text(paragraph, row, reference_mode=in_references,
                              size=8 if in_references else None)
    doc.save(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=['pdf', 'docx'])
    parser.add_argument('output', type=Path)
    parser.add_argument('--figure', type=Path)
    parser.add_argument('--layout', choices=['two-column', 'one-column'], default='two-column')
    parser.add_argument('--task-chart', type=Path,
                        default=ROOT / 'archive/2026-11-28_build_assets/figures/figure_2_task_distribution.png')
    parser.add_argument('--myeloma-chart', type=Path,
                        default=ROOT / 'archive/2026-11-28_build_assets/figures/figure_3_myeloma_concordance.png')
    args = parser.parse_args()
    if args.kind == 'pdf':
        build_figure(args.output)
    else:
        if args.figure is None:
            parser.error('--figure is required for DOCX')
        build_word(args.output, args.figure, args.layout, args.task_chart, args.myeloma_chart)
