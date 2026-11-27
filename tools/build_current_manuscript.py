"""Build the current selection figure and Word draft from repository sources."""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

from reportlab.lib import colors
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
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


def build_word(output, figure):
    from docx import Document
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt, RGBColor

    draft = (ROOT / 'docs/manuscript/Paper_Draft.md').read_text(encoding='utf-8')
    manuscript = draft.split('\n---\n', 1)[0]
    doc = Document()
    doc.core_properties.title = 'Agentic AI in clinical care'
    doc.core_properties.subject = 'Taxonomy based analysis of 40 selected reports'
    section = doc.sections[0]
    section.top_margin = section.bottom_margin = Inches(0.78)
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Cambria'
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(7)
    normal.paragraph_format.line_spacing = 1.15
    for name, size in [('Title', 23), ('Subtitle', 13), ('Heading 1', 15), ('Heading 2', 12)]:
        style = styles[name]
        style.font.name = 'Cambria'
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string('000000')
        for border in style.element.findall('.//' + qn('w:pBdr')):
            border.getparent().remove(border)
    title = doc.add_paragraph('Agentic AI in clinical care', style='Title')
    title.paragraph_format.keep_with_next = True
    doc.add_paragraph('A taxonomy based comparison of 40 selected reports', style='Subtitle')
    doc.add_paragraph('Working manuscript • 27 November 2026')
    for block in manuscript.split('\n\n')[2:]:
        block = block.strip()
        if block.startswith('### '):
            doc.add_heading(block[4:], level=2)
        elif block.startswith('## '):
            doc.add_heading(block[3:], level=1)
        elif block.startswith('[Figure 1.'):
            doc.add_page_break()
            doc.add_heading('Figure 1  Report selection flow', level=1)
            doc.add_picture(str(figure), width=Inches(6.25))
            doc.add_page_break()
        else:
            for row in block.splitlines():
                paragraph = doc.add_paragraph()
                for i, part in enumerate(re.split(r'\*\*([^*]+)\*\*', row)):
                    run = paragraph.add_run(part.replace('*', ''))
                    run.bold = i % 2 == 1
    doc.save(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=['pdf', 'docx'])
    parser.add_argument('output', type=Path)
    parser.add_argument('--figure', type=Path)
    args = parser.parse_args()
    if args.kind == 'pdf':
        build_figure(args.output)
    else:
        if args.figure is None:
            parser.error('--figure is required for DOCX')
        build_word(args.output, args.figure)
