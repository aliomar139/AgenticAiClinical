"""Create manuscript figures from the preserved Phase 3 data and Phase 4 flow."""
from pathlib import Path
import json
import re
import textwrap

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
OUT = WORK / 'figures'
OUT.mkdir(exist_ok=True)
A = json.loads((ROOT / 'working/phase3_2026-11-26/analysis.json').read_text(encoding='utf-8'))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.spines.top': False,
                     'axes.spines.right': False, 'svg.fonttype': 'none'})
BLUE, RUST = '#315B7A', '#A86646'


def save(fig, name):
    fig.savefig(OUT / (name + '.png'), dpi=300, bbox_inches='tight', facecolor='white')
    fig.savefig(OUT / (name + '.svg'), bbox_inches='tight', facecolor='white')
    plt.close(fig)


def main():
    import importlib.util
    from reportlab.graphics import renderPDF
    spec = importlib.util.spec_from_file_location('phase4_report_figure', ROOT / 'working/phase4_2026-11-27/build_report.py')
    report = importlib.util.module_from_spec(spec); spec.loader.exec_module(report)
    report.fonts(); drawing = report.diagram()
    for item in drawing.contents:
        if hasattr(item, 'text'):
            item.text = item.text.replace(' See pages 4 and 6.', '')
    doc = pymupdf.open(stream=renderPDF.drawToString(drawing), filetype='pdf')
    doc[0].get_pixmap(matrix=pymupdf.Matrix(3, 3), clip=pymupdf.Rect(30, 28, 565, 785), alpha=False).save(OUT / 'Figure1_PRISMA.png')
    fig, ax = plt.subplots(figsize=(7.0, 4.8))
    ax.set(xlim=(0, 4), ylim=(0, 6)); ax.axis('off')
    ax.add_patch(FancyBboxPatch((.65, 5.35), 2.7, .5, boxstyle='round,pad=0.06', facecolor=BLUE, edgecolor=BLUE))
    ax.text(2, 5.60, 'Clinical LLM agent evidence\n85 selected reports', ha='center', va='center', color='white', fontsize=11)
    branches = [
        ('Clinical context', ['D1 Clinical purpose\nand users', 'D2 Clinical inputs', 'D3 Outputs and\ninteraction']),
        ('System and use', ['D4 Model and\nknowledge', 'D5 Agent design', 'D6 Clinical\nintegration and use']),
        ('Evaluation and safety', ['D7 Study design', 'D8 Outcomes', 'D9 Safety and\noversight']),
        ('Evidence robustness', ['D10 Meaning\npreservation', 'D11 Human-AI error\ncomplementarity', 'D12 Provider\ndiversity', 'D13 Scoring\ndependence', 'D14 Evaluator\ncontext']),
    ]
    for i, (label, dims) in enumerate(branches):
        x = i + .5
        ax.plot([2, 2, x, x], [5.29, 5.1, 5.1, 4.92], color='#8C9CA7', linewidth=.8)
        ax.text(x, 4.70, '\n'.join(textwrap.wrap(label, 19)), ha='center', va='center', fontsize=9.2, fontweight='bold')
        for j, dim in enumerate(dims):
            y = 3.9 - j * .78
            ax.add_patch(FancyBboxPatch((i + .05, y - .25), .90, .53, boxstyle='round,pad=0.04', facecolor='#EDF3F7', edgecolor='#B2C1CC', linewidth=.6))
            ax.text(x, y + .01, dim, ha='center', va='center', fontsize=8.7)
    save(fig, 'Figure2_Taxonomy')

    counts = A['counts']['D1']
    labels, vals = zip(*sorted(counts.items(), key=lambda v: v[1]))
    fig, ax = plt.subplots(figsize=(7, 4.5)); fig.subplots_adjust(left=.40, right=.91)
    ax.barh(range(len(vals)), vals, color=BLUE, height=.64)
    ax.set_yticks(range(len(vals)), labels, fontsize=9)
    ax.set(xlim=(0, 18), xlabel='Reports (one primary task per report; n = 85)')
    for i, v in enumerate(vals): ax.text(v + .15, i, f'{v} ({v/85:.1%})', va='center', fontsize=8.5)
    save(fig, 'Figure3_Clinical_Tasks')

    access = A['access_counts']; palette = ['#315B7A', '#A86646', '#5B8C83', '#7C6B96', '#B9B9B9']
    fig, ax = plt.subplots(figsize=(7, 2.9)); ax.axis('off')
    cells = [label for label, n in access.items() for _ in range(n)]
    assert len(cells) == 85
    for i, label in enumerate(cells):
        ax.add_patch(plt.Rectangle((i % 17, 4-i//17), .88, .88, color=palette[list(access).index(label)]))
    ax.set(xlim=(-.2, 17), ylim=(-1.8, 5))
    for i, (label, n) in enumerate(access.items()):
        x = (i % 2) * 8.8; y = - .55 - (i//2)*.56
        ax.add_patch(plt.Rectangle((x, y-.05), .3, .3, color=palette[i]))
        ax.text(x+.45, y+.09, f'{label}: {n}/85 ({n/85:.1%})', fontsize=8, va='center')
    save(fig, 'Figure4_Data_Access')

    fig, ax = plt.subplots(figsize=(7, 3.6)); fig.subplots_adjust(left=.42, right=.90, bottom=.22)
    labels = ['D10 Meaning preservation', 'D11 Error complementarity', 'D12 Provider\ndiversity', 'D13 Scoring\ndependence', 'D14 Evaluator\ncontext']
    recorded = [85-A['counts'][f'D{i}'].get('Not Reported', 0) for i in range(10, 15)]
    matrix = np.array([[n, 85-n] for n in recorded])
    ax.imshow(matrix, cmap='Blues', vmin=0, vmax=85, aspect='auto')
    ax.set_yticks(range(5), labels, fontsize=9)
    ax.set_xticks([0, 1], ['Any recorded category', 'Not Reported'])
    for (i,j), n in np.ndenumerate(matrix): ax.text(j, i, str(n), ha='center', va='center', color='white' if n>45 else '#20364A', fontsize=12)
    save(fig, 'Figure5_Evidence_Reporting')

    panels = [
        ('P6 Expert concordance', ['Simple\nRAG','Iterative\nRAG','Full\ncontext','Skill\nRAG','Agent'], [71.5,75.7,75.8,79.0,80.1], 'Concordance (%)', (0,100)),
        ('P13 Clinical report accuracy', ['One\nstage','Two\nstages','Three\nstages'], [.7154,.7123,.7038], 'CheXpert F1', (0,1)),
        ('P11 Internal validation', ['Random\nforest','GPT-5 MDT\nand context'], [.7857,.8419], 'AUC', (0,1)),
        ('P99 Calculation errors', ['Llama\nbase','Llama\ntools','GPT\nbase','GPT\ntools'], [88,16,64,4.8], 'Incorrect responses (%)', (0,100)),
    ]
    p99 = next(r for r in A['records'] if r['paper_id']=='P99')
    doc = pymupdf.open(ROOT / p99['pdf_path'])
    source = re.sub(r'\s+', ' ', '\n'.join(p.get_text() for p in doc))
    assert '88%' in source and '16%' in source and '64%' in source and '4.8%' in source
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.2)); fig.subplots_adjust(wspace=.40, hspace=.55, bottom=.12)
    for ax, (title, labels, vals, ylabel, limits) in zip(axes.flat, panels):
        ax.bar(range(len(vals)), vals, color=[BLUE]*(len(vals)-1)+[RUST], width=.65)
        ax.set_xticks(range(len(vals)), labels, fontsize=8)
        ax.set(title=title, ylabel=ylabel, ylim=limits)
        ax.title.set_fontsize(10); ax.yaxis.label.set_size(8.5)
        for i,v in enumerate(vals): ax.text(i, v+(limits[1]*.025), str(v), ha='center', fontsize=8)
    save(fig, 'Figure6_Within_Report_Comparisons')
    (WORK/'figure_data.json').write_text(json.dumps({'D1':counts,'data_access':access,
        'D10_D14_recorded_categories':dict(zip([f'D{i}' for i in range(10,15)],recorded)),
        'comparison_panels':panels},indent=2),encoding='utf-8',newline='\n')
    print('Created six evidence-based manuscript figures.')


if __name__ == '__main__': main()
