"""Build the review presentation as a standalone HTML deck and a PowerPoint file with notes.

Both files come from one slide list, so they share the same order, wording and layout.
Every slide belongs to one of eight parts, shown as a progress tracker at the top:
main idea -> gap -> prior work -> our approach -> the field -> measures -> findings -> what next.

Usage:
    python build_figures.py --slide-assets ASSETS/svg --word-assets ASSETS/png
    python build_presentation.py --assets ASSETS
"""

import argparse
import base64
import csv
import html
import re
from collections import Counter
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
ROOT = HERE.parents[2]
OUT = PROJECT / 'Presentation_Agentic_AI_Clinical_Final'

W, H = 1280, 720
EMU = 9525                       # one layout pixel on a 13.333 x 7.5 in slide
INK, MUTED, TEAL, BLUE, RUST = '#163047', '#526b7d', '#007b75', '#3d5a91', '#ad4b23'
LINE, PALE, MINT, WHITE = '#dce6ec', '#f1f6f8', '#e3f1ef', '#ffffff'
SERIF, SANS = 'Georgia', 'Segoe UI'
X0, CW = 64, 1152                # content margin and width
TOP = 132                        # first content line under the title

PARTS = ['Main idea', 'The gap', 'Prior work', 'Our approach', 'The field', 'Measures', 'Findings', 'What next']

ASSETS = None
OVERFLOWS = []


# --------------------------------------------------------------------------- primitives
class Slide:
    def __init__(self, part, title, *, kicker=None, source='', notes='', cover=False):
        self.part, self.title, self.kicker, self.source = part, title, kicker, source
        self.notes, self.cover, self.items = notes, cover, []

    def rect(self, x, y, w, h, fill, stroke=None, radius=0):
        self.items.append(dict(kind='rect', x=x, y=y, w=w, h=h, fill=fill, stroke=stroke, radius=radius))

    def text(self, x, y, w, h, paras, *, size=19, color=INK, font=SANS, bold=False,
             align='left', valign='top', gap=6, lh=1.22):
        if isinstance(paras, str):
            paras = [paras]
        paras = [p if isinstance(p, tuple) else (p, {}) for p in paras]
        item = dict(kind='text', x=x, y=y, w=w, h=h, paras=paras, size=size, color=color, font=font,
                    bold=bold, align=align, valign=valign, gap=gap, lh=lh)
        check_fit(item, self.title)
        self.items.append(item)

    def image(self, x, y, w, h, name, align='center'):
        with Image.open(ASSETS / 'png' / f'{name}.png') as im:
            ratio = im.width / im.height
        iw, ih = (w, w / ratio) if w / h < ratio else (h * ratio, h)
        ix = x + (w - iw) / 2 if align == 'center' else x
        self.items.append(dict(kind='img', x=ix, y=y + (h - ih) / 2, w=iw, h=ih, name=name))
        return ix, y + (h - ih) / 2, iw, ih

    def line(self, x1, y1, x2, y2, color=MUTED, width=1.5, arrow=False, dash=False):
        self.items.append(dict(kind='line', x1=x1, y1=y1, x2=x2, y2=y2, color=color, width=width,
                               arrow=arrow, dash=dash))


def runs(text):
    """Split '**bold**' and '[[accent]]' markup into (text, bold, accent) runs."""
    out = []
    for piece in re.split(r'(\*\*.+?\*\*|\[\[.+?\]\])', text):
        if not piece:
            continue
        if piece.startswith('**'):
            out.append((piece[2:-2], True, False))
        elif piece.startswith('[['):
            out.append((piece[2:-2], True, True))
        else:
            out.append((piece, False, False))
    return out


def plain(text):
    return ''.join(r[0] for r in runs(text))


FONT_FILES = {(SERIF, False): 'georgia.ttf', (SERIF, True): 'georgiab.ttf',
              (SANS, False): 'segoeui.ttf', (SANS, True): 'segoeuib.ttf'}
_fonts = {}


def text_width(text, font, bold, size):
    from PIL import ImageFont
    key = (font, bold, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(str(Path('C:/Windows/Fonts') / FONT_FILES[(font, bold)]), size)
    return _fonts[key].getlength(text)


def check_fit(item, where):
    """Overflow guard: wrap with real font metrics (6% safety margin) and compare with the box."""
    total = 0
    for text, style in item['paras']:
        size = style.get('size', item['size'])
        font, bold = style.get('font', item['font']), style.get('bold', item['bold'])
        limit = item['w'] / 1.06
        lines = 0
        for chunk in plain(text).split('\n'):
            current, count = '', 1
            for word in chunk.split(' '):
                trial = f'{current} {word}' if current else word
                if current and text_width(trial, font, bold, size) > limit:
                    count, current = count + 1, word
                else:
                    current = trial
            lines += count
        total += lines * size * item['lh'] + style.get('before', 0)
    total += item['gap'] * (len(item['paras']) - 1)
    if total > item['h'] + 2:
        OVERFLOWS.append(f'"{where[:50]}": needs ~{total:.0f}px, box {item["h"]:.0f}px: '
                         f'{plain(item["paras"][0][0])[:50]}')


# --------------------------------------------------------------------------- slide chrome
def chrome(s, number, total):
    if s.cover:
        return
    s.rect(0, 0, W, 6, TEAL)
    part = PARTS.index(s.part)
    label = f'{part + 1:02d}  ·  {s.part.upper()}' + (f'  ·  {s.kicker}' if s.kicker else '')
    s.text(X0, 24, 430, 22, label, size=13, color=TEAL, bold=True)
    step = 88
    x = W - 64 - step * len(PARTS)
    for i, name in enumerate(PARTS):
        color = TEAL if i == part else (INK if i < part else '#9fb3bf')
        s.text(x + i * step, 21, step - 6, 19, name, size=12, color=color, bold=i == part)
        s.rect(x + i * step, 42, step - 6, 3 if i == part else 2, color if i <= part else LINE)
    s.text(X0, 58, CW, 52, s.title, size=33, font=SERIF, bold=True, lh=1.15)
    s.line(X0, 676, X0 + CW, 676, LINE, 1)
    if s.source:
        s.text(X0, 683, 1020, 20, s.source, size=12, color=MUTED)
    s.text(W - 64 - 90, 683, 90, 20, f'{number:02d} / {total}', size=12, color=MUTED, align='right')


def takeaway(s, y, text, h=None):
    """Key message, always pinned just above the footer."""
    h = h or 56
    y = 654 - h
    s.rect(X0, y, 5, h, TEAL)
    s.text(X0 + 20, y, CW - 20, h, text, size=21, valign='middle')


def cards(s, y, h, items, *, cols=None, head=22, body=19, accent=TEAL, fill=None, gap=24):
    cols = cols or len(items)
    w = (CW - gap * (cols - 1)) / cols
    for i, (title, text) in enumerate(items):
        x = X0 + (i % cols) * (w + gap)
        yy = y + (i // cols) * (h + gap)
        if fill:
            s.rect(x, yy, w, h, fill)
        s.rect(x, yy, w, 4, accent)
        pad = 14 if fill else 0
        s.text(x + pad, yy + 14, w - 2 * pad, h - 20,
               [(title, dict(size=head, bold=True)), (text, dict(size=body))], gap=6)


def step_flow(s, y, h, items, *, body=19):
    """Numbered steps joined by arrows."""
    gap = 40
    w = (CW - gap * (len(items) - 1)) / len(items)
    for i, (title, text) in enumerate(items):
        x = X0 + i * (w + gap)
        s.rect(x, y, w, h, PALE, radius=6)
        s.rect(x, y, w, 4, TEAL)
        s.text(x + 16, y + 16, w - 32, h - 24,
               [(f'{i + 1}  {title}', dict(size=22, bold=True)), (text, dict(size=body))], gap=8)
        if i:
            s.line(x - gap + 6, y + h / 2, x - 6, y + h / 2, TEAL, 2.5, arrow=True)


def stats(s, y, h, items, *, number=52):
    gap = 24
    w = (CW - gap * (len(items) - 1)) / len(items)
    for i, (big, head, text) in enumerate(items):
        x = X0 + i * (w + gap)
        s.rect(x, y, w, h, PALE, radius=6)
        s.text(x + 20, y + 16, w - 40, number * 1.3, big, size=number, font=SERIF, bold=True, color=TEAL)
        s.text(x + 20, y + 22 + number * 1.3, w - 40, h - 34 - number * 1.3,
               [(head, dict(size=21, bold=True)), (text, dict(size=18))], gap=6)


def table(s, y, columns, rows, *, size=17, head=16, row_h=None, widths=None):
    widths = widths or [CW / len(columns)] * len(columns)
    row_h = row_h or 44
    s.rect(X0, y, CW, 34, PALE)
    x = X0
    for col, wd in zip(columns, widths):
        s.text(x + 10, y + 6, wd - 20, 24, col, size=head, bold=True)
        x += wd
    y += 34
    for r, row in enumerate(rows):
        x = X0
        for c, (cell, wd) in enumerate(zip(row, widths)):
            s.text(x + 10, y + 5, wd - 20, row_h - 8, cell, size=size, bold=c == 0, valign='middle')
            x += wd
        y += row_h
        s.line(X0, y, X0 + CW, y, LINE, 1)
    return y


def panel(s, x, y, w, h, blocks, *, size=19):
    """Right-hand explanation panel: list of (heading, text)."""
    paras = []
    for i, (head, text) in enumerate(blocks):
        if head:
            paras.append((head, dict(size=15, bold=True, color=TEAL, before=10 if i else 0)))
        paras.append((text, dict(size=size)))
    s.text(x, y, w, h, paras, gap=5)


def figure_split(s, name, blocks, *, img_w=700, y=TOP, h=430, size=19, take=None):
    """Chart on the left, reading guide on the right, key message in the bottom bar."""
    s.image(X0, y, img_w, h, name)
    panel(s, X0 + img_w + 40, y + 6, CW - img_w - 40, h - 6, blocks, size=size)
    if take:
        takeaway(s, None, take)


# --------------------------------------------------------------------------- data
def taxonomy_counts():
    rows = list(csv.DictReader(open(ROOT / 'docs/research/Selected_Reports_40.csv', encoding='utf-8-sig')))
    assert len(rows) == 40
    top = {}
    for d in [f'D{i}' for i in range(1, 14)]:
        counts = Counter(r[d] for r in rows)
        assert sum(counts.values()) == 40
        top[d] = counts
    return top


SHORT = {
    'Treatment recommendation': 'Treatment advice', 'Diagnostic reasoning': 'Diagnosis',
    'Diagnostic or management decision': 'Diagnosis or management decision',
    'Mixed technical and clinical-process endpoints': 'Technical + clinical process',
    'Safety or error outcomes measured': 'Safety or errors measured',
    'Same-model baseline or ablation': 'Same-model baseline or ablation',
    'Same system run on several LLMs': 'Same system on several LLMs',
    'Not Reported': 'Not reported',
}


# --------------------------------------------------------------------------- the deck
def build_slides():
    tax = taxonomy_counts()
    S = []

    def new(*a, **k):
        s = Slide(*a, **k)
        S.append(s)
        return s

    # ---- cover
    s = new('Main idea', 'Clinical Large Language Model Agents', cover=True, notes=(
        'Open with the practical question behind the review: what can a published clinical-agent score tell '
        'a clinician who has to act before the workup is complete? The talk follows eight steps: the idea, '
        'the gap, earlier reviews, our approach, the field, how we measured it, the findings and what should '
        'change. We retained 85 reports and classified 40 in detail.'))
    s.rect(0, 0, W, H, '#f0f6f5')
    s.rect(0, 0, W, 8, TEAL)
    s.text(96, 150, 1000, 160, 'Clinical Large Language Model Agents', size=64, font=SERIF, bold=True, lh=1.05)
    s.text(96, 310, 1000, 50, 'A systematic review of evaluation at the point of decision', size=30,
           color='#2b5963')
    s.rect(96, 386, 96, 4, TEAL)
    s.text(96, 420, 1000, 30, 'Ali Omar  ·  Abdallah Mestrah  ·  Hazar Kais  ·  Nada Aljajieh', size=22, bold=True)
    s.text(96, 458, 1000, 60, ['Lebanese University', 'Supervisor Dr. Hussein Hazimeh'], size=19, color=MUTED, gap=2)
    s.line(96, 650, W - 96, 650, LINE, 1)
    s.text(96, 662, 1000, 24, 'PubMed and IEEE Xplore  ·  search cutoff 13 November 2026  ·  85 retained reports  ·  '
           '40 classified in detail', size=14, color=MUTED)

    # ---- roadmap
    s = new('Main idea', 'How this talk is organised', kicker='ROADMAP', notes=(
        'Each slide carries this tracker at the top, so the audience always knows where we are. We move from '
        'the idea to the gap, then to what earlier reviews did, then to what we did. Only after the method and '
        'the categories are clear do we show results, one research question at a time.'))
    steps = [('Main idea', 'What must an evaluation tell a clinician?'),
             ('The gap', 'What does a headline score hide?'),
             ('Prior work', 'What have earlier reviews covered?'),
             ('Our approach', 'What did we ask, search and select?'),
             ('The field', 'Which agents were built, and how do we classify them?'),
             ('Measures', 'How did we measure timing, shared errors and comparisons?'),
             ('Findings', 'What did the reports show for each question?'),
             ('What next', 'What should the next evaluation record?')]
    cw, chh = (CW - 24) / 2, 112
    for i, (name, q) in enumerate(steps):
        x = X0 + (i // 4) * (cw + 24)
        y = TOP + 6 + (i % 4) * (chh + 14)
        s.rect(x, y, cw, chh, PALE, radius=6)
        s.text(x + 18, y, 64, chh, f'{i + 1:02d}', size=34, font=SERIF, bold=True, color=TEAL, valign='middle')
        s.text(x + 96, y + 10, cw - 116, chh - 20, [(name, dict(size=23, bold=True)), (q, dict(size=19))],
               valign='middle', gap=3)

    # ---- 1 main idea
    s = new('Main idea', 'An agent is often asked to act before the workup is complete',
            source='Illustrative sequence after Ji et al. (SpAgents)  ·  Manuscript, Introduction', notes=(
        'A patient reaches primary care with back pain. The clinician can take a history, order tests or refer '
        'before imaging exists. An agent meant to help at that visit faces the same incomplete information. '
        'Define the three terms we use throughout: the decision point, an arm, and the backbone. The main idea '
        'is the takeaway line: a score only means something if we know what the agent knew when it acted and '
        'what outcome was scored.'))
    s.text(X0, TOP, CW, 30, 'A patient reaches primary care with back pain. Imaging is not available yet.',
           size=21, color=MUTED)
    step_flow(s, TOP + 50, 170, [
        ('At presentation', 'History and current observations are all the agent has.'),
        ('Decision point', 'Request a test, defer, refer or recommend an action.'),
        ('Later in care', 'Laboratory tests and MRI establish the reference diagnosis.')])
    cards(s, TOP + 256, 130, [
        ('Decision point', 'The moment a recommendation or action is expected.'),
        ('Arm', 'One configuration tested on a task, e.g. agent or single LLM.'),
        ('Backbone', 'The underlying LLM that an arm runs on.')], head=21, body=19, accent=BLUE)
    takeaway(s, TOP + 380, '**Main idea:** a score is interpretable only if the study states what the agent '
             'knew when it acted and which outcome was scored.', h=64)

    # ---- 2 two questions
    s = new('Main idea', 'Two questions every clinical-agent evaluation should answer',
            source='Manuscript, Introduction  ·  these become RQ1 and RQ2', notes=(
        'These two questions are what a clinician needs before trusting an agent. The first is about timing: '
        'what information was there and was the next action scored. The second is about errors: when the agent '
        'fails, does the alternative catch it? Two accuracy totals cannot answer that. Two context questions '
        'follow and become RQ3 and RQ4.'))
    qw = (CW - 24) / 2
    for i, (tag, q, sub) in enumerate([
            ('Question 1  ·  Timing', 'What did the agent know when it acted, and was its action scored?',
             'The information available at the decision point, and the outcome graded there.'),
            ('Question 2  ·  Shared errors', 'When the agent is wrong, does the alternative get it right?',
             'Which misses both arms share on the same cases, not just two accuracy totals.')]):
        x = X0 + i * (qw + 24)
        s.rect(x, TOP + 6, qw, 350, PALE, radius=6)
        s.rect(x, TOP + 6, qw, 5, TEAL)
        s.text(x + 28, TOP + 30, qw - 56, 22, tag.upper(), size=15, bold=True, color=TEAL)
        s.text(x + 28, TOP + 70, qw - 56, 160, q, size=33, font=SERIF, bold=True, lh=1.18)
        s.text(x + 28, TOP + 250, qw - 56, 90, sub, size=20, color=MUTED)
    takeaway(s, TOP + 340, 'Two context questions follow: did the comparison isolate the agent design, and do '
             'reports give the safety and setup details needed to repeat the study?', h=64)

    # ---- 3 the gap
    s = new('The gap', 'A headline score can hide the answer to both questions',
            source='Ji et al., Table 5  ·  Wu et al., 90 headache vignettes  ·  Moll et al., 469 patient-question pairs',
            notes=(
        'Three published examples show the gap. SpAgents: with history alone, 83 percent of definite answers '
        'were right, but the agent was unsure on 90 percent of cases, so only 8 percent of assigned cases got a '
        'correct answer. Headache: the agent made 57 errors and the alternative 64 on 90 vignettes. From those '
        'totals alone, the shared misses could be anywhere from 31 to 57; the paired table shows 46. Myeloma: '
        'the agent gain shrank from 4.3 to an inconclusive 1.1 points once the comparator had the same skills. '
        'No earlier review counted how often reports give enough to avoid these traps.'))
    stats(s, TOP + 4, 390, [
        ('83% → 8%', 'Timing', 'SpAgents with history only: accuracy among definite answers versus correct '
         'answers across all assigned cases. The agent was unsure on 90% of cases.'),
        ('31 to 57', 'Shared errors', 'Headache red flags: from the error totals alone (57 agent, 64 alternative, '
         '90 cases), shared misses could be anywhere in this range. The paired table shows 46.'),
        ('4.3 → 1.1', 'Comparator access', 'Myeloma: the agent’s lead in percentage points over full context '
         'shrank to an inconclusive 1.1 against skill-matched retrieval.')])
    takeaway(s, TOP + 360, '**The gap:** reports rarely give enough to answer the two questions, and no review '
             'had counted how often they do.', h=60)

    # ---- 4 prior work
    s = new('Prior work', 'What earlier reviews covered, and what they left open',
            source='Artsi; Shool; Gorenshtein; Mugambiwa & Ndlovu; Prakash; El Arab; Ren; Chow & Li; Amoei  ·  '
                   'Manuscript, Table I', notes=(
        'Earlier reviews looked at workflows, agent versus LLM comparisons, multi-agent RAG and deployment '
        'readiness. Methods papers proposed interactive benchmarks and pairwise failure measurement. The ideas '
        'exist, but none applied timing and shared-error checks to a defined clinical-agent corpus. The right '
        'column is what we add, and it previews our method.'))
    y = table(s, TOP + 2, ['Review', 'What it examined', 'What we add'], [
        ('Artsi et al.', 'LLMs in real clinical workflows', 'Stage of use: practice versus retrospective, case and silent tests'),
        ('Shool et al.', 'Clinical LLM evaluations across system types', 'Which outcomes are measured at each stage'),
        ('Gorenshtein et al.', 'Agent versus LLM comparisons', 'What changed between arms: fixed model or model swap'),
        ('Mugambiwa, Ndlovu', 'Multi-agent RAG for decision support', 'Single tool-using and neuro-symbolic agents too'),
        ('Prakash et al.', 'Deployment readiness and governance', 'Counts of hosts, settings and measured safety'),
        ('El Arab; Ren et al.', 'Agency attribution; fixed vs interactive tests', '[[Point of decision:]] input timing and the outcome graded'),
        ('Chow, Li; Amoei et al.', 'Pairwise failures; clinician–model overlap', '[[Recoverable paired evidence]] across clinical-agent reports'),
    ], row_h=56, widths=[230, 400, 522])
    takeaway(s, y + 18, 'The building blocks existed separately. We apply both checks to one clinical-agent corpus.', h=40)

    # ---- 5 RQs
    s = new('Our approach', 'Four research questions, each answered by its own instrument',
            source='Manuscript, Section II-A', notes=(
        'RQ1 and RQ2 are the two questions from the opening, and each gets a corpus-wide audit of all 85 '
        'retained reports. RQ3 and RQ4 give context: they use the 13-dimension taxonomy of the 40 selected '
        'reports, plus a reanalysis of published benchmarks. That is our contribution: a report-level audit of '
        'two properties, located in a map of the field.'))
    rq = [('RQ1', 'Point of decision', 'What can evaluations establish, given the information available when the agent acted?',
           'Decision-time audit  ·  85 reports'),
          ('RQ2', 'Shared errors', 'How often can readers recover shared errors and cases only one arm got right?',
           'Shared-error audit  ·  85 reports'),
          ('RQ3', 'Comparison design', 'How do task, model controls and comparator access change the reading of a result?',
           'Taxonomy (40) + benchmark reanalysis'),
          ('RQ4', 'Safety and repetition', 'What safety, hosting and configuration evidence do reports give?',
           'Taxonomy D6, D9, D12–D13  ·  40 reports')]
    w4 = (CW - 3 * 20) / 4
    for i, (code, name, q, inst) in enumerate(rq):
        x = X0 + i * (w4 + 20)
        s.rect(x, TOP + 4, w4, 400, PALE, radius=6)
        s.rect(x, TOP + 4, w4, 5, TEAL if i < 2 else BLUE)
        s.text(x + 18, TOP + 24, w4 - 36, 46, code, size=36, font=SERIF, bold=True, color=TEAL if i < 2 else BLUE)
        s.text(x + 18, TOP + 80, w4 - 36, 30, name, size=22, bold=True)
        s.text(x + 18, TOP + 120, w4 - 36, 190, q, size=19)
        s.rect(x + 18, TOP + 324, w4 - 36, 64, WHITE, radius=4)
        s.text(x + 28, TOP + 324, w4 - 56, 64, inst, size=16, bold=True, color=INK, valign='middle')
    takeaway(s, TOP + 392, '**Contribution:** a report-level audit of two properties (RQ1, RQ2), set in a '
             'taxonomy of the field (RQ3, RQ4).', h=56)

    # ---- 6 PRISMA
    s = new('Our approach', 'From 542 records to 85 retained and 40 classified in detail',
            source='PubMed and IEEE Xplore, 2023–2026  ·  search cutoff 13 November 2026  ·  PRISMA 2020  ·  Prisma.pdf',
            notes=(
        'Trace the flow from left to right. 542 records, 133 full texts assessed, 85 retained. Of the 48 '
        'assessment exclusions, 20 had a criterion-based reason and 28 were unresolved at administrative '
        'closure. The 85 feed both audits. Forty went into the detailed comparison: 31 from an earlier set of '
        '38 and nine chosen for fuller method descriptions, so the 40 may overstate reporting quality. We also '
        'removed the prospective-design requirement after screening began; that is disclosed in the paper.'))
    main = [('542', 'Records identified', 'PubMed 339\nIEEE Xplore 203'), ('539', 'Screened by title', ''),
            ('262', 'Screened by abstract', ''), ('237', 'Sought for retrieval', ''),
            ('133', 'Assessed in full', ''), ('85', 'Retained', 'Both audits'), ('40', 'Detailed comparison', 'Taxonomy and benchmarks')]
    side = ['3 duplicates', '277 excluded at title', '25 excluded at abstract', '104 not retrieved',
            '48 excluded: 20 by criterion, 28 unresolved', '45 used in audits only']
    gap = 22
    bw = (CW - gap * 6) / 7
    by, bh = TOP + 6, 134
    for i, (n, label, sub) in enumerate(main):
        x = X0 + i * (bw + gap)
        final = i >= 5
        s.rect(x, by, bw, bh, TEAL if final else PALE, radius=6)
        col = WHITE if final else INK
        paras = [(n, dict(size=32, font=SERIF, bold=True, color=col)), (label, dict(size=15, bold=True, color=col))]
        if sub:
            paras.append((sub, dict(size=13, color=col)))
        s.text(x + 8, by + 8, bw - 16, bh - 12, paras, align='center', gap=2, lh=1.15)
        if i:
            s.line(x - gap + 2, by + bh / 2, x - 3, by + bh / 2, TEAL, 2, arrow=True)
        if i < 6:
            cx = x + bw + gap / 2
            ex, ew, ey = cx - bw / 2, bw, by + bh + 40
            eh = 80
            s.line(cx, by + bh / 2, cx, ey, '#9fb3bf', 1.2, dash=True)
            s.rect(ex, ey, ew, eh, WHITE, stroke='#b4c9d3', radius=4)
            s.text(ex + 6, ey + 4, ew - 12, eh - 8, side[i], size=14, align='center', valign='middle', lh=1.15)
    py = by + bh + 150
    pw = (CW - 24) / 2
    for i, (head, body) in enumerate([
            ('85 retained reports  →  both audits', 'Decision-time audit (RQ1) and shared-error audit (RQ2) '
             'cover every retained report.'),
            ('40 selected reports  →  taxonomy and benchmarks', '31 came from an earlier set of 38; nine were '
             'added for fuller descriptions of data, tools, oversight and safety (RQ3, RQ4).')]):
        x = X0 + i * (pw + 24)
        s.rect(x, py, pw, 128, MINT, radius=6)
        s.text(x + 20, py + 12, pw - 40, 108, [(head, dict(size=20, bold=True)), (body, dict(size=18))], gap=6)
    takeaway(s, py + 132, 'Selection favoured fuller reporting, so the 40 may overstate reporting completeness.', h=40)

    # ---- 7 field: tasks + trend
    s = new('The field', 'What the 40 agents were built to do, and when they appeared',
            source='Selected-report registry, D1  ·  publication-date audit, search cutoff 13 November 2026', notes=(
        'Before the categories, show the field itself. Left: one primary clinical topic per report. Diagnosis '
        'and treatment recommendation lead with nine each. The five topics with at least four reports were '
        'benchmarked. Right: 33 of the 40 appeared in 2026, by month and topic. November is only observed to '
        'the 13th, and December lies beyond the search.'))
    hw = (CW - 40) / 2
    s.image(X0, TOP - 4, hw, 450, 'clinical-tasks')
    s.image(X0 + hw + 40, TOP - 4, hw, 450, 'publication-trend')
    takeaway(s, TOP + 420, 'Diagnosis and treatment advice lead with nine reports each; 33 of the 40 appeared '
             'in 2026. Five topics had enough reports to benchmark.', h=60)

    # ---- 8 taxonomy overview
    def top_of(d, k=1):
        items = sorted(tax[d].items(), key=lambda kv: (-kv[1], kv[0]))[:k]
        return ', '.join(f'{SHORT.get(a, a)} {b}' for a, b in items)

    groups = [
        ('Clinical task', TEAL, [('D1', 'Purpose', top_of('D1', 2)), ('D2', 'Input', top_of('D2')), ('D3', 'Output', top_of('D3'))]),
        ('System and use', BLUE, [('D4', 'Model and knowledge', top_of('D4')), ('D5', 'Agent design', top_of('D5')),
                                  ('D6', 'Setting', top_of('D6'))]),
        ('Evaluation', '#80568d', [('D7', 'Study data', top_of('D7')), ('D8', 'Outcomes', top_of('D8')),
                                   ('D9', 'Safety and oversight', top_of('D9'))]),
        ('Comparability', INK, [('D10', 'Workflow attribution', top_of('D10')), ('D11', 'Backbone comparison', top_of('D11')),
                                ('D12', 'Hosting', top_of('D12')), ('D13', 'Model settings', top_of('D13'))]),
    ]
    s = new('The field', 'We classified every report on 13 dimensions in four groups',
            source='Selected-report registry, 40 reports  ·  most common category and its count shown under each dimension',
            notes=(
        'This is the map we use for the rest of the talk. Clinical task: what the agent is for, what it reads '
        'and what it produces. System and use: the model, the agent design and where it was tested. Evaluation: '
        'the data, the outcome measured and whether safety was measured. Comparability: whether the comparison '
        'isolates the agent design, whether other LLMs were tried, and whether the host and settings were '
        'reported. Under each dimension is its most common category.'))
    gw = (CW - 3 * 18) / 4
    for i, (name, color, dims) in enumerate(groups):
        x = X0 + i * (gw + 18)
        s.rect(x, TOP, gw, 40, color, radius=4)
        s.text(x + 14, TOP, gw - 28, 40, name, size=19, bold=True, color=WHITE, valign='middle')
        y = TOP + 52
        for code, label, top in dims:
            s.text(x + 4, y, gw - 8, 120 if len(dims) == 3 else 94,
                   [(f'{code}  {label}', dict(size=18, bold=True)), (top, dict(size=16, color=MUTED))], gap=3)
            y += 130 if len(dims) == 3 else 100
    takeaway(s, TOP + 400, 'Each report received one primary category per dimension, backed by a quoted passage '
             'or page.', h=50)

    # ---- 9 taxonomy D1-D6
    s = new('The field', 'Clinical context and system design (D1–D6)',
            source='Selected-report registry, 40 reports  ·  counts sum to 40 within each dimension', notes=(
        'Read each column top to bottom. The clinical task is mostly diagnosis or treatment advice from '
        'clinical text, producing a decision. Most systems are LLM workflows; role-staged teams and single '
        'tool-using agents are the two common designs. Only 10 of 40 were tested in clinical practice.'))
    s.image(X0, TOP - 6, CW, 470, 'taxonomy-clinical')
    takeaway(s, TOP + 478, 'Role-staged teams (13) and single tool-using agents (12) dominate; 10 of 40 were '
             'tested in clinical practice.', h=50)

    # ---- 10 taxonomy D7-D13
    s = new('The field', 'Evaluation, safety and model reporting (D7–D13)',
            source='Selected-report registry, 40 reports  ·  “Not reported” means the extraction found no qualifying detail',
            notes=(
        'Most reports used real clinical data. Half measured a safety or error outcome; ten only described '
        'safeguards and ten reported nothing. 23 had a same-model baseline. 14 never named where the model ran '
        'and 13 gave neither the reason for the model choice nor its settings.'))
    s.image(X0, TOP, CW, 455, 'taxonomy-evidence')
    takeaway(s, TOP + 462, 'Half measured safety or errors. 14 named no host and 13 gave neither model rationale '
             'nor settings.', h=50)

    # ---- 11 measures: coding
    s = new('Measures', 'How each report was extracted, coded and counted',
            source='Manuscript, Sections II-C and II-D  ·  SWiM reporting guideline', notes=(
        'Four steps, applied to every report. Extraction keeps the original unit, denominator and page. Coding '
        'gives one primary category per dimension, or NR when the paper does not establish it. D1 to D9 came '
        'from the primary studies and background reviews; D10 to D13 from a term search of 27 background '
        'reviews. We count reports, not patients, because shared cohorts are not yet linked.'))
    step_flow(s, TOP + 6, 330, [
        ('Extract', 'Objective, methods, dataset, setting and results, with the original unit, denominator and page.'),
        ('Code', 'One primary category per dimension with a supporting passage. NR if the paper does not say.'),
        ('Derive', 'D1–D9 from the primary studies and reviews; D10–D13 from a term search of 27 reviews.'),
        ('Count', 'The unit is a report. Results stay in original units, grouped by clinical topic.')], body=21)
    takeaway(s, TOP + 310, 'Single-reviewer extraction; independent re-coding and risk-of-bias appraisal are '
             'still pending.', h=50)

    # ---- 12 measures: decision time
    s = new('Measures', 'Measuring decision time: four nested checks per report', kicker='RQ1',
            source='Decision-time audit of 85 reports  ·  Manuscript, Section II-E', notes=(
        'Each check sits inside the previous one. First, the evaluation must score a case-specific diagnosis, '
        'risk, action or care plan. Then we ask whether it stated a timing rule, whether patient information '
        'arrived in stages or had to be requested, and finally whether the action itself was scored in that '
        'same evaluation. Real encounters are kept apart from simulated ones. A later diagnosis can be a valid '
        'reference, so input timing and the reference are coded separately.'))
    checks = [('Eligible decision evaluation', 'Scores a case-specific diagnosis, risk estimate, clinical action or care plan.'),
              ('Explicit timing rule', 'Documents a cutoff or a plan for releasing patient information.'),
              ('Staged or interactive inputs', 'Staged: released in set steps. Interactive: the agent must ask, with a simulated or real patient.'),
              ('Action scored', 'The same evaluation grades the next clinical action, not only the final diagnosis.')]
    for i, (head, body) in enumerate(checks):
        inset = i * 40
        y = TOP + 6 + i * 114
        s.rect(X0 + inset, y, 760 - inset, 102, [PALE, '#e6f0f2', MINT, TEAL][i], radius=6)
        col = WHITE if i == 3 else INK
        s.text(X0 + inset + 18, y + 12, 740 - inset - 36, 84,
               [(f'{i + 1}  {head}', dict(size=21, bold=True, color=col)), (body, dict(size=17, color=col))], gap=4)
    panel(s, X0 + 800, TOP + 10, CW - 800, 440, [
        ('A later reference is allowed', 'A test result after the decision can still grade it. We code what the '
         'agent received separately from what the reference grades.'),
        ('Counting', 'A report counts once per check if any evaluation in it qualifies. Unresolved cases stay '
         'visible.')], size=19)

    # ---- 13 measures: shared errors
    s = new('Measures', 'Measuring shared errors: the four paired outcomes', kicker='RQ2',
            source='Shared-error audit of 85 reports  ·  one selected contrast per report  ·  Manuscript, Section II-F',
            notes=(
        'Put the agent and the alternative on the same cases. Every case lands in one of four cells. The '
        'highlighted cell is the one a second opinion needs: the agent was wrong and the alternative was right. '
        'If a paper gives the four counts, the result is exact. If it gives only the two error totals, the shared '
        'errors are bounded: at least the sum of the errors minus the number of cases, and at most the smaller '
        'error total. Walk through the headache example: 31 to 57, with 46 actually observed.'))
    gx, gy, cell = X0 + 150, TOP + 50, 170
    s.text(gx, TOP + 4, 2 * cell, 22, 'Alternative', size=15, bold=True, align='center', color=MUTED)
    for j, lab in enumerate(['right', 'wrong']):
        s.text(gx + j * cell, TOP + 24, cell, 22, lab, size=14, align='center', color=MUTED)
    s.text(X0, gy + cell - 12, 70, 24, 'Agent', size=15, bold=True, color=MUTED)
    cells = [('Both right', PALE, INK), ('Agent only', PALE, INK),
             ('Alternative only', TEAL, WHITE), ('Both wrong', '#e6edf1', INK)]
    for k, (lab, fill, col) in enumerate(cells):
        r, c = divmod(k, 2)
        s.rect(gx + c * cell + 2, gy + r * cell + 2, cell - 4, cell - 4, fill, radius=4)
        s.text(gx + c * cell + 10, gy + r * cell + 2, cell - 20, cell - 4, lab, size=19, bold=True, color=col,
               align='center', valign='middle')
    for r, lab in enumerate(['right', 'wrong']):
        s.text(X0 + 76, gy + r * cell, 70, cell, lab, size=14, color=MUTED, valign='middle')
    s.text(gx - 20, gy + 2 * cell + 10, 2 * cell + 40, 50, 'The teal cell: agent errors the alternative got right.',
           size=15, color=TEAL, bold=True, align='center')
    panel(s, X0 + 560, TOP + 4, CW - 560, 320, [
        ('Exact', 'The four counts are given or can be derived.'),
        ('Range', 'Only the two error totals: max(0, e₁ + e₂ − N)  ≤  shared  ≤  min(e₁, e₂). Tightened '
         'when strata or paired statistics allow.'),
        ('Not recoverable', 'Direction only, or no aligned yes/no outcome.')], size=19)
    s.rect(X0 + 560, TOP + 340, CW - 560, 120, MINT, radius=6)
    s.text(X0 + 580, TOP + 352, CW - 600, 100,
           [('Worked example  ·  headache red flags, 90 vignettes', dict(size=16, bold=True, color=TEAL)),
            ('57 agent errors and 64 alternative errors give 31 to 57 shared errors. The paired table shows 46.',
             dict(size=19))], gap=4)

    # ---- 14 measures: comparison
    s = new('Measures', 'Measuring a fair comparison: what must be held fixed', kicker='RQ3 · RQ4',
            source='Manuscript, Section II-D  ·  SWiM: synthesis without meta-analysis', notes=(
        'Use the tree from the top. A workflow comparison is only about the workflow if both arms saw the same '
        'cases, used the same endpoint and kept the backbone and the sources fixed. If the backbone or the '
        'sources change, it compares whole systems. Results stay in their own units and are grouped by topic; '
        'we do not rank across papers. For RQ4 we read the setting against safety and the hosting and settings '
        'fields.'))
    figure_split(s, 'comparison-tree', [
        ('Unit of comparison', 'Two arms on the same cases, with the same endpoint and scoring.'),
        ('Whole-system comparison', 'If the backbone or the sources change, the result compares whole systems, '
         'not the workflow alone.'),
        ('Synthesis', 'Grouped by clinical topic and kept in original units (SWiM). No cross-paper ranking.'),
        ('RQ4', 'Setting (D6) is read against safety (D9); hosting and settings come from D12–D13.')],
        img_w=640, size=18, take='A gain is credited to the workflow only when cases, endpoint, backbone and sources '
        'are all held fixed.')

    # ---- findings RQ1
    s = new('Findings', 'Only five reports scored an action while information changed', kicker='RQ1',
            source='85-report decision-time audit  ·  21 outside scope, 3 unresolved', notes=(
        'Walk down the funnel: 85 retained, 61 with an eligible decision evaluation, 14 with staged or '
        'interactive inputs, and 5 that also scored an action. Separately, 19 of the 61 stated an explicit '
        'timing rule. Counting the three unresolved reports as eligible gives 14 to 17 of 64.'))
    s.image(X0 + 40, TOP, CW - 80, 420, 'decision-audit-flow')
    takeaway(s, TOP + 370, '19 of 61 eligible reports stated a timing rule; 14 used staged or interactive '
             'inputs; **5 scored the action.**', h=56)

    s = new('Findings', 'Where the five action scores came from', kicker='RQ1',
            source='Decision-time evidence ledger  ·  P16 pre-procedure calls  ·  P41 vestibular history-taking', notes=(
        'Read the bars by design. None of the three staged reports scored an action. Four of nine simulated '
        'interactions did. Only two used real patients, and one of those scored an action. A patient actor '
        'or simulator is not a clinical encounter.'))
    figure_split(s, 'decision-action-matrix', [
        ('Staged inputs', '3 reports, none scored an action.'),
        ('Simulated interaction', '9 reports, 4 scored an action.'),
        ('Real interaction', '2 reports, 1 scored an action: pre-procedure calls and vestibular history-taking.')],
        img_w=640, take='Four of the five action scores come from simulation; only one comes from real patients.')

    s = new('Findings', 'Example: a high diagnosis score can cover few assigned cases', kicker='RQ1',
            source='Ji et al., SpAgents, Table 5  ·  doi:10.1038/s41746-026-02372-4', notes=(
        'Both lines describe the same arm. The upper line is accuracy among definite answers. The lower line '
        'counts correct definite answers across every assigned case. With history alone the agent was unsure '
        'on 90 percent of cases, so only 8 percent got a correct answer. After MRI the two lines meet at about 85 '
        'percent. Whether deferring early was the right call needs its own outcome.'))
    s.image(X0, TOP, CW, 440, 'decision-denominators')
    takeaway(s, TOP + 400, 'With history alone: **83.33%** of definite answers right, but only **8.26%** of all '
             'assigned cases. After MRI: 85.32%.', h=56)

    s = new('Findings', 'Example: the full workup changed how often it answered', kicker='RQ1',
            source='Decision-time audit by corpus group  ·  Ji et al., Table 5', notes=(
        'Panel A splits the audit into the 40 selected and the 45 other retained reports: the pattern is the '
        'same in both. Panel B shows SpAgents by stage: the unsure share collapses once HLA-B27 and MRI arrive. '
        'The study scored diagnostic yield; it did not grade whether asking for a test or deferring was '
        'appropriate.'))
    s.image(X0, TOP, CW, 445, 'decision-time')
    takeaway(s, TOP + 420, 'The study scored the diagnosis, not whether asking for a test or deferring was '
             'appropriate.', h=50)

    s = new('Findings', 'Example: a later reference can judge an earlier decision', kicker='RQ1',
            source='Zoller et al., HemaGuide, Fig. 6  ·  doi:10.1038/s41591-026-04494-4', notes=(
        'HemaGuide is the positive example. The agent recorded its recommendation the day before the tumour '
        'board, and the board decided while blinded to it. That design shows what was known before the decision '
        'and uses a contemporaneous reference. It supports agreement with the board; effects on treatment or '
        'outcomes need separate evidence.'))
    step_flow(s, TOP + 6, 180, [
        ('Day before', 'HemaGuide receives the case material and records a recommendation.'),
        ('Tumour board', 'The board decides while blinded to the agent’s output.'),
        ('Evaluation', 'The earlier recommendation is compared with the board decision.')])
    stats(s, TOP + 206, 180, [
        ('53 / 64', 'Agreement with the board (82.8%)', 'Eligible cases from 92 consecutive cases.'),
        ('Blinded', 'Timing is documented', 'The reference was decided without seeing the agent output.')], number=40)
    takeaway(s, TOP + 400, 'This measures agreement with the board. Effects on care or outcomes need separate '
             'evidence.', h=50)

    # ---- findings RQ2
    s = new('Findings', 'Only 10 of 79 comparisons give an exact paired result', kicker='RQ2',
            source='85-report shared-error audit  ·  one selected contrast per report', notes=(
        'Of the 85, 79 had a comparison on shared inputs. Ten were exact: nine linked joint counts plus one '
        'with a zero-error margin. Twenty-four supported a range: seven tighter than the simple margins and '
        'seventeen margin-only. The rest gave direction only or no aligned yes/no result. Selected and other '
        'retained reports look alike.'))
    s.image(X0, TOP, CW, 420, 'shared-error-coverage')
    takeaway(s, TOP + 384, 'Of 79 shared-input comparisons, **10 were exact** and **24 gave a range**. 45 could '
             'not identify shared errors.', h=56)

    s = new('Findings', 'Example: paired tables show what the averages hide', kicker='RQ2',
            source='Wu et al., headache benchmark  ·  Huang et al., released ADAM run 01', notes=(
        'Rows are agent correctness, columns are the alternative. The highlighted cell counts agent errors the '
        'alternative got right. Headache: 11 of the agent’s 57 misses, with 46 missed by both. ADAM: XGBoost got '
        'all eight ADAM misses right. A checking policy still needs a rule for disagreements.'))
    figure_split(s, 'shared-error-matrices', [
        ('Headache red flags', 'The alternative got 11 of the agent’s 57 misses right; 46 were missed by both.'),
        ('ADAM', 'XGBoost got all 8 ADAM misses right; ADAM got the one XGBoost miss right.')],
        img_w=640, take='Complementary errors help only if a rule decides which answer wins when the two disagree.')

    s = new('Findings', 'Example: separate totals can still bound the overlap', kicker='RQ2',
            source='Delirium, headache, evidence responses, simulated diagnosis, ADAM  ·  different endpoints and cohorts',
            notes=(
        'Each line is one study, in its own units. A point is an exact count; a bar is the range left by the '
        'published totals. For delirium, CatBoost may have handled anywhere from 0 to 20 of the agent’s 334 '
        'errors. Do not rank these against each other.'))
    figure_split(s, 'shared-error-ranges', [
        ('How to read', 'A point is an exact count. A bar is the range left by published totals.'),
        ('Delirium risk', 'CatBoost got between 0 and 20 of the agent’s 334 errors right.')],
        img_w=640, take='Each study keeps its own denominator, so these results cannot be ranked across tasks.')

    # ---- findings RQ3
    s = new('Findings', 'A stronger comparator narrowed the myeloma gain', kicker='RQ3',
            source='Moll et al., 469 adjudicated patient-question pairs  ·  doi:10.1038/s41698-026-01733-2', notes=(
        'Same model, same questions. The arms differ in access to the skill library and in retrieval. Against '
        'full context the agent leads by 4.3 points; against skill-matched retrieval only by 1.1, which is '
        'inconclusive. Which comparator you choose changes the answer.'))
    figure_split(s, 'myeloma-comparison', [
        ('Same model, same questions', 'Arms differ only in access to skills and in how context is retrieved.'),
        ('Result', '+4.3 points over full context, but an inconclusive +1.1 over skill-matched retrieval.')],
        img_w=640, take='Match what the comparator can access before crediting a gain to the agent.')

    s = new('Findings', 'The headache workflow gain depended on the prompt', kicker='RQ3',
            source='Wu et al., 90 vignettes, Table 3  ·  doi:10.1093/jamia/ocag111', notes=(
        'Each bar compares the multi-agent workflow with a single LLM on the same cases and backbone. With the '
        'guideline prompt all five backbones gained. With the question-only prompt four lost. Qwen-8B went from '
        'a 0.181 loss to a 0.074 gain. The workflow includes the specialist prompts.'))
    figure_split(s, 'headache-bars', [
        ('Within one backbone', 'Each bar: multi-agent workflow minus single LLM, macro-F1.'),
        ('Guideline prompt', 'All five backbones gained.'),
        ('Question-only prompt', 'Four of five lost F1. Qwen-8B: −0.181 became +0.074.')],
        img_w=640, take='The same workflow helped or hurt depending on the prompt, so the prompt is part of the comparison.')

    s = new('Findings', 'Accuracy and missing outputs tell different stories', kicker='RQ3',
            source='Preoperative frailty, 204 matched patients, Table 1  ·  doi:10.1038/s44484-026-00012-8', notes=(
        'Panel A is the authors’ imputed accuracy; panel B counts outputs that never came back. With Llama 3.1 '
        '8B the agent mostly fixed missing scores: 41 down to one. Mistral returned all scores in both arms and '
        'gained 25 points. Qwen2.5 72B was the one case where the agent was lower, by two points, not '
        'significant.'))
    s.image(X0, TOP, CW, 420, 'frailty-pairs')
    takeaway(s, TOP + 384, 'Llama 3.1 8B: missing scores fell from 41 to 1. Mistral returned every score and '
             'gained 25 points. Qwen2.5 72B fell 2 points.', h=56)

    s = new('Findings', 'The most accurate MedQA configuration took twice as long', kicker='RQ3',
            source='Liu et al., Table 1 and released runs, 214 scenarios  ·  doi:10.1038/s41746-026-02443-6', notes=(
        'Linked by scenario: the tool-enabled OpenManus MedAssist configuration got 129 right against 110 for '
        'Llama-4, gaining 43 and losing 24. The authors found no significant overall gain. Mean time rose from '
        '32 to 69 seconds and tokens from about 15 thousand to 169 thousand.'))
    s.image(X0 + 60, TOP, CW - 120, 430, 'medqa-resources')
    takeaway(s, TOP + 400, 'Tool-enabled MedAssist: 60.3% in 68.9 s versus Llama-4 at 51.4% in 32.2 s. '
             'Paired: 43 gained, 24 lost.', h=56)

    s = new('Findings', 'Few reports separate the workflow effect from the model', kicker='RQ3',
            source='Selected-report taxonomy, D10 against D11', notes=(
        'To credit the workflow, keep the model fixed; to know whether it transfers, repeat it on other models. '
        '23 reports had a same-model baseline or ablation, and 15 of those also swapped the backbone. 17 had no '
        'qualifying fixed-model comparison.'))
    figure_split(s, 'comparator-coverage-tree', [
        ('Fixed-model comparison', '23 of 40 had a same-model baseline or ablation.'),
        ('Both checks', '15 of those also ran the workflow on another backbone.')],
        img_w=640, take='17 of 40 had no qualifying fixed-model comparison, so their gains cannot be credited to the workflow.')

    # ---- findings RQ4
    s = new('Findings', 'The setting decides which safety outcomes can be observed', kicker='RQ4',
            source='Selected-report taxonomy, D6 and D9, 40 reports', notes=(
        'Retrospective tests can only detect disagreement. Silent prospective tests run alongside care '
        'without showing the output. Only practice can observe whether a clinician detected or corrected an '
        'error. Five of the ten practice reports measured safety or errors, two only described safeguards and '
        'three reported neither.'))
    s.image(X0, TOP, CW, 410, 'clinical-safety-tree')
    takeaway(s, TOP + 370, 'Of 10 clinical-practice reports, **5 measured safety or errors**, 2 described '
             'safeguards only and 3 reported neither.', h=56)

    s = new('Findings', 'Details needed to repeat a study were often missing', kicker='RQ4',
            source='Selected-report taxonomy, D7, D12 and D13, 40 reports', notes=(
        'To repeat a study, another team needs the host, the model and its settings, and access to data. 26 '
        'named a host: 12 local, 11 cloud API, two mixed and one web chat. Only 12 gave both the reason for the '
        'model choice and its settings; six gave none of the three fields. 24 used restricted institutional data.'))
    stats(s, TOP + 4, 330, [
        ('26 / 40', 'Named a host', '12 local, 11 cloud API, 2 mixed, 1 web chat.'),
        ('12 / 40', 'Gave model rationale and settings', 'Six reports gave none of host, rationale or settings.'),
        ('24 / 40', 'Used restricted institutional data', 'Replication outside the original site depends on access.')])
    takeaway(s, TOP + 330, 'Reporting the host, versions, prompts and settings is cheap, and missing in over a '
             'third of reports.', h=50)

    # ---- what next
    s = new('What next', 'Each finding points to a change in study design',
            source='Manuscript, Table IV  ·  counts refer to reports', notes=(
        'This brings the talk back to the gap. Each row is a finding and a concrete change. The first two rows '
        'come from the audits of all 85; the rest from the 40-report taxonomy.'))
    y = table(s, TOP + 2, ['Gap', 'What we found', 'What would address it'], [
        ('Point of decision', '[[5/61]] scored an action with changing information', 'State the information available; score the next action and the diagnosis separately'),
        ('Shared errors', '[[10/79]] exact; 24 ranges', 'Give the four paired counts and how failures and deferrals were handled'),
        ('Workflow effects', '[[17/40]] lacked a fixed-model comparison', 'Hold the backbone, cases and scoring fixed; vary one component'),
        ('Transfer between models', '[[16/40]] ran one workflow on several LLMs', 'Repeat each variant on each model and report paired differences'),
        ('Safety in practice', '[[5/10]] practice reports measured safety', 'Count and grade errors; record detection, correction and escalation'),
        ('Deployment', '[[14/40]] named no host', 'Report host, model and tool versions, prompts, settings and timeouts'),
    ], row_h=70, widths=[230, 380, 542])

    s = new('What next', 'A proposed decision-time evaluation',
            source='Proposed future work  ·  Manuscript, Discussion  ·  not yet tested prospectively', notes=(
        'The proposal follows the two questions. Before: freeze the time point, the cases, the inputs and what '
        'each arm may use. During: score the next action, including asking for information or deferring, and '
        'record failures and time. After: link outcomes case by case and publish the four paired counts. A later '
        'prospective study can then test oversight and safety in practice.'))
    step_flow(s, TOP + 6, 330, [
        ('Before the decision', 'Freeze the time point, cases, patient inputs and the tools and sources each arm may use.'),
        ('At the decision', 'Score the next action, including a request for information or a decision to defer.'),
        ('After scoring', 'Report every assignment and the four paired counts, with failures, time and settings.')], body=22)
    takeaway(s, TOP + 280, 'This answers both questions: what the agent knew when it acted, and which errors the '
             'alternative would have caught.', h=60)

    s = new('What next', 'Limitations of this review',
            source='Manuscript, Discussion: strengths and limitations', notes=(
        'Be open about these; reviewers will ask. Two databases and English only. 104 reports could not be '
        'retrieved and 28 were unresolved at closure. The eligibility rule changed after screening began, and '
        'the 40 were chosen for fuller reporting. One reviewer extracted; independent re-coding and risk-of-bias '
        'assessment are pending. Counts are per report, not per patient.'))
    cards(s, TOP + 6, 210, [
        ('Search', 'Two databases, English only. 104 reports not retrieved; 28 unresolved at closure.'),
        ('Selection', 'Eligibility changed after screening began; the 40 favour fuller reporting.'),
        ('Extraction', 'Single reviewer. Independent re-coding and risk-of-bias appraisal are pending.'),
        ('Synthesis', 'Post hoc, report-level counts; shared cohorts are not linked across reports.')],
        cols=2, fill=PALE, head=23, body=21)

    s = new('What next', 'A score needs its decision point and its paired denominator',
            source='85 retained reports  ·  40 in the detailed taxonomy  ·  post hoc report-level audits', notes=(
        'Return to the two questions from the start and give their answers. Timing: only five of the 14 staged '
        'or interactive evaluations scored the action. Shared errors: 10 exact and 24 ranges out of 79. Then the '
        'one-line message.'))
    qw = (CW - 24) / 2
    for i, (tag, big, text) in enumerate([
            ('Question 1  ·  Timing', '5 of 14', 'staged or interactive evaluations scored the clinical action '
             'while information changed.'),
            ('Question 2  ·  Shared errors', '10 of 79', 'shared-input comparisons gave exact paired outcomes; '
             '24 more gave a range.')]):
        x = X0 + i * (qw + 24)
        s.rect(x, TOP + 6, qw, 330, PALE, radius=6)
        s.rect(x, TOP + 6, qw, 5, TEAL)
        s.text(x + 28, TOP + 30, qw - 56, 22, tag.upper(), size=15, bold=True, color=TEAL)
        s.text(x + 28, TOP + 70, qw - 56, 90, big, size=66, font=SERIF, bold=True, color=TEAL)
        s.text(x + 28, TOP + 180, qw - 56, 140, text, size=23)
    takeaway(s, TOP + 270, 'Studies should record what the agent knew at each decision, score the action as well '
             'as the diagnosis, and report paired outcomes for every case.', h=64)

    s = new('What next', 'Which evaluation would change a clinical decision?', kicker='QUESTIONS',
            source='Paper, source summaries and report-level evidence ledgers are available', notes=(
        'Be ready to explain why the unit is the report, how one contrast was chosen per report, and why one '
        'of the 10 exact results came from a zero-error margin. Prior methods already measure shared errors; our '
        'novelty is applying recoverability and decision-time checks systematically to a defined corpus.'))
    cards(s, TOP + 20, 240, [
        ('Timing', 'What would we accept as evidence that a next action was appropriate?'),
        ('Paired errors', 'How would a clinician decide which answer to trust when the two disagree?')],
        fill=PALE, head=26, body=25)
    s.text(X0, TOP + 330, CW, 60, 'Thank you.', size=40, font=SERIF, bold=True, color=TEAL)
    return S


# --------------------------------------------------------------------------- HTML
def html_render(slides):
    svg_cache = {}

    def svg_uri(name):
        if name not in svg_cache:
            data = (ASSETS / 'svg' / f'{name}.svg').read_bytes()
            svg_cache[name] = 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()
        return svg_cache[name]

    def fmt(text):
        out = []
        for t, b, a in runs(text):
            t = html.escape(t).replace('\n', '<br>')
            out.append(f'<b class="ac">{t}</b>' if a else (f'<b>{t}</b>' if b else t))
        return ''.join(out)

    body = []
    for n, s in enumerate(slides, 1):
        els, lines = [], []
        for it in s.items:
            k = it['kind']
            if k == 'rect':
                st = f'left:{it["x"]:.1f}px;top:{it["y"]:.1f}px;width:{it["w"]:.1f}px;height:{it["h"]:.1f}px;background:{it["fill"]}'
                if it['stroke']:
                    st += f';border:1px solid {it["stroke"]}'
                if it['radius']:
                    st += f';border-radius:{it["radius"]}px'
                els.append(f'<div class="r" style="{st}"></div>')
            elif k == 'text':
                ps = []
                for i, (t, style) in enumerate(it['paras']):
                    size = style.get('size', it['size'])
                    css = [f'font-size:{size}px']
                    if style.get('bold', it['bold']):
                        css.append('font-weight:700')
                    if style.get('font', it['font']) != it['font']:
                        css.append(f'font-family:{style["font"]},serif')
                    if style.get('color', it['color']) != it['color']:
                        css.append(f'color:{style["color"]}')
                    mt = (it['gap'] if i else 0) + style.get('before', 0)
                    if mt:
                        css.append(f'margin-top:{mt}px')
                    ps.append(f'<p style="{";".join(css)}">{fmt(t)}</p>')
                fam = f"{it['font']},{'serif' if it['font'] == SERIF else 'Arial,sans-serif'}"
                jc = {'top': 'flex-start', 'middle': 'center', 'bottom': 'flex-end'}[it['valign']]
                st = (f'left:{it["x"]:.1f}px;top:{it["y"]:.1f}px;width:{it["w"]:.1f}px;height:{it["h"]:.1f}px;'
                      f'font-family:{fam};color:{it["color"]};text-align:{it["align"]};justify-content:{jc};'
                      f'line-height:{it["lh"]}')
                tag = 'h1' if (s.cover and it['size'] >= 60) else ('h2' if (it['font'] == SERIF and it['size'] == 33) else 'div')
                els.append(f'<{tag} class="t" style="{st}">{"".join(ps)}</{tag}>')
            elif k == 'img':
                alt = html.escape(s.title)
                els.append(f'<img class="i" alt="Chart: {alt}" src="{svg_uri(it["name"])}" style="left:{it["x"]:.1f}px;'
                           f'top:{it["y"]:.1f}px;width:{it["w"]:.1f}px;height:{it["h"]:.1f}px">')
            elif k == 'line':
                extra = ' marker-end="url(#ah)"' if it['arrow'] else ''
                if it['dash']:
                    extra += ' stroke-dasharray="4 4"'
                lines.append(f'<line x1="{it["x1"]:.1f}" y1="{it["y1"]:.1f}" x2="{it["x2"]:.1f}" y2="{it["y2"]:.1f}" '
                             f'stroke="{it["color"]}" stroke-width="{it["width"]}"{extra} style="color:{it["color"]}"/>')
        svg = ('<svg class="l" viewBox="0 0 1280 720" aria-hidden="true"><defs><marker id="ah" viewBox="0 0 10 10" '
               'refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" '
               f'fill="{TEAL}"/></marker></defs>{"".join(lines)}</svg>')
        notes = f'<aside class="notes"><b>Speaker notes.</b> {html.escape(s.notes)}</aside>'
        body.append(f'<section class="slide" id="slide-{n}" aria-label="Slide {n}: {html.escape(s.title)}">'
                    f'<div class="canvas">{"".join(els)}{svg}</div>{notes}</section>')

    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Clinical Large Language Model Agents | Review presentation</title>
<style>
*{{box-sizing:border-box}}html,body{{margin:0;background:#122536}}
.slide{{position:relative;margin:0 auto 12px;width:1280px}}
.canvas{{position:relative;width:1280px;height:720px;background:#fff;overflow:hidden;transform-origin:0 0}}
.r,.t,.i,.l{{position:absolute}}.l{{left:0;top:0;width:1280px;height:720px;pointer-events:none}}
.t{{display:flex;flex-direction:column;margin:0;font-weight:400}}.t p{{margin:0}}.ac{{color:{TEAL}}}
h1.t,h2.t{{font-weight:700}}
.notes{{display:none;width:1280px;background:#f4f7f9;color:#163047;font:15px/1.45 'Segoe UI',Arial,sans-serif;padding:14px 22px}}
.show-notes .notes{{display:block}}
nav{{display:none}}.js nav{{display:flex;gap:12px;justify-content:center;align-items:center;padding:8px;color:#fff;
font:14px 'Segoe UI',Arial,sans-serif}}
nav button{{border:1px solid #8cafbb;border-radius:3px;background:transparent;color:#fff;padding:5px 14px;font:inherit;cursor:pointer}}
nav button:disabled{{opacity:.45;cursor:default}}
.js .slide[hidden]{{display:none}}.js .slide{{margin:0 auto}}
@page{{size:1280px 720px;margin:0}}
@media print{{html,body{{background:#fff;print-color-adjust:exact;-webkit-print-color-adjust:exact}}
.slide,.js .slide[hidden]{{display:block;margin:0;break-after:page;width:1280px}}.canvas{{transform:none!important}}
.js .slide{{width:1280px!important;height:720px!important}}nav,.notes,.show-notes .notes{{display:none!important}}}}
</style></head><body><main>
{chr(10).join(body)}
</main>
<nav aria-label="Slide navigation"><button id="back" type="button">Previous</button><span id="position" aria-live="polite"></span>
<button id="next" type="button">Next</button><button id="notes" type="button" aria-pressed="false">Notes (N)</button></nav>
<script>
document.documentElement.classList.add('js');
const slides=[...document.querySelectorAll('.slide')];
const back=document.getElementById('back'),next=document.getElementById('next'),notes=document.getElementById('notes');
const position=document.getElementById('position');let active=0;
function fit(){{const navH=46,noteH=document.body.classList.contains('show-notes')?150:0;
const s=Math.min(innerWidth/1280,(innerHeight-navH-noteH)/720);
slides.forEach(sl=>{{sl.style.width=1280*s+'px';sl.style.height=720*s+'px';sl.querySelector('.canvas').style.transform=`scale(${{s}})`;
const n=sl.querySelector('.notes');n.style.width=1280*s+'px';}});}}
function show(i){{active=Math.min(slides.length-1,Math.max(0,i));slides.forEach((s,k)=>{{s.hidden=k!==active}});
back.disabled=active===0;next.disabled=active===slides.length-1;position.textContent=`Slide ${{active+1}} of ${{slides.length}}`;
history.replaceState(null,'','#slide-'+(active+1));}}
function toggleNotes(){{const on=document.body.classList.toggle('show-notes');notes.setAttribute('aria-pressed',on);fit();}}
back.onclick=()=>show(active-1);next.onclick=()=>show(active+1);notes.onclick=toggleNotes;
addEventListener('resize',fit);
addEventListener('hashchange',()=>show(Number(location.hash.slice(7))-1||0));
document.addEventListener('keydown',e=>{{if(e.altKey||e.ctrlKey||e.metaKey)return;
if(e.target instanceof Element&&e.target.closest('input,button,select,textarea,a'))return;
if(e.key==='n'||e.key==='N'){{toggleNotes();return;}}
const d={{ArrowRight:active+1,PageDown:active+1,' ':active+1,ArrowLeft:active-1,PageUp:active-1,Home:0,End:slides.length-1}}[e.key];
if(d===undefined)return;e.preventDefault();show(d);}});
addEventListener('beforeprint',()=>slides.forEach(s=>{{s.hidden=false}}));
addEventListener('afterprint',()=>show(active));
fit();show(Number(location.hash.slice(7))-1||0);
</script></body></html>
'''


# --------------------------------------------------------------------------- PPTX
def rgb(hexcode):
    return RGBColor.from_string(hexcode.lstrip('#'))


def pptx_render(slides, path):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(W * EMU), Emu(H * EMU)
    blank = prs.slide_layouts[6]
    for s in slides:
        sl = prs.slides.add_slide(blank)
        for it in s.items:
            k = it['kind']
            if k == 'rect':
                shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if it['radius'] else MSO_SHAPE.RECTANGLE
                sh = sl.shapes.add_shape(shape_type, Emu(int(it['x'] * EMU)), Emu(int(it['y'] * EMU)),
                                         Emu(int(it['w'] * EMU)), Emu(int(it['h'] * EMU)))
                if it['radius']:
                    sh.adjustments[0] = min(.5, it['radius'] / min(it['w'], it['h']))
                sh.fill.solid()
                sh.fill.fore_color.rgb = rgb(it['fill'])
                if it['stroke']:
                    sh.line.color.rgb = rgb(it['stroke'])
                    sh.line.width = Pt(.75)
                else:
                    sh.line.fill.background()
                sh.shadow.inherit = False
            elif k == 'text':
                tb = sl.shapes.add_textbox(Emu(int(it['x'] * EMU)), Emu(int(it['y'] * EMU)),
                                           Emu(int(it['w'] * EMU)), Emu(int(it['h'] * EMU)))
                tf = tb.text_frame
                tf.word_wrap = True
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.vertical_anchor = {'top': MSO_ANCHOR.TOP, 'middle': MSO_ANCHOR.MIDDLE,
                                      'bottom': MSO_ANCHOR.BOTTOM}[it['valign']]
                bodypr = tf._txBody.find(qn('a:bodyPr'))
                for child in list(bodypr):
                    bodypr.remove(child)
                for i, (t, style) in enumerate(it['paras']):
                    lines = t.split('\n')
                    for li, line_text in enumerate(lines):
                        p = tf.paragraphs[0] if (i == 0 and li == 0) else tf.add_paragraph()
                        p.alignment = {'left': PP_ALIGN.LEFT, 'center': PP_ALIGN.CENTER, 'right': PP_ALIGN.RIGHT}[it['align']]
                        p.line_spacing = it['lh'] * .87
                        if i and li == 0:
                            p.space_before = Pt((it['gap'] + style.get('before', 0)) * .75)
                        size = style.get('size', it['size'])
                        for rt, b, a in runs(line_text):
                            r = p.add_run()
                            r.text = rt
                            r.font.size = Pt(size * .75)
                            r.font.name = style.get('font', it['font'])
                            r.font.bold = b or style.get('bold', it['bold'])
                            r.font.color.rgb = rgb(TEAL if a else style.get('color', it['color']))
            elif k == 'img':
                sl.shapes.add_picture(str(ASSETS / 'png' / f'{it["name"]}.png'), Emu(int(it['x'] * EMU)),
                                      Emu(int(it['y'] * EMU)), Emu(int(it['w'] * EMU)), Emu(int(it['h'] * EMU)))
            elif k == 'line':
                ln = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Emu(int(it['x1'] * EMU)), Emu(int(it['y1'] * EMU)),
                                             Emu(int(it['x2'] * EMU)), Emu(int(it['y2'] * EMU)))
                ln.line.color.rgb = rgb(it['color'])
                ln.line.width = Pt(it['width'] * .75)
                lnxml = ln.line._get_or_add_ln()
                if it['dash']:
                    dash = lnxml.makeelement(qn('a:prstDash'), {'val': 'dash'})
                    lnxml.append(dash)
                if it['arrow']:
                    tail = lnxml.makeelement(qn('a:tailEnd'), {'type': 'triangle', 'w': 'med', 'len': 'med'})
                    lnxml.append(tail)
        sl.notes_slide.notes_text_frame.text = s.notes
    prs.core_properties.title = 'Clinical Large Language Model Agents: review presentation'
    prs.core_properties.author = 'Ali Omar, Abdallah Mestrah, Hazar Kais, Nada Aljajieh'
    prs.save(path)


# --------------------------------------------------------------------------- main
def main():
    global ASSETS
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--assets', type=Path, required=True,
                        help='Folder holding svg/ and png/ exports from build_figures.py')
    parser.add_argument('--out', type=Path, default=OUT, help='Output path without extension')
    args = parser.parse_args()
    ASSETS = args.assets
    slides = build_slides()
    for n, s in enumerate(slides, 1):
        assert s.notes, f'Slide {n} has no speaker notes'
        chrome(s, n, len(slides))
    if OVERFLOWS:
        raise SystemExit('Text may overflow:\n  ' + '\n  '.join(OVERFLOWS))
    order = [PARTS.index(s.part) for s in slides]
    assert order == sorted(order), 'Slides must follow the eight-part order'
    args.out.with_suffix('.html').write_text(html_render(slides), encoding='utf-8')
    pptx_render(slides, args.out.with_suffix('.pptx'))
    print(f'{len(slides)} slides ->', args.out.with_suffix('.html').name, 'and', args.out.with_suffix('.pptx').name)
    for part in PARTS:
        print(f'  {part:13s} {sum(1 for s in slides if s.part == part)}')


if __name__ == '__main__':
    main()
