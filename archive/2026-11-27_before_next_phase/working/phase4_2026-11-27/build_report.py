"""Render the reconciled PRISMA diagram and its documented review methods."""
from pathlib import Path
import csv
import hashlib
import json
from xml.sax.saxutils import escape

from reportlab.graphics import renderPDF, renderSVG
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, PageBreak, Table, TableStyle

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
DATA = json.loads((WORK / 'reconciliation_summary.json').read_text(encoding='utf-8'))
QUERIES = json.loads((WORK / 'Search_Strategies.json').read_text(encoding='utf-8'))
OUTPUT = ROOT / 'Agentic_AI_Clinical/Prisma.pdf'
SVG = ROOT / '01_Search_and_PRISMA/PRISMA_Current_85_Reports.svg'
INK = colors.HexColor('#20364A')
BLUE = colors.HexColor('#315B7A')
PALE = colors.HexColor('#EDF3F7')
MUTED = colors.HexColor('#526675')
WIDTH, HEIGHT = A4


def fonts():
    for name, filename in [('Review', 'arial.ttf'), ('ReviewBold', 'arialbd.ttf'), ('Query', 'consola.ttf')]:
        path = Path('C:/Windows/Fonts') / filename
        assert path.is_file(), path
        pdfmetrics.registerFont(TTFont(name, str(path)))
    pdfmetrics.registerFontFamily('Review', normal='Review', bold='ReviewBold', italic='Review', boldItalic='ReviewBold')


def wrap(text, width, font='Review', size=10):
    lines, line = [], ''
    for word in text.split():
        proposed = (line + ' ' + word).strip()
        if line and pdfmetrics.stringWidth(proposed, font, size) > width:
            lines.append(line)
            line = word
        else:
            line = proposed
    return lines + [line]


def diagram():
    d = Drawing(WIDTH, HEIGHT)

    def text(x, y, value, size=10, bold=False, color=INK):
        d.add(String(x, y, value, fontName='ReviewBold' if bold else 'Review', fontSize=size, fillColor=color))

    def box(x, top, width, height, title, lines, fill=colors.white, size=10):
        d.add(Rect(x, top - height, width, height, rx=4, ry=4, fillColor=fill, strokeColor=BLUE, strokeWidth=.7))
        y = top - 18
        for line in wrap(title, width - 22, 'ReviewBold', 10.5):
            text(x + 11, y, line, 10.5, True)
            y -= 13
        y -= 3
        for value in lines:
            for line in wrap(value, width - 22, size=size):
                text(x + 11, y, line, size)
                y -= size + 3
        assert y >= top - height + 2, (title, y)

    def arrow(x1, y1, x2, y2):
        d.add(Line(x1, y1, x2, y2, strokeColor=BLUE, strokeWidth=.9))
        if y2 < y1:
            points = [x2, y2, x2 - 3, y2 + 6, x2 + 3, y2 + 6]
        else:
            points = [x2, y2, x2 - 6, y2 - 3, x2 - 6, y2 + 3]
        d.add(Polygon(points, fillColor=BLUE, strokeColor=BLUE))

    text(36, 803, 'Selection of clinical LLM-agent reports', 18, True)
    text(36, 783, 'PRISMA 2020 structure | selection closed 27 November 2026', 10, color=MUTED)
    left, right, bw, center = 46, 324, 226, 159
    text(left, 757, 'IDENTIFICATION', 8.5, True, BLUE)
    box(left, 744, bw, 75, 'Database records identified (n = 542)', ['PubMed: 339', 'IEEE Xplore: 203'])
    box(right, 744, bw, 75, 'Records removed before screening', ['Duplicates: 3', 'No additional pre-screen removals recorded'])
    arrow(left + bw, 706, right, 706)
    text(left, 651, 'SCREENING', 8.5, True, BLUE)
    box(left, 639, bw, 51, 'Records screened by title', ['n = 539'])
    box(right, 639, bw, 51, 'Records excluded at title', ['n = 277'])
    arrow(center, 669, center, 639)
    arrow(left + bw, 613, right, 613)
    box(left, 558, bw, 51, 'Abstracts screened', ['n = 262'])
    box(right, 558, bw, 51, 'Records excluded at abstract', ['n = 25'])
    arrow(center, 588, center, 558)
    arrow(left + bw, 532, right, 532)
    text(left, 488, 'RETRIEVAL AND ELIGIBILITY', 8.5, True, BLUE)
    box(left, 476, bw, 51, 'Reports sought for retrieval', ['n = 237'])
    box(right, 476, bw, 51, 'Reports not retrieved', ['n = 104; retrieval closed by user'])
    arrow(center, 507, center, 476)
    arrow(left + bw, 450, right, 450)
    box(left, 395, bw, 65, 'Full-text assessment recorded', ['n = 133', 'Source-verification limits apply'])
    box(right, 395, bw, 183, 'Reports excluded (n = 48)', [
        'E1 Outside clinical-care scope: 9',
        'E3 Agent behavior not established: 7',
        'E4 Not primary research: 2',
        'E5 No evaluation: 1',
        'E7 Real-data/clinician rule: 1',
        'C2 Unresolved eligibility: 28',
        '(user-directed closure)',
        '20 criterion-based + 28 closure decisions',
    ], size=9.2)
    arrow(center, 425, center, 395)
    arrow(left + bw, 362, right, 362)
    text(left, 310, 'INCLUDED', 8.5, True, BLUE)
    box(left, 298, bw, 86, 'Reports included (n = 85)', [
        'Open candidate decisions: 0',
        'Unique studies/cohorts: not yet established',
    ], fill=PALE)
    arrow(center, 330, center, 298)
    notes = [
        'Recorded eligibility flow: 237 = 104 + 133; 133 = 48 + 85. This reconstructs the amended existing collection, not a new search.',
        'The 28 C2 exclusions reflect unresolved eligibility at user-directed closure. They are not additional findings of failure of E1-E7.',
        'The 133 assessment-stage records do not establish a complete independent full-text review: 6 criterion exclusions cite abstracts only, 3 lack a locator, and 12 C2 records cite abstracts only. See pages 4 and 6.',
        '85 is a report count. Independent screening/extraction, formal risk-of-bias appraisal and cohort linkage remain unresolved.',
    ]
    y = 188
    for note in notes:
        for line in wrap(note, WIDTH - 76, size=8.5):
            text(38, y, line, 8.5, color=MUTED)
            y -= 10.5
        y -= 5
    text(38, 34, 'Adapted structure: Page et al., BMJ 2021;372:n71. PRISMA templates: CC BY 4.0.', 7.8, color=MUTED)
    text(38, 22, 'www.prisma-statement.org/prisma-2020-flow-diagram | Reconciled from the local screening and closure registers.', 7.5, color=MUTED)
    return d


def main():
    fonts()
    chart = diagram()
    renderSVG.drawToFile(chart, str(SVG))
    svg_text = SVG.read_text(encoding='utf-8').replace('font-family: ReviewBold;',
        'font-family: Arial, Helvetica, sans-serif; font-weight: 700;').replace('font-family: Review;',
        'font-family: Arial, Helvetica, sans-serif;')
    svg_text = svg_text.replace('<title>...</title>', '<title>PRISMA: 85 selected clinical LLM-agent reports</title>')
    svg_text = svg_text.replace('<desc>...</desc>', '<desc>Reconciled selection flow from 542 identified records. Eligibility and independent-review limitations appear below the diagram.</desc>')
    SVG.write_text(svg_text, encoding='utf-8', newline='\n')
    styles = {
        'title': ParagraphStyle('Title', fontName='ReviewBold', fontSize=20, leading=24, textColor=INK, spaceAfter=12),
        'sub': ParagraphStyle('Sub', fontName='ReviewBold', fontSize=11.5, leading=15, textColor=BLUE, spaceBefore=10, spaceAfter=5),
        'body': ParagraphStyle('Body', fontName='Review', fontSize=10, leading=13.5, textColor=INK, spaceAfter=7),
        'small': ParagraphStyle('Small', fontName='Review', fontSize=8.5, leading=11, textColor=INK, spaceAfter=5),
        'query': ParagraphStyle('Query', fontName='Query', fontSize=8.3, leading=11, textColor=INK, spaceAfter=9, splitLongWords=True),
    }
    story = [Spacer(1, 690), PageBreak()]

    def p(value, style='body'):
        story.append(Paragraph(value, styles[style]))

    def title(value):
        p(value, 'title')

    def heading(value):
        p(value, 'sub')

    def table(headers, records, widths):
        content = [[Paragraph(escape(str(v)), styles['small']) for v in row] for row in [headers] + records]
        t = Table(content, colWidths=widths, repeatRows=1, hAlign='LEFT')
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), PALE),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 7), ('RIGHTPADDING', (0, 0), (-1, -1), 7),
            ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ('LINEBELOW', (0, 0), (-1, 0), .5, BLUE),
            ('LINEBELOW', (0, 1), (-1, -1), .2, colors.HexColor('#DCE4EA')),
        ]))
        story.append(t)
        story.append(Spacer(1, 6))

    title('Review objectives and eligibility')
    p('This review examines LLM-based agents used for clinical care and care-facing documentation or decision support. It relates clinical tasks, agent design, evaluation conditions and reported outcomes through a 14-dimension taxonomy. PRISMA 2020 guides reporting [1]; the present report reconciles existing records rather than rerunning a literature search.')
    heading('Research questions retained from the existing manuscript')
    for value in [
        '<b>RQ1.</b> Which clinical tasks, populations and care settings are addressed, and what information do the systems receive and produce?',
        '<b>RQ2.</b> How are agents, models, external knowledge and tools organized, and what control do clinicians retain over system actions?',
        '<b>RQ3.</b> How are systems evaluated, and which technical, clinician and patient outcomes are measured under each evaluation setting?',
        '<b>RQ4.</b> What reporting gaps and unresolved comparisons limit the interpretation of clinical performance, safety and human oversight?',
    ]:
        p(value)
    heading('Eligibility rules and amendments')
    p('The documented scope requires English-language, peer-reviewed primary research published in 2023-2026, an LLM-based clinical agent contribution and an evaluation. Publication status remains an eligibility assertion requiring independent verification; it is not established by a filename or database listing alone.')
    table(['Rule', 'Recorded operational meaning'], [
        ['E1', 'Exclude non-care tasks, administrative-only systems, research tools and medical-professional education. Patient education remains care-facing.'],
        ['E2 / E3', 'The proposed system must use an LLM and demonstrate evaluated agent behavior. Standalone prompting, RAG-only chatbots and independent fixed ensembles do not establish that behavior.'],
        ['E4 / E5', 'Require primary research and evaluation of the proposed system.'],
        ['E7', 'Require real clinical data OR actual participating doctors/nurses. Simulated settings can qualify through either route. Planned future oversight is insufficient.'],
        ['E6 / E8', 'Retrieval failure is reported separately. The prospective/RCT-only restriction E8 was withdrawn post hoc on 26 November 2026.'],
    ], [65, 446])
    p('Role-staged interaction, model-directed control and development-stage agency are coded separately. Removing E8 permits retrospective and other eligible evaluations; it does not make designs equivalent. C2 is an administrative closure category, not a new scientific criterion.', 'small')

    story.append(PageBreak())
    title('Documented literature search')
    p('<b>Search date:</b> 13 November 2026, as recorded in the original screening workbook and explanation document. <b>Sources:</b> PubMed (339 records) and IEEE Xplore Command Search (203 records). <b>Publication window:</b> 2023-2026. The preserved collection contains records from 2024-2026; none are dated 2023.')
    p('The refined strategy combines agent, LLM and clinical concepts. The earlier 28 October search involving Springer is historical and is not added to the 542-record identification total. Archive PDFs and NCBI/Europe PMC full text supported retrieval of already identified records; they are not additional identification streams.')
    heading('PubMed: saved query, transcribed verbatim')
    p(escape(QUERIES['pubmed']['query']), 'query')
    heading('IEEE Xplore: saved Command Search query')
    p(escape(QUERIES['ieee']['query']), 'query')
    p('Recorded IEEE interface limits were 2023-2026 and Journals + Conferences. Its actual query uses Abstract fields, despite broader title/abstract wording elsewhere in the old guide. English and peer-reviewed status are eligibility rules; the saved IEEE string alone does not demonstrate those filters.')
    heading('Search reproducibility limits')
    p('Both exact strings agree between the preserved original workbook and the explanation document. Independent database run receipts, exact execution times, original export settings, search peer review and a versioned search-validation protocol are not available in the inspected records. The broad date limit includes 2026, but the documented last search remains 13 November 2026. Later metadata checks and this reconciliation are not a search update. These distinctions follow the search-transparency purpose of PRISMA-S [2].')

    story.append(PageBreak())
    title('Selection history and reconstruction')
    p('Each of the 542 records receives one terminal stage in PRISMA_Record_Ledger.csv. The reconciliation applies duplicate, title and abstract decisions first, then the dated closure override, prior criterion-based exclusions and the selected-report registry. It preserves original decision columns: the 28 old Pending full-text cells become C2 only in the derived reporting ledger.')
    table(['Stage', '13 Nov snapshot', '26 Nov reassessment', '27 Nov closure'], [
        ['Identified / duplicates', '542 / 3', '542 / 3', '542 / 3'],
        ['Titles screened / excluded', '539 / 277', '539 / 277', '539 / 277'],
        ['Abstracts screened / excluded', '262 / 104', '262 / 25', '262 / 25'],
        ['Reports sought / not retrieved', '158 / 71', '237 / 104', '237 / 104'],
        ['Full-text assessment recorded', '87', '133', '133'],
        ['Full-text exclusions', '49', '20', '48'],
        ['Included reports', '38', '85', '85'],
        ['Pending full-text decisions', 'Not reconstructed', '28', '0'],
    ], [203, 97, 112, 99])
    p('Comparison with the saved original ledger identifies 80 prior abstract exclusions reopened and one prior abstract inclusion newly excluded: a net reduction of 79 exclusions. Abstract_Decision_Changes_81.csv identifies every changed row. No new database records were added. Changes in retrieval totals are not failures to retrieve previously available reports. Each of the three original duplicate flags has a DOI-matched retained PubMed record; the historical deduplication software and full rule sequence are undocumented.', 'small')
    heading('Recorded full-text exclusions: 48 reports')
    table(['Code', 'Primary recorded reason', 'Reports'], [
        ['E1', 'Outside clinical-care scope', '9'],
        ['E3', 'Evaluated agent behavior not established', '7'],
        ['E4', 'Not primary research', '2'],
        ['E5', 'No evaluation of the system', '1'],
        ['E7', 'Real-data/participating-clinician rule', '1'],
        ['C2', 'Eligibility unresolved at user-directed closure', '28'],
    ], [48, 405, 58])
    p('Full_Text_Exclusions_48.csv retains each title, identifier, recorded reason and evidence locator. The separate 104 not-retrieved reports remain outside the full-text-exclusion total. Of the 20 criterion-coded exclusions, 6 cite only an abstract and 3 lack a detailed locator; 12 C2 records cite only an abstract. Thus 133 is the recorded assessment-stage count, not proof of complete or independent full-text adjudication.', 'small')

    story.append(PageBreak())
    title('Extraction, taxonomy and comparison')
    heading('Data collection and checking')
    p('The Phase 2 registry maps each of 85 selected reports to an exact published title, stable internal identifier, unchanged PDF filename and bibliographic reference. Existing review cards and Phase 3 extraction record clinical tasks, system contributions, data, models, evaluation protocols, metric-specific findings and limitations. Sources include inspected PDFs and explicitly identified JATS full text or bibliographic metadata where used. No report or PDF was added by Phase 4.')
    p('Phase 3 uses page-addressed source passages, targeted source inspection and AI-assisted extraction. Its evidence ledger contains 1,991 automatically collected passages; that total is not a count of independently verified findings. Source locations and saved workbook cells allow checking, but no independent duplicate extraction or completed disagreement-resolution process is documented. Authors were not contacted as part of the documented Phase 4 work.')
    p('Extracted items include dataset origin, sample units, access, splits and external validation; model configuration and adaptation; planning, memory, tools and agent interaction; oversight and privacy; comparators, outcome definitions, reported values and resource use. Author-reported model-selection reasons remain separate from reviewer interpretations. Not Reported, Not Applicable, Not evaluated, uncertainty and explicit negative evidence remain distinct; unavailable information is not imputed.')
    heading('Taxonomy construction')
    p('The existing framework combines nine review-derived dimensions (clinical purpose/users, inputs, outputs/interaction, model/knowledge, agent design, integration/use, evaluation design, outcomes and safety/oversight) with D10-D14: meaning preservation, human-AI error complementarity, provider diversity, scoring dependence and evaluator-context dependence. The local professor SLR informed the workbook structure; its unrelated taxonomy categories were not adopted.')
    p('Phase 3 applies the same definitions to all 85 reports, using explicit evidence levels and separate agency-stage labels. Fourteen category sheets synchronize with the full extraction matrix. Formula-based frequencies and percentages use the 85-report denominator for single primary assignments; overlapping features require explicit denominators. A separate proposed five-dimension replacement remains unadopted. The review-comparison index selects 12 of 27 clinical reviews by coverage of at least five of the original nine dimensions; these reviews remain contextual literature, outside the 85-report corpus.')
    heading('Comparative analysis')
    p('Eleven clinical task groups structure report-level comparisons. Numerical comparisons prioritize matched within-report conditions and retain original metrics, sample units, directions and comparators. Cross-report conclusions remain qualitative when tasks, datasets, model configurations or evaluation protocols differ. No pooled effect estimate, meta-analysis or artificial overall performance score was calculated, and no new model experiments were performed. Missing reporting cannot establish feature absence or clinical benefit.')
    p('The 85 reports are not 85 proven independent studies. P52 and P53 may share a 62-patient radiotherapy cohort; linked development and trial reports also require adjudication. Reports remain separate for descriptive taxonomy counts, while patients and cohorts must not be summed as independent replications.')

    story.append(PageBreak())
    title('Appraisal and reporting limitations')
    heading('Study quality and risk of bias')
    p('The available extraction describes sampling, study design, comparators, split transparency, external validation, missing information and author/reviewer limitations. These descriptions support cautious interpretation of evidence strength, but they do not constitute a completed formal risk-of-bias assessment. No design-specific appraisal tool, reviewer-level judgments, consensus process or valid aggregate quality grade is documented. Phase 4 therefore assigns no invented appraisal scores and does not claim low risk of bias.')
    p('Formal appraisal remains to be specified for the mixed designs and performed with independently checked judgments. Likewise, no formal assessment of publication/reporting bias or certainty of the body of evidence is documented. Absence of meta-analysis does not remove these reporting limitations.')
    heading('Outstanding information and consequences')
    table(['Issue', 'Documented status / implication'], [
        ['Reviewer independence', 'All 542 Reviewer 2 fields are blank. Claude-labeled suggestions and subsequent Codex assistance are not independent human double screening. No human-reviewer count, agreement statistic or adjudication process can be inferred.'],
        ['Assessment-stage evidence', 'Full-text locators are incomplete for some excluded reports. The diagram labels 133 as a recorded assessment-stage count and retains the reason/source trail for review.'],
        ['Post hoc decisions', 'E8 was withdrawn after inconsistent application. C2 closes 28 unresolved candidates by user direction; it does not establish an E1-E7 failure. Both changes can affect selection bias.'],
        ['Retrieval loss', '104 reports remain not retrieved at closure. Their availability and eligibility were not resolved; exclusion from synthesis can affect coverage.'],
        ['Search documentation', 'Exact saved queries and a dated statement survive. Original run receipts, precise export settings and search peer review are unavailable.'],
        ['Independent study units', 'Cohort/report linkage remains incomplete. Use report denominators and avoid independent patient totals or pooled effects.'],
        ['Protocol and registration', 'No prospective registration or accessible prespecified protocol was located in the inspected project records. Do not describe the amendments as preregistered.'],
        ['Full reporting status', 'This document reports available methods and gaps. It is not a certification of PRISMA compliance or a completed critical appraisal.'],
    ], [120, 391])
    p('These gaps require substantive review or original records; formatting changes cannot resolve them. The count reconciliation closes no scientific uncertainty and does not replace clinical review.', 'small')

    story.append(PageBreak())
    title('Provenance and use in the manuscript')
    p('This Phase 4 document supersedes the historical 38-report flow for reporting the current selection. It leaves the original PRISMA PDF/PNG, published research PDFs, workbooks and completed extraction unchanged. The diagram is also available as an editable SVG for placement in the methodology section during Phase 5. The existing abstract/introduction still contains historical counts and requires its scheduled Phase 5 revision; it has not been silently treated as current.')
    heading('Supporting audit files')
    table(['File in working/phase4_2026-11-27/', 'Purpose'], [
        ['PRISMA_Record_Ledger.csv', 'One terminal stage per original search record, retaining original decisions and closure overrides.'],
        ['Full_Text_Exclusions_48.csv', '48 report-level exclusions with titles, reasons and available evidence locators.'],
        ['Duplicate_Map.csv', 'Three removed IEEE records and their DOI-matched retained PubMed counterparts.'],
        ['PRISMA_Counts.csv; Exclusion_Reasons.csv', 'Machine-readable stage and reason counts for the diagram and independent checks.'],
        ['Search_Strategies.json', 'Verbatim saved queries, recorded limits, search date and source provenance.'],
        ['Methodology_Evidence_Map.csv', 'Claim-to-source map and explicit limitations for the requested methodology elements.'],
        ['reconciliation_summary.json', 'Input hashes, numerical reconciliation and remaining methodological gaps.'],
    ], [241, 270])
    heading('Primary local evidence')
    p('Selection: working/selection_closure_2026-11-27/Screening_Register.csv, Closed_Reports.csv and selection_summary.json; membership and amendments: working/phase2_2026-11-26/Paper_Registry.csv and ELIGIBILITY_AMENDMENT.txt. Search: 06_For_the_Doctor/Explanation_for_Dr_Hazimi.docx and the preserved original screening workbook in AgenticAiClinical_Archive/2026-11-14_before_local_links/. Extraction: working/phase3_2026-11-26/Verified_Extraction.csv, analysis.json, Evidence_Ledger.csv and PHASE3_ANALYSIS.txt. Research questions: Clinical_AI_Abstract_and_Introduction_Updated.docx.', 'small')
    heading('Reporting references')
    p('[1] Page MJ et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ. 2021;372:n71. <link href="https://doi.org/10.1136/bmj.n71" color="#315B7A">doi:10.1136/bmj.n71</link>. Official diagram structure: <link href="https://www.prisma-statement.org/prisma-2020-flow-diagram" color="#315B7A">PRISMA flow diagram</link> (CC BY 4.0).', 'small')
    p('[2] Rethlefsen ML et al. PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. Systematic Reviews. 2021;10:39. <link href="https://doi.org/10.1186/s13643-020-01542-z" color="#315B7A">doi:10.1186/s13643-020-01542-z</link>.', 'small')
    p('Official reporting resources consulted on 27 November 2026: <link href="https://www.prisma-statement.org/prisma-2020-checklist" color="#315B7A">PRISMA 2020 checklist</link> and <link href="https://www.prisma-statement.org/prisma-search" color="#315B7A">PRISMA-S resources</link>. This consultation concerns reporting guidance, not a new search for primary clinical-agent studies.', 'small')

    def footer(canvas, doc):
        canvas.setFont('Review', 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(42, 23, 'Clinical LLM agents | Phase 4 | 27 November 2026')
        canvas.drawRightString(WIDTH - 42, 23, str(doc.page))

    def first(canvas, doc):
        renderPDF.draw(chart, canvas, 0, 0)

    document = SimpleDocTemplate(str(OUTPUT), pagesize=A4, leftMargin=42, rightMargin=42,
                                 topMargin=36, bottomMargin=40, title='Clinical LLM agents: PRISMA and review methodology',
                                 author='Clinical Agentic AI Review Project')
    document.build(story, onFirstPage=first, onLaterPages=footer)
    for name, targets in [('LOCAL_ASSETS.csv', [OUTPUT]), ('Source_Inventory_2026-11-14.csv', [OUTPUT, SVG])]:
        inventory = ROOT / name
        with inventory.open(encoding='utf-8', newline='') as stream:
            records = {r['path']: r for r in csv.DictReader(stream)}
        for target in targets:
            rel = target.relative_to(ROOT).as_posix()
            records[rel] = {'path': rel, 'bytes': str(target.stat().st_size),
                            'sha256': hashlib.sha256(target.read_bytes()).hexdigest()}
        with inventory.open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=['path', 'bytes', 'sha256'], lineterminator='\n')
            writer.writeheader()
            writer.writerows(records.values())
    print(OUTPUT)
    print(SVG)


if __name__ == '__main__':
    main()
