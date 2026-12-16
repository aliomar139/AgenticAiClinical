"""Rebuild the vector figures from the selected-report registry and date audit."""

import calendar
import argparse
import csv
from collections import Counter
from datetime import date
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FIGURES = HERE / 'figures'
WORD_ASSETS = None
SLIDE_ASSETS = None
INK, MUTED, GRID, TEAL, BLUE = '#18334a', '#536b7d', '#dce6ec', '#007b75', '#3d5a91'
COLORS = [TEAL, '#ad4b23', BLUE, '#80568d', '#9a681a', '#667b39', '#496270', '#bc567b', '#46427a', '#735846']
TASKS = {
    'Diagnostic reasoning': 'Diagnostic reasoning',
    'Treatment recommendation': 'Treatment recommendation',
    'Documentation and report quality': 'Documentation',
    'Patient education and support': 'Patient education and support',
    'Risk and clinical prediction': 'Risk prediction',
    'Clinical queries and calculations': 'Clinical queries and calculations',
    'Clinical trial matching': 'Trial matching',
    'Medication safety': 'Medication safety',
    'Radiotherapy planning': 'Radiotherapy planning',
    'Workflow and imaging assistance': 'Workflow and imaging assistance',
}
DIMENSIONS = {
    'D1': 'Clinical purpose and users', 'D2': 'Clinical input data', 'D3': 'Outputs and interaction',
    'D4': 'Model and knowledge', 'D5': 'System and agent design', 'D6': 'Clinical setting and use',
    'D7': 'Study data and design', 'D8': 'Evaluation outcomes', 'D9': 'Safety and oversight',
    'D10': 'Workflow attribution', 'D11': 'Backbone comparison', 'D12': 'Model hosting',
    'D13': 'Model choice and settings',
}
SHORT_LEAVES = {
    'Mixed technical and clinical-process endpoints': 'Technical + clinical process',
    'Human-rated quality and technical metrics': 'Human rating + technical',
    'Diagnostic or management decision': 'Diagnosis or management',
    'Baseline uses a different or unreported model': 'Different or unknown model',
    'Several LLMs, not swapped within one system': 'Multiple LLMs, no swap',
    'Rationale and configuration reported': 'Rationale and configuration',
    'Evidence answer, query or calculation': 'Evidence, query or calculation',
    'Workflow assessment or recommendation': 'Workflow assessment/advice',
    'Images and structured clinical data': 'Images and structured data',
    'Documentation and report quality': 'Documentation/report quality',
    'Workflow and imaging assistance': 'Workflow and imaging support',
    'Clinician-evaluated constructed cases': 'Clinician-rated cases',
    'Clinical queries and calculations': 'Queries and calculations',
    'Architecture incompletely reported': 'Architecture unclear',
    'Workflow, usability or engagement': 'Workflow/usability/engage.',
    'Safety or error outcomes measured': 'Measured safety/errors',
    'Same-model baseline or ablation': 'Same model or ablation',
    'No baseline without the agent design': 'No workflow-free baseline',
    'Same system run on several LLMs': 'One workflow, several LLMs',
}
mpl.rcParams.update({'font.family': 'sans-serif',
                     'font.sans-serif': ['Arial', 'Liberation Sans', 'Helvetica', 'DejaVu Sans'],
                     'font.size': 9, 'text.color': INK,
                     'axes.labelcolor': INK, 'xtick.color': MUTED, 'ytick.color': MUTED,
                     'pdf.fonttype': 42, 'savefig.facecolor': 'white'})
# Figures used in the manuscript are drawn at their printed width (IEEE A4: column 252 pt,
# text block 516 pt) so that one type scale holds across all of them.
COL, WIDE = 252/72.27, 516/72.27
LABEL, TICK, NOTE, TITLE = 7.5, 7, 6.8, 8
LIGHT, ORANGE = '#edf5f5', '#ad4b23'


def paper_axes(ax, grid='x'):
    """Shared look for manuscript charts: no box, light grid behind the data."""
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.spines['bottom'].set_color('#b4c9d3')
    ax.tick_params(axis='both', length=0, labelsize=TICK, colors=MUTED)
    ax.xaxis.label.set_size(LABEL)
    ax.yaxis.label.set_size(LABEL)
    if grid:
        ax.grid(axis=grid, color=GRID, linewidth=.6)
    ax.set_axisbelow(True)


def box(ax, x, y, w, h, text, *, fc=LIGHT, color=INK, size=NOTE, weight='normal', ha='center', ec='none'):
    """Rounded box centred on (x, y) in data units (inches on the flow canvases)."""
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle='round,pad=0,rounding_size=.04',
                                fc=fc, ec=ec, lw=.6, zorder=2))
    tx = x if ha == 'center' else x-w/2+.07
    ax.text(tx, y, text, ha=ha, va='center', color=color, fontsize=size, fontweight=weight,
            linespacing=1.25, zorder=3)


def arrow(ax, start, end, label=None, *, side='right'):
    ax.annotate('', end, start, arrowprops={'arrowstyle': '-|>,head_length=.35,head_width=.18',
                                            'lw': .8, 'color': '#8198a8', 'shrinkA': 0, 'shrinkB': 0})
    if label:
        mx, my = (start[0]+end[0])/2, (start[1]+end[1])/2
        dx, dy = (.05, 0) if start[0] == end[0] else (0, .07)
        ax.text(mx+dx, my+dy, label, fontsize=NOTE, color=MUTED, fontweight='bold',
                ha='left' if side == 'right' else 'center', va='center' if start[0] == end[0] else 'bottom')


def flow_canvas(width, height):
    fig, ax = plt.subplots(figsize=(width, height))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.axis('off')
    return fig, ax


def records(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def medqa_resources(rows, compact=False):
    fig, ax = plt.subplots(figsize=(COL, 2.05) if compact else (6.8, 2.52), layout='constrained')
    names = ['Llama-4', 'OpenManus', 'MedAssist', 'MedAssist Tool']
    for row, name, color in zip(rows, names, [INK, BLUE, TEAL, '#ad4b23']):
        seconds = float(row['mean_seconds'])
        accuracy = float(row['accuracy_percent'])
        tokens = int(row['mean_tokens'])
        ax.scatter(seconds, accuracy, s=38 if compact else 68, color=color, zorder=3)
        rightmost = name == 'MedAssist Tool'
        offset = (-8, 0) if rightmost else (8, -4 if name == 'MedAssist' else 2)
        token_label = f'{tokens / 1000:.1f}k tokens' if compact else f'{tokens:,} tokens'
        ax.annotate(f'{name}\n{token_label}', (seconds, accuracy),
                    xytext=offset, textcoords='offset points',
                    ha='right' if rightmost else 'left', va='center', fontsize=NOTE if compact else 8)
    ax.set(xlim=(28, 75), ylim=(45, 64), yticks=[45, 50, 55, 60],
           xlabel='Mean time per scenario (s)', ylabel='Diagnostic accuracy (%)')
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(color=GRID, linewidth=.6)
    if compact:
        paper_axes(ax, grid='both')
        ax.spines['left'].set_visible(True)
        ax.spines['left'].set_color('#b4c9d3')
    save(fig, 'medqa-resources-compact' if compact else 'medqa-resources')


def save(fig, name):
    fig.savefig(FIGURES / f'{name}.pdf')
    if WORD_ASSETS is not None:
        fig.savefig(WORD_ASSETS / f'{name}.png',dpi=300)
    if SLIDE_ASSETS is not None:
        fig.savefig(SLIDE_ASSETS / f'{name}.svg', format='svg')
    plt.close(fig)


def selection_flow():
    """PRISMA 2020 flow: main path on the left, exclusions on the right (counts from Prisma.pdf)."""
    main = [(542, 'Records identified', 'PubMed 339\nIEEE Xplore 203'),
            (539, 'Records screened by title', None), (262, 'Records screened by abstract', None),
            (237, 'Reports sought for retrieval', None), (133, 'Reports assessed for eligibility', None),
            (85, 'Reports retained', 'Both evaluation audits'),
            (40, 'Reports in detailed comparison', 'Taxonomy and benchmarks')]
    # side[i] removes the drop from main[i] to main[i + 1].
    side = [(3, 'Duplicates removed', None), (277, 'Excluded at title', None),
            (25, 'Excluded at abstract', None), (104, 'Not retrieved', None),
            (48, 'Excluded at assessment', 'Criterion-based 20: scope 9, agent\nbehaviour 7, not primary 2, no\n'
                 'evaluation 1, data source 1\nUnresolved at closure 28'),
            (45, 'Retained for audits only', None)]
    assert all(a[0]-b[0] == s[0] for a, b, s in zip(main, main[1:], side))
    assert 9+7+2+1+1 == 20 and 20+28 == 48
    height = 4.12
    fig, ax = flow_canvas(COL, height)
    band_w, mx, mw, sx, sw = .16, 1.20, 1.86, 2.735, 1.47
    hs = [.56, .26, .26, .26, .26, .36, .36]
    gaps = [.17, .17, .17, .17, .66, .29]
    ys, y = [], height-.04
    for h, g in zip(hs, gaps+[0]):
        ys.append(y-h/2)
        y -= h+g
    def label(n, title, sub):
        return f'{title} (n = {n})' + (f'\n{sub}' if sub else '')
    for i, ((n, title, sub), y, h) in enumerate(zip(main, ys, hs)):
        final = i == len(main)-1
        box(ax, mx, y, mw, h, label(n, title, sub), fc=TEAL if final else LIGHT,
            color='white' if final else INK, weight='bold' if final else 'normal')
        if i:
            arrow(ax, (mx, ys[i-1]-hs[i-1]/2), (mx, y+h/2))
    for i, (n, title, sub) in enumerate(side):
        mid = ((ys[i]-hs[i]/2)+(ys[i+1]+hs[i+1]/2))/2
        h = .74 if sub else .24
        text = label(n, title, sub)
        box(ax, sx, mid, sw, h, text, fc='white', ec='#b4c9d3', ha='left' if sub else 'center',
            size=6.3 if sub else NOTE)
        arrow(ax, (mx, mid), (sx-sw/2, mid))
    for first, last, name in [(0, 0, 'Identification'), (1, 4, 'Screening'), (5, 6, 'Included')]:
        top, bottom = ys[first]+hs[first]/2, ys[last]-hs[last]/2
        ax.add_patch(FancyBboxPatch((.01, bottom), band_w, top-bottom,
                                    boxstyle='round,pad=0,rounding_size=.04', fc=INK, ec='none'))
        ax.text(.01+band_w/2, (top+bottom)/2, name, rotation=90, ha='center', va='center',
                color='white', fontsize=6.3, fontweight='bold')
    assert ys[-1]-hs[-1]/2 > 0, ys
    save(fig, 'selection-flow')


def tree(rows, groups, filename, height):
    fig, ax = plt.subplots(figsize=(WIDE, height))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(0, 1), ylim=(0, height*72))
    ax.axis('off')
    top = height*72 - 4
    for col, (heading, codes) in enumerate(groups):
        x = .007 + col / 3
        color = (TEAL, BLUE, INK)[col]
        ax.add_patch(plt.Rectangle((x,top-19),.313,19,ec='none',fc=color))
        ax.text(x+.012,top-10,heading,color='white',fontsize=8.5,fontweight='bold',va='center')
        y = top-36
        parent_positions = []
        for code in codes:
            counts = Counter(r[code] for r in rows)
            assert sum(counts.values()) == 40 and '' not in counts
            parent_positions.append(y)
            ax.text(x+.025,y,f'{code}  {DIMENSIONS[code]}',fontsize=8,fontweight='bold',va='center')
            leaf_y = [y-13-i*11.6 for i in range(len(counts))]
            ax.plot([x+.029,x+.029],[y-5,leaf_y[-1]],color='#b4c9d3',linewidth=.65)
            for yy, (key, value) in zip(leaf_y, sorted(counts.items(), key=lambda kv:(kv[0]=='Not Reported', -kv[1], kv[0]))):
                ax.plot([x+.029,x+.041],[yy,yy],color='#b4c9d3',linewidth=.65)
                ax.text(x+.047,yy,SHORT_LEAVES.get(key,key),fontsize=7.5,va='center')
                ax.text(x+.306,yy,str(value),color=color,ha='right',fontsize=7.8,va='center',fontweight='bold')
            y = leaf_y[-1]-17
        assert y >= -6
        ax.plot([x+.010,x+.010],[top-19,parent_positions[-1]],color=color,linewidth=.7)
        for yy in parent_positions:
            ax.plot([x+.010,x+.021],[yy,yy],color=color,linewidth=.7)
    save(fig, filename)


def task_chart(rows):
    fig, ax = plt.subplots(figsize=(COL, 2.0))
    fig.subplots_adjust(left=.47, right=.97, bottom=.17, top=.99)
    counts = Counter(r['D1'] for r in rows)
    vals = [counts[task] for task in reversed(TASKS)]
    ax.barh(list(reversed(TASKS.values())), vals, color=list(reversed(COLORS)), height=.66)
    for n, v in enumerate(vals):
        ax.text(v+.2, n, str(v), va='center', fontweight='bold', fontsize=NOTE, color=INK)
    ax.axhline(4.5, color=MUTED, lw=.6, ls=(0, (2, 2)))
    ax.text(9.9, 4.62, 'benchmarked (4 or more)', ha='right', va='top', fontsize=6.3, color=MUTED)
    ax.set(xlim=(0, 10), xticks=range(0, 11, 2), xlabel='Selected reports')
    paper_axes(ax)
    ax.tick_params(axis='y', labelcolor=INK)
    save(fig, 'clinical-tasks')


def trend(rows, dates):
    """Topic-by-month grid of the 2026 reports; replaces a ten-series line chart."""
    cutoff = date(2026, 11, 13)
    by_id = {r['Paper ID']: r['D1'] for r in rows if r['Year'] == '2026'}
    assert set(by_id) == {r['report'] for r in dates} and len(dates) == len(by_id)
    counts = Counter()
    for record in dates:
        if record['include'] == 'yes':
            month = record['first_publication'][:7]
            assert month <= cutoff.isoformat()[:7]
            day = record['first_publication']
            assert len(day) == 7 or date.fromisoformat(day) <= cutoff
            counts[by_id[record['report']], int(month[-2:])] += 1
    topics = list(TASKS)
    grid = np.array([[counts[t, m] for m in range(1, 13)] for t in topics])
    totals = grid.sum(axis=0)
    fig, ax = plt.subplots(figsize=(COL, 2.55))
    fig.subplots_adjust(left=.405, right=.995, bottom=.115, top=.935)
    cmap = mpl.colors.LinearSegmentedColormap.from_list('teal', ['#e3f1ef', TEAL])
    for i, topic in enumerate(topics):
        for m in range(12):
            value = grid[i, m]
            y = i+1.35
            if m == 11:
                ax.add_patch(plt.Rectangle((m+.06, y-.44), .88, .88, fc='white', ec=GRID, hatch='/////', lw=0))
                continue
            fc = cmap((value-1)/2) if value else '#f6f8f9'
            ax.add_patch(plt.Rectangle((m+.06, y-.44), .88, .88, fc=fc, ec='none'))
            if value:
                ax.text(m+.5, y, value, ha='center', va='center', fontsize=6.5, fontweight='bold',
                        color='white' if value >= 2 else INK)
    for m in range(11):
        ax.text(m+.5, 0, totals[m], ha='center', va='center', fontsize=NOTE, fontweight='bold', color=INK)
    ax.text(11.5, 0, '—', ha='center', va='center', fontsize=NOTE, color=MUTED)
    ax.axhline(.67, color='#b4c9d3', lw=.6)
    ax.set(xlim=(0, 12), ylim=(len(topics)+.85, -.5))
    ax.set_yticks([0]+[i+1.35 for i in range(len(topics))], ['All topics']+list(TASKS.values()))
    ax.get_yticklabels()[0].set_fontweight('bold')
    ax.set_xticks(np.arange(12)+.5, [*'JFMAMJJASO', 'N*', 'D'])
    ax.xaxis.tick_top()
    ax.tick_params(length=0, labelsize=6.5, colors=MUTED)
    ax.tick_params(axis='y', labelcolor=INK)
    ax.spines[:].set_visible(False)
    fig.text(.995, .01, 'Months of 2026. *Observed to 13 November; December not observed', ha='right', va='bottom',
             fontsize=6.2, color=MUTED)
    save(fig, 'publication-trend')
    print('Trend total:', sum(counts.values()), 'window:', cutoff)


def evidence_profiles(rows):
    metrics = [
        ('Clinical\npractice', 'D6', 'Clinical practice'),
        ('Measured\nsafety/errors', 'D9', 'Safety or error outcomes measured'),
        ('Same model\nor ablation', 'D10', 'Same-model baseline or ablation'),
        ('Backbone\nswap', 'D11', 'Same system run on several LLMs'),
        ('Hosting\nstated', 'D12', None),
        ('Rationale +\nconfiguration', 'D13', 'Rationale and configuration reported'),
    ]
    angles = np.linspace(0, 2*np.pi, len(metrics), endpoint=False)
    fig, axes = plt.subplots(1, 2, subplot_kw={'projection':'polar'}, figsize=(7.4, 3.45))
    fig.subplots_adjust(left=.11, right=.89, top=.88, bottom=.28, wspace=.50)
    groups = [list(TASKS)[:2], list(TASKS)[2:5]]
    for ax, topics in zip(axes, groups):
        ax.set_theta_offset(np.pi/2)
        ax.set_theta_direction(-1)
        ax.set_xticks(angles, [x[0] for x in metrics], fontsize=7.25)
        ax.set_ylim(0, 100)
        ax.set_yticks([25,50,75,100], ['25','50','75','100%'], fontsize=6.1, color=MUTED)
        ax.set_rlabel_position(24)
        ax.tick_params(axis='x', pad=7)
        ax.grid(color=GRID, linewidth=.7)
        ax.spines['polar'].set_color(GRID)
        for task in topics:
            reports = [r for r in rows if r['D1'] == task]
            values = [100*sum(r[d] == v if v else r[d] != 'Not Reported' for r in reports)/len(reports)
                      for _,d,v in metrics]
            ax.plot(np.r_[angles,angles[0]], [*values,values[0]], color=COLORS[list(TASKS).index(task)],
                    marker='o', markersize=3, lw=1.6, label=f'{TASKS[task]} (n={len(reports)})')
        bounds = ax.get_position()
        fig.legend(*ax.get_legend_handles_labels(), loc='upper center',
                   bbox_to_anchor=((bounds.x0+bounds.x1)/2,.143), borderaxespad=0,
                   frameon=False, fontsize=7.45)
    save(fig, 'evidence-radars')


def myeloma():
    fig, ax = plt.subplots(figsize=(COL, 1.62))
    fig.subplots_adjust(left=.29, right=.90, top=.97, bottom=.25)
    labels = ['Skill-guided agent', 'Skill RAG', 'Full context', 'Iterative RAG', 'Simple RAG']
    values = [80.1, 79.0, 75.8, 75.7, 71.5]
    ax.barh(labels, values, height=.6, color=[TEAL, '#559b97']+[BLUE]*3)
    for label, value in zip(labels, values):
        ax.text(value-1.8, label, f'{value:.1f}%', va='center', ha='right', color='white',
                fontsize=NOTE, fontweight='bold')
    ax.plot([82.5, 84, 84, 82.5], [0, 0, 1, 1], color=MUTED, lw=.7)
    ax.text(85.5, .5, '1.1 pp', va='center', ha='left', fontsize=NOTE, color=MUTED, fontweight='bold')
    ax.set(xlim=(0, 100), xticks=np.arange(0, 101, 25), xlabel='Expert concordance (%)')
    ax.invert_yaxis()
    paper_axes(ax)
    ax.tick_params(axis='y', labelcolor=INK)
    save(fig, 'myeloma-comparison')


def headache_contrasts(rows):
    question = [round(float(r['multi_question'])-float(r['single_question']), 3) for r in rows]
    guideline = [round(float(r['multi_guideline'])-float(r['single_guideline']), 3) for r in rows]
    assert len(rows) == 5 and sum(v > 0 for v in question) == 1 and all(v > 0 for v in guideline)
    # Paired 95% intervals from the public case-level release (tools/paired_reanalysis.py).
    paired = {(r['backbone'], r['prompt']): r for r in records(HERE / 'headache_paired_intervals.csv')}
    assert len(paired) == 10
    fig, ax = plt.subplots(figsize=(COL, 2.35))
    fig.subplots_adjust(left=.235, right=.845, top=.86, bottom=.18)
    places = np.arange(len(rows))
    for counts, offset, color, label, prompt in (
        (question, -.19, BLUE, 'Question-only prompt', 'question'),
        (guideline, .19, TEAL, 'Guideline prompt', 'guideline')
    ):
        ax.barh(places+offset, counts, height=.34, color=color, alpha=.85, label=label)
        for y, value, row in zip(places+offset, counts, rows):
            p = paired[row['backbone'], prompt]
            est, low, high = float(p['release_difference']), float(p['ci_low']), float(p['ci_high'])
            ax.plot([low, high], [y, y], color=INK, lw=.8)
            ax.plot([est, est], [y-.12, y+.12], color=INK, lw=1.1)
            mark = '' if p['matches_published'] == 'True' else '†'
            ax.text(1.02, y, f'{value:+.3f}'.replace('-', '−') + mark, color=color, ha='left', va='center',
                    fontsize=6.3, transform=ax.get_yaxis_transform())
    ax.axvline(0, lw=.8, color=MUTED)
    ax.set(yticks=places, yticklabels=[r['backbone'] for r in rows], xlim=(-.29, .25),
           xticks=[-.2, -.1, 0, .1, .2], xticklabels=['−0.2', '−0.1', '0', '+0.1', '+0.2'],
           xlabel='Change in macro F1 (multi-agent − single LLM)')
    ax.invert_yaxis()
    paper_axes(ax)
    ax.tick_params(axis='y', labelcolor=INK)
    handles, labels = ax.get_legend_handles_labels()
    handles.append(plt.Line2D([], [], color=INK, lw=.8, marker='|', markersize=5))
    labels.append('Release, paired 95% CI')
    ax.legend(handles, labels, loc='lower center', bbox_to_anchor=(.50, 1.0), ncol=3, frameon=False,
              fontsize=6.2, handlelength=1.1, columnspacing=.9)
    save(fig, 'headache-bars')


def tree_canvas(height):
    fig, ax = plt.subplots(figsize=(7.16,height))
    fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
    ax.set(xlim=(0,1),ylim=(0,1))
    ax.axis('off')
    return fig,ax


def tree_node(ax,x,y,width,height,label,*,dark=False,size=9):
    ax.add_patch(FancyBboxPatch((x-width/2,y-height/2),width,height,
                                boxstyle='round,pad=.005,rounding_size=.012',
                                facecolor=INK if dark else '#edf5f5',edgecolor='none',zorder=2))
    ax.text(x,y,label,ha='center',va='center',linespacing=1.3,
            color='white' if dark else INK,fontsize=size,fontweight='semibold',zorder=3)


def branch(ax,x,start,end,children):
    mid = (start+end)/2
    ax.plot([x,x],[start,mid],color='#8198a8',lw=.85)
    ax.plot([min(x,*children),max(x,*children)],[mid,mid],color='#8198a8',lw=.85)
    for child in children:
        ax.plot([child,child],[mid,end],color='#8198a8',lw=.85)


def comparison_tree():
    """Two yes/no checks read top to bottom; a 'No' exits to the right."""
    fig, ax = flow_canvas(COL, 1.78)
    lx, lw, rx, rw = .95, 1.80, 2.71, 1.44
    q1, q2, end = 1.52, .91, .27
    box(ax, lx, q1, lw, .40, 'Do the arms share cases,\nendpoint and scoring?', fc=INK, color='white', weight='bold')
    box(ax, rx, q1, rw, .40, 'Report each result with\nits own test conditions')
    box(ax, lx, q2, lw, .40, 'Are the backbone and permitted\nsources also held fixed?', fc=INK, color='white',
        weight='bold')
    box(ax, rx, q2, rw, .40, 'Compare the\ncomplete systems')
    box(ax, lx, end, lw, .40, 'Compare workflows\nor components', fc=TEAL, color='white', weight='bold')
    for y in (q1, q2):
        arrow(ax, (lx+lw/2, y), (rx-rw/2, y), 'No', side='center')
    arrow(ax, (lx, q1-.20), (lx, q2+.20), 'Yes')
    arrow(ax, (lx, q2-.20), (lx, end+.20), 'Yes')
    save(fig, 'comparison-tree')


def count_tree(total, groups, filename, root_label, height=2.10, width=None):
    width = width or 7.16
    fig, ax = flow_canvas(width, height)
    step = width/len(groups)
    positions = [(i+.5)*step for i in range(len(groups))]
    top = height-.2
    box(ax, width/2, top, min(2.4, width*.6), .3, f'{root_label} ({total})', fc=INK, color='white', weight='bold',
        size=LABEL)
    mid = top-.32
    ax.plot([width/2, width/2], [top-.15, mid], color='#8198a8', lw=.8)
    ax.plot([positions[0], positions[-1]], [mid, mid], color='#8198a8', lw=.8)
    node_y, node_h = mid-.33, .42
    for x, (label, leaves) in zip(positions, groups):
        arrow(ax, (x, mid), (x, node_y+node_h/2))
        n = sum(v for _, v in leaves)
        box(ax, x, node_y, step-.12, node_h, f'{label} ({n})', weight='bold', size=NOTE)
        left = x-(step-.12)/2+.09
        ys = [node_y-node_h/2-.2-i*.24 for i in range(len(leaves))]
        ax.plot([left, left], [node_y-node_h/2, ys[-1]], color='#8198a8', lw=.8)
        for (leaf, value), y in zip(leaves, ys):
            ax.plot([left, left+.1], [y, y], color='#8198a8', lw=.8)
            ax.text(left+.15, y, leaf, va='center', fontsize=NOTE)
            ax.text(x+(step-.12)/2-.05, y, str(value), ha='right', va='center', color=TEAL,
                    fontweight='bold', fontsize=LABEL)
        assert ys[-1] > .05
    assert sum(v for _, leaves in groups for _, v in leaves) == total
    save(fig, filename)


def evidence_trees(reports):
    controlled = 'Same-model baseline or ablation'
    swapped = 'Same system run on several LLMs'
    compare = Counter((r['D10'] == controlled, r['D11'] == swapped) for r in reports)
    count_tree(len(reports), [
        ('Same-model baseline\nor ablation', [
            ('Backbone swapped', compare[True, True]),
            ('No swap shown', compare[True, False])]),
        ('No same-model baseline\nor ablation', [
            ('Backbone swapped', compare[False, True]),
            ('No swap shown', compare[False, False])]),
    ], 'comparator-coverage-tree', 'Selected reports', 1.62, COL)

    safety = Counter((r['D6'], r['D9']) for r in reports)
    stages = [
        ('Retrospective evaluation', 'Retrospective'),
        ('Clinician case evaluation', 'Clinician case'),
        ('Prospective silent evaluation', 'Prospective silent'),
        ('Clinical practice', 'Clinical practice'),
    ]
    states = [
        ('Safety or error outcomes measured', 'Measured'),
        ('Safeguards described', 'Safeguards only'),
        ('Not Reported', 'Unreported'),
    ]
    count_tree(len(reports), [
        (name, [(short, safety[stage, state]) for state, short in states]) for stage, name in stages
    ], 'clinical-safety-tree', 'Selected reports', 2.10)


def decision_time():
    research = ROOT / 'docs/research'
    report_groups = {row['Report ID']: row['Corpus group']
                     for row in records(research / 'Workflow_Comparison_Audit_85.csv')}
    audit = records(research / 'Clinical_Agent_Decision_Time_Evidence.csv')
    assert set(report_groups) == {row['Report ID'] for row in audit}
    assert len({(row['Report ID'], row['Evaluation ID']) for row in audit}) == len(audit)
    stages = records(HERE / 'decision_time_spagents.csv')
    unsure = np.array([float(row['unsure_percent']) for row in stages])
    correct = np.array([float(row['correct_definite_percent']) for row in stages])
    conditional = np.array([float(row['accuracy_among_definite_percent']) for row in stages])
    assert np.allclose((100 - unsure) * conditional / 100, correct, atol=0.011, rtol=0)

    fig, (audit_ax, case_ax) = plt.subplots(1, 2, figsize=(7.16, 2.60),
                                           gridspec_kw={'width_ratios': [1.12, 1]})
    fig.subplots_adjust(left=.225, right=.985, top=.83, bottom=.35, wspace=.81)
    staged_designs = {'Staged', 'Interactive simulated', 'Interactive clinical'}
    indicators = ['Explicit input timing', 'Staged or interactive inputs', 'Also scored a clinical action']
    positions = np.arange(len(indicators))
    for offset, group, label, color in [
        (-.17, 'Selected 40', 'Selected', TEAL), (.17, 'Other retained 45', 'Other retained', BLUE)
    ]:
        eligible = [row for row in audit if row['Screen'] == 'Eligible'
                    and report_groups[row['Report ID']] == group]
        staged = [row for row in eligible if row['Patient information design'] in staged_designs]
        subsets = [
            [row for row in eligible if row['Information timing'] == 'Explicit'],
            staged,
            [row for row in staged if row['Scoring scope'] in {'Action', 'Both'}],
        ]
        count = len({row['Report ID'] for row in eligible})
        values = [len({row['Report ID'] for row in subset}) for subset in subsets]
        bars = audit_ax.barh(positions + offset, values, height=.28,
                             color=color, label=f'{label} ({count})')
        audit_ax.bar_label(bars, padding=3, fontsize=8)
    audit_ax.set(yticks=positions, yticklabels=indicators, xticks=[0, 4, 8, 12],
                 xlim=(0, 14), xlabel='Reports')
    audit_ax.invert_yaxis()
    audit_ax.set_title('A   Decision-time audit', loc='left', fontsize=9.4, fontweight='bold')
    audit_ax.legend(loc='upper left', bbox_to_anchor=(-.03, -.43), fontsize=7.4,
                    frameon=False, ncol=2, columnspacing=.7, handletextpad=.45)

    case_ax.barh(range(len(stages)), 100, height=.63, color=GRID, label='Unsure')
    case_ax.barh(range(len(stages)), 100 - unsure, height=.63,
                 color='#ad4b23', label='Incorrect')
    case_ax.barh(range(len(stages)), correct, height=.63, color=TEAL, label='Correct')
    for index, value in enumerate(correct):
        case_ax.text(value - 2 if value > 25 else value + 2, index, f'{value:.1f}%',
                     va='center', ha='right' if value > 25 else 'left', fontsize=8,
                     color='white' if value > 25 else INK)
    case_ax.set(yticks=range(len(stages)), yticklabels=[row['stage'] for row in stages],
                xticks=[0, 25, 50, 75, 100], xlim=(0, 101), xlabel='All assigned cases (%)')
    case_ax.invert_yaxis()
    case_ax.set_title('B   SpAgents workup', loc='left', fontsize=9.4, fontweight='bold')
    handles, labels = case_ax.get_legend_handles_labels()
    case_ax.legend(handles[::-1], labels[::-1], loc='upper left', bbox_to_anchor=(-.09, -.43),
                   fontsize=7.05, frameon=False, ncol=3, columnspacing=.65, handletextpad=.45)
    for ax in (audit_ax, case_ax):
        ax.spines[['top', 'right', 'left']].set_visible(False)
        ax.spines['bottom'].set_color(GRID)
        ax.tick_params(axis='both', length=0, labelsize=7.8)
        ax.xaxis.label.set_fontsize(8.2)
        ax.set_axisbelow(True)
        ax.grid(axis='x', color=GRID, linewidth=.6, alpha=.8)
    save(fig, 'decision-time')


def audit_figures():
    research = ROOT / 'docs/research'
    timing = records(research / 'Clinical_Agent_Decision_Time_Evidence.csv')
    errors = records(research / 'Clinical_Agent_Shared_Error_Evidence.csv')
    ids = {r['Report ID'] for r in timing}
    assert len(ids) == len(errors) == 85 and ids == {r['report_id'] for r in errors}
    staged_designs = ('Staged', 'Interactive simulated', 'Interactive clinical')
    eligible = [r for r in timing if r['Screen'] == 'Eligible']
    staged = [r for r in eligible if r['Patient information design'] in staged_designs]
    clinical_action = [r for r in staged if r['Scoring scope'] in {'Action', 'Both'}]
    cohorts = (ids, {r['Report ID'] for r in eligible}, {r['Report ID'] for r in staged},
               {r['Report ID'] for r in clinical_action})
    counts = [len(group) for group in cohorts]
    assert counts == [85, 61, 14, 5]

    fig, ax = plt.subplots(figsize=(7.16, 2.05), layout='constrained')
    labels = ('Retained reports', 'Eligible decision evaluation', 'Staged or interactive inputs',
              'Scored an action during that evaluation')
    ax.barh(labels, counts, color=[GRID, BLUE, '#559b97', TEAL], height=.68)
    for y, value in enumerate(counts):
        note = '    5 of 14' if y == 3 else ''
        ax.text(value+1.3, y, f'{value}{note}', va='center', fontweight='bold')
    ax.set(xlim=(0, 94), xticks=[])
    ax.invert_yaxis()
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    save(fig, 'decision-audit-flow')

    fig, ax = plt.subplots(figsize=(COL, 1.30))
    fig.subplots_adjust(left=.30, right=.99, top=.99, bottom=.03)
    names = ['Retained reports', 'Eligible evaluation', 'Staged or interactive', 'Action scored']
    ax.barh(names, counts, color=['#c9d8e0', BLUE, '#559b97', TEAL], height=.66)
    shares = ['', f'{counts[1]/counts[0]:.0%} of retained', f'{counts[2]/counts[1]:.0%} of eligible',
              f'{counts[3]/counts[2]:.0%} of staged or interactive']
    for i, (count, share) in enumerate(zip(counts, shares)):
        ax.text(count+1.5, i, str(count), va='center', fontweight='bold', fontsize=LABEL, color=INK)
        if share:
            ax.annotate(share, (count, i), xytext=(7+5*len(str(count)), 0), textcoords='offset points',
                        va='center', fontsize=NOTE, color=MUTED)
    ax.set(xlim=(0, 96), xticks=[])
    ax.invert_yaxis()
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, labelsize=TICK, labelcolor=INK)
    save(fig, 'decision-audit-compact')

    count_matrix = np.zeros((3, 2), dtype=int)
    for i, design in enumerate(staged_designs):
        matches = {r['Report ID'] for r in staged if r['Patient information design'] == design}
        actions = {r['Report ID'] for r in clinical_action if r['Patient information design'] == design}
        count_matrix[i] = len(matches - actions), len(actions)
    assert count_matrix.tolist() == [[3, 0], [5, 4], [1, 1]]
    fig, ax = plt.subplots(figsize=(COL, 1.28))
    fig.subplots_adjust(left=.30, right=.99, top=.80, bottom=.24)
    designs = ['Staged inputs', 'Simulated interaction', 'Real interaction']
    ax.barh(designs, count_matrix[:, 1], color=TEAL, height=.6, label='Action scored in that evaluation')
    ax.barh(designs, count_matrix[:, 0], left=count_matrix[:, 1], color='#c9d8e0', height=.6,
            label='No action score')
    for i, (without, with_) in enumerate(count_matrix):
        if with_:
            ax.text(with_/2, i, with_, ha='center', va='center', color='white', fontweight='bold', fontsize=LABEL)
        ax.text(with_+without/2, i, without, ha='center', va='center', color=INK, fontweight='bold',
                fontsize=LABEL)
        ax.text(with_+without+.15, i, f'{with_} of {with_+without}', va='center', fontsize=NOTE, color=MUTED)
    ax.set(xlim=(0, 10.6), xticks=range(0, 11, 2), xlabel='Reports (14 staged or interactive)')
    ax.invert_yaxis()
    paper_axes(ax)
    ax.tick_params(axis='y', labelcolor=INK)
    fig.legend(loc='upper left', bbox_to_anchor=(.01, 1.0), ncol=2, frameon=False, fontsize=NOTE,
               handlelength=1, columnspacing=1.2)
    save(fig, 'decision-action-matrix')

    stages = records(HERE / 'decision_time_spagents.csv')
    fig, ax = plt.subplots(figsize=(7.16, 2.6), layout='constrained')
    x = range(len(stages))
    for key, label, color, marker in [
        ('accuracy_among_definite_percent', 'Accuracy among definite answers', BLUE, 's'),
        ('correct_definite_percent', 'Correct definite answers per assignment', TEAL, 'o'),
    ]:
        values = [float(row[key]) for row in stages]
        ax.plot(x, values, color=color, marker=marker, lw=2, label=label)
    ax.set(ylim=(0, 114), ylabel='Percent', yticks=[0, 25, 50, 75, 100], xticks=list(x),
           xticklabels=['History', '+ Inflammatory markers', '+ HLA-B27', '+ MRI'])
    ax.legend(loc='upper left', ncol=2, frameon=False, fontsize=8.4)
    ax.text(.04, 12, '8.26%', color=TEAL)
    ax.spines[['right', 'top']].set_visible(False)
    ax.grid(axis='y', color=GRID)
    save(fig, 'decision-denominators')

    fig, ax = plt.subplots(figsize=(COL, 1.95))
    fig.subplots_adjust(left=.14, right=.97, top=.86, bottom=.14)
    for key, label, color, marker in [
        ('accuracy_among_definite_percent', 'Correct among definite answers', BLUE, 's'),
        ('correct_definite_percent', 'Correct across all assignments', TEAL, 'o'),
    ]:
        values = [float(row[key]) for row in stages]
        ax.plot(x, values, color=color, marker=marker, lw=1.6, markersize=3.8, label=label)
        for i in (0, len(values)-1):
            ax.annotate(f'{values[i]:.1f}', (i, values[i]), xytext=(0, -10 if color == TEAL else 5),
                        textcoords='offset points', ha='center', fontsize=6.3, color=color, fontweight='bold')
    ax.fill_between(x, [float(r['correct_definite_percent']) for r in stages],
                    [float(r['accuracy_among_definite_percent']) for r in stages], color=GRID, alpha=.45, lw=0)
    ax.text(.55, 46, 'gap = unsure answers', fontsize=6.3, color=MUTED, ha='left', va='center')
    ax.set(ylim=(0, 100), ylabel='Correct (%)', yticks=[0, 25, 50, 75, 100], xticks=list(x),
           xticklabels=['History', '+ Markers', '+ HLA-B27', '+ MRI'], xlim=(-.25, 3.25))
    ax.legend(loc='lower center', bbox_to_anchor=(.45, 1.0), ncol=2, frameon=False, fontsize=NOTE,
              columnspacing=1, handlelength=1.8)
    paper_axes(ax, grid='y')
    ax.spines['left'].set_visible(False)
    ax.tick_params(axis='x', labelcolor=INK)
    save(fig, 'decision-denominators-compact')

    statuses = ['measured overlap', 'constrained overlap', 'margins only',
                'paired change only', 'no aligned binary result', 'no qualifying contrast']
    status_labels = ['Linked joint counts', 'Tighter bounds', 'Separate totals',
                     'Paired direction', 'No aligned binary result', 'No qualifying contrast']
    observed = Counter(r['evidence_status'] for r in errors)
    assert [observed[key] for key in statuses] == [9, 7, 18, 9, 36, 6]
    assert (sum(bool(r['both_wrong_min']) for r in errors),
            sum(r['both_wrong_min'] != '' and r['both_wrong_min'] == r['both_wrong_max']
                and r['alternative_only_correct_min'] == r['alternative_only_correct_max']
                for r in errors)) == (34, 10)
    fig, ax = plt.subplots(figsize=(7.16, 2.37), layout='constrained')
    for j, (group, name) in enumerate([('selected 40', 'Selected 40'), ('other retained 45', 'Other 45')]):
        counter = Counter(r['evidence_status'] for r in errors if r['corpus_group'] == group)
        left = 0
        for i, (key, label, color) in enumerate(zip(
                statuses, status_labels, [TEAL, '#47708f', '#a1cdc9', '#a58058', '#e1e9ef', '#f2e7da'])):
            value = counter[key]
            ax.barh(j, value, left=left, color=color, height=.48, label=label if j == 0 else None)
            ax.text(left+value/2, j, value, ha='center', va='center',
                    color='white' if i in (0,1) else INK, fontweight='bold')
            left += value
    ax.set(yticks=[0, 1], yticklabels=['Selected 40', 'Other 45'], xlim=(0, 45), xlabel='Reports')
    ax.invert_yaxis()
    ax.spines[['right', 'top', 'left']].set_visible(False)
    ax.tick_params(length=0)
    ax.legend(loc='upper center', bbox_to_anchor=(.47, -.34), ncol=3, frameon=False, fontsize=7.7)
    save(fig, 'shared-error-coverage')

    by_id = {r['report_id']: r for r in errors}
    fig, axes = plt.subplots(1, 2, figsize=(COL, 1.72), sharey=True)
    fig.subplots_adjust(left=.20, right=.995, top=.86, bottom=.20, wspace=.07)
    # Concordant cells stay neutral; the agent-wrong/alternative-right cell carries the colour.
    cell_colors = [['#e3ecef', '#f3f6f7'], [TEAL, '#d9dfe3']]
    for ax, ident, title in zip(axes, ('P18', 'P90'), ('A  Headache (n = 90)', 'B  ADAM run 01 (n = 30)')):
        data = np.array([int(by_id[ident][key+'_observed']) for key in
                         ('both_right', 'agent_only_correct', 'alternative_only_correct', 'both_wrong')]).reshape(2,2)
        assert data.sum() == int(by_id[ident]['n_common'])
        for (i, j), value in np.ndenumerate(data):
            ax.add_patch(plt.Rectangle((j-.47, i-.47), .94, .94, fc=cell_colors[i][j], ec='none'))
            ax.text(j, i, value, ha='center', va='center', fontweight='bold', fontsize=10,
                    color='white' if (i, j) == (1, 0) else INK)
        ax.set(xlim=(-.5, 1.5), ylim=(1.5, -.5), xticks=[0, 1], xticklabels=['Right', 'Wrong'],
               yticks=[0, 1], yticklabels=['Agent\nright', 'Agent\nwrong'])
        ax.set_xlabel('Alternative', fontsize=NOTE, color=MUTED, labelpad=2)
        ax.set_title(title, fontsize=TITLE-.5, loc='left', fontweight='bold', color=INK)
        ax.tick_params(length=0, labelsize=NOTE, labelcolor=INK)
        ax.spines[:].set_visible(False)
    save(fig, 'shared-error-matrices')

    fig, ax = plt.subplots(figsize=(COL, 1.78))
    fig.subplots_adjust(left=.31, right=.97, top=.98, bottom=.22)
    for y, (ident, label) in enumerate([
        ('P12','Delirium risk'), ('P18','Headache red flags'), ('P38','Evidence responses'),
        ('P79','Simulated diagnosis'), ('P90','ADAM run 01')]):
        row = by_id[ident]
        n = int(row['agent_errors'])
        lo, hi = (int(row[key]) for key in ('alternative_only_correct_min','alternative_only_correct_max'))
        color = TEAL if lo == hi else BLUE
        ax.plot([lo/n*100, hi/n*100], [y,y], color=color, lw=2.4, marker='o', markersize=4.2,
                solid_capstyle='round')
        fraction = f'{lo}/{n}' if lo == hi else f'{lo}–{hi} of {n}'
        ax.text(hi/n*100+3 if hi<n else 96.5, y, fraction, color=color, va='center', fontsize=NOTE,
                fontweight='bold', ha='left' if hi<n else 'right')
    ax.set(xlim=(-2, 102), ylim=(4.5, -.5), yticks=range(5),
           yticklabels=['Delirium risk (range)', 'Headache red flags', 'Evidence responses',
                        'Simulated diagnosis', 'ADAM run 01'],
           xticks=[0, 25, 50, 75, 100], xlabel='Agent errors the alternative got right (%)')
    paper_axes(ax)
    ax.tick_params(axis='y', labelcolor=INK)
    save(fig, 'shared-error-ranges')


def frailty_pairs(rows):
    fig, (accuracy, failures) = plt.subplots(1, 2, figsize=(WIDE, 1.95), sharey=True,
                                            gridspec_kw={'width_ratios': [1.25, 1]})
    fig.subplots_adjust(left=.135, right=.99, top=.86, bottom=.21, wspace=.06)
    fields = [('accuracy', accuracy, 'A   Imputed accuracy (%)', 100),
              ('failures', failures, 'B   Missing scores (of 204 patients)', 1)]
    for metric, ax, title, scale in fields:
        for i, row in enumerate(rows):
            single = float(row[f'single_{metric}']) * scale
            agent = float(row[f'agent_{metric}']) * scale
            worse = (agent < single) if metric == 'accuracy' else (agent > single)
            ax.hlines(i, single, agent, color=ORANGE if worse else '#9fc9c5', lw=2.2, zorder=1)
            ax.scatter(single, i, s=22, facecolors='white', edgecolors=BLUE, lw=1, zorder=2,
                       label='Single LLM' if i == 0 else None)
            ax.scatter(agent, i, s=20, color=TEAL, marker='D', zorder=3, label='Agent' if i == 0 else None)
        ax.set_title(title, loc='left', fontsize=TITLE, fontweight='bold', color=INK)
        paper_axes(ax)
    accuracy.set(yticks=range(len(rows)), yticklabels=[row['backbone'] for row in rows])
    accuracy.tick_params(axis='y', labelcolor=INK)
    accuracy.invert_yaxis()
    accuracy.set_xlim(54, 89)
    failures.set_xlim(-2, 45)
    accuracy.text(81.0, 3.0, 'lower with agent', color=ORANGE, fontsize=6.3, ha='right', va='center')
    failures.legend(loc='lower right', ncol=2, frameon=False, fontsize=NOTE, handletextpad=.3)
    save(fig, 'frailty-pairs')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--word-assets',type=Path,help='Also export 300 dpi PNG files for the editable Word manuscript')
    parser.add_argument('--slide-assets', type=Path, help='Also export SVG files for the HTML presentation')
    args = parser.parse_args()
    WORD_ASSETS, SLIDE_ASSETS = args.word_assets, args.slide_assets
    for destination in (WORD_ASSETS, SLIDE_ASSETS):
        if destination is not None:
            destination.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(exist_ok=True)
    reports = records(ROOT / 'docs/research/Selected_Reports_40.csv')
    assert len({r['Paper ID'] for r in reports}) == len(reports) == 40
    selection_flow()
    tree(reports, [('Clinical purpose and inputs', ['D1','D2']),('Output and model', ['D3','D4']),('Agent design and use', ['D5','D6'])], 'taxonomy-clinical', 3.65)
    tree(reports, [('Evaluation and safety', ['D7','D8','D9']),('Comparators', ['D10','D11']),('Deployment reporting', ['D12','D13'])], 'taxonomy-evidence', 3.02)
    task_chart(reports)
    trend(reports, records(HERE / 'publication_dates_2026.csv'))
    evidence_profiles(reports)
    myeloma()
    headache_contrasts(records(HERE / 'headache_benchmark.csv'))
    comparison_tree()
    evidence_trees(reports)
    decision_time()
    audit_figures()
    frailty_pairs(records(HERE / 'frailty_benchmark.csv'))
    medqa = records(HERE / 'medqa_benchmark.csv')
    medqa_resources(medqa)
    medqa_resources(medqa, compact=True)
