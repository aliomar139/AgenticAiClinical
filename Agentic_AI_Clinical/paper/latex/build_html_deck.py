"""Build the standalone HTML presentation.

The HTML deck follows the same 39 slides, in the same order and eight-part flow, as the PowerPoint
built by build_presentation.py, and reuses its speaker notes and registry counts. Its layouts, type
and slide wording are its own: the slides use flowing HTML layouts instead of the PowerPoint
coordinates, and the figures are embedded as SVG.

Usage:
    python build_figures.py --slide-assets ASSETS/svg --word-assets ASSETS/png
    python build_html_deck.py --assets ASSETS

Keys in the deck: arrows, space or PageUp/PageDown to move, Home/End, O for the slide overview,
N for speaker notes, F for full screen. Print or "Save as PDF" gives one slide per page.
Open the file with ?check to list slides whose content overflows its area.
"""

import argparse
import base64
import html
import re
from pathlib import Path

import build_presentation as bp

HERE = Path(__file__).resolve().parent
OUT = bp.OUT.with_suffix('.html')
FONTS = HERE / 'fonts'
PARTS = bp.PARTS
ASSETS = None


# --------------------------------------------------------------------------- helpers
def md(text):
    """'**bold**' -> strong, '[[figure]]' -> highlighted number, '\\n' -> line break."""
    out = []
    for piece in re.split(r'(\*\*.+?\*\*|\[\[.+?\]\])', text):
        if not piece:
            continue
        if piece.startswith('**'):
            out.append(f'<strong>{html.escape(piece[2:-2])}</strong>')
        elif piece.startswith('[['):
            out.append(f'<span class="hi">{html.escape(piece[2:-2])}</span>')
        else:
            out.append(html.escape(piece))
    return ''.join(out).replace('\n', '<br>')


_svg = {}


def fig(name, alt, cls=''):
    if name not in _svg:
        data = (ASSETS / 'svg' / f'{name}.svg').read_bytes()
        _svg[name] = 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()
    return f'<figure class="plate {cls}"><img src="{_svg[name]}" alt="{html.escape(alt)}"></figure>'


def guide(blocks, cls=''):
    parts = ''.join((f'<h4>{md(h)}</h4>' if h else '') + f'<p>{md(t)}</p>' for h, t in blocks)
    return f'<div class="guide {cls}">{parts}</div>'


def split(name, alt, blocks, cols='62fr 38fr'):
    return f'<div class="split" style="grid-template-columns:{cols}">{fig(name, alt)}{guide(blocks)}</div>'


def steps(items, cls=''):
    lis = ''.join(f'<li><span class="n">{i}</span><h4>{md(h)}</h4><p>{md(t)}</p></li>'
                  for i, (h, t) in enumerate(items, 1))
    return f'<ol class="steps {cls}" style="--k:{len(items)}">{lis}</ol>'


def cards(items, cls='', cols=None):
    lis = ''.join(f'<div class="card"><h4>{md(h)}</h4><p>{md(t)}</p></div>' for h, t in items)
    return f'<div class="cards {cls}" style="--k:{cols or len(items)}">{lis}</div>'


def frac(num, den):
    """The deck's signature: a count set over its denominator."""
    return f'<span class="frac" aria-label="{num} of {den}"><span class="num">{num}</span><span class="den">{den}</span></span>'


def big(text):
    m = re.fullmatch(r'(\S+) / (\S+)', text)
    return frac(*m.groups()) if m else md(text)


def stats(items, cls=''):
    lis = ''.join(f'<div class="stat"><div class="big">{big(b)}</div><h4>{md(h)}</h4><p>{md(t)}</p></div>'
                  for b, h, t in items)
    return f'<div class="stats {cls}" style="--k:{len(items)}">{lis}</div>'


def table(columns, rows, widths, cls=''):
    cg = ''.join(f'<col style="width:{w}%">' for w in widths)
    th = ''.join(f'<th>{md(c)}</th>' for c in columns)
    tb = ''.join('<tr>' + ''.join(f'<td>{md(c)}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table class="tbl {cls}"><colgroup>{cg}</colgroup><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>'


# --------------------------------------------------------------------------- slides
class Slide:
    def __init__(self, part, title, body, *, kicker=None, source='', take=None, cls='', lede=None):
        self.part, self.title, self.body, self.kicker = part, title, body, kicker
        self.source, self.take, self.cls, self.lede = source, take, cls, lede
        self.notes = ''


def build():
    tax = bp.taxonomy_counts()
    S = []

    def add(*a, **k):
        S.append(Slide(*a, **k))

    # ---- 1 cover
    add('Main idea', 'Clinical Large Language Model Agents', f'''
<p class="masthead"><b>Systematic review</b><span>Lebanese University &middot; Faculty of Sciences</span></p>
<h1>Clinical Large Language Model Agents</h1>
<p class="sub">Evaluation at the point of decision</p>
<p class="hook">What can a published score tell a clinician who has to act before the workup is complete?</p>
<ol class="ladder">
  <li><b>542</b><span>records identified</span></li>
  <li><b>85</b><span>reports retained</span></li>
  <li><b>63</b><span>in the 12-month window</span></li>
  <li><b>34</b><span>classified in detail</span></li>
</ol>
<div class="byline"><b>Ali Omar &middot; Abdallah Mestrah &middot; Hazar Kais &middot; Nada Aljajieh</b>
<span>Supervisor Dr. Hussein Hazimeh &middot; PubMed and IEEE Xplore, December 2025 to 13 November 2026</span></div>''',
        cls='cover')

    # ---- 2 roadmap
    road = [('Main idea', 'What must an evaluation tell a clinician?'),
            ('The gap', 'What does a headline score hide?'),
            ('Prior work', 'What have earlier reviews covered?'),
            ('Our approach', 'What did we ask, search and select?'),
            ('The field', 'Which agents were built, and how do we classify them?'),
            ('Measures', 'How did we measure timing, shared errors and comparisons?'),
            ('Findings', 'What did the reports show, and which approach did best?'),
            ('What next', 'What should the next evaluation record?')]
    tiles = ''.join(f'<li><span class="n">{i:02d}</span><h4>{n}</h4><p>{q}</p></li>' for i, (n, q) in enumerate(road, 1))
    add('Main idea', 'Eight steps, from a clinical question to a better evaluation',
        f'<ol class="road">{tiles}</ol>', kicker='Roadmap',
        lede='The tracker in the top right of every slide shows where we are.')

    # ---- 3 main idea
    add('Main idea', 'An agent is often asked to act before the workup is complete',
        steps([('At presentation', 'History and current observations are all the agent has.'),
               ('Decision point', 'Request a test, defer, refer or recommend an action.'),
               ('Later in care', 'Laboratory tests and MRI establish the reference diagnosis.')], 'timeline') +
        '<dl class="gloss"><div><dt>Decision point</dt><dd>The moment a recommendation or action is expected.</dd></div>'
        '<div><dt>Arm</dt><dd>One configuration tested on a task, such as the agent or a single LLM.</dd></div>'
        '<div><dt>Backbone</dt><dd>The underlying LLM an arm runs on.</dd></div></dl>',
        lede='A patient reaches primary care with back pain. Imaging isn’t available yet.',
        source='Illustrative sequence after Ji et al. (SpAgents) · Manuscript, Introduction',
        take='A score means something only if the study says **what the agent knew when it acted** and '
             '**which outcome it scored**.')

    # ---- 4 two questions
    add('Main idea', 'Every clinical-agent evaluation owes the clinician two answers',
        '<div class="questions">'
        '<div class="q"><p class="tag">Question 1 · Timing</p><h3>What did the agent know when it acted, and was its action scored?</h3>'
        '<p>The information available at the decision point, and the outcome graded there.</p></div>'
        '<div class="q"><p class="tag">Question 2 · Shared errors</p><h3>When the agent is wrong, does the alternative get it right?</h3>'
        '<p>Which misses both arms share on the same cases; two accuracy totals can’t show it.</p></div></div>',
        source='Manuscript, Introduction · these become RQ1 and RQ2',
        take='Two context questions follow: did the comparison isolate the agent design, and do reports give '
             'the safety and setup details needed to repeat the study?')

    # ---- 5 the gap
    add('The gap', 'A headline score can hide the answer to both questions',
        stats([('83% → 8%', 'Timing', 'SpAgents with history only: accuracy among definite answers, against correct '
                'answers across all assigned cases. It was unsure on 90% of cases.'),
               ('31 to 57', 'Shared errors', 'Headache red flags: the error totals alone (57 agent, 64 alternative, '
                '90 cases) leave the shared misses anywhere in this range. The paired table shows 46.'),
               ('4.3 → 1.1', 'Comparator access', 'Myeloma: the agent’s lead over full context, in percentage points, '
                'shrank to an inconclusive 1.1 against skill-matched retrieval.')], 'warn'),
        source='Ji et al., Table 5 · Wu et al., 90 headache vignettes · Moll et al., 469 patient-question pairs',
        take='Reports rarely give enough to answer the two questions, and **no review had counted how often they do**.')

    # ---- 6 prior work
    add('Prior work', 'Earlier reviews had the pieces but never applied them to a clinical-agent corpus',
        table(['Review', 'What it examined', 'What we add'], [
            ('Artsi et al.', 'LLMs in real clinical workflows', 'Stage of use: practice versus retrospective, case and silent tests'),
            ('Shool et al.', 'Clinical LLM evaluations across system types', 'Which outcomes are measured at each stage'),
            ('Gorenshtein et al.', 'Agent versus LLM comparisons', 'What changed between arms: fixed model or model swap'),
            ('Mugambiwa, Ndlovu', 'Multi-agent RAG for decision support', 'Single tool-using and neuro-symbolic agents too'),
            ('Prakash et al.', 'Deployment readiness and governance', 'Counts of hosts, settings and measured safety'),
            ('El Arab; Ren et al.', 'Agency attribution; fixed versus interactive tests', '[[Point of decision:]] input timing and the outcome graded'),
            ('Chow, Li; Amoei et al.', 'Pairwise failures; clinician–model overlap', '[[Recoverable paired evidence]] across clinical-agent reports'),
        ], [20, 36, 44], 'addcol'),
        source='Artsi; Shool; Gorenshtein; Mugambiwa & Ndlovu; Prakash; El Arab; Ren; Chow & Li; Amoei · Manuscript, Table I',
        take='We apply both checks to one corpus and **compare agents that tackle the same problem**.')

    # ---- 7 RQs
    rq = [('RQ1', 'Point of decision', 'What can evaluations establish, given the information available when the agent acted?', 'Decision-time audit · 63 reports'),
          ('RQ2', 'Shared errors', 'How often can readers recover shared errors and the cases only one arm got right?', 'Shared-error audit · 63 reports'),
          ('RQ3', 'Same problem', 'Which approaches gain most over their comparators, and how do controls change that reading?', 'Cross-paper benchmark (31) + reanalysis'),
          ('RQ4', 'Safety and repetition', 'What safety, hosting and configuration evidence do reports give?', 'Taxonomy D6, D9, D12–D13 · 34 reports')]
    rqs = ''.join(f'<div class="rq rq{i}"><span class="code">{c}</span><h4>{n}</h4><p>{q}</p><p class="inst">{t}</p></div>'
                  for i, (c, n, q, t) in enumerate(rq, 1))
    add('Our approach', 'Four research questions, each answered by its own instrument',
        f'<div class="rqs">{rqs}</div>', source='Manuscript, Section II-A',
        take='**Contribution:** a report-level audit of two properties (RQ1, RQ2) and a benchmark of agents on the '
             'same problem (RQ3), set in a taxonomy (RQ4).')

    # ---- 8 PRISMA as proportional bars
    flow = [(542, 'Records identified', 'PubMed 339 · IEEE Xplore 203'), (539, 'Screened by title', '3 duplicates removed'),
            (262, 'Screened by abstract', '277 excluded at title'), (237, 'Sought for retrieval', '25 excluded at abstract'),
            (133, 'Assessed in full', '104 not retrieved'), (85, 'Retained', '48 excluded: 20 by criterion, 28 unresolved'),
            (63, 'In the 12-month window', '22 published before December 2025 · both audits (RQ1, RQ2)'),
            (34, 'Classified in detail', '29 in the audits only · taxonomy and benchmark (RQ3, RQ4)')]
    rows = ''.join(f'<li class="{"keep" if n <= 63 else ""}"><span class="lab">{lab}</span>'
                   f'<span class="track"><span class="bar" style="width:{n / 542 * 100:.1f}%"></span>'
                   f'<b>{n}</b></span><span class="note">{note}</span></li>' for n, lab, note in flow)
    add('Our approach', 'From 542 records to 63 in the window and 34 classified in detail',
        f'<ol class="prisma">{rows}</ol>',
        source='PubMed and IEEE Xplore, 2023–2026 · search cutoff 13 November 2026 · PRISMA 2020 · Prisma.pdf',
        take='We chose the 34 for fuller reporting, so they **may overstate how completely the field reports**.')

    # ---- 9 field
    add('The field', 'Diagnosis and treatment advice make up half of the 34 agents',
        '<div class="two">' + fig('clinical-tasks', 'Bar chart of the primary clinical topic of the 34 selected reports') +
        fig('publication-trend', 'Reports per month and topic over the 12-month window') + '</div>',
        source='Selected-report registry, D1 · 12-month window, December 2025 to 13 November 2026',
        take='Six topics had at least two reports each: **31 reports** we could set against each other.')

    # ---- 10 taxonomy overview
    def top_of(d, k=1):
        items = sorted(tax[d].items(), key=lambda kv: (-kv[1], kv[0]))[:k]
        return ' · '.join(f'{bp.SHORT.get(a, a)} <b>{b}</b>' for a, b in items)

    groups = [('Clinical task', 'g1', [('D1', 'Purpose', top_of('D1', 2)), ('D2', 'Input', top_of('D2')), ('D3', 'Output', top_of('D3'))]),
              ('System and use', 'g2', [('D4', 'Model and knowledge', top_of('D4')), ('D5', 'Agent design', top_of('D5')), ('D6', 'Setting', top_of('D6'))]),
              ('Evaluation', 'g3', [('D7', 'Study data', top_of('D7')), ('D8', 'Outcomes', top_of('D8')), ('D9', 'Safety and oversight', top_of('D9'))]),
              ('Comparability', 'g4', [('D10', 'Workflow attribution', top_of('D10')), ('D11', 'Backbone comparison', top_of('D11')),
                                       ('D12', 'Hosting', top_of('D12')), ('D13', 'Model settings', top_of('D13'))])]
    cols = ''.join(f'<div class="grp {c}"><h4>{n}</h4><ul>' +
                   ''.join(f'<li><span class="dc">{code}</span><b>{lab}</b><small>{top}</small></li>' for code, lab, top in dims) +
                   '</ul></div>' for n, c, dims in groups)
    add('The field', 'Thirteen dimensions in four groups describe every report', f'<div class="groups">{cols}</div>',
        source='Selected-report registry, 34 reports · the most common category and its count under each dimension',
        take='Each report gets **one primary category per dimension**, backed by a quoted passage or page.')

    # ---- 11-12 taxonomy figures
    practice = tax['D6']['Clinical practice']
    llm_only = tax['D4']['LLM workflow']
    add('The field', f'Mostly LLM-only systems, and only {practice} of 34 used in clinical practice',
        fig('taxonomy-clinical', 'Category counts for dimensions D1 to D6', 'full'),
        source=f'Selected-report registry, 34 reports · {llm_only} built only from LLMs · counts sum to 34 in each dimension',
        take=f'Fixed-role teams (13) and single tool-using agents (8) are the common designs; **{practice} of 34** were '
             'tested in clinical practice.')
    safety, nohost = tax['D9']['Safety or error outcomes measured'], tax['D12']['Not Reported']
    add('The field', 'Just over half measured safety, and a third never named where the model ran',
        fig('taxonomy-evidence', 'Category counts for dimensions D7 to D13', 'full'),
        source='Selected-report registry, 34 reports · “Not reported” means the extraction found no qualifying detail',
        take=f'**{safety} of 34** measured safety or errors. **{nohost}** named no host, and '
             f'{tax["D13"]["Not Reported"]} gave neither the reason for the model nor its settings.')

    # ---- 13 coding
    add('Measures', 'Every count traces back to a quoted passage and page',
        steps([('Extract', 'Objective, methods, dataset, setting and results, with the original unit, denominator and page.'),
               ('Code', 'One primary category per dimension with a supporting passage. NR if the paper doesn’t say.'),
               ('Derive', 'D1–D9 from the primary studies and reviews; D10–D13 from a term search of 27 reviews.'),
               ('Count', 'The unit is a report. Results stay in original units, grouped by clinical topic.')], 'tall'),
        source='Manuscript, Section II-C · SWiM reporting guideline',
        take='One reviewer extracted. A second check **corrected 12 codes in 7 reports**; full re-coding and '
             'risk-of-bias appraisal are still pending.')

    # ---- 14 decision-time checks
    checks = [('Eligible decision evaluation', 'Scores a case-specific diagnosis, risk estimate, clinical action or care plan.'),
              ('Explicit timing rule', 'Documents a cutoff or a plan for releasing patient information.'),
              ('Staged or interactive inputs', 'Staged: released in set steps. Interactive: the agent must ask a simulated or real patient.'),
              ('Action scored', 'The same evaluation grades the next clinical action, not only the final diagnosis.')]
    nest = ''
    for i, (h, t) in reversed(list(enumerate(checks, 1))):
        nest = f'<div class="nest n{i}"><h4><span>{i}</span>{h}</h4><p>{t}</p>{nest}</div>'
    add('Measures', 'Decision time: four nested checks, each stricter than the last',
        f'<div class="split" style="grid-template-columns:64fr 36fr">{nest}' +
        guide([('A later reference is allowed', 'A test result after the decision can still grade it. We code what the '
                'agent received separately from what the reference grades.'),
               ('Counting', 'A report counts once per check if any evaluation in it qualifies. Unresolved cases stay visible.')]) +
        '</div>', kicker='RQ1', source='Decision-time audit of 63 reports · Manuscript, Section II-D')

    # ---- 15 shared-error matrix
    mat = ('<div class="matrix"><span class="ax top">Alternative</span><span class="ax side">Agent</span>'
           '<span class="h c1">right</span><span class="h c2">wrong</span><span class="h r1">right</span><span class="h r2">wrong</span>'
           '<div class="cell">Both right</div><div class="cell">Agent only</div>'
           '<div class="cell key">Alternative only<small>agent errors the alternative got right</small></div>'
           '<div class="cell dim">Both wrong</div></div>')
    add('Measures', 'Shared errors: the one cell a second opinion depends on',
        '<div class="split" style="grid-template-columns:44fr 56fr">' + mat + '<div class="stack">' +
        guide([('Exact', 'The four counts are given or can be derived.'),
               ('Range', 'Only the two error totals: max(0, e1 + e2 − N) ≤ shared ≤ min(e1, e2). Tightened when '
                'strata or paired statistics allow.'),
               ('Not recoverable', 'Direction only, or no aligned yes/no outcome.')]) +
        '<div class="example"><h4>Worked example · headache red flags, 90 vignettes</h4><p>57 agent errors and 64 '
        'alternative errors leave <b>31 to 57</b> shared errors. The paired table shows <b>46</b>.</p></div></div></div>',
        kicker='RQ2', source='Shared-error audit of 63 reports · one selected contrast per report · Manuscript, Section II-E')

    # ---- 16-17 comparison method
    add('Measures', 'A gain belongs to the workflow only if everything else stayed fixed',
        split('comparison-tree', 'Decision tree for what a comparison isolates', [
            ('Unit of comparison', 'Two arms on the same cases, with the same endpoint and scoring.'),
            ('Whole-system comparison', 'If the backbone or the sources change, the result compares whole systems, not the workflow alone.'),
            ('Synthesis', 'Grouped by clinical problem, in original units (SWiM). We compare gains, never absolute scores.'),
            ('RQ4', 'Setting (D6) is read against safety (D9); hosting and settings come from D12–D13.')], '56fr 44fr'),
        kicker='RQ3 · RQ4', source='Manuscript, Section II-F · SWiM: synthesis without meta-analysis',
        take='Credit the workflow only when **cases, endpoint, backbone and sources** are all held fixed.')
    add('Measures', 'Comparing papers on the same problem, without a shared test set',
        split('tree-benchmark', 'Tree of the nine clinical problems in the cross-paper benchmark', [
            ('Group', 'By clinical problem: 9 problems with at least two reports, 31 reports.'),
            ('Gain', 'Points over the comparator the authors chose, in each report’s own metric.'),
            ('Comparator', 'Same LLM without the workflow, another LLM, a classical model or clinicians.'),
            ('Strength', 'Same-model control, backbone swap, real data, clinicians, prospective use, safety.')]),
        kicker='RQ3', source='Manuscript, Section II-F · cross_paper_benchmark.csv',
        take='No two reports shared a test set, so we compare **gains over comparators**, not absolute scores.')

    # ---- 18-22 RQ1
    add('Findings', 'Only 4 of 50 eligible reports scored an action while information changed',
        fig('decision-audit-flow', 'Funnel of the decision-time audit: 63, 50, 12 and 4 reports', 'wide'),
        kicker='RQ1', source='63-report decision-time audit · 12 outside scope, 1 unresolved',
        take='17 of 50 stated a timing rule and 12 used staged or interactive inputs, but **only 4 scored the action**.')
    add('Findings', 'Three of the four action scores came from simulation',
        split('decision-action-matrix', 'Input design against whether an action was scored', [
            ('Staged inputs', '2 reports; neither scored an action.'),
            ('Simulated interaction', '8 reports; 3 scored an action.'),
            ('Real interaction', '2 reports; 1 scored an action: pre-procedure calls. Vestibular history-taking didn’t.')], '58fr 42fr'),
        kicker='RQ1', source='Decision-time evidence ledger · P16 pre-procedure calls · P41 vestibular history-taking',
        take='Only **one** action score came from real patients. A patient actor or simulator isn’t a clinical encounter.')
    add('Findings', '83% of its definite answers were right, yet only 8% of patients got one',
        fig('decision-denominators', 'SpAgents accuracy among definite answers and across all assigned cases, by stage', 'wide'),
        kicker='RQ1', source='Ji et al., SpAgents, Table 5 · doi:10.1038/s41746-026-02372-4',
        take='History alone: **83.33%** of definite answers right, but only **8.26%** of all assigned cases. After MRI the two meet at 85.32%.')
    add('Findings', 'Once HLA-B27 and MRI arrived, the agent seldom answered “unsure”',
        fig('decision-time', 'Decision-time audit by corpus group and SpAgents answers by stage', 'wide'),
        kicker='RQ1', source='Decision-time audit by corpus group · Ji et al., Table 5',
        take='The study scored the diagnosis, **not whether asking for a test or deferring was appropriate**.')
    add('Findings', 'HemaGuide got the timing right: recommend first, then a blinded board decides',
        steps([('Day before', 'HemaGuide receives the case material and records a recommendation.'),
               ('Tumour board', 'The board decides while blinded to the agent’s output.'),
               ('Evaluation', 'The earlier recommendation is compared with the board decision.')], 'timeline') +
        stats([('53 / 64', 'Agreement with the board (82.8%)', 'Eligible cases from 92 consecutive cases.'),
               ('Blinded', 'Timing is documented', 'The reference was decided without seeing the agent output.')], 'compact'),
        kicker='RQ1', source='Zoller et al., HemaGuide, Fig. 6 · doi:10.1038/s41591-026-04494-4',
        take='This measures agreement with the board. Effects on care or outcomes **need separate evidence**.')

    # ---- 23-25 RQ2
    add('Findings', 'Only 7 of 58 comparisons give an exact paired result',
        fig('shared-error-coverage', 'Shared-error recoverability for 58 comparisons, selected and other reports', 'wide'),
        kicker='RQ2', source='63-report shared-error audit · one selected contrast per report',
        take='Of 58 shared-input comparisons, **7 were exact** and **19 gave a range**; 32 couldn’t identify shared errors.')
    add('Findings', 'Paired tables show which errors the alternative would have caught',
        split('shared-error-matrices', 'Paired outcome tables for the headache and MedQA comparisons', [
            ('Headache red flags', 'The alternative got 11 of the agent’s 57 misses right; 46 were missed by both.'),
            ('MedQA', 'Llama-4 got 24 of the tool-enabled arm’s 85 misses right; 61 were missed by both. The tool arm '
             'still gained more than it lost, 43 against 24.')]),
        kicker='RQ2', source='Wu et al., headache benchmark · Liu et al., linked AgentClinic–MedQA runs, 214 scenarios',
        take='Complementary errors help only if **a rule decides which answer wins** when the two disagree.')
    add('Findings', 'Separate totals can still bound the overlap',
        split('shared-error-ranges', 'Exact counts and ranges of shared errors for five studies', [
            ('How to read', 'A point is an exact count. A bar is the range left by published totals.'),
            ('Delirium risk', 'CatBoost got between 0 and 20 of the agent’s 334 errors right.')]),
        kicker='RQ2', source='Delirium, frailty, headache, MedQA, hematology planning · different endpoints and cohorts',
        take='Each study keeps its own denominator, so these results **can’t be ranked across tasks**.')

    # ---- 26-32 RQ3
    add('Findings', 'The largest gains came where the comparator lacked the agent’s evidence',
        split('cross-paper-gains', 'Gain of each agent over its authors’ comparator, by clinical problem', [
            ('Largest gains', '+36 CPS-Net, +35 AgentEYE, +33 audiology skill: evidence, specialist models or task knowledge.'),
            ('Small gains', 'Risk agents beat classical models by 1 to 6 points.'),
            ('No gain', 'An added critic or verifier lowered the clinical score by 1.1 to 1.3 points.'),
            ('Strength', '19 of 31 had a same-model control; 7 ran prospectively or in practice; 14 gave no numeric gain.')]),
        kicker='RQ3', source='Cross-paper benchmark · gains over each report’s own comparator · no shared test set',
        take='**None of the three largest gains** came from a prospective or in-practice test.')
    add('Findings', 'Where each approach excelled, and where its evidence fell short',
        table(['Problem', 'Where an approach excelled', 'Where the evidence fell short'], [
            ('Diagnosis, fixed record (4)', '[[+36.1]] CPS-Net, [[+35.4]] AgentEYE over the same LLM', 'Single-institution tests; headache gain depended on the prompt'),
            ('Diagnostic workup (5)', 'DxDirector-7B [[+16.2]]; vestibular agent 79.6% on 176 patients', 'An added critic lowered accuracy; no same-model control'),
            ('Answer-key questions (3)', 'All three beat a standalone LLM by [[10–13]] points', 'Two changed the model too; two used 30 or 45 items'),
            ('Treatment plans (5)', 'HemaGuide: same-model gain, 555 external cases, silent test', 'Large margins rest on one case or four scenarios'),
            ('Report generation (3)', 'Audiology skill [[+32.7]] on the same model', 'Added stages lowered CheXpert-F1 by 1.1 points'),
            ('Record summaries (2)', 'Myeloma agent [[+4.3]] over full context', 'Only 1.1 points against matched skills'),
            ('Risk prediction (4)', '[[+1.1 to +5.6]] over classical models', 'One tested difference, p = 0.18'),
            ('Patient communication (3)', 'Voice agent counted errors in 800 real calls', 'No shared outcome or comparator'),
            ('Clinical questions (2)', 'Faithfulness 0.94 on 30 questions', 'No control; no shared outcome'),
        ], [23, 39, 38], 'dense versus'),
        kicker='RQ3', source='Manuscript, Table III · gains in points over the authors’ own comparator')
    add('Findings', 'A fairer comparator shrank the myeloma gain from 4.3 to 1.1 points',
        split('myeloma-comparison', 'Myeloma agent against two comparators', [
            ('Same model, same questions', 'The arms differ only in access to skills and in how context is retrieved.'),
            ('Result', '+4.3 points over full context, but an inconclusive +1.1 over skill-matched retrieval.')], '58fr 42fr'),
        kicker='RQ3', source='Moll et al., 469 adjudicated patient-question pairs · doi:10.1038/s41698-026-01733-2',
        take='Match what the comparator can access **before** crediting a gain to the agent.')
    add('Findings', 'The same headache workflow helped or hurt, depending on the prompt',
        split('headache-bars', 'Multi-agent minus single-LLM macro-F1 by backbone and prompt', [
            ('Within one backbone', 'Each bar: multi-agent workflow minus single LLM, macro-F1.'),
            ('Guideline prompt', 'All five backbones gained.'),
            ('Question-only prompt', 'Four of five lost F1. Qwen-8B went from −0.181 to +0.074.')], '58fr 42fr'),
        kicker='RQ3', source='Wu et al., 90 vignettes, Table 3 · doi:10.1093/jamia/ocag111',
        take='The specialist prompts belong to the workflow, so **the prompt is part of the comparison**.')
    add('Findings', 'Accuracy and missing outputs tell different stories',
        fig('frailty-pairs', 'Frailty agent accuracy and missing outputs for three backbones', 'wide'),
        kicker='RQ3', source='Preoperative frailty, 204 matched patients, Table 1 · doi:10.1038/s44484-026-00012-8',
        take='Llama 3.1 8B: missing scores fell **from 41 to 1**. Mistral returned every score and gained 25 points. '
             'Qwen2.5 72B fell 2 points.')
    add('Findings', 'The most accurate MedQA setup took twice as long and nearly 12 times the tokens',
        fig('medqa-resources', 'Accuracy, time and tokens for MedQA configurations', 'wide'),
        kicker='RQ3', source='Liu et al., Table 1 and released runs, 214 scenarios · doi:10.1038/s41746-026-02443-6',
        take='Tool-enabled MedAssist: **60.3% in 68.9 s** against Llama-4 at 51.4% in 32.2 s. Paired: 43 gained, 24 lost.')
    nofix = 34 - tax['D10']['Same-model baseline or ablation']
    add('Findings', f'{nofix} of 34 reports can’t separate the workflow effect from the model',
        split('comparator-coverage-tree', 'Reports by fixed-model comparison and backbone swap', [
            ('Fixed-model comparison', f'{tax["D10"]["Same-model baseline or ablation"]} of 34 had a same-model baseline or ablation.'),
            ('Both checks', '13 of those also ran the workflow on another backbone.'),
            ('The rest', f'{nofix} had no qualifying fixed-model comparison, so their gains can’t be credited to the workflow.')], '58fr 42fr'),
        kicker='RQ3', source='Selected-report taxonomy, D10 against D11',
        take='Hold the model fixed to credit the workflow; **repeat it on other models** to know whether it transfers.')

    # ---- 33-34 RQ4
    add('Findings', 'The setting decides which safety outcomes can be observed',
        fig('clinical-safety-tree', 'Safety reporting by evaluation setting', 'wide'),
        kicker='RQ4', source='Selected-report taxonomy, D6 and D9, 34 reports',
        take=f'Of {practice} clinical-practice reports, **3 measured safety or errors**, 1 described safeguards only '
             'and 1 reported neither.')
    host = 34 - nohost
    add('Findings', 'The host, model settings and data access were often missing',
        stats([(f'{host} / 34', 'Named a host', f'{tax["D12"]["Local / on-premise"]} local, {tax["D12"]["Cloud API"]} cloud API, '
                f'{tax["D12"]["Mixed hosting"]} mixed.'),
               (f'{tax["D13"]["Rationale and configuration reported"]} / 34', 'Gave model rationale and settings',
                'Five reports gave none of host, rationale or settings.'),
               ('21 / 34', 'Used restricted institutional data', 'Replication outside the original site depends on access.')]),
        kicker='RQ4', source='Selected-report taxonomy, D7, D12 and D13, 34 reports',
        take='Reporting the host, versions, prompts and settings costs little, yet **over a third** of reports left out the host.')

    # ---- 35-39 what next
    add('What next', 'Every finding points to one change in study design',
        table(['Gap', 'What we found', 'What would address it'], [
            ('Point of decision', '[[4/50]] scored an action with changing information', 'State the information available; score the next action and the diagnosis separately'),
            ('Shared errors', '[[7/58]] exact; 19 ranges', 'Give the four paired counts and how failures and deferrals were handled'),
            ('Workflow effects', f'[[{nofix}/34]] lacked a fixed-model comparison', 'Hold the backbone, cases and scoring fixed; vary one component'),
            ('Transfer between models', '[[14/34]] ran one workflow on several LLMs', 'Repeat each variant on each model and report paired differences'),
            ('Safety in practice', f'[[3/{practice}]] practice reports measured safety', 'Count and grade errors; record detection, correction and escalation'),
            ('Shared benchmarks', '[[9]] problems, [[0]] with a shared test set', 'Share fixed cases, allowed inputs and scoring so agents can be ranked'),
            ('Deployment', f'[[{nohost}/34]] named no host', 'Report host, model and tool versions, prompts, settings and timeouts'),
        ], [21, 33, 46], 'gaps'),
        source='Manuscript, Table IV · counts refer to reports')
    add('What next', 'A proposed decision-time evaluation, in three stages',
        steps([('Before the decision', 'Freeze the time point, cases, patient inputs and the tools and sources each arm may use.'),
               ('At the decision', 'Score the next action, including a request for information or a decision to defer.'),
               ('After scoring', 'Report every assignment and the four paired counts, with failures, time and settings.')], 'tall'),
        source='Proposed future work · Manuscript, Discussion · not yet tested prospectively',
        take='It answers both questions: **what the agent knew when it acted**, and **which errors the alternative would have caught**.')
    add('What next', 'What this review can’t tell you',
        cards([('Search', 'Two databases, English only, last 12 months. 104 reports not retrieved; 28 unresolved.'),
               ('Selection', 'Eligibility changed after screening began; the 34 favour fuller reporting.'),
               ('Extraction', 'Single reviewer with a targeted second check of the codes. Full re-coding and risk-of-bias appraisal are pending.'),
               ('Synthesis', 'Report-level counts. Cross-paper gains rest on each author’s comparator, not a shared test set.')],
              'limits', cols=2),
        source='Manuscript, Discussion: strengths and limitations')
    add('What next', 'A score needs its decision point and its paired denominator',
        '<div class="answers">'
        f'<div><p class="tag">Question 1 · Timing</p>{frac(4, 12)}<p>staged or interactive evaluations scored the clinical action while information changed.</p></div>'
        f'<div><p class="tag">Question 2 · Shared errors</p>{frac(7, 58)}<p>shared-input comparisons gave exact paired outcomes; 19 more gave a range.</p></div></div>',
        source='63 reports in the 12-month window · 34 in the detailed taxonomy · post hoc report-level audits',
        take='Record what the agent knew at each decision, score the action as well as the diagnosis, and report '
             'paired outcomes for every case.', cls='dark closing')
    add('What next', 'Which evaluation would change a clinical decision?',
        '<div class="questions">'
        '<div class="q"><p class="tag">Timing</p><h3>What would we accept as evidence that a next action was appropriate?</h3></div>'
        '<div class="q"><p class="tag">Paired errors</p><h3>How would a clinician decide which answer to trust when the two disagree?</h3></div>'
        '</div><p class="thanks">Thank you.</p>',
        kicker='Questions', source='Paper, source summaries and report-level evidence ledgers are available', cls='qa')
    return S


# --------------------------------------------------------------------------- page
def font_face():
    def uri(name):
        return 'data:font/woff2;base64,' + base64.b64encode((FONTS / name).read_bytes()).decode()
    return (f"@font-face{{font-family:'Atkinson';src:url({uri('atkinson-next.woff2')}) format('woff2');font-weight:200 800;font-style:normal}}\n"
            f"@font-face{{font-family:'Atkinson';src:url({uri('atkinson-next-italic.woff2')}) format('woff2');font-weight:200 800;font-style:italic}}\n"
            f"@font-face{{font-family:'Newsreader';src:url({uri('newsreader.woff2')}) format('woff2');font-weight:200 800;font-style:normal}}\n")


CSS = r'''
/* Hallmark · genre: editorial · macrostructure: journal offprint (custom) · theme: custom
 * vibe: "medical journal offprint, ruled tables, denominators" · paper oklch(97.6% 0.005 85) · accent oklch(52% 0.165 36) vermilion
 * display: Newsreader 600 · body: Atkinson Hyperlegible Next · axes: light / high-contrast-serif / warm
 * signature: results set as stacked fractions (numerator over denominator)
 * Hallmark · pre-emit critique: P5 H4 E4 S5 R4 V4 */
:root{
--paper:oklch(97.6% .005 85);--paper-2:oklch(94.4% .009 85);--plate:oklch(99.4% .002 85);
--ink:oklch(23% .03 258);--ink-2:oklch(35% .025 258);--muted:oklch(47% .018 258);
--rule:oklch(85% .01 80);--rule-2:oklch(90.5% .008 80);
--accent:oklch(52% .165 36);--accent-ink:oklch(44% .145 36);--accent-wash:oklch(93.6% .028 45);--on-accent:oklch(98.5% .004 85);
--inverse:oklch(21% .03 258);--on-inverse:oklch(95.5% .008 85);--on-inverse-2:oklch(80% .02 258);--on-inverse-3:oklch(66% .02 258);
--accent-on-inverse:oklch(75% .13 48);--rule-inverse:oklch(34% .03 258);
--stage:oklch(17% .02 258);--stage-2:oklch(24% .025 258);
--font-display:'Newsreader',Georgia,'Times New Roman',serif;
--font-body:'Atkinson','Segoe UI',system-ui,-apple-system,Arial,sans-serif;
--space-3xs:4px;--space-2xs:8px;--space-xs:12px;--space-sm:16px;--space-md:24px;--space-lg:32px;--space-xl:48px;--space-2xl:72px;
--ease-out:cubic-bezier(.16,1,.3,1);--dur:240ms}
*{box-sizing:border-box}
::selection{background:var(--accent-wash);color:var(--ink)}
html,body{margin:0;height:100%;overflow-x:clip;background:var(--stage);font-family:var(--font-body);color:var(--ink);
-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
/* ---------- the page */
.slide{position:relative;width:1280px;height:720px;overflow:hidden;background:var(--paper);
display:grid;grid-template-rows:auto auto auto minmax(0,1fr) auto auto;padding:26px 72px 0;
font-size:19.5px;line-height:1.4;font-variant-numeric:lining-nums tabular-nums}
h1,h2,h3,h4,p{margin:0;font-style:normal}
strong{font-weight:700}
.hi{color:var(--accent-ink);font-weight:700}
/* running head: title · section index */
.slide>header{display:flex;justify-content:space-between;align-items:baseline;gap:var(--space-md);
padding-bottom:9px;border-bottom:1px solid var(--ink)}
.rh{font-family:var(--font-display);font-size:15px;font-weight:600;color:var(--ink);white-space:nowrap}
.rh span{font-weight:400;color:var(--muted)}
.idx{display:flex;gap:16px;list-style:none;margin:0;padding:0;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
.idx li{color:var(--muted);position:relative}
.idx li.done{color:var(--ink-2)}
.idx li.on{color:var(--ink);font-weight:700}
.idx li.on::after{content:'';position:absolute;left:0;right:0;bottom:-11px;height:3px;background:var(--accent)}
.idx li.on em{font-style:normal;color:var(--accent-ink);margin-left:6px}
.slide>h2{font-family:var(--font-display);font-optical-sizing:auto;font-weight:600;font-size:41px;line-height:1.08;
letter-spacing:-.018em;margin:26px 0 0;max-width:1080px;text-wrap:balance;color:var(--ink)}
.lede{margin:10px 0 0;font-family:var(--font-display);font-size:23px;line-height:1.3;color:var(--ink-2);max-width:980px}
.body{min-height:0;margin-top:22px;display:flex;flex-direction:column;justify-content:center;gap:var(--space-md)}
.body>*{min-height:0}
/* key point: a ruled standfirst, not a callout box */
.take{display:grid;grid-template-columns:132px 1fr;column-gap:var(--space-md);align-items:baseline;margin:18px 0 0;
padding:12px 0 2px;border-top:1px solid var(--ink);font-family:var(--font-display);font-size:23px;line-height:1.28;color:var(--ink)}
.take .tl{font-family:var(--font-body);font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent-ink)}
.take strong,.take .hi{color:var(--accent-ink);font-weight:600}
.slide>footer{display:flex;justify-content:space-between;align-items:center;gap:var(--space-md);height:42px;margin-top:14px;
border-top:1px solid var(--rule);font-size:12.5px;color:var(--muted)}
.slide>footer .src{overflow:hidden;white-space:nowrap;text-overflow:ellipsis;font-family:var(--font-display);font-size:14px}
.slide>footer .pg{flex:none;font-family:var(--font-display);font-size:16px;color:var(--ink)}
.slide>footer .pg span{color:var(--muted);font-size:13px}
h4{font-size:19.5px;font-weight:700;line-height:1.25}
/* ---------- signature: fractions */
.frac{display:inline-grid;grid-template-rows:auto auto;justify-items:center;vertical-align:middle;font-family:var(--font-display);
font-weight:600;line-height:1;letter-spacing:-.02em}
.frac .num{padding:0 .1em .06em;border-bottom:.055em solid var(--accent);color:var(--ink)}
.frac .den{padding-top:.08em;color:var(--muted);font-weight:500}
/* ---------- figures: reproduced plates */
.plate{margin:0;min-height:0;height:100%;background:var(--plate);border:1px solid var(--rule);
padding:12px 16px;display:flex;align-items:center;justify-content:center}
.plate img{display:block;width:100%;height:100%;object-fit:contain}
.plate.full,.plate.wide{flex:1}
.split{display:grid;gap:40px;height:100%;min-height:0;align-items:stretch}
.split>.guide{align-self:center}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--space-md);height:100%;min-height:0}
.guide{display:flex;flex-direction:column;font-size:18.5px;color:var(--ink-2)}
.guide h4{font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--ink);
margin-top:14px;padding-top:12px;border-top:1px solid var(--rule)}
.guide h4:first-child{margin-top:0;padding-top:0;border-top:0}
.guide p{margin-top:4px}
/* ---------- steps: ruled columns */
.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--k),minmax(0,1fr));gap:var(--space-lg)}
.steps li{position:relative;border-top:2px solid var(--ink);padding-top:16px}
.steps .n{display:block;font-family:var(--font-display);font-weight:600;font-size:40px;line-height:1;color:var(--accent);margin-bottom:12px}
.steps h4{font-size:21px;margin-bottom:6px}
.steps p{color:var(--ink-2)}
.steps.tall li{min-height:280px}.steps.tall p{font-size:20px}
.steps.timeline li+li::before{content:'';position:absolute;top:-6px;left:-20px;width:9px;height:9px;border-top:2px solid var(--ink);
border-right:2px solid var(--ink);transform:rotate(45deg)}
.steps.timeline .n{font-size:30px;margin-bottom:8px}
/* ---------- glossary */
.gloss{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--space-lg);margin:4px 0 0;padding-top:18px;border-top:1px solid var(--rule)}
.gloss dt{font-family:var(--font-display);font-weight:600;font-size:24px;color:var(--ink);margin-bottom:2px}
.gloss dd{margin:0;color:var(--ink-2)}
/* ---------- questions */
.questions{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--space-xl)}
.q{min-height:250px;border-top:2px solid var(--ink);padding-top:18px;display:flex;flex-direction:column;gap:18px}
.tag{font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent-ink)}
.q h3{font-family:var(--font-display);font-weight:500;font-size:36px;line-height:1.14;letter-spacing:-.012em}
.q p:last-child:not(.tag){color:var(--muted);font-size:20px;margin-top:auto}
.qa .q{min-height:230px}
/* ---------- stats */
.stats{display:grid;grid-template-columns:repeat(var(--k),minmax(0,1fr));gap:var(--space-xl)}
.stat{min-height:290px;border-top:2px solid var(--ink);padding-top:20px;display:flex;flex-direction:column;gap:10px}
.stats.compact .stat{min-height:0}
.stat .big{font-family:var(--font-display);font-weight:600;font-size:58px;line-height:1;color:var(--ink);letter-spacing:-.025em;margin-bottom:10px}
.stat .big .frac{font-size:54px}
.stat h4{font-size:20px}.stat p{color:var(--ink-2);font-size:18.5px}
.stats.warn .big{color:var(--accent-ink)}
.stats.compact{flex:0 0 auto}.stats.compact .stat{flex-direction:row;align-items:center;gap:var(--space-md);padding-top:16px}
.stats.compact .big{font-size:46px;margin:0;flex:none}.stats.compact .big .frac{font-size:38px}
/* ---------- tables: journal rules */
.tbl{width:100%;border-collapse:collapse;table-layout:fixed;font-size:17.5px;border-top:2px solid var(--ink);border-bottom:2px solid var(--ink)}
.tbl th{text-align:left;font-size:12.5px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--ink);
padding:11px 14px 9px;border-bottom:1px solid var(--ink)}
.tbl td{padding:8px 14px;border-bottom:1px solid var(--rule-2);vertical-align:middle;color:var(--ink-2)}
.tbl tr:last-child td{border-bottom:0}
.tbl td:first-child{font-weight:700;color:var(--ink)}
.tbl.addcol th:last-child{color:var(--accent-ink)}.tbl.addcol td:last-child{background:var(--paper-2);color:var(--ink)}
.tbl.dense{font-size:15.5px}.tbl.dense td{padding:6px 12px}
.tbl.versus th:nth-child(3){color:var(--accent-ink)}
.tbl.gaps{font-size:16.5px}.tbl.gaps td{padding:7px 14px}
.tbl.gaps td:nth-child(2) .hi{font-family:var(--font-display);font-size:23px;font-weight:600}
/* ---------- contents (roadmap) */
.road{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);
grid-template-rows:repeat(4,auto);grid-auto-flow:column;column-gap:var(--space-xl);border-top:2px solid var(--ink)}
.road li{display:grid;grid-template-columns:58px 1fr;column-gap:var(--space-sm);padding:16px 0 15px;border-bottom:1px solid var(--rule)}
.road .n{grid-row:span 2;font-family:var(--font-display);font-weight:600;font-size:34px;line-height:1;color:var(--accent)}
.road h4{font-size:21px}.road p{color:var(--ink-2);font-size:18px}
/* ---------- research questions */
.rqs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--space-lg);flex:1}
.rq{border-top:2px solid var(--ink);padding-top:16px;display:flex;flex-direction:column;gap:10px}
.rq .code{font-family:var(--font-display);font-weight:600;font-size:46px;line-height:1;color:var(--accent)}
.rq h4{font-size:21px}.rq p{color:var(--ink-2)}
.rq .inst{margin-top:auto;padding-top:12px;border-top:1px solid var(--rule);font-size:15.5px;font-weight:700;color:var(--ink)}
/* ---------- PRISMA bars */
.prisma{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;justify-content:space-between;flex:1;border-top:2px solid var(--ink);padding-top:10px}
.prisma li{display:grid;grid-template-columns:230px minmax(0,1fr) 340px;gap:20px;align-items:center}
.prisma .lab{font-weight:700;font-size:18px;text-align:right}
.prisma .track{display:flex;align-items:center;gap:12px;height:28px}
.prisma .bar{display:block;height:100%;background:var(--rule);min-width:6px}
.prisma b{font-family:var(--font-display);font-size:25px;font-weight:600}
.prisma .note{font-size:15px;color:var(--muted)}
.prisma li.keep .bar{background:var(--ink-2)}.prisma li.keep .note{color:var(--ink-2)}
.prisma li:last-child .bar{background:var(--accent)}.prisma li:last-child b,.prisma li:last-child .lab{color:var(--accent-ink)}
/* ---------- taxonomy groups */
.groups{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--space-lg);flex:1}
.grp{display:flex;flex-direction:column;border-top:2px solid var(--ink);padding-top:12px}
.grp h4{font-family:var(--font-display);font-weight:600;font-size:24px;margin-bottom:4px}
.grp ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;justify-content:space-around;flex:1}
.grp li{display:grid;grid-template-columns:44px 1fr;column-gap:4px;padding:9px 0;border-bottom:1px solid var(--rule-2)}
.grp li:last-child{border-bottom:0}
.grp .dc{grid-row:span 2;font-size:13px;font-weight:700;color:var(--accent-ink);padding-top:3px}
.grp b{font-weight:700;font-size:18px}.grp small{font-size:15px;color:var(--muted);line-height:1.3}
.grp small b{font-size:15px;color:var(--ink)}
/* ---------- nested checks: each indented inside the last */
.split>.nest{align-self:center}
.nest{padding:14px 0 0 20px;border-left:1px solid var(--ink-2)}
.split>.nest{border-top:2px solid var(--ink);border-left:0;padding-left:0}
.nest .nest{margin-top:12px}
.nest h4{display:flex;align-items:baseline;gap:12px;font-size:20px;margin-bottom:2px}
.nest h4 span{font-family:var(--font-display);font-weight:600;font-size:24px;color:var(--accent);flex:none;width:18px}
.nest p{font-size:17px;color:var(--ink-2);padding-left:30px}
.nest.n4{background:var(--accent-wash);border-left:0;padding:14px 18px 16px;margin-left:0}
.nest.n4 h4 span{color:var(--accent-ink)}
/* ---------- 2×2 shared-error matrix */
.matrix{display:grid;grid-template-columns:60px 70px minmax(0,1fr) minmax(0,1fr);grid-template-rows:30px 30px 1fr 1fr;gap:6px;align-self:center;height:430px}
.matrix .ax{font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--ink)}
.matrix .ax.top{grid-column:3/5;grid-row:1;text-align:center}
.matrix .ax.side{grid-column:1;grid-row:3/5;writing-mode:vertical-rl;transform:rotate(180deg);text-align:center}
.matrix .h{font-size:15px;color:var(--muted);display:grid;place-items:center}
.matrix .c1{grid-column:3;grid-row:2}.matrix .c2{grid-column:4;grid-row:2}
.matrix .r1{grid-column:2;grid-row:3}.matrix .r2{grid-column:2;grid-row:4}
.matrix .cell{background:var(--plate);border:1px solid var(--rule);display:flex;flex-direction:column;
align-items:center;justify-content:center;text-align:center;font-family:var(--font-display);font-weight:600;font-size:22px;padding:10px}
.matrix .cell:nth-of-type(1){grid-column:3;grid-row:3}.matrix .cell:nth-of-type(2){grid-column:4;grid-row:3}
.matrix .cell:nth-of-type(3){grid-column:3;grid-row:4}.matrix .cell:nth-of-type(4){grid-column:4;grid-row:4}
.matrix .cell.key{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.matrix .cell.key small{font-family:var(--font-body);font-weight:400;font-size:14.5px;margin-top:8px;line-height:1.3}
.matrix .cell.dim{background:var(--paper-2);color:var(--ink-2)}
.stack{display:flex;flex-direction:column;gap:var(--space-md);justify-content:center}
.example{background:var(--paper-2);padding:16px 20px}
.example h4{font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink);margin-bottom:6px}
.example b{font-family:var(--font-display);font-weight:600;font-size:24px;color:var(--accent-ink)}
/* ---------- limits */
.cards{display:grid;grid-template-columns:repeat(var(--k),minmax(0,1fr));column-gap:var(--space-xl);row-gap:var(--space-md)}
.card{min-height:170px;border-top:2px solid var(--ink);padding-top:14px;display:flex;flex-direction:column;gap:8px}
.card h4{font-family:var(--font-display);font-weight:600;font-size:27px;color:var(--ink)}
.card p{font-size:20.5px;color:var(--ink-2)}
/* ---------- cover: a journal title page */
.cover{display:block;padding:0}
.cover>header,.cover>h2,.cover>footer,.cover .lede,.cover .take{display:none}
.cover .body{margin:0;height:720px;padding:34px 72px 40px;gap:0;justify-content:flex-start}
.masthead{display:flex;justify-content:space-between;padding-bottom:10px;border-bottom:1px solid var(--ink);
font-family:var(--font-display);font-size:16px;color:var(--ink-2)}
.masthead b{font-weight:600;color:var(--ink)}
.cover h1{font-family:var(--font-display);font-optical-sizing:auto;font-weight:600;font-size:84px;line-height:.98;letter-spacing:-.03em;
color:var(--ink);margin:56px 0 0;max-width:980px;text-wrap:balance}
.cover .sub{font-family:var(--font-display);font-size:30px;line-height:1.2;color:var(--ink-2);margin-top:18px}
.cover .hook{font-size:21px;line-height:1.4;color:var(--ink);max-width:720px;margin-top:30px;padding-left:18px;border-left:1px solid var(--accent)}
.ladder{list-style:none;margin:auto 0 0;padding:14px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--ink)}
.ladder li{display:flex;flex-direction:column;gap:4px;padding-right:var(--space-md)}
.ladder b{font-family:var(--font-display);font-weight:600;font-size:48px;line-height:1;color:var(--ink);letter-spacing:-.02em}
.ladder li:last-child b{color:var(--accent)}
.ladder span{font-size:15.5px;color:var(--muted)}
.byline{margin-top:22px;display:flex;justify-content:space-between;align-items:baseline;gap:var(--space-md);font-size:17px;color:var(--ink)}
.byline b{font-weight:700}.byline span{font-size:14.5px;color:var(--muted)}
/* ---------- closing: the one inverted page */
.dark{background:var(--inverse);color:var(--on-inverse)}
.dark>header{border-color:var(--on-inverse-3)}
.dark .rh{color:var(--on-inverse)}.dark .rh span,.dark .idx li{color:var(--on-inverse-3)}
.dark .idx li.done{color:var(--on-inverse-2)}.dark .idx li.on{color:var(--on-inverse)}
.dark .idx li.on::after{background:var(--accent-on-inverse)}
.dark>h2{color:var(--on-inverse)}
.dark>footer{border-color:var(--rule-inverse);color:var(--on-inverse-3)}.dark>footer .pg{color:var(--on-inverse)}
.dark .take{border-color:var(--on-inverse-3);color:var(--on-inverse)}
.dark .take .tl,.dark .take strong{color:var(--accent-on-inverse)}
.answers{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--space-2xl)}
.answers>div{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto 1fr;column-gap:var(--space-lg);row-gap:14px;align-items:center}
.answers .tag{grid-column:1/3;color:var(--accent-on-inverse)}
.answers .frac{font-size:104px}
.answers .frac .num{color:var(--on-inverse);border-color:var(--accent-on-inverse)}
.answers .frac .den{color:var(--on-inverse-2)}
.answers p:last-child{font-size:22px;color:var(--on-inverse-2)}
.thanks{font-family:var(--font-display);font-weight:600;font-size:44px;color:var(--accent);margin-top:4px}
/* ---------- viewer */
.deck{position:fixed;inset:0 0 56px 0;display:grid;place-items:center}
.frame{position:relative;overflow:hidden;box-shadow:0 22px 60px -12px oklch(8% .02 258 / .7)}
.frame .slide{position:absolute;left:0;top:0;transform-origin:0 0}
.js .frame{display:none}.js .frame.on{display:block;animation:in var(--dur) var(--ease-out)}
@keyframes in{from{opacity:0;filter:blur(3px)}to{opacity:1;filter:none}}
@media (prefers-reduced-motion:reduce){.js .frame.on{animation:none}.controls .prog i{transition:none}}
.controls{position:fixed;left:0;right:0;bottom:0;height:56px;display:flex;align-items:center;gap:12px;padding:0 20px;
color:var(--on-inverse-2);font:14px var(--font-body);background:var(--stage);border-top:1px solid var(--stage-2)}
.controls button{font:inherit;min-height:36px;color:var(--on-inverse);background:transparent;border:1px solid var(--rule-inverse);
padding:6px 14px;cursor:pointer;transition:background-color 150ms var(--ease-out),border-color 150ms var(--ease-out)}
.controls button:hover{background:var(--stage-2);border-color:var(--on-inverse-3)}
.controls button:active{background:var(--rule-inverse)}
.controls button:focus-visible{outline:2px solid var(--accent-on-inverse);outline-offset:2px}
.controls button[aria-pressed=true]{border-color:var(--accent-on-inverse);color:var(--accent-on-inverse)}
.controls .pos{min-width:76px;text-align:center;font-family:var(--font-display);font-size:16px;color:var(--on-inverse)}
.controls .prog{flex:1;height:2px;background:var(--stage-2);overflow:hidden}
.controls .prog i{display:block;height:100%;width:100%;background:var(--accent-on-inverse);transform-origin:0 50%;transform:scaleX(0);transition:transform var(--dur) var(--ease-out)}
.notes-panel{position:fixed;left:50%;bottom:70px;transform:translateX(-50%);width:min(1100px,94vw);max-height:32vh;overflow:auto;
background:var(--paper);color:var(--ink);padding:18px 24px;font:17px/1.55 var(--font-body);
box-shadow:0 18px 50px -10px oklch(8% .02 258 / .8);display:none;scrollbar-color:var(--rule) transparent}
.show-notes .notes-panel{display:block}
.notes-panel b{font-family:var(--font-display);font-weight:600;color:var(--accent-ink)}
.slide .notes{display:none}
/* overview */
.overview .deck{position:static;display:flex;flex-wrap:wrap;gap:18px;justify-content:center;padding:24px 24px 92px;min-height:100%}
.overview .frame{display:block!important;cursor:pointer;animation:none!important;box-shadow:0 6px 18px -6px oklch(8% .02 258 / .8);outline:3px solid transparent;outline-offset:3px}
.overview .frame.on{outline-color:var(--accent-on-inverse)}
.overview .frame:hover{outline-color:var(--on-inverse-3)}
.overview{overflow:auto;scrollbar-color:var(--rule-inverse) var(--stage)}
/* print: one slide per page */
@page{size:1280px 720px;margin:0}
@media print{html,body{background:var(--paper)}.controls,.notes-panel{display:none!important}
.deck{position:static;display:block}.frame{display:block!important;width:1280px!important;height:720px!important;box-shadow:none;break-after:page;animation:none!important}
.frame .slide{transform:none!important}
*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
'''

JS = r'''
document.documentElement.classList.add('js');
const frames=[...document.querySelectorAll('.frame')],root=document.documentElement;
const pos=document.getElementById('pos'),prog=document.querySelector('.prog i'),panel=document.querySelector('.notes-panel');
const bN=document.getElementById('notes'),bO=document.getElementById('ov');let at=0;
function scale(){
  const ov=root.classList.contains('overview');
  const s=ov?Math.min(0.24,(innerWidth-80)/4/1280):Math.min((innerWidth-32)/1280,(innerHeight-54-24)/720);
  frames.forEach(f=>{f.style.width=1280*s+'px';f.style.height=720*s+'px';f.firstElementChild.style.transform=`scale(${s})`});
}
function show(i,push=true){
  at=Math.max(0,Math.min(frames.length-1,i));
  frames.forEach((f,k)=>f.classList.toggle('on',k===at));
  pos.textContent=`${at+1} / ${frames.length}`;prog.style.transform=`scaleX(${(at+1)/frames.length})`;
  const n=frames[at].querySelector('.notes');panel.innerHTML=n?n.innerHTML:'';
  if(push)history.replaceState(null,'','#'+(at+1));
}
function overview(on){root.classList.toggle('overview',on);bO.setAttribute('aria-pressed',on);scale();
  if(on)frames[at].scrollIntoView({block:'center'});}
function notes(){const on=root.classList.toggle('show-notes');bN.setAttribute('aria-pressed',on);}
frames.forEach((f,k)=>f.addEventListener('click',()=>{if(root.classList.contains('overview')){overview(false);show(k);}}));
document.getElementById('prev').onclick=()=>show(at-1);document.getElementById('next').onclick=()=>show(at+1);
bN.onclick=notes;bO.onclick=()=>overview(!root.classList.contains('overview'));
document.getElementById('fs').onclick=()=>document.fullscreenElement?document.exitFullscreen():root.requestFullscreen();
addEventListener('keydown',e=>{
  if(e.altKey||e.ctrlKey||e.metaKey)return;
  const k=e.key;
  if(k==='o'||k==='O'){overview(!root.classList.contains('overview'));return;}
  if(k==='Escape'&&root.classList.contains('overview')){overview(false);return;}
  if(k==='n'||k==='N'){notes();return;}
  if(k==='f'||k==='F'){document.getElementById('fs').click();return;}
  const d={ArrowRight:at+1,ArrowDown:at+1,PageDown:at+1,' ':at+1,ArrowLeft:at-1,ArrowUp:at-1,PageUp:at-1,Home:0,End:frames.length-1}[k];
  if(d===undefined||root.classList.contains('overview'))return;
  if(e.target.closest&&e.target.closest('button')&&k===' ')return;
  e.preventDefault();show(d);
});
let x0=null;addEventListener('touchstart',e=>{x0=e.touches[0].clientX},{passive:true});
addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)show(at+(dx<0?1:-1));x0=null});
addEventListener('resize',scale);addEventListener('hashchange',()=>show((parseInt(location.hash.slice(1))||1)-1,false));
scale();show((parseInt(location.hash.slice(1))||1)-1,false);
if(location.search.includes('check')){document.fonts.ready.then(()=>{
  root.classList.remove('js');const out=[];
  document.querySelectorAll('.slide').forEach((s,i)=>{
    s.querySelectorAll('.body,.body *,h2,.take').forEach(el=>{
      if(el.scrollHeight>el.clientHeight+2&&getComputedStyle(el).overflow!=='visible'||el.scrollWidth>el.clientWidth+2&&el.tagName!=='IMG')
        if(['DIV','OL','UL','LI','P','H2','H3','H4','TABLE','TD','FIGURE','SECTION'].includes(el.tagName))
          out.push(`${i+1} ${el.tagName}.${el.className} w${el.scrollWidth}/${el.clientWidth} h${el.scrollHeight}/${el.clientHeight}`);});
    const b=s.querySelector('.body'),r=b.getBoundingClientRect();
    [...b.children].forEach(c=>{const q=c.getBoundingClientRect();if(q.bottom>r.bottom+1)out.push(`${i+1} child past body by ${Math.round(q.bottom-r.bottom)}px: ${c.className}`)});
    const sr=s.getBoundingClientRect();s.querySelectorAll('*').forEach(el=>{const q=el.getBoundingClientRect();
      if(q.width&&(q.bottom>sr.bottom+1||q.right>sr.right+1))out.push(`${i+1} outside slide: ${el.tagName}.${el.className}`)});
  });
  const pre=document.createElement('pre');pre.id='check';pre.textContent=out.length?out.join('\n'):'OK';document.body.append(pre);});}
'''


def render(slides, notes):
    total = len(slides)
    frames = []
    for n, (s, note) in enumerate(zip(slides, notes), 1):
        part = PARTS.index(s.part)
        trk = ''.join(f'<li class="{"on" if i == part else ("done" if i < part else "")}"'
                      f'{" aria-current=\"step\"" if i == part else ""}>{p}'
                      f'{f"<em>{s.kicker}</em>" if i == part and s.kicker else ""}</li>' for i, p in enumerate(PARTS))
        lede = f'<p class="lede">{md(s.lede)}</p>' if s.lede else '<span></span>'
        take = f'<p class="take"><span class="tl">Key point</span><span>{md(s.take)}</span></p>' if s.take else '<span></span>'
        frames.append(
            f'<div class="frame"><section class="slide {s.cls}" id="s{n}" aria-label="Slide {n}: {html.escape(s.title)}">'
            f'<header><p class="rh">Clinical LLM agents <span>· a systematic review</span></p>'
            f'<ol class="idx" aria-label="Sections">{trk}</ol></header>'
            f'<h2>{md(s.title)}</h2>{lede}<div class="body">{s.body}</div>{take}'
            f'<footer><span class="src">{md(s.source)}</span><span class="pg">{n}<span> / {total}</span></span></footer>'
            f'<div class="notes"><b>Slide {n}.</b> {html.escape(note)}</div></section></div>')
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Clinical Large Language Model Agents · Review presentation</title>'
            f'<style>{font_face()}{CSS}</style></head><body>'
            f'<main class="deck">{"".join(frames)}</main>'
            '<aside class="notes-panel" aria-live="polite"></aside>'
            '<nav class="controls" aria-label="Slide controls"><button id="prev" type="button" aria-label="Previous slide">←</button>'
            '<span class="pos" id="pos"></span><button id="next" type="button" aria-label="Next slide">→</button>'
            '<span class="prog" aria-hidden="true"><i></i></span>'
            '<button id="ov" type="button" aria-pressed="false">Overview (O)</button>'
            '<button id="notes" type="button" aria-pressed="false">Notes (N)</button>'
            '<button id="fs" type="button">Full screen (F)</button></nav>'
            f'<script>{JS}</script></body></html>\n')


def main():
    global ASSETS
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--assets', type=Path, required=True, help='Folder holding svg/ and png/ from build_figures.py')
    ap.add_argument('--out', type=Path, default=OUT)
    args = ap.parse_args()
    ASSETS = bp.ASSETS = args.assets
    reference = bp.build_slides()                 # PowerPoint slide list: order, parts and speaker notes
    slides = build()
    assert len(slides) == len(reference), (len(slides), len(reference))
    for i, (a, b) in enumerate(zip(slides, reference), 1):
        assert a.part == b.part, f'slide {i}: {a.part} != {b.part}'
    args.out.write_text(render(slides, [s.notes for s in reference]), encoding='utf-8')
    print(f'{len(slides)} slides -> {args.out.name} ({args.out.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()
