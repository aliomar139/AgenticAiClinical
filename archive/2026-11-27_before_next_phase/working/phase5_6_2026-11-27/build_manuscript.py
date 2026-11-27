"""Create the full editable manuscript from the existing reconciled review evidence."""
from pathlib import Path
import csv
import json
import re
from collections import Counter
from zipfile import ZipFile
import xml.etree.ElementTree as ET

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
FIG = WORK / 'figures'
OUT = ROOT / 'Agentic_AI_Clinical/paper/paper.docx'
A = json.loads((ROOT / 'working/phase3_2026-11-26/analysis.json').read_text(encoding='utf-8'))
P = {r['paper_id']: r for r in A['records']}
with (WORK / 'Related_Review_Analysis_27.csv').open(encoding='utf-8', newline='') as stream:
    REV = list(csv.DictReader(stream))
R = {r['review_id']: r for r in REV}
REFS = {**P, **R,
        'PRISMA': {'authors': 'Matthew J. Page; et al.', 'published_title': 'The PRISMA 2020 statement: an updated guideline for reporting systematic reviews', 'journal': 'BMJ', 'year': '2021', 'doi': '10.1136/bmj.n71'},
        'PRISMAS': {'authors': 'Melissa L. Rethlefsen; et al.', 'published_title': 'PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews', 'journal': 'Systematic Reviews', 'year': '2021', 'doi': '10.1186/s13643-020-01542-z'}}
ORDER = []
CLAIMS = []


def cite(*ids):
    values = []
    for pid in ids:
        assert pid in REFS, pid
        if pid not in ORDER:
            ORDER.append(pid)
        values.append(str(ORDER.index(pid) + 1))
    return '[' + ', '.join(values) + ']'


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.2677); sec.page_height = Inches(11.6929)
    sec.top_margin = sec.bottom_margin = Inches(.70)
    sec.left_margin = sec.right_margin = Inches(.72)
    normal = doc.styles['Normal']
    normal.font.name = 'Times New Roman'; normal.font.size = Pt(11)
    normal.paragraph_format.line_spacing = 1.12
    normal.paragraph_format.space_after = Pt(6)
    for name, size in [('Title', 19), ('Heading 1', 14), ('Heading 2', 12), ('Heading 3', 11)]:
        s = doc.styles[name]; s.font.name = 'Times New Roman'; s.font.size = Pt(size); s.font.color.rgb = RGBColor(0, 0, 0)
        s.font.bold = True; s.paragraph_format.keep_with_next = True
        s.paragraph_format.space_before = Pt(10); s.paragraph_format.space_after = Pt(5)
    doc.styles['Title'].paragraph_format.space_before = Pt(0)
    for style in doc.styles:
        for border in style.element.xpath('.//w:pBdr'):
            border.getparent().remove(border)
    for name in ['Caption', 'Table Caption']:
        if name not in doc.styles:
            from docx.enum.style import WD_STYLE_TYPE
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        doc.styles[name].font.name = 'Times New Roman'; doc.styles[name].font.size = Pt(9)
        doc.styles[name].font.color.rgb = RGBColor(0, 0, 0)
        doc.styles[name].paragraph_format.space_after = Pt(5)
    sec.footer_distance = Inches(.25)
    footer = sec.footer.paragraphs[0]; footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement('w:fldSimple'); field.set(qn('w:instr'), 'PAGE'); footer._p.append(field)
    doc.core_properties.title = 'LLM-based clinical agents: a systematic literature review and taxonomy'
    doc.core_properties.subject = '85-report clinical agent review with reconciled selection and explicit verification limitations'
    doc.core_properties.author = ''
    doc.core_properties.keywords = 'agentic AI; clinical medicine; systematic review; taxonomy; LLM; evaluation'

    def p(text, evidence=None):
        doc.add_paragraph(text)
        if evidence:
            CLAIMS.append({'claim': text, 'evidence': evidence, 'status': 'Supported by existing extraction; independent verification pending'})

    def h(text, level=1):
        doc.add_heading(text, level=level)

    def table(number, caption, headers, data, widths):
        cp = doc.add_paragraph(f'Table {number}. {caption}', style='Table Caption')
        cp.paragraph_format.keep_with_next = True
        t = doc.add_table(rows=1, cols=len(headers)); t.autofit = False
        for c, width in zip(t.columns, widths): c.width = Inches(width)
        for cell, label in zip(t.rows[0].cells, headers): cell.text = label
        repeat = OxmlElement('w:tblHeader'); t.rows[0]._tr.get_or_add_trPr().append(repeat)
        for record in data:
            for cell, value in zip(t.add_row().cells, record): cell.text = str(value)
        for i, row in enumerate(t.rows):
            no_split = OxmlElement('w:cantSplit'); row._tr.get_or_add_trPr().append(no_split)
            for cell, width in zip(row.cells, widths):
                cell.width = Inches(width)
                tcpr = cell._tc.get_or_add_tcPr()
                borders = OxmlElement('w:tcBorders')
                bottom = OxmlElement('w:bottom'); bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '3'); bottom.set(qn('w:color'), 'D8D8D8'); borders.append(bottom); tcpr.append(borders)
                if i == 0:
                    shade = OxmlElement('w:shd'); shade.set(qn('w:fill'), 'EDEDED'); tcpr.append(shade)
                for para in cell.paragraphs:
                    para.paragraph_format.space_after = Pt(3); para.paragraph_format.space_before = Pt(3)
                    para.paragraph_format.line_spacing = 1.02
                    for run in para.runs:
                        run.font.name = 'Times New Roman'; run.font.size = Pt(9)
                        if i == 0: run.bold = True
        doc.add_paragraph().paragraph_format.space_after = Pt(1)

    def figure(number, name, caption, width=6.60, own_page=False):
        if own_page: doc.add_page_break()
        para = doc.add_paragraph(); para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.keep_with_next = True
        para.paragraph_format.line_spacing = 1.0
        para.paragraph_format.space_after = Pt(2)
        para.add_run().add_picture(str(FIG / name), width=Inches(width))
        cp = doc.add_paragraph(f'Figure {number}. {caption}', style='Caption')
        cp.paragraph_format.keep_with_next = False
        if own_page: doc.add_page_break()

    doc.add_paragraph('LLM-based clinical agents: a systematic literature review and taxonomy', style='Title')
    h('Abstract', 2)
    p('Large language model (LLM) agents are being evaluated for clinical documentation, decision support and patient communication, but agent labels conceal differences in control, data and evaluation. We synthesized an existing PubMed and IEEE Xplore search documented on 13 November 2026 for English-language research from 2023 to 2026. The reconciled collection contains 542 records, three duplicates, 104 reports not retrieved and 85 selected reports. A post hoc withdrawal of a prospective/RCT-only restriction and user-directed closure of 28 unresolved eligibility decisions are reported explicitly. We applied a 14-dimension taxonomy and compared reports within 11 clinical task groups. Diagnostic reasoning was the largest primary task group (16/85); role-staged teams were the largest architecture category (36/85). Evaluation-data access was restricted institutional in 36 reports and open research data in 15. Meaning-specific errors were quantified in two reports, while controlled provider-diversity effects and qualifying paired human-AI error partitions were not established in this extraction. Matched comparisons show conditional benefits, neutral results and metric-specific deterioration; they do not support a universal multi-agent advantage. The contribution is an evidence-addressed taxonomy connecting clinical purpose, agent mechanisms and the conditions under which performance was measured. All counts describe reports rather than independently resolved studies or cohorts. AI-assisted screening/extraction, incomplete source locators for some exclusions, unresolved cohort linkage and the absence of completed formal risk-of-bias appraisal limit confidence. Reliable clinical interpretation requires task-matched comparisons, transparent source and split reporting, and independent verification before claims of patient benefit.')
    p('Keywords: agentic AI; large language models; clinical medicine; systematic literature review; taxonomy; clinical evaluation; human oversight.')

    h('1 Introduction')
    with ZipFile(ROOT / 'Clinical_AI_Abstract_and_Introduction_Updated.docx') as z:
        tree = ET.fromstring(z.read('word/document.xml'))
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    old = [''.join(t.text or '' for t in q.findall('.//w:t', ns)) for q in tree.findall('.//w:p', ns)]
    p(old[7].replace('[1,2]', cite('R07','R01')))
    p('Agentic systems add action selection, tool use, state or interaction among software roles to an LLM workflow. A controller may retrieve additional information, invoke a calculator or treatment-planning system, and revise an answer in response to intermediate outputs. Several agents can also exchange drafts or critique one another. Gorenshtein et al. distinguish tool-using single agents from collaborating teams, while architecture surveys examine planning, memory and interaction '+cite('R06','R16')+'. We therefore separate reported agency from standalone prompting, retrieval alone, deterministic tools, simulated patients and research evaluators. Fixed role sequencing is coded separately from model-directed control.')
    intro_refs = {'4': cite('R14'), '5': cite('R22')}
    p(re.sub(r'\[(4|5)\]', lambda m: intro_refs[m[1]], old[9]))
    p(old[10].replace('[1]',cite('R07')).replace('[2]',cite('R01')).replace('[3]',cite('R06')).replace('[4]',cite('R14')))
    p('This review retains the clinical-care direction and four research questions of the existing project. Its current corpus contains 85 selected reports after reassessment and selection closure on 27 November 2026. The contribution is the joint representation of clinical purpose, data and model configuration, agent control, evidence strength and reporting uncertainty. It is not a claim to have first identified clinical agents, human oversight or safety. Directly relevant reviews already cover these topics. We instead examine whether finer distinctions help explain apparently conflicting results and prevent reported engineering gains from being interpreted as clinical effectiveness.')
    questions = [
        'Which clinical tasks, populations and care settings are addressed, and what information do the systems receive and produce?',
        'How are agents, models, external knowledge and tools organized, and what control do clinicians retain over system actions?',
        'How are systems evaluated, and which technical, clinician and patient outcomes are measured under each evaluation setting?',
        'What reporting gaps and unresolved comparisons limit the interpretation of clinical performance, safety and human oversight?',
    ]
    for i,q in enumerate(questions,1): p(f'RQ{i}. {q}')
    p('The paper develops the background and related-review comparison, explains the reconciled methodology, and presents the taxonomy before dataset/model analysis and literature-reported benchmarking. The discussion answers each question and prioritizes research needs. The complete report catalog and contextual-review comparison accompany the main synthesis. No new clinical AI experiment was performed.')

    h('2 Background and related work')
    h('2.1 From prediction to clinical agent workflows',2)
    p('Artificial intelligence describes computational approaches to tasks requiring inference or decision making; machine learning estimates patterns from data, and deep learning uses multilayer representations. Generative models produce content, while LLMs specialize in language-conditioned generation and evaluation. These categories overlap: a conventional predictor can operate as a tool inside an LLM-controlled system. An imaging classifier, calculator or database engine does not become an agent solely because an LLM invokes it. The clinical system must be described at the level of its evaluated workflow.')
    p('Grounding with retrieved evidence can improve access to information without establishing autonomous control. A fixed retrieval-and-generation pipeline, a scheduled prompt sequence and a controller that adaptively selects tools expose different failure paths. Memory can mean a transient message history, a shared team state or retrieval from longitudinal records; these are not interchangeable assurances of reliable clinical memory. Surveys of healthcare agents and AI hospitals already organize roles, tools, handoffs and workflow evaluation '+cite('R02','R17','R18')+'. Our taxonomy retains these distinctions and separately identifies agency used during development or prompt optimization.')
    h('2.2 Existing reviews and their limits of transfer',2)
    p('The contextual library contains 27 collected reviews and surveys, rather than 27 uniformly defined or peer-reviewed SLRs. The preserved versions of R06 and R23 are preprints. The existing comparison selected 12 reviews covering at least five of the original nine dimensions; the remaining 15 still inform background. Coverage measures the recorded breadth of a taxonomy comparison, not methodological quality or eligibility of primary reports. Appendix B presents actual titles, years, reported corpus sizes, scopes, methods and coverage for all 27.')
    p('Implementation reviews concentrate on documentation quality, efficiency and stakeholder experience. Artsi et al. included four real-workflow studies, while documentation and scribe reviews each selected eleven '+cite('R01','R03','R07')+'. They motivate attention to verification workload and workflow integration but do not provide an agent-only architectural comparison. Adaptation and implementation guidance reviews explain fine-tuning, retrieval, model choice and human factors '+cite('R11','R26','R27')+'. Their selection units differ from our clinical-agent report denominator.')
    p('Broad LLM syntheses expose evaluation heterogeneity at a much larger scale: the LLM-assisted clinical review reports 4,609 studies and the evaluation review 761 '+cite('R04','R14')+'. R05 and R08 examine clinical LLMs and the intersection of LLM, RAG and agentic decision support '+cite('R05','R08')+'. Specialist syntheses in otolaryngology, oncology and colorectal cancer ask narrower clinical questions '+cite('R19','R20','R15')+'. Diagnostic and question-answering meta-analyses also include standalone LLM comparisons, so their pooled estimates cannot be assigned to agent architectures without re-establishing compatible eligibility and tasks '+cite('R22','R24')+'.')
    p('Agent-specific reviews are the closest comparators. R06 synthesized 20 reports and describes agent-versus-baseline improvements; R09 reports 12 multi-agent RAG studies and proposes an integrative framework; R13 selects 25 empirical studies under a clinical-agent framework '+cite('R06','R09','R13')+'. Architecture and healthcare-agent surveys discuss broader system families '+cite('R02','R16','R17','R18')+'. This overlap rules out a claim that our review introduces agent taxonomy itself. Our added emphasis is the link between evidence levels, agency stage, primary clinical task and the matched conditions supporting individual comparisons.')
    p('Safety and governance are also established review topics. R10 addresses autonomous decision making and accountability, R12 responsible and explainable decision support, and R23 bias across clinical LLM applications '+cite('R10','R12','R23')+'. Evaluation challenges and broad clinical/surgical applications appear in R25 and R21 '+cite('R25','R21')+'. Accordingly, D10-D14 are treated as explicit analytical constructs, not unsupported claims that earlier reviews ignored safety. We distinguish generic safety mentions from assertion-specific errors, paired human-AI error partitions, isolated provider effects and changes in scoring or evaluator context.')
    p('Differences among review sizes cannot establish which review is more complete. Searches, date ranges, publication status and inclusion units differ. For example, R21 includes mixed publication types, while R17 reports 223 final studies after broader screening. Where no unambiguous aggregate was extracted from a survey, Appendix B states that limitation instead of counting references as included studies. The remaining need is a clinically grounded account of when agent mechanisms and evaluation conditions move together, and where the available evidence cannot separate their effects.')

    h('3 Research methodology')
    h('3.1 Review design and information sources',2)
    p('We report an AI-assisted systematic literature review with descriptive taxonomy and structured comparative synthesis. PRISMA 2020 and PRISMA-S guide reporting '+cite('PRISMA','PRISMAS')+'. No prospective registration or accessible prespecified protocol was located in the inspected project records. This synthesis reconstructs the existing collection; it is not a newly executed search or a certification of full PRISMA compliance. Post hoc eligibility and closure decisions are disclosed because they can affect selection bias.')
    p('The refined search was documented on 13 November 2026 in PubMed (339 records) and IEEE Xplore Command Search (203 records), with a 2023-2026 publication window and English-language eligibility. It combined agent, LLM and clinical concepts. The saved PubMed strategy uses title/abstract fields, English and date restrictions, and publication-type/title exclusions. The saved IEEE syntax uses Abstract fields and recorded interface limits of Journals + Conferences and 2023-2026; the syntax alone does not prove equivalent language or publication-status filtering. Exact strings are reproduced in Appendix C. The earlier Springer-inclusive search was superseded and is not added to the identification count.')
    p('Archived PDFs and NCBI/Europe PMC texts supported retrieval of records already identified by the database search. They were not extra identification streams. Independent run receipts, exact execution times and export settings are not available in the inspected records. Later metadata checks do not change the documented last search date. These limits constrain claims of complete search reproducibility.')
    h('3.2 Eligibility and amendments',2)
    p('Eligible contributions propose and evaluate an LLM-based agent for clinical care or care-facing documentation/decision support. Publication within 2023-2026, English and peer-reviewed primary research are documented eligibility rules; status remains an assertion requiring independent verification. E1 excludes non-care, administrative-only, research-tool-only and medical-professional education tasks. E2 requires an LLM in the proposed system, rather than only a comparator. E3 requires evaluated agent behavior beyond standalone prompting, plain RAG or independent fixed ensembles. E4 excludes non-primary reports and E5 systems without evaluation.')
    p('E7 requires real clinical data OR participating real doctors/nurses. A simulation can qualify through real source data or actual clinician evaluation; proposed future supervision is insufficient. The prospective/RCT-only restriction E8 was withdrawn on 26 November after inconsistent application. Removing it permits retrospective and other evaluated designs without treating them as equivalent evidence. Retrieval failure, historically E6, remains a separate PRISMA outcome. A rare feature is not by itself a reason to exclude a clinical contribution.')
    p('On 27 November the user closed 132 unresolved candidates: 104 remain not retrieved and 28 were removed because eligibility remained unresolved (C2). This post hoc closure does not establish failure of E1-E7. We preserve the original decisions and closure reasons instead of inventing scientific exclusions. The selected set contains 31 retained reports from the historical 38 and 54 additions; the other seven original PDFs remain preserved outside the final primary-report package.')
    h('3.3 Selection reconstruction and reviewer roles',2)
    p('Figure 1 reports the recorded flow: 542 identified records minus three duplicates gives 539 title-screened records; 277 title exclusions leave 262 abstracts. Twenty-five abstract exclusions leave 237 reports sought, of which 104 were not retrieved. The recorded assessment stage contains 133 reports: 48 exclusions and 85 selected reports. The 48 comprise E1 9, E3 7, E4 2, E5 1, E7 1 and C2 28. No candidate decision remains open.')
    p('A one-record-one-terminal-stage ledger reconstructs these totals from duplicate flags, title/abstract decisions, dated closure overrides and membership. The original abstract history contains 80 exclusions reopened and one earlier include newly excluded, a net reduction of 79 exclusions. All three removed IEEE records have DOI-matched retained PubMed counterparts. The original deduplication software and full rule sequence are undocumented. No additional database records were introduced during this reconstruction.')
    p('The assessment count is explicitly qualified: six of the 20 criterion-coded exclusions cite only an abstract and three have no detailed locator; twelve C2 records cite only an abstract. Therefore 133 is a recorded assessment-stage count, not proof of complete independent full-text adjudication. Screening rows label earlier Claude suggestions and later Codex assistance; all 542 Reviewer 2 fields are blank. Neither two AI tools nor populated extraction cells establish independent human double screening, a human-reviewer count or an adjudication process.')
    figure(1,'Figure1_PRISMA.png','Reconciled selection of 85 reports. The 28 C2 decisions represent user-directed unresolved-eligibility closure; 104 not-retrieved reports are separate. The full-text-assessment box denotes the recorded stage, with incomplete source locators and independent review still pending. Adapted from the PRISMA 2020 reporting structure '+cite('PRISMA')+'.',width=6.0,own_page=True)
    h('3.4 Data collection and evidence status',2)
    p('A stable registry links each selected report to its printed title, unchanged PDF filename, authors, year, source identifier and DOI where available. Phase 3 combines page-addressed passage collection, targeted source inspection and AI-assisted extraction. Its 1,991 automatically collected passages are source aids, not independently verified findings. Data items cover clinical task/users, input/output, datasets and sample units, access and splits, model configuration and adaptation, agent control, memory, tools, collaboration, oversight, privacy, resource use, design, comparators, metrics, findings and limitations.')
    p('We distinguish Not Reported, Not Applicable, Not evaluated, uncertainty and explicit negative evidence. No sample sizes, DOIs or missing outcomes are imputed. Author-stated reasons for model choice are separated from reviewer interpretation. References, internal IDs and page locators support checking, but independent duplicate extraction and a completed disagreement-resolution process are not documented. We did not contact authors or perform new model evaluations in this phase.')
    h('3.5 Taxonomy development and synthesis rules',2)
    p('The taxonomy retains nine dimensions derived from the existing review comparison and five defined evidence constructs, D10-D14. The professor\'s local Systematic_ReviewO PDF and workbook informed the paper-column organization, category definitions and frequency summaries; unrelated conversational-agent categories were not copied into clinical agent research. Both current workbooks share 14 definitions and the same 85-report extraction. Figure 2 shows the framework. Separate proposals concerning personalization, calibration, drift, counterfactuals and longitudinal memory inform subfeatures where evidence exists; no unsupported replacement of the adopted dimensions occurred.')
    figure(2,'Figure2_Taxonomy.png','General taxonomy linking clinical context, system and clinical use, evaluation/safety and evidence robustness. Labels summarize the 14 adopted definitions; agency stage and evidence level qualify interpretation rather than creating additional independent report denominators.')
    p('One primary category per report supports each dimension\'s frequency summary. Report shares use n/85; access and task summaries also use this denominator. More detailed overlapping features and secondary tasks must not be forced into a part-to-whole total. The counts describe reports and cannot be read as patient, model-run or independent-study counts. Sparse dimensions were retained for their scientific meaning rather than deleted solely because few reports qualified.')
    p('Benchmark groups follow clinical problems, with comparability judged by task, outcome definition, sample/case unit, dataset/cohort, split, model configuration, tool access, prompting, attempt budget and human assistance. Matched within-report comparisons are emphasized. Cross-report differences remain qualitative when protocols differ; incompatible metrics are not pooled into an overall score. Eleven primary task groups structure the synthesis. No meta-analysis, pooled effect estimate or new experiment is reported.')
    h('3.6 Quality appraisal and related-report handling',2)
    p('Sampling, comparators, split transparency, external validation and reporting limitations are described in the extraction, but a completed formal risk-of-bias assessment is not documented. No design-specific tool, independently checked domain judgments or consensus process can be inferred, and we assign no invented quality score. Formal reporting-bias and certainty assessments are also not documented. This absence limits inference even for a descriptive review.')
    p('Identical DOI, normalized title and PDF-byte checks did not identify selected duplicate publications in the prior audit. Related reports were not removed merely because they describe the same product. P52 and P53 may share a 62-patient radiotherapy cohort '+cite('P52','P53')+'. Such reports remain separate descriptive records, while patient numbers and effects must not be summed as independent replications. Cohort linkage remains unresolved; 85 is therefore a report count.')

    h('4 Taxonomy and classification')
    p('The framework separates what a system is for, what it operates on, how it controls actions and what was actually evaluated. Figure 3 summarizes primary clinical tasks; the complete report catalog appears in Appendix A. The workbooks provide report-level assignments and source locations. Counts below reproduce their synchronized categories; small counts and Not Reported reflect the present extraction rather than proof that a capability never exists.')
    figure(3,'Figure3_Clinical_Tasks.png','Primary clinical-task distribution across 85 reports. Diagnostic reasoning (16) and risk/prediction (14) are the largest groups; these categories summarize primary purpose and do not enumerate every secondary clinical use.')
    interpretation = [
        'Task grouping protects comparisons from combining a diagnostic endpoint with a documentation-quality score. Diagnostic reasoning is the largest group, but treatment recommendation and patient support have different users and failure consequences.',
        'Clinical text dominates the primary input labels, while images, structured tables, voice and phenotype/genetic information occur in distinct combinations. Multimodal system input does not prove that the LLM itself directly interprets every modality; specialized tools can mediate the input.',
        'The output taxonomy distinguishes generated reports and dialogue from decisions, risk scores, structured data and executable plans. Completion of a draft or query is not the same endpoint as correct interpretation or beneficial patient management.',
        'An LLM-only workflow, an LLM with specialist predictors and a neuro-symbolic system expose different sources of error. A model-provider name alone does not identify the full evaluated configuration or demonstrate why it was selected.',
        'Role-staged teams are common, but a fixed sequence of roles is not autonomous planning. Dynamic team selection, explicit symbolic constraints and a single tool-using controller represent different mechanisms. Development-stage agency must not be attributed automatically to clinical inference.',
        'The most direct observed use is distinguished from intended future deployment. Offline, clinician case and silent prospective evaluation cannot be translated automatically into demonstrated change in routine patient care.',
        'Real-source, constructed and mixed evaluations differ in what their results support. A curated case, a note and a patient are distinct units; repeated outputs and expert ratings do not increase the patient denominator.',
        'Technical correctness, human ratings and workflow endpoints measure different constructs. The category identifies endpoint families rather than assigning a common scale; a higher language-overlap score may coexist with worse clinical factuality.',
        'Measured errors and harms differ from a described safeguard. Local deployment, a verification role or a human-in-the-loop statement does not by itself establish privacy, safety or the effectiveness of oversight.',
        'Meaning preservation concerns negation, certainty, timing and attribution. P13 and P43 quantify relevant errors; P106/P107 provide qualitative examples and other reports describe mechanisms or limitations. These evidence levels must not be combined as eight equivalent validation studies.',
        'A qualifying paired partition must identify human-only, AI-only and shared errors on the same cases, together with combined performance. Human-versus-AI mean scores or assisted improvement alone do not establish error complementarity.',
        'Five reports describe mixed-provider designs, but the provider-diversity effect is not isolated. P24 changes model capability and architecture together. A controlled comparison would need to hold other resources and configurations constant.',
        'Seven reports compare scoring, matching, reference adjudication or judge approaches. Such changes can alter the interpretation of a performance result, but alternate metrics alone are not evidence of robust rank stability.',
        'A qualifying evaluator-context effect tests whether specialty, setting or background explains differing judgments of the same outputs. Interrater disagreement or clinician task performance alone is insufficient; no qualifying effect was established here.',
    ]
    for i,d in enumerate(A['definitions']):
        h(d[0]+' '+d[1],2)
        p(d[2]+' '+interpretation[i])
        values = '; '.join(f'{k}: {n}/85 ({100*n/85:.1f}%)' for k,n in A['counts'][d[0]].items())
        p('Recorded categories: '+values+'.', evidence='analysis.json counts.'+d[0]+'; Full_taxonomy.xlsx; Taxonomy_By_Category.xlsx')
        if i == 9: p('Quantitative examples are the report-stage factuality analysis and medication temporal-anchor errors '+cite('P13','P43')+'. Their presence supersedes the historical zero count for meaning-specific analysis.')
        if i == 11: p('P24 illustrates why provider mixture and provider-effect identification must remain separate '+cite('P24')+'.')
    p('Figure 4 separates any recorded D10-D14 category from Not Reported. Mechanism descriptions, examples and limitations are evidence levels, not equivalent tests of an intervention.')
    figure(4,'Figure5_Evidence_Reporting.png','Evidence reporting for D10-D14. Any recorded category includes mechanisms, examples or limitations where applicable; it is not a count of successful controlled tests. D10 has two quantitative analyses, D12 has five non-isolated mixed-provider designs, and D13 has seven scoring-related comparisons. Not Reported is not evidence of absence.')

    h('5 Detailed analysis of selected contributions')
    h('5.1 Clinical tasks and data units',2)
    p('The largest groups concern diagnosis, risk prediction, treatment recommendation and patient support, yet their evaluations rely on different information units. P8 evaluates a single clinical case with 30 expert raters; it does not establish a 30-patient validation. P6 retains 469 adjudicated question pairs from 100 patients, with exploratory external questions from a separate cohort '+cite('P8','P6')+'. Treating questions, ratings or repeated trials as independent patients would exaggerate the clinical evidence base.')
    p('The eleven groups span information extraction, trial matching, medication safety, radiotherapy, calculations and workflow assistance as well as diagnostic or conversational tasks. Executable outputs create additional validation needs: a feasible treatment plan or successfully executed query must also satisfy clinical constraints and preserve intended meaning. Documentation and support systems can impose verification work even when their draft text appears fluent. These task differences are the reason to retain clinical purpose as the first grouping variable.')
    h('5.2 Dataset access and generalizability',2)
    access = '; '.join(f'{k}: {v}/85 ({v/85*100:.1f}%)' for k,v in A['access_counts'].items())
    p('Evaluation-data access is distinct from code availability. '+access+'. Restricted institutional cohorts are the largest group. Credentialed access remains separate from open research data, while mixed access includes combinations of released benchmarks and restricted patient sources. A public repository does not make an institutional cohort publicly reproducible.', evidence='analysis.json access_counts; dataset tables in Full_taxonomy.xlsx')
    p('Figure 5 displays these access categories with one square per report; code availability cannot be inferred from its colors.')
    figure(5,'Figure4_Data_Access.png','Evaluation-data access across 85 reports, with one square per report. Open research data, credentialed data and mixed access remain distinct; these categories do not describe code licensing.')
    p('Named-resource counts in the existing structured dataset field identify MIMIC-IV in ten reports, MIMIC-III in six, eICU in two, and MIMIC-CXR/Diff-VQA in one. MedQA appears in three and ClinicalTrials.gov in two. These are explicit-name extraction counts, not proof that no other report used a related resource. A shared resource family does not make benchmarks compatible: release versions, cohort definitions, tasks, splits and label derivation still differ.')
    p('P74 reports both controlled synthetic validation and real-report extraction, but different metrics prevent their difference being interpreted as a pure distribution-shift estimate '+cite('P74')+'. P82 uses different sampling and prevalence in refinement and validation; changes in sensitivity cannot be attributed solely to prevalence '+cite('P82')+'. External cohorts in P12, P17 and P31 broaden testing under their own protocols without establishing prospective patient benefit '+cite('P12','P17','P31')+'. Cohort size, case enrichment, missing split details and restricted access constrain transfer claims.')
    h('5.3 Models and the location of agency',2)
    p('The corpus includes named proprietary and open-weight LLM configurations, specialist predictors, imaging components and symbolic constraints. Selection rationales are not always stated. P6, P17 and P95 describe local governance considerations; P20 emphasizes long-context reasoning; P31 separates fast control from a reasoning model; P64 considers discriminator cost '+cite('P6','P17','P95','P20','P31','P64')+'. These are report-specific author rationales, not controlled evidence that one provider or model family is best for a clinical task.')
    p('Agency-stage assignments are 78 clinical-inference reports, two clinical-inference/adaptation reports, three development-and-inference reports, one development/data-synthesis report and one development/prompt-optimization report. The labels are mutually exclusive primary stage assignments. P29 and P82 illustrate why agentic data synthesis or prompt optimization does not turn the final deployed predictor into an autonomous clinical team '+cite('P29','P82')+'. Clinical claims must follow the system component and phase actually evaluated.')
    p('Mechanisms are task dependent. Task-specific calculators can enforce deterministic operations; executable queries can expose code for checking; treatment-planning tools can enforce optimization constraints. Retrieval can ground answers in external evidence but also introduces source-selection error. A critique role can repeat an incorrect assumption, and shared memory can propagate it across agents. The relevant comparison is the complete tested configuration, including tools and information budget, rather than the count of agent names.')
    h('5.4 Oversight, clinical validation and reporting discrepancies',2)
    p('Human oversight must be interpreted as an evaluated intervention, an observed workflow or a proposal. A clinician rating answers in an offline experiment is not the same as supervising a live system. Silent prospective evaluation does not expose patients to agent actions, while an implementation study can reveal verification burden and workflow interruption. Data confidentiality requires more than noting that a model ran behind a firewall; access controls, logs and failure recovery still require assessment.')
    p('We retain inconsistencies instead of harmonizing them into favorable results. P13 has lower Table 2 CheXpert-F1 despite adjacent superiority language. P43 distinguishes 409 screened charts and 300 retained charts while a separate 144-chart statement remains unresolved. P110 reports different rounded abstract and conclusion accuracies '+cite('P13','P43','P110')+'. P60 includes fallback behavior in 170/170 draft completion, so this is not 170 flawless quantitative workflows '+cite('P60')+'. These examples show why endpoint definitions and source locations matter as much as headline performance.')

    h('6 Comparative benchmarking')
    p('Benchmarking here means structured comparison of literature-reported evaluations, not a new experiment. Table 1 organizes all eleven task groups, preserving datasets, comparators and restrictions. Similar clinical labels alone do not justify pooling numerical results. Figure 6 places four within-report comparisons in separate panels with their original scales and directions; panel heights cannot be ranked across tasks.')
    rows=[]
    for group, purpose, comparison, restriction, finding in A['comparisons']:
        rows.append([group,comparison,restriction+' '+finding])
    table(1,'Clinical task groups and the conditions limiting numerical comparison.', ['Task group','Informative within-group evidence','Comparability restriction and interpretation'], rows,[1.25,2.65,2.90])
    h('6.1 Documentation and report generation',2)
    p('With the primary local backbone, P6 reports 80.1% expert concordance for the skill-guided agent versus 75.8% for full-context input and 79.0% for skill-RAG. The agent-versus-full-context difference is +4.3 percentage points (p = .004), while the aggregate agent-versus-skill-RAG difference is not significant. The advantage is therefore not attributable to an agent label independently of the skill library, context and task complexity '+cite('P6')+'. Across five backbones the agent is not always highest, which further limits a general architectural claim.')
    p('P13 offers a counterexample to uniform multi-stage improvement. On 321 IU X-Ray test samples, Table 2 CheXpert-F1 falls from 0.7154 (one stage) to 0.7123 (two) and 0.7038 (three); Clinical-F1 also declines. A lexical metric can improve while clinical factuality worsens. The table and adjacent superiority language conflict, so both the numeric decline and reporting discrepancy remain visible '+cite('P13')+'. P37 reports no significant physician-only versus AI-assisted reporting-quality difference and low workflow/usability ratings; P89 finds a standalone reasoning judge stronger than tested agent teams under its summary-evaluation setup '+cite('P37','P89')+'.')
    h('6.2 Prediction and treatment support',2)
    p('In P11, GPT-5 with MDT and in-context learning reaches internal-validation AUC 0.8419, versus 0.7857 for random forest. The contrast with random forest is not significant (p = .18), and adding MDT alone does not significantly improve matched single-agent conditions. Comparing the best combined configuration with an unaided model cannot isolate an MDT effect '+cite('P11')+'. Distinct outcomes such as AKI, Alzheimer risk, remission and postoperative complications also differ in prediction horizon, prevalence and clinical consequences; their accuracies cannot define one league table.')
    p('Treatment-support studies range from real decisions to clinician-rated constructed scenarios. P15 includes prospective physician decisions, P17 external and silent prospective evaluation, and P20 randomized simulated encounters '+cite('P15','P17','P20')+'. These designs support different conclusions. A single-case panel rating, board-style vignette and real-patient management endpoint cannot be treated as independent replications of clinical effectiveness. P24 also changes model and architecture together, preventing an isolated provider-diversity interpretation '+cite('P24')+'.')
    h('6.3 Tools, executable outputs and radiotherapy',2)
    p('P99 reports incorrect-response reductions from 88% to 16% for the evaluated Llama configuration and from 64% to 4.8% for the evaluated GPT configuration with task-specific calculation tools. These are calculation-task error proportions, not patient-outcome estimates. Retrieval, code-interpreter and tool conditions must be compared on matched task sets; the result supports the tested tool configuration rather than universal autonomous clinical reliability '+cite('P99')+'.')
    p('Radiotherapy reports compare iterative treatment-planning systems and constraint satisfaction. P52/P53 likely share a 62-patient lung cohort; P56 spans sites and differentiates IMRT and VMAT; P108 covers head-and-neck IMRT '+cite('P52','P53','P56','P108')+'. P56\'s gains concentrate in IMRT without a significant VMAT difference. Such technique-specific findings should inform where a workflow may help, while cohort linkage and differences in planning systems prevent pooled independent-patient conclusions.')
    figure(6,'Figure6_Within_Report_Comparisons.png','Four report-specific comparisons. P6: 469 adjudicated question pairs with the primary backbone, with a nonsignificant aggregate agent versus skill-RAG contrast. P13: three-stage CheXpert-F1 declines on 321 test samples. P11: internal-validation AUC for a combined MDT/context configuration versus random forest is not significantly different (p = .18) and does not isolate MDT. P99: tools reduce incorrect calculation responses in the evaluated configurations. Scales and clinical units differ; no cross-panel ranking is valid '+cite('P6','P13','P11','P99')+'.')
    p('Across the remaining groups, P50 provides matched backbone/architecture and scoring checks for diagnostic reasoning, while P59 evaluates team/single variants on the same records. P66/P79 reuse AgentClinic families with different agent settings and resource budgets '+cite('P50','P59','P66','P79')+'. Trial matching depends on patient/criterion representation and executable eligibility logic; medication safety depends on chronology, drug context and reference adjudication. P26/P107 and P43/P73/P109 exemplify these separate clinical requirements '+cite('P26','P107','P43','P73','P109')+'. Clinical extraction in P64/P74 and workflow/imaging tasks in P60/P65/P71/P92/P93 likewise require their own units and failure analyses '+cite('P64','P74','P60','P65','P71','P92','P93')+'.')

    h('7 Results and discussion')
    h('7.1 RQ1 Clinical tasks populations settings and information',2)
    p(questions[0])
    p('The 85 reports span eleven primary clinical-task groups. Diagnostic reasoning contributes 16 and risk/prediction 14, while treatment recommendation and patient education/support each contribute 12. Clinical text alone is the primary input in 40 reports, with text-plus-tables, image combinations, voice and specialist biological inputs in other groups. These distributions answer the task/input part of RQ1 without claiming exhaustive secondary-task coverage. Patients, notes, questions, fields and expert raters remain separate sample units. D1-D3 describe purpose and information; D6-D7 qualify setting and evaluation. Evidence from P8 and P6 demonstrates why those units matter '+cite('P8','P6')+'. No pooled patient denominator or general estimate of clinical effectiveness follows from this corpus.')
    h('7.2 RQ2 Models agents knowledge tools and clinician control',2)
    p(questions[1])
    p('D4-D6 and D9 distinguish model configurations, agent control, use and oversight. The primary architecture assignments include 36 role-staged teams, 22 single tool-using agents, 16 dynamic teams, six hybrid symbolic teams, three single conversational agents and two incompletely reported architectures. These counts support architectural diversity rather than superiority of a dominant design. Development versus inference agency is explicitly separated. P6, P99 and the radiotherapy reports illustrate task-specific mechanisms, while P11 shows that a combined configuration cannot isolate the benefit of an agent role '+cite('P6','P99','P52','P56','P11')+'. Clinician involvement must be judged from observed workflow and evaluated controls, not a generic oversight statement.')
    h('7.3 RQ3 Evaluation design outcomes and conditional benefit',2)
    p(questions[2])
    p('D7-D8 connect design and endpoints, and D10-D13 qualify what a reported score means. Evaluations include retrospective records, clinician-rated cases, silent prospective work and selected clinical implementations. Matched comparisons show benefits conditioned on tools and context, neutral differences and metric-specific deterioration. P6 supports a task- and skill-dependent concordance gain, P11 does not establish an isolated MDT gain, P13 shows declining clinical F1, and P37 does not show improved reporting quality under its integrated workflow '+cite('P6','P11','P13','P37')+'. Technical completion, expert agreement, usability and patient outcomes cannot be substituted for one another. Without independent verification and formal appraisal, apparent consistency of a headline metric cannot establish a robust clinical benefit.')
    h('7.4 RQ4 Reporting gaps and unresolved comparisons',2)
    p(questions[3])
    p('The main gaps concern source/split transparency, independent verification, linked cohorts, compatible benchmark definitions, assertion preservation and the isolation of architectural effects. D10 contains two quantitative meaning-error analyses; D11 and D14 have no qualifying paired-error or evaluator-context explanation established. D12 contains five mixed-provider designs without an isolated diversity effect, and D13 seven scoring-related comparisons. These are evidence-addressed extraction findings rather than universal absence claims. P13/P43 and P24 illustrate why error semantics and confounding must remain explicit '+cite('P13','P43','P24')+'. Mechanistic descriptions should not be counted as successful validation, and changes in judge/reference rules require sensitivity analysis on the same outputs.')
    h('7.5 Clinical interpretation and limits of the review',2)
    p('The clinically useful question is where a system can support a specific task with defined supervision and failure recovery. Retrospective accuracy or an expert-rated answer can justify further evaluation, but does not establish net benefit after verification burden, omissions, unsafe actions and workflow disruption. Mechanisms such as deterministic tools or auditable plans can make failures easier to inspect, yet require validation of tool selection and clinical inputs. Local data governance and selective autonomy should be assessed under the intended clinical context rather than inferred from model branding.')
    p('This review has substantive selection and verification limitations. E8 was amended post hoc and 28 unresolved candidates were closed by user direction. Another 104 reports were not retrieved, which may alter topic coverage. Original search receipts and portions of full-text-exclusion evidence are incomplete. Screening and extraction are AI-assisted without documented independent human double review, formal risk-of-bias appraisal or certainty assessment. The 85 reports are not a proven independent-study count, and publication status requires further verification. These constraints limit confidence and preclude a claim that the review is clinically validated or fully PRISMA compliant.')
    p('The taxonomy is descriptive and depends on operational coding choices. One primary category aids readable frequency summaries but can hide secondary clinical uses. An English-language, two-database strategy may miss relevant work; restricting peer-reviewed primary reports can also differ from surveys that include preprints. We preserve Not Reported and conflicting source statements rather than completing them by inference. These safeguards improve traceability, but they cannot replace independent reassessment of the source material.')

    h('8 Challenges and future research directions')
    p('First, independent clinical and methodological review should verify eligibility, source passages, publication status and linked cohorts before strong synthesis claims are made. A design-appropriate risk-of-bias process should use explicit domain judgments and independent checking rather than one aggregate quality number across incompatible evaluations. Reconsidering retrieval loss requires original source access and a documented selection amendment; a later change should propagate through the registry, workbooks, diagram and manuscript.')
    p('Second, comparative evaluations should separate model capability from agent architecture. Matched ablations need the same task set, information/tool access, prompt resources, attempt budget and inference conditions. Studies of provider diversity should hold these factors constant. A common dataset name is insufficient: authors should report cohort derivation, patient-level separation, repeated-run handling and outcome horizons, with external validation appropriate to the intended setting.')
    p('Third, evaluation should measure clinically consequential errors rather than rely only on aggregate answer quality. Negation, certainty, timing and attribution deserve explicit analyses; paired human-AI error partitions can test whether assistance corrects or reproduces clinician errors. Scoring/reference sensitivity and evaluator-context effects should be examined on the same outputs with transparent adjudication. These are proposed responses to the observed gaps, not capabilities already demonstrated across the corpus.')
    p('Fourth, workflow studies should measure oversight burden, escalation, recovery, privacy controls and effects on decisions. Prospective silent testing, supervised implementation and randomized evaluation answer different questions and should be chosen according to risk and readiness. End-to-end latency, cost, tool failures, false reassurance and review effort can determine whether a technical gain has practical value. Clinical memory should preserve provenance and change over time; replayable audits and explicit deferral conditions are promising design requirements, not established guarantees of safety.')

    h('9 Conclusion')
    p('We synthesized 85 selected clinical LLM-agent reports from a reconciled 542-record collection using 14 taxonomy dimensions and eleven clinical task groups. The framework connects task, information, agent mechanism and evaluation rather than treating every agent-labeled system as equivalent. Role-staged teams are common, restricted institutional data predominate in the access summary, and controlled evidence for several proposed robustness constructs remains limited in the present extraction.')
    p('Literature-reported comparisons show conditional improvements, nonsignificant results and metric-specific deterioration. Tools, skills, backbones, datasets and human assistance can confound an apparent architecture effect. The review therefore supports task-matched evaluation and explicit evidence levels rather than a universal multi-agent advantage. Its main contribution is a traceable comparison structure and a clear account of what the current evidence can and cannot establish. Independent verification, formal appraisal and cohort linkage remain necessary before stronger clinical conclusions or independent-study counts are warranted.')

    h('Appendix A Selected report catalog')
    p('Table A1 maps every selected report to its printed title, year and primary clinical-task group. Internal identifiers retain historical gaps and are not filenames. Each catalog citation is part of the reviewed corpus; the submission PDF names and exact-title list preserve the registry mapping.')
    table('A1','All 85 selected reports and their primary task groups.', ['ID and citation','Printed title and year','Primary group'],
          [[r['paper_id']+' '+cite(r['paper_id']), r['published_title']+' ('+r['year']+')',r['group']] for r in A['records']], [.72,4.26,1.82])
    h('Appendix B Contextual review comparison')
    p('Table B1 analyzes all 27 collected contextual review PDFs. The 12-review comparison-set cutoff uses at least five of the original nine dimensions and is separate from the primary-report eligibility process. Counts are the review authors\' reported corpus units, not re-estimated independent studies. Review/survey type and preserved preprint status are retained; no clear aggregate is invented from a bibliography. The final column explains recorded coverage and why findings do not transfer automatically to the present agent-only synthesis.')
    table('B1','Published titles, methods, scope, reported corpus size and transfer limits of the 27 collected reviews.',
          ['Review title and year','Scope objective and method','Reported N','Recorded coverage and transfer limits'],
          [[r['review_id']+' '+cite(r['review_id'])+'\n'+r['published_title']+'\n'+r['year']+(' | preprint version' if r['review_id'] in {'R06','R23'} else '')+'\n'+r['comparison_set']+' in the breadth comparison',
            r['scope_and_domains']+'. '+str(r['objective_and_contribution'])+'\n'+r['methodology'],
            r['corpus_size_reported'].replace('No unambiguous aggregate extracted','Not extracted')+'\nPDF pp. '+r['count_source_pages'],
            r['dimensions']+' ('+r['coverage_9']+'/9). '+r['limitations_and_difference']] for r in REV], [2.12,1.87,.70,2.11])
    h('Appendix C Preserved search strategies')
    query = json.loads((ROOT / 'working/phase4_2026-11-27/Search_Strategies.json').read_text(encoding='utf-8'))
    p('The strings below are verbatim transcriptions corroborated between the original archived workbook and explanation document. Both searches are documented as run on 13 November 2026. Recorded syntax and interface limits are distinct from independent run verification.')
    h('PubMed',2); p(query['pubmed']['query'])
    h('IEEE Xplore Command Search',2); p(query['ieee']['query'])
    p('Recorded IEEE UI limits: 2023-2026; Journals + Conferences. PubMed limits appear within its saved query. The inspected project does not retain independent execution receipts, exact export settings or evidence of equivalent language/publication-status filtering in the IEEE interface.')
    h('References')
    reference_map=[]
    for n,key in enumerate(ORDER,1):
        r=REFS[key]; authors=r['authors'].split(';'); first=authors[0].strip()
        author=first+(' et al.' if len(authors)>1 else '')
        venue = r.get('journal', '') or ('Preprint' if key in {'R06','R23'} else '')
        ref=f'[{n}] {author}, "{r["published_title"]}," '+(venue+', ' if venue else '')+str(r['year'])+'.'
        if key in {'R06','R23'}: ref+=' Preserved preprint version.'
        if r.get('doi'): ref+=' doi: '+r['doi']+'.'
        elif r.get('source_url'): ref+=' '+r['source_url']
        p(ref)
        reference_map.append({'reference_number':n,'source_key':key,'title':r['published_title'],'year':r['year'],'doi':r.get('doi',''),'reference':ref})
    assert len(ORDER)==114 and set(ORDER)==set(REFS), (len(ORDER),set(REFS)-set(ORDER))
    doc.save(OUT)
    (WORK/'Reference_Map.json').write_text(json.dumps(reference_map,indent=2,ensure_ascii=False),encoding='utf-8',newline='\n')
    (WORK/'Claim_Evidence_Map.json').write_text(json.dumps(CLAIMS,indent=2,ensure_ascii=False),encoding='utf-8',newline='\n')
    print(f'Created {OUT}; {len(ORDER)} cited references; {len(doc.paragraphs)} paragraphs; {len(doc.tables)} tables.')


if __name__=='__main__': main()
