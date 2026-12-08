"""Build the 16:9 defense deck with editable text and slide-specific presenter notes."""

import argparse
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


HERE = Path(__file__).resolve().parent
INK, MUTED, TEAL = '18334A', '426072', '006D66'
WHITE, PALE, LINE = 'FFFFFF', 'EDF5F5', 'DCE6EC'


def color(value):
    return RGBColor.from_string(value)


def box(slide, x, y, w, h, fill):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, *map(Inches, (x, y, w, h)))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    shape.line.fill.background()
    return shape


def label(slide, value, x, y, w, h, size, *, tone=INK, bold=False, align=PP_ALIGN.LEFT):
    shape = slide.shapes.add_textbox(*map(Inches, (x, y, w, h)))
    frame = shape.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.text = value
    for para in frame.paragraphs:
        para.alignment = align
        para.font.name = 'Aptos'
        para.font.size = Pt(size)
        para.font.bold = bold
        para.font.color.rgb = color(tone)
    return shape


def build(assets, output):
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(13 + 1/3), Inches(7.5)
    deck.core_properties.title = 'Clinical Large Language Model Agents'
    deck.core_properties.subject = 'A systematic review of evaluation at the point of decision'
    deck.core_properties.author = 'Ali Omar, Abdallah Mestrah, Hazar Kais, Nada Aljajieh'

    def add(section, title, takeaway, source, notes, *, figure=None, tiles=()):
        slide = deck.slides.add_slide(deck.slide_layouts[6])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = color(WHITE)
        box(slide, 0, 0, 13 + 1/3, .085, TEAL)
        label(slide, section, .67, .36, 12, .3, 12, tone=TEAL, bold=True)
        label(slide, title, .67, .75, 12, .82, 29, bold=True)
        if figure:
            asset = assets / f'{figure}.png'
            with Image.open(asset) as im:
                ratio = im.width / im.height
            width = min(11.94, 4.12 * ratio)
            height = width / ratio
            picture = slide.shapes.add_picture(str(asset), Inches((13 + 1/3 - width) / 2),
                                               Inches(1.70 + (4.12 - height) / 2), width=Inches(width))
            picture._element.nvPicPr.cNvPr.set('descr', takeaway)
        if tiles:
            area, gap = 11.99, .20
            columns = len(tiles) if len(tiles) <= 3 else 2
            width = (area - gap * (columns - 1)) / columns
            height = 2.8 if len(tiles) <= 3 else 1.36
            top = 2.12 if len(tiles) <= 3 else 1.77
            for i, (headline, body) in enumerate(tiles):
                row, col = divmod(i, columns)
                x, y = .67 + col * (width + gap), top + row * (height + .14)
                box(slide, x, y, width, height, PALE)
                box(slide, x, y, .048, height, TEAL)
                label(slide, headline, x + .22, y + .11, width - .45, .47,
                      20 if len(tiles) <= 3 else 17, bold=True, tone=TEAL)
                label(slide, body, x + .22, y + .58, width - .45, height - .68,
                      19 if len(tiles) <= 3 else 15)
        box(slide, .67, 6.03, 11.99, .66, PALE)
        label(slide, takeaway, .84, 6.09, 11.60, .53, 16, bold=True)
        box(slide, .67, 6.94, 11.99, .012, LINE)
        label(slide, source, .67, 7.01, 11.19, .23, 10, tone=MUTED)
        label(slide, str(len(deck.slides)), 11.96, 7.01, .7, .23, 10,
              tone=MUTED, align=PP_ALIGN.RIGHT)
        slide.notes_slide.notes_text_frame.text = notes

    cover = deck.slides.add_slide(deck.slide_layouts[6])
    cover.background.fill.solid()
    cover.background.fill.fore_color.rgb = color(INK)
    box(cover, .88, 1.0, .08, 3.61, '77C9BA')
    label(cover, 'Clinical Large Language\nModel Agents', 1.18, 1.07, 10.8, 2.07, 49,
          tone=WHITE, bold=True)
    label(cover, 'A systematic review of evaluation at the point of decision',
          1.2, 3.45, 10.75, .8, 28, tone='BFE7DF')
    label(cover, 'Ali Omar  ·  Abdallah Mestrah  ·  Hazar Kais  ·  Nada Aljajieh',
          1.2, 5.36, 10.9, .38, 18, tone=WHITE)
    label(cover, 'Lebanese University  ·  Supervisor Dr. Hussein Hazimeh',
          1.2, 5.91, 10.9, .37, 16, tone='BFE7DF')
    cover.notes_slide.notes_text_frame.text = (
        'Open with a practical question: what can a published clinical-agent score tell a clinician who has to act before the workup is complete? '
        'The review measures two properties of the published evaluations and uses the taxonomy and benchmarks to explain them. '
        'We retained 85 reports and used 40 in the detailed taxonomy. Our proposed evaluation protocol comes at the end.')

    add('Clinical problem', 'What can an agent decide before imaging?',
        'A decision point links the information available then with the action the study asks the agent to take.',
        'Illustrative clinical sequence · Manuscript Introduction and decision-time audit',
        'An LLM agent can gather information, use tools or take a workflow step before returning a recommendation. Give the example of a clinician seeing back pain before imaging. '
        'Separate the information available at presentation from data used later to establish the reference diagnosis. Follow next with the questions that distinction creates.',
        tiles=[('Presentation', 'History and observations are available.'),
               ('Decision point', 'Request a test, defer or recommend an action.'),
               ('Later reference', 'The workup may establish the final diagnosis.')])

    add('Research questions', 'Four questions about clinical-agent evidence',
        'The contribution measures decision-time design and recoverable shared errors across the 85 retained reports.',
        'Manuscript §II · RQ1–RQ4',
        'RQ1 and RQ2 determine the two corpus-wide audits. RQ3 and RQ4 explain why evaluation design, comparators and reporting change what a result supports. '
        'The second question becomes concrete when two systems are evaluated on the same cases: do we know which failures they share?',
        tiles=[('RQ1 · Point of decision', 'Which inputs were available and which action was scored?'),
               ('RQ2 · Shared errors', 'Can the comparison identify joint misses or alternative-only successes?'),
               ('RQ3 · Comparison design', 'What do differences in models, tasks and comparator access explain?'),
               ('RQ4 · Safety and replication', 'What outcomes and system details are available for independent evaluation?')])

    add('Selected literature', '85 retained reports, 40 classified in detail',
        'The two audits cover all 85 retained reports. The 13-dimension taxonomy uses the selected 40.',
        'PubMed and IEEE Xplore · Cutoff 13 November 2026 · PRISMA 2020 flow',
        'Trace 542 records to 133 full-text assessments and 85 retained reports. Of 48 assessment exclusions, 20 have a criterion-based reason and 28 were unresolved at administrative closure. '
        'The detailed selection favored richer methods descriptions. It may therefore overstate reporting completeness. The 27 reviews supplied background, with a separate source summary for each.',
        figure='selection-flow')

    add('Review methodology', 'How each report was coded',
        'Count reports once per indicator and carry uncertainty forward when the source cannot establish a code.',
        'Decision-time ledger · Shared-error ledger · Selected-report registry',
        'Decision-time extraction records the initial input, how more evidence became available, and what was scored. Shared-error extraction retains one specified contrast per report. '
        'Taxonomy coding identifies one primary code per dimension for each selected report. Discuss post hoc audits, the eligibility revision after screening began, and the lack of independent duplicate extraction.',
        tiles=[('Decision-time audit', 'Check case eligibility, timing, input acquisition and scoring.'),
               ('Shared-error audit', 'Check common starting cases and one aligned scored endpoint.'),
               ('Detailed taxonomy', 'Record a primary category and supporting passage for each dimension.')])

    add('Taxonomy', 'Clinical purpose, design and evaluation',
        'Diagnosis and treatment each account for nine reports. Fixed-role teams and single tool-using agents are the most common designs.',
        'Selected-report registry · 40 reports · D1–D13',
        'Explain the difference between components and execution. Therapy guidance can use a fixed team, one agent with tools, or dynamic routing. '
        'The taxonomy separates model components, workflow execution, evidence and deployment reporting. The paper shows the count at each leaf. One primary code may hide secondary tasks.',
        tiles=[('D1–D3 · Clinical task', 'Purpose, input and observable output'),
               ('D4–D6 · System and use', 'Models and knowledge, agent design, and setting'),
               ('D7–D9 · Evaluation', 'Data sources, outcomes, and safety or oversight'),
               ('D10–D13 · Comparability', 'Workflow control, backbone swap, hosting, and settings')])

    add('Existing approaches', 'Diagnosis and treatment dominate the selected set',
        'Five topics reached four reports and entered the detailed benchmark tables.',
        'Selected-report registry · One primary clinical topic per report',
        'Clinical topic determines what a useful endpoint means. Detector sensitivity, recommendation concordance, and documentation time answer different questions. '
        'The separate Benchmark Supplement groups similar tasks while keeping each outcome in its original unit. Introduce the decision-time results before comparing particular study designs.',
        figure='clinical-tasks')

    add('Decision-time results', 'Five reports scored action as inputs changed',
        'Only 19 of 61 eligible reports stated an input timing rule. That count can overlap the staged and interactive set.',
        '85-report decision-time audit · 61 eligible, 21 outside scope, 3 unresolved',
        'Walk through the denominators 85, 61, 14 and 5. Staged inputs are made available under a predefined rule. '
        'In an interactive test, the system must acquire additional information. The action score must come from that same evaluation. Treating all three unresolved as eligible gives a range of 14–17 staged or interactive reports out of 64.',
        figure='decision-audit-flow')

    add('Decision-time results', 'Real interactions were uncommon',
        'Four action results came from simulated interaction and one from a real patient interaction.',
        'Decision-time evidence ledger · P16 pre-procedure calls · P41 vestibular history-taking',
        'Read the 3 by 2 matrix by row: staged 3/0, simulated 5/4 and real 1/1 for no action score/action score. '
        'Explain the distinction between a patient actor or simulator and a clinical encounter. The vestibular study also has a separate fixed-history evaluation.',
        figure='decision-action-matrix')

    add('Benchmark · SpAgents', 'A high score can cover few assigned cases',
        'With history alone, 83.33% of definite diagnoses were correct. Across all assignments, 8.26% yielded a correct definite diagnosis.',
        'Ji et al. · Table 5 · doi:10.1038/s41746-026-02372-4',
        'History-only answers were unsure on 90.09% of assignments. The accuracy among definite answers stays high but the yield increases as tests become available. '
        'After the MRI stage, the all-assignment yield is 85.32%. Whether early deferral or test ordering was appropriate requires a separate action outcome.',
        figure='decision-denominators')

    add('Benchmark · HemaGuide', 'Later evidence can judge an earlier decision',
        'HemaGuide agreed with the board in 53 of 64 eligible cases (82.8%), from 92 consecutive cases.',
        'Zoller et al. · Figure 6 · doi:10.1038/s41591-026-04494-4',
        'Emphasize that the study documents what was available before the recommendation, and uses a contemporaneous board decision as a later reference. '
        'Members were blinded to the agent output. The design supports prospective agreement with the board. A causal effect on treatment or patient outcomes would require further evidence.',
        tiles=[('Day before the meeting', 'The agent receives the case document and records a recommendation.'),
               ('Tumor board', 'Members make their decision while blinded to the agent output.'),
               ('Comparison', 'Compare the previous recommendation with the board decision.')])

    add('Shared-error results', 'What can published comparisons recover?',
        'Of 79 qualifying reports, 10 supported an exact paired result and 24 supported a range for the selected contrast.',
        '85-report shared-error ledger · One selected contrast per report',
        'Nine gave linked outcomes or paired summaries. One exact result followed from a zero-error margin. Seven ranges were tighter than the simple error margins, and 17 were margin-only. '
        'The remaining 45 qualifying reports gave direction only or lacked an aligned absolute binary endpoint. Six were outside the shared-input comparison scope. Treat the 85 as reports, since some may share a cohort.',
        figure='shared-error-coverage')

    add('Shared-error results', 'Which failures did the alternative handle?',
        'In the headache comparison, the alternative got 11 of the agent’s 57 misses right. The two missed 46 cases together.',
        'Wu et al. · 90 vignettes · Huang et al. · ADAM release, run 01',
        'Read rows as agent correctness and columns as alternative correctness. The lower-left cell counts agent errors handled by the alternative. '
        'ADAM uses an XGBoost prediction as an input, so its matrix compares two stages of a workflow. In this run XGBoost covered eight ADAM misses and ADAM covered one XGBoost miss. A policy needs a rule for resolving disagreement.',
        figure='shared-error-matrices')

    add('Shared-error results', 'Separate totals may identify a range',
        'In delirium prediction, CatBoost may have covered anywhere from 0 to 20 of the agent’s 334 errors.',
        'Delirium, headache, evidence responses, MedQA and ADAM · Different endpoints and cohorts',
        'Explain that error margins also pin down algebraic limits on the number of shared errors. For delirium, class totals and an exact paired test tighten those limits. '
        'Each point or line keeps the original denominator. Interpret each independently and avoid ranking the potential of a second opinion across these tasks.',
        figure='shared-error-ranges')

    add('Benchmark · Comparator access', 'A stronger baseline narrowed the difference',
        'In myeloma, 4.3 percentage points over full context became an inconclusive 1.1 points over skill-matched retrieval.',
        'Moll et al. · 469 adjudicated patient-question pairs · doi:10.1038/s41698-026-01733-2',
        'Hold the model and questions in view. The evaluated alternatives differ in access to the same skill library and in how they retrieve context. '
        'The change in comparison answers a different question about workflow value. The remaining 1.1-point difference is not an established improvement.',
        figure='myeloma-comparison')

    add('Benchmark · Prompt conditions', 'The headache result depended on the prompt',
        'Qwen-8B moved from a 0.181 macro-F1 loss to a 0.074 gain when the evaluation used the guideline prompt.',
        'Wu et al. · Table 3 · 90 vignettes · doi:10.1093/jamia/ocag111',
        'Each bar compares a multi-agent workflow with a single LLM on the same cases and backbone, within one prompt regime. '
        'All five models gained under guideline prompting. Only one gained under a question-only prompt. The difference in gains is descriptive and the workflow includes the specialist prompts.',
        figure='headache-bars')

    add('Benchmark · Output failures', 'Accuracy and missing outputs tell different stories',
        'With Llama 3.1 8B, missing scores fell from 41 to one. Both Mistral arms returned scores for all 204 patients.',
        'Preoperative frailty · Table 1 · doi:10.1038/s44484-026-00012-8',
        'The accuracy panel uses the authors’ bootstrap and imputation. The second panel counts observed missing outputs. For Mistral the accuracy gain was 25 points. '
        'For Qwen2.5 72B accuracy fell by two points and the adjusted p-value was .18. The paper notes that the source table labels Llama 3.3 72B and Methods lists 70B.',
        figure='frailty-pairs')

    add('Benchmark · Resource use', 'The most accurate MedQA setup took longer',
        'Tool-enabled OpenManus gained 19 net correct cases over Llama-4, with mean time rising from 32.2 to 68.9 seconds.',
        'Liu et al. · Table 1 and linked release · 214 scenarios · doi:10.1038/s41746-026-02443-6',
        'Start at Llama-4 with 110 correct and tool-enabled OpenManus with 129 correct. Linking the same 214 cases reveals 43 gains and 24 losses. '
        'The authors did not find a statistically significant overall improvement over Llama-4 on MedQA. Use paper means for resources because the deposited token field differs. '
        'Mean tokens rose from 14,576 to 168,957, about 9.9 times as many per correct diagnosis. Elapsed time here describes a simulated evaluation, independent of deployment deadlines.',
        figure='medqa-resources')

    add('Critical analysis', 'Setting determines which safety outcome is observable',
        'Five of ten clinical-practice reports measured safety or errors. Two described safeguards alone.',
        '40 selected reports · Taxonomy dimensions D6 and D9',
        'Retrospective tests can detect disagreement; silent prospective tests run on a care timeline without exposing the output. Clinical practice can observe detection, correction and escalation. '
        'The selected set contains 15 retrospective, 13 clinician-case, two silent and ten practice reports. Measuring safety differs from establishing improved safety.',
        figure='clinical-safety-tree')

    add('Research gap and contribution', 'Reporting rarely supports both practical questions',
        'The contribution is an audit and reporting method for interpreting how agents were evaluated.',
        'Review findings · Action scoring 5/61 eligible · Exact paired evidence 10/79 qualifying',
        'State the contribution plainly. The first audit locates decisions and input timing. The second checks whether readers can recover shared errors or defensible bounds. '
        'The audit does not assume the same set of reports holds both properties. The methods show why stronger reporting can make existing comparisons more informative.',
        tiles=[('5 of 61', 'Scored an action in a staged or interactive clinical decision evaluation.'),
               ('10 of 79', 'Supported exact paired results for the selected shared-input contrast.'),
               ('24 of 79', 'Supported a range when exact paired results could not be determined.')])

    add('Proposed evaluation', 'How to evaluate an agent at the intended decision',
        'The next study should test whether the reporting protocol produces interpretable results in a prospective workflow.',
        'Proposed future work · Manuscript Discussion, RQ1–RQ4',
        'Propose a same-case, clinically grounded study with a defined data cutoff and access shared across arms. Score requests for information, deferral or escalation apart from the final diagnosis. '
        'Publish the four paired outcomes and time, failure and configuration fields. A later prospective study can assess adjudication and safety in practice. This protocol has not been evaluated prospectively here.',
        tiles=[('Before', 'Set the time point, cases, patient inputs and tool permissions.'),
               ('During', 'Score the next action and record failures, deferrals and elapsed time.'),
               ('After', 'Link outcomes by case and report paired counts, uncertainty and settings.')])

    add('Conclusion', 'A clinical-agent score needs its decision and denominator',
        'The corpus audit shows where published benchmarks support a decision in progress and where paired performance remains uncertain.',
        '85 retained reports · 40 in the detailed taxonomy · Post hoc report-level audits',
        'Return to the clinician seeing an incomplete workup. A meaningful evaluation says what the agent knew and when, what counted as success, and what the alternate workflow did on the same failures. '
        'Name the limits: selective retrieval and detailed selection, independent duplicate extraction and formal appraisal pending, and no patient-level synthesis across reports.',
        tiles=[('Decision', 'Name the decision point and score the action taken there.'),
               ('Comparison', 'Keep all assignments and reveal shared and discordant errors.')])

    add('Questions and discussion', 'Which evaluation would change a clinical decision?',
        'Paper, source summaries and report-level evidence ledgers are available for discussion.',
        'Lebanese University · Clinical Large Language Model Agents',
        'Be ready to explain why the audit units are reports, how one contrast was chosen, and why 10 exact results include one zero-error case. '
        'For the clinical example, distinguish hindsight in input from a valid later reference. For claims of novelty, prior methods already measure shared errors. '
        'The review applies recoverability and decision-time checks systematically to a defined clinical-agent corpus.',
        tiles=[('Timing', 'What would we accept as evidence that a next action was appropriate?'),
               ('Paired errors', 'How would a clinician decide which answer to trust on a disagreement?')])

    add('Backup · Comparator coverage', 'A backbone swap is a distinct comparison',
        'Fifteen of 23 reports with a same-model baseline or ablation also repeated the workflow on another backbone.',
        'Selected-report taxonomy · D10 and D11',
        'Use this slide if asked whether the taxonomy implies causal attribution across models. The two properties can overlap without running the baseline on all backbones. '
        'A factorial comparison would repeat each workflow variant under the same prompts, access and scoring on each backbone.',
        figure='comparator-coverage-tree')

    output.parent.mkdir(parents=True, exist_ok=True)
    deck.save(output)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--assets', required=True, type=Path, help='PNG exports from build_figures.py')
    cli.add_argument('--output', type=Path, default=HERE / 'Presentation_Agentic_AI_Clinical_Final.pptx')
    options = cli.parse_args()
    build(options.assets, options.output)
