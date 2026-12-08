"""Build the standalone review presentation from the paper's vector figures."""

import argparse
from base64 import b64encode
from html import escape
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
TITLE = 'Clinical Large Language Model Agents'
AUDIT = '../docs/research/Clinical_Agent_Decision_Time_Audit.md'
OVERLAP = '../docs/research/Clinical_Agent_Contribution_Audit.md#full-85-report-shared-error-audit'

def link(label, url):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'

def build(assets):
    slides = []

    def add(title, body, source='', label=''):
        slides.append((title, label, body, source))

    def chart(asset, description):
        svg = b64encode((assets / f'{asset}.svg').read_bytes()).decode('ascii')
        return f'<img class="chart" src="data:image/svg+xml;base64,{svg}" alt="{escape(description, quote=True)}">'

    def flow(*items):
        return '<ol class="flow">' + ''.join(
            f'<li><h3>{title}</h3><p>{text}</p></li>' for title, text in items) + '</ol>'

    add('Clinical Large Language Model Agents',
        '<p class="deck-subtitle">A systematic review of evaluation at the point of decision</p>'
        '<div class="cover-rule"></div><p class="authors">Ali Omar · Abdallah Mestrah · Hazar Kais · Nada Aljajieh</p>'
        '<p class="muted">Lebanese University<br>Supervisor Dr. Hussein Hazimeh</p>',
        '85 retained reports · 40 in the detailed taxonomy', 'cover')

    add('What information did the agent have when it acted?',
        '<p class="lead">Suppose an agent is asked what to do next when a patient presents. '
        'A later test result can establish the diagnosis. The study must still record what the agent knew at the earlier decision.</p>'
        + flow(('At presentation','History and current observations'), ('Decision to score','Request more evidence, defer, or recommend an action'),
               ('Later in care','Test results and a reference diagnosis'))
        + '<p class="takeaway">Mark the point at which the outcome is scored and who supplied any new patient information.</p>',
        'Illustrative workflow · ' + link('Decision-time coding rules', AUDIT))

    add('What the review counted',
        chart('selection-flow', '542 records, 539 titles, 262 abstracts, 237 sought, 133 assessed, 85 retained, 40 selected')
        + '<div class="split"><div><h3>85 retained reports</h3><p>We audited decision-time evidence and shared-error reporting across the full retained pool.</p></div>'
        '<div><h3>40 selected reports</h3><p>We coded 13 dimensions and compared published tests by clinical topic. Selection favoured fuller reporting.</p></div></div>',
        'PubMed and IEEE Xplore · search cutoff 13 November 2026 · ' + link('Selection record','Prisma.pdf'))

    add('Four research questions',
        flow(('Point of decision','Which patient information was available and which clinical action was scored?'),
             ('Shared errors','Which misses were shared and when can readers recover the counts?'),
             ('Comparability and safety','How do comparator access, clinical setting, and configuration affect interpretation?')),
        link('Research questions and scope', '../docs/manuscript/Research_Questions.md'))

    add('How the 40 studies were classified',
        chart('taxonomy-clinical', 'Six dimensions cover clinical purpose, input and output, models and knowledge, agent design and clinical use.')
        + '<p class="takeaway">The rest of the taxonomy covers evidence, safety, comparator design, backbone testing, hosting and configuration.</p>',
        link('Selected-report taxonomy, D1–D13', '../docs/research/Selected_Reports_40.csv'))

    add('Only five reports scored an action while information changed',
        chart('decision-audit-flow', 'Of 85 retained reports, 61 evaluated a clinical decision, 14 used staged or interactive inputs, and five of those scored a clinical action.')
        + '<p class="takeaway">19 of 61 reported an explicit input timing rule. That indicator can overlap with staged and interactive designs.</p>',
        link('85-report decision-time audit', AUDIT))

    add('Where the five action scores came from',
        chart('decision-action-matrix', 'Three staged reports gave no action score. Of nine simulated interaction reports, four scored action. Of two real interaction reports, one scored action.')
        + '<p class="takeaway">The two real interactions were pre-procedure calls and vestibular history-taking.</p>',
        link('P16 and P41 in the decision-time evidence ledger','../docs/research/Clinical_Agent_Decision_Time_Evidence.csv'))

    add('A high diagnosis score can cover few assigned cases',
        chart('decision-denominators', 'SpAgents history only: 83.33 percent accuracy among definite answers, 8.26 percent correct definite answers across all assignments. At the MRI stage the corresponding values are 88.57 and 85.32 percent.')
        + '<p class="takeaway">With history alone, SpAgents was unsure on 90.09% of assignments. The lower line counts a correct definite diagnosis per assigned case.</p>',
        link('Ji et al. · Table 5','https://doi.org/10.1038/s41746-026-02372-4'))

    add('The full workup changed how often the agent answered',
        chart('decision-time', 'Decision-time reporting by corpus group and 100 percent stacked bars for correct, incorrect and unsure at four SpAgents workup stages.')
        + '<p class="takeaway">The study scored diagnostic yield. It did not grade whether asking for a test or deferring a decision was appropriate.</p>',
        link('Ji et al. · Table 5','https://doi.org/10.1038/s41746-026-02372-4'))

    add('A later reference can judge an earlier decision',
        flow(('Day before the meeting','HemaGuide receives the case material and records a recommendation.'),
             ('Tumor board meeting','The board decides while blinded to the agent output.'),
             ('Evaluation','53 of 64 eligible cases agreed with the board (82.8%). The cohort began with 92 consecutive cases.'))
        + '<p class="takeaway">The result measures agreement with the board. Patient outcomes and changes to care require separate evidence.</p>',
        link('Zoller et al. · Fig. 6','https://doi.org/10.1038/s41591-026-04494-4'))

    add('How much can readers recover about shared errors?',
        chart('shared-error-coverage', 'Of 85 reports, 9 had linked joint counts, 7 tighter bounds, 18 separate totals, 9 paired direction only, 36 no aligned binary result, and 6 no qualifying contrast.')
        + '<p class="takeaway">79 had a shared-input comparison. For the selected contrast, 10 were exact and 24 gave a range. One exact result followed from a zero-error margin.</p>',
        link('85-report shared-error audit', OVERLAP))

    add('Two paired tables show what the average hides',
        chart('shared-error-matrices', 'Headache: 15 both right, 18 agent only, 11 alternative only, 46 both wrong. ADAM: 21 both right, 1 agent only, 8 alternative only, 0 both wrong.')
        + '<p class="takeaway">In ADAM run 01, XGBoost answered all eight ADAM misses correctly. ADAM answered the one XGBoost miss correctly.</p>',
        link('Wu et al. · headache benchmark','https://doi.org/10.1093/jamia/ocag111') + ' · '
        + link('Huang et al. · released ADAM run','https://github.com/melhzy/ADAM/blob/32d87e359cc050cab74b68fcccbef97172acc00c/ADAM_experiment01.ipynb'))

    add('Published evidence can give a count or a range',
        chart('shared-error-ranges', 'Alternative correct among agent errors: delirium risk zero to 20 of 334; headache 11 of 57; evidence responses 4 of 21; simulated diagnosis 24 of 85; ADAM 8 of 8.')
        + '<p class="takeaway">For delirium risk, the published class totals and paired test leave CatBoost with 0 to 20 possible correct answers among the agent’s 334 errors.</p>',
        link('Studies, denominators and calculations', OVERLAP))

    add('Benchmark context', '<p class="lead">Two design choices affect the reading of a reported score. '
        'One is what the comparator receives. The other is how the study treats missing or failed outputs.</p>'
        + flow(('Match the cases','Use the same evaluated units and reference.'),
               ('Document access','State what evidence, tools and prompts each arm could use.'),
               ('Count dispositions','Track all assignments, with failures and deferrals visible.')),
        link('Full benchmark tables','paper/latex/benchmark_supplement.pdf'))

    add('In myeloma, a stronger baseline narrowed the difference',
        chart('myeloma-comparison', 'On 469 patient-question pairs, skill-guided agent 80.1%, skill-based retrieval 79%, full context 75.8%, iterative retrieval 75.7%, simple retrieval 71.5%.')
        + '<p class="takeaway">The gain moved from 4.3 points against full context to an inconclusive 1.1 points against skill-matched retrieval.</p>',
        link('Moll et al. · expert concordance','https://doi.org/10.1038/s41698-026-01733-2'))

    add('The headache workflow result depended on the prompt',
        chart('headache-bars', 'Within-backbone macro-F1 differences for five models under guideline and question-only prompts.')
        + '<p class="takeaway">The multi-agent workflow gained on all five backbones with the guideline prompt. Four lost F1 with the question-only prompt.</p>',
        link('Wu et al. · 90 vignettes, Table 3','https://doi.org/10.1093/jamia/ocag111'))

    add('Frailty accuracy and missing outputs tell different stories',
        chart('frailty-pairs', 'Dumbbell plots compare imputed accuracy and missing outputs for six backbones. Llama 3.1 8B: accuracy rises from 65 to 74 percent, failures fall from 41 to one.')
        + '<p class="takeaway">With Llama 3.1 8B, missing scores fell from 41 to one. Both Mistral arms returned all 204 scores and the agent gained 25 accuracy points.</p>',
        link('Frailty evaluation · 204 matched patients, Table 1','https://doi.org/10.1038/s44484-026-00012-8'))

    add('The most accurate MedQA configuration took longer',
        chart('medqa-resources', 'Tool-enabled OpenManus reached 60.3% accuracy in 68.9 seconds compared with 51.4% in 32.2 seconds for Llama-4. Mean token counts were 168,957 and 14,576.')
        + '<p class="takeaway">On 214 matched scenarios, the tool-enabled system gained 43 correct answers and lost 24 relative to Llama-4.</p>',
        link('Liu et al. · Table 1 and released runs', 'https://doi.org/10.1038/s41746-026-02443-6'))

    add('Evaluation setting changes the consequences a study can measure',
        chart('clinical-safety-tree', 'Four settings classified for measured safety, described safeguards, or unreported safety. Five of ten practice reports measured safety or errors.')
        + '<p class="takeaway">Five of ten clinical-practice reports measured a safety or error outcome.</p>',
        link('Selected-report taxonomy, D6 and D9','../docs/research/Selected_Reports_40.csv'))

    add('What a decision-time benchmark should record',
        flow(('Before the decision','Freeze the patient information, the case set and the resources each arm can use.'),
             ('At the decision','Score the next action, including a request for more information or a decision to defer.'),
             ('After scoring','Report every assignment and all four paired outcomes when comparing arms.'))
        + '<p class="takeaway">The two audits describe reporting in the retained corpus. Independent extraction and formal risk-of-bias appraisal remain pending.</p>',
        link('Manuscript','paper/latex/paper.pdf') + ' · ' + link('PowerPoint with notes','Presentation_Agentic_AI_Clinical_Final.pptx'))

    add('Which evaluation would change a clinical decision?',
        flow(('Decision-time evidence','What would count as a clinically appropriate response when more information is needed?'),
             ('Paired evidence','How would a clinician choose between two answers on a disagreement?')),
        link('Manuscript','paper/latex/paper.pdf') + ' · ' + link('Source summaries','paper/latex/source_summaries.pdf'))

    add('Appendix. Clinical topics in the 40-report comparison',
        chart('clinical-tasks', 'Report counts for ten clinical topics. Diagnosis and treatment recommendation each had nine reports.')
        + '<p class="takeaway">Five topics met the threshold of four reports for the numerical comparison.</p>',
        link('Selected-report registry','../docs/research/Selected_Reports_40.csv'))

    add('Appendix. Comparator coverage in the selected reports',
        chart('comparator-coverage-tree', 'Cross-tabulation of same-model baseline or ablation and reuse of the workflow across several backbones.'),
        link('Selected-report registry, D10 and D11','../docs/research/Selected_Reports_40.csv'))

    sections = []
    for index, (heading, label, body, source) in enumerate(slides, 1):
        cover = label == 'cover'
        tag = 'h1' if cover else 'h2'
        sections.append(f'<section class="slide{" cover" if cover else ""}" id="slide-{index}" tabindex="-1" aria-labelledby="title-{index}">'
                        f'<div class="content"><{tag} id="title-{index}">{escape(heading)}</{tag}>{body}</div>'
                        f'<footer>{source}<span class="folio">{index:02d} / {len(slides):02d}</span></footer></section>')
    return HEAD.replace('{{TITLE}}', TITLE) + '\n'.join(sections) + END


HEAD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{TITLE}} | Review presentation</title>
<style>
:root{color-scheme:light;--ink:#163047;--teal:#007b75;--paper:#fff;--line:#dce6ec;--muted:#526b7d}
*{box-sizing:border-box}body{margin:0;background:#122536;color:var(--ink);font:23px/1.34 'Segoe UI',Arial,sans-serif}
.slide{background:var(--paper);width:min(1280px,100%);min-height:720px;margin:0 auto 1px;padding:46px 65px 25px;
display:flex;flex-direction:column;justify-content:space-between;border-top:8px solid var(--teal)}
.js .slide[hidden]{display:none}.slide:focus{outline:none}
h1,h2,h3,p{margin:0}h1{font:700 69px/1.02 Georgia,serif;letter-spacing:-.035em;max-width:900px}
h2{font:700 47px/1.08 Georgia,serif;letter-spacing:-.02em;max-width:1120px;margin-bottom:25px}
h3{font-size:23px;line-height:1.15;margin-bottom:8px}
.chart{display:block;width:100%;height:382px;object-fit:contain;object-position:center}
.slide:has(.split) .chart{height:212px}
.slide:has(.split) .chart[alt^="542"]{height:115px;margin:25px auto}
.takeaway,.lead{max-width:1040px;font-size:23px}.takeaway{margin-top:17px;padding-left:16px;border-left:4px solid var(--teal)}
.lead{margin:20px 0 30px}.muted,footer{color:var(--muted)}
.split,.flow{display:grid;gap:30px}.split{grid-template-columns:1fr 1fr;margin-top:18px}
.flow{grid-template-columns:repeat(3,1fr);list-style:none;padding:0;margin:27px 0}
.flow li{padding:14px 12px 8px 0;border-top:4px solid var(--teal)}
.flow li p,.split p{font-size:22px}
.cover{justify-content:space-between;background:#f0f6f5;padding-top:124px}
.deck-subtitle{font-size:34px;margin-top:20px;max-width:910px;color:#2b5963}
.cover-rule{width:95px;height:4px;background:var(--teal);margin:36px 0 24px}
.authors{font-weight:600;margin-bottom:12px}
footer{display:flex;justify-content:space-between;gap:16px;margin-top:25px;padding-top:10px;border-top:1px solid var(--line);font-size:14px}
.folio{margin-left:auto;white-space:nowrap;font-variant-numeric:tabular-nums}
a{color:#00675f;text-underline-offset:.13em}
nav{display:none}.js nav{display:flex;gap:12px;justify-content:center;align-items:center;padding:9px;color:white;font-size:14px}
nav button{border:1px solid #8cafbb;border-radius:3px;background:transparent;color:white;padding:6px 14px;font:inherit;cursor:pointer}
nav button:disabled{opacity:.45;cursor:default}nav button:focus-visible{outline:2px solid #a5ddd6;outline-offset:3px}
@media screen and (max-width:850px){.slide{min-height:0;padding:30px 26px 20px}h1{font-size:clamp(44px,8vw,65px)}h2{font-size:clamp(29px,5vw,45px)}.chart{height:auto;max-height:60vh}.flow,.split{grid-template-columns:1fr}.cover{padding-top:65px}.takeaway,.lead,.flow li p,.split p,.muted{font-size:18px}}
@page{size:1280px 720px;margin:0}
@media print{html,body{background:white;print-color-adjust:exact;-webkit-print-color-adjust:exact}.slide,.js .slide[hidden]{display:flex;width:1280px;height:720px;min-height:720px;margin:0;break-after:page}.slide:last-child{break-after:auto}nav,.js nav{display:none}}
</style></head><body><main>
"""
END = """</main>
<nav aria-label="Slide navigation"><button id="back" type="button">Previous</button><span id="position" aria-live="polite"></span><button id="next" type="button">Next</button></nav>
<script>
document.documentElement.classList.add('js');
const slides = [...document.querySelectorAll('.slide')];
const back = document.getElementById('back'), next = document.getElementById('next');
const position = document.getElementById('position');
let active = 0;
function show(index, focus=false) {
  active = Math.min(slides.length - 1, Math.max(0, index));
  slides.forEach((slide, i) => {slide.hidden = i !== active});
  back.disabled = active === 0;
  next.disabled = active === slides.length - 1;
  position.textContent = `Slide ${active + 1} of ${slides.length}`;
  history.replaceState(null, '', '#slide-' + (active + 1));
  if (focus) slides[active].focus({preventScroll:true});
}
back.onclick = () => show(active - 1);
next.onclick = () => show(active + 1);
window.addEventListener('hashchange', () => show(Number(location.hash.slice(7)) - 1 || 0));
document.addEventListener('keydown', event => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (event.target instanceof Element && event.target.closest('input,button,select,textarea,a')) return;
  const destination = {'ArrowRight': active + 1, 'PageDown': active + 1, ' ': active + 1,
                       'ArrowLeft': active - 1, 'PageUp': active - 1, 'Home': 0, 'End': slides.length - 1}[event.key];
  if (destination === undefined) return;
  event.preventDefault();
  show(destination, true);
});
show(Number(location.hash.slice(7)) - 1 || 0);
</script></body></html>
"""

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets', type=Path, required=True)
    args = parser.parse_args()
    html = build(args.assets)
    assert html.count('<section class="slide') == 23
    for suffix in ('', '_Final'):
        (PROJECT / f'Presentation_Agentic_AI_Clinical{suffix}.html').write_text(html, encoding='utf-8')
