"""Render the current finalized report-selection flow from the combined register."""
import json
from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'outputs/Prisma'
DATA = json.loads((ROOT / 'outputs/Prisma/supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json').read_text(encoding='utf-8'))
S = DATA['summary']
WIDTH, HEIGHT = landscape(A3)
BLUE = HexColor('#234b70')
INK = HexColor('#172d40')
RED = HexColor('#934345')
GREEN = HexColor('#28644c')
AMBER = HexColor('#8a6221')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / 'Primary_Agentic_Selection_Flow.pdf'
    c = canvas.Canvas(str(path), pagesize=(WIDTH, HEIGHT))
    c.setTitle('PRISMA report-selection flow - clinical LLM agents')
    c.setAuthor('Clinical LLM review project')
    c.setFillColor(INK)
    c.setFont('Helvetica-Bold', 23)
    c.drawCentredString(WIDTH / 2, HEIGHT - 35, 'Clinical LLM agents: current PRISMA selection flow')
    c.setFont('Helvetica', 12)
    c.drawCentredString(WIDTH / 2, HEIGHT - 56, 'Finalized report selection. First-pass screening and later reassessments are distinguished below.')

    def paragraph(text, x, y, w, h, size=11, color=INK, bold=False):
        style = ParagraphStyle('cell', fontName='Helvetica-Bold' if bold else 'Helvetica', fontSize=size,
                               leading=size * 1.22, textColor=color, alignment=TA_CENTER)
        p = Paragraph(text, style)
        _, ph = p.wrap(w - 14, h - 10)
        assert ph <= h - 8, ('Text exceeds box', text, ph, h)
        p.drawOn(c, x + 7, y + (h - ph) / 2)

    def box(text, x, y, w, h, kind='main', size=11):
        color = {'main': BLUE, 'exclude': RED, 'pending': AMBER, 'retain': GREEN}[kind]
        fill = {'main': '#eef3f9', 'exclude': '#fcf2f2', 'pending': '#fff7e8', 'retain': '#ecf6f0'}[kind]
        c.setStrokeColor(color)
        c.setFillColor(HexColor(fill))
        c.setLineWidth(1.1)
        c.roundRect(x, y, w, h, 6, fill=1, stroke=1)
        paragraph(text, x, y, w, h, size=size, color=INK)

    def arrow(x1, y1, x2, y2):
        c.setStrokeColor(BLUE)
        c.setFillColor(BLUE)
        c.setLineWidth(1.1)
        c.line(x1, y1, x2, y2)
        p = c.beginPath()
        if x1 == x2:
            p.moveTo(x2, y2)
            p.lineTo(x2 - 3, y2 + 6)
            p.lineTo(x2 + 3, y2 + 6)
        else:
            p.moveTo(x2, y2)
            p.lineTo(x2 - 6, y2 - 3)
            p.lineTo(x2 - 6, y2 + 3)
        p.close()
        c.drawPath(p, fill=1, stroke=0)

    margin, gap = 28, 32
    lane_w = (WIDTH - 2 * margin - gap) / 2
    main_w, side_w, inner_gap = 294, lane_w - 294 - 14, 14
    y_top, step, box_h = HEIGHT - 155, 77, 60
    left_x, right_x = margin, margin + lane_w + gap
    c.setFillColor(INK)
    c.setFont('Helvetica-Bold', 14)
    c.drawCentredString(left_x + lane_w / 2, HEIGHT - 91, 'DATABASE SEARCH: documented task records')
    c.drawCentredString(right_x + lane_w / 2, HEIGHT - 91, 'OTHER SOURCES: preselected papers + downloads')

    def row(x, i, text, side=None, side_kind='exclude', main_kind='main', connect=True):
        y = y_top - i * step
        box(text, x, y, main_w, box_h, main_kind)
        if side:
            box(side, x + main_w + inner_gap, y, side_w, box_h, side_kind, size=10.3)
            arrow(x + main_w, y + box_h / 2, x + main_w + inner_gap, y + box_h / 2)
        if i and connect:
            arrow(x + main_w / 2, y + step, x + main_w / 2, y + box_h)

    row(left_x, 0, '<b>Records identified: 2,172</b><br/>PubMed 868; IEEE 1,092; Springer 212',
        '<b>Removed before screening: 97</b><br/>88 duplicates; 9 other removals')
    row(left_x, 1, '<b>Title screening: 2,075</b>', '<b>First-pass title exclusions: 1,011</b><br/>E1 659; E2 151; E3 64; E5 137')
    row(left_x, 2, '<b>Abstract screening: 1,064</b>', '<b>First-pass abstract exclusions: 342</b><br/>Includes 4 duplicates found during screening')
    row(left_x, 3, '<b>Passed title/abstract screening: 722</b>', '<b>First-pass scope exclusions: 467</b><br/>RAG-only interpretation')
    db = S['final_database_route']
    dc = db['decisions']
    row(left_x, 4, f"<b>Reports sought after reassessment: {db['sought']}</b><br/>255 first pass + 9 reopened records", f"<b>Full reports not retrieved: {dc['Not retrieved']}</b>")
    row(left_x, 5, f"<b>Reports assessed: {dc['Retain'] + dc['Exclude']}</b><br/>122 original + 8 reopened with full text", f"<b>Reports excluded: {dc['Exclude']}</b><br/>Primary reasons are recorded individually")
    row(left_x, 6, f"<b>Included reports: {dc['Retain']}</b>", main_kind='retain')

    other = S['final_other_sources_route']
    sc = other['decisions']
    row(right_x, 0, '<b>Supplementary source entries: 94</b><br/>46 preselected + 48 download entries',
        f"<b>Linked / repeated entries: {other['entries_linked_to_database_or_repeated']}</b><br/>23 linked to original screening + 1 repeated within the batch")
    row(right_x, 1, f"<b>Additional reports to this review: {other['new_reports']}</b>",
        f"<b>Full report not retrieved: {sc['Not retrieved']}</b><br/>Incomplete preview")
    row(right_x, 2, f"<b>Reports assessed: {sc['Retain'] + sc['Exclude']}</b>",
        f"<b>Reports excluded: {sc['Exclude']}</b><br/>Primary reasons are recorded individually")
    row(right_x, 3, f"<b>Included reports: {sc['Retain']}</b>", main_kind='retain')
    box('<b>Nine linked records reopened in the database branch</b><br/>3 title exclusions, 3 abstract exclusions, 3 scope exclusions.<br/>Reassessment: 1 included, 7 excluded, 1 full report unavailable.<br/>Their IDs and earlier decisions are preserved in the register.',
        right_x, y_top - 4.5 * step, lane_w, 86, 'main', size=11)
    note_y = y_top - 6 * step
    paragraph('94 - 24 = 70 additional reports.<br/>The 9 reopened records are counted once, in the 264-report database branch.<br/>264 + 70 = 334 unique reports tracked.',
              right_x, note_y, lane_w, 67, size=11)

    totals = S['combined_working_decisions']
    footer_y = 83
    box(f"<b>Current selection: {S['selected_reports']} included reports</b><br/>"
        f"88 database-route + 28 other-source reports. Across both routes: {S['excluded_reports']} excluded; {S['unretrieved_reports']} not retrieved.<br/>"
        'Unique investigations are not yet counted separately; report-to-study linkage remains to be established.',
        margin, footer_y, WIDTH - 2 * margin, 72, size=12)
    paragraph('Source: preserved original screening records and records/All_Reports_Primary_and_Secondary_Decisions.json. Original decisions remain available alongside current decisions.<br/>'
              'Current selection adopts the AI-assisted source assessments at the user\'s request. Independent human adjudication and source authentication are not established.<br/>'
              'The complete review still requires study linkage, critical appraisal and synthesis. This diagram counts reports, not underlying investigations.',
              margin, 20, WIDTH - 2 * margin, 55, size=9)
    c.showPage()
    c.save()
    assert path.is_file()
    print(f'Created {path.name}.')


if __name__ == '__main__':
    main()
