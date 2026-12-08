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
mpl.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'text.color': INK,
                     'axes.labelcolor': INK, 'xtick.color': MUTED, 'ytick.color': MUTED,
                     'pdf.fonttype': 42, 'savefig.facecolor': 'white'})


def records(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def medqa_resources(rows, compact=False):
    fig, ax = plt.subplots(figsize=(3.42, 2.42) if compact else (6.8, 2.52), layout='constrained')
    names = ['Llama-4', 'OpenManus', 'MedAssist', 'MedAssist Tool']
    for row, name, color in zip(rows, names, [INK, BLUE, TEAL, '#ad4b23']):
        seconds = float(row['mean_seconds'])
        accuracy = float(row['accuracy_percent'])
        tokens = int(row['mean_tokens'])
        ax.scatter(seconds, accuracy, s=68, color=color, zorder=3)
        rightmost = name == 'MedAssist Tool'
        offset = (-8, 0) if rightmost else (8, -4 if name == 'MedAssist' else 2)
        token_label = f'{tokens / 1000:.1f}k tokens' if compact else f'{tokens:,} tokens'
        ax.annotate(f'{name}\n{token_label}', (seconds, accuracy),
                    xytext=offset, textcoords='offset points',
                    ha='right' if rightmost else 'left', va='center', fontsize=7.1 if compact else 8)
    ax.set(xlim=(28, 75), ylim=(45, 64), yticks=[45, 50, 55, 60],
           xlabel='Mean time per scenario (s)', ylabel='Diagnostic accuracy (%)')
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(color=GRID, linewidth=.6)
    save(fig, 'medqa-resources-compact' if compact else 'medqa-resources')


def save(fig, name):
    fig.savefig(FIGURES / f'{name}.pdf')
    if WORD_ASSETS is not None:
        fig.savefig(WORD_ASSETS / f'{name}.png',dpi=300)
    if SLIDE_ASSETS is not None:
        fig.savefig(SLIDE_ASSETS / f'{name}.svg', format='svg')
    plt.close(fig)


def selection_flow():
    labels = [('542','Records found'),('539','Titles screened'),('262','Abstracts screened'),
              ('237','Reports sought'),('133','Reports assessed'),('85','Retained'),('40','Analysed')]
    fig, ax = plt.subplots(figsize=(7.16,.65))
    fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
    ax.set(xlim=(0,7),ylim=(0,1))
    ax.axis('off')
    for i,(count,label) in enumerate(labels):
        ax.add_patch(plt.Rectangle((i+.055,.11),.89,.78,fc='#eaf4f3' if i<6 else TEAL,ec='none'))
        ax.text(i+.5,.62,count,ha='center',va='center',fontsize=12,fontweight='bold',color=INK if i<6 else 'white')
        ax.text(i+.5,.34,label,ha='center',va='center',fontsize=6.25,color=INK if i<6 else 'white')
        if i<6:
            ax.annotate('',(i+1.05,.5),(i+.945,.5),arrowprops={'arrowstyle':'->','lw':.7,'color':MUTED})
    save(fig,'selection-flow')


def tree(rows, groups, filename, height):
    fig, ax = plt.subplots(figsize=(7.16, height))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(0, 1), ylim=(0, height*72))
    ax.axis('off')
    top = height*72 - 4
    for col, (heading, codes) in enumerate(groups):
        x = .007 + col / 3
        color = (TEAL, BLUE, INK)[col]
        ax.add_patch(plt.Rectangle((x,top-19),.313,19,ec='none',fc=color))
        ax.text(x+.012,top-10,heading,color='white',fontsize=9.4,fontweight='bold',va='center')
        y = top-36
        parent_positions = []
        for code in codes:
            counts = Counter(r[code] for r in rows)
            assert sum(counts.values()) == 40 and '' not in counts
            parent_positions.append(y)
            ax.text(x+.025,y,f'{code}  {DIMENSIONS[code]}',fontsize=8.45,fontweight='bold',va='center')
            leaf_y = [y-13-i*11.6 for i in range(len(counts))]
            ax.plot([x+.029,x+.029],[y-5,leaf_y[-1]],color='#b4c9d3',linewidth=.65)
            for yy, (key, value) in zip(leaf_y, sorted(counts.items(), key=lambda kv:(kv[0]=='Not Reported', -kv[1], kv[0]))):
                ax.plot([x+.029,x+.041],[yy,yy],color='#b4c9d3',linewidth=.65)
                ax.text(x+.047,yy,SHORT_LEAVES.get(key,key),fontsize=8,va='center')
                ax.text(x+.306,yy,str(value),color=color,ha='right',fontsize=8.3,va='center',fontweight='bold')
            y = leaf_y[-1]-17
        assert y >= -6
        ax.plot([x+.010,x+.010],[top-19,parent_positions[-1]],color=color,linewidth=.7)
        for yy in parent_positions:
            ax.plot([x+.010,x+.021],[yy,yy],color=color,linewidth=.7)
    save(fig, filename)


def task_chart(rows):
    fig, ax = plt.subplots(figsize=(3.45, 1.89))
    fig.subplots_adjust(left=.46, right=.98, bottom=.22, top=.995)
    counts = Counter(r['D1'] for r in rows)
    vals = [counts[task] for task in reversed(TASKS)]
    ax.barh(list(reversed(TASKS.values())), vals, color=list(reversed(COLORS)), height=.61)
    for n, v in enumerate(vals):
        ax.text(v+.22, n, str(v), va='center', fontweight='bold', fontsize=6.8)
    ax.set(xlim=(0, 10), xticks=range(0, 11, 2), xlabel='Selected reports')
    ax.xaxis.label.set_size(7)
    ax.tick_params(axis='both', length=0, labelsize=6.6)
    ax.grid(axis='x', color=GRID, lw=.65)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    save(fig, 'clinical-tasks')


def trend(rows, dates):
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
    fig, ax = plt.subplots(figsize=(7.4, 2.85))
    fig.subplots_adjust(left=.11, right=.97, bottom=.32, top=.92)
    cutoff_x = 11 + 13/30
    ax.axvspan(cutoff_x, 12.5, color='#eef2f5', zorder=0)
    stop = {'marker': 'o', 'markersize': 2.8, 'linewidth': 1.55}
    styles = ['-', '--', '-.', ':', '-', '--', '-.', ':', '--', '-.']
    for i, (task, label) in enumerate(TASKS.items()):
        nums = [counts[task, month] for month in range(1, 12)]
        ax.plot(range(1, 12), nums, color=COLORS[i], linestyle=styles[i], **stop, label=label)
    ax.axvline(cutoff_x, ls='--', lw=1, color=MUTED)
    ax.text(cutoff_x-.07, .97, '13 Nov cutoff', transform=ax.get_xaxis_transform(), ha='right', va='top', fontsize=8, color=MUTED)
    ax.set(xlim=(.55, 12.48), ylim=(-.12, max(counts.values())+.7), xticks=range(1, 13),
           xticklabels=list(calendar.month_abbr)[1:], yticks=range(max(counts.values())+1), ylabel='Published reports')
    ax.grid(axis='y', color=GRID, lw=.65)
    ax.set_axisbelow(True)
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color(GRID)
    ax.tick_params(axis='both', length=0, labelsize=8)
    ax.legend(loc='upper center', bbox_to_anchor=(.50, -.17), ncol=3, frameon=False, fontsize=7.1, handlelength=2.8)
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
    fig, ax = plt.subplots(figsize=(3.45,1.72))
    fig.subplots_adjust(left=.33, right=.945, top=.98, bottom=.26)
    labels = ['Skill-guided agent', 'Skill RAG', 'Full context', 'Iterative RAG', 'Simple RAG']
    values = [80.1, 79.0, 75.8, 75.7, 71.5]
    ax.barh(labels, values, height=.55, color=[TEAL]+[BLUE]*4)
    for label,value in zip(labels, values):
        ax.text(value-2.4,label,f'{value:.1f}%',va='center',ha='right',color='white',
                fontsize=7.5,fontweight='bold')
    ax.set(xlim=(0,100), xticks=np.arange(0,101,25), xlabel='Expert concordance (%)')
    ax.invert_yaxis()
    ax.xaxis.label.set_size(8)
    ax.tick_params(axis='both', length=0, labelsize=7.5)
    ax.spines[:].set_visible(False)
    ax.grid(axis='x',color=GRID,linewidth=.65)
    ax.set_axisbelow(True)
    save(fig,'myeloma-comparison')


def headache_contrasts(rows):
    question = [round(float(r['multi_question'])-float(r['single_question']),3) for r in rows]
    guideline = [round(float(r['multi_guideline'])-float(r['single_guideline']),3) for r in rows]
    assert len(rows) == 5 and sum(v>0 for v in question) == 1 and all(v>0 for v in guideline)
    fig, ax = plt.subplots(figsize=(7.16,2.44))
    fig.subplots_adjust(left=.16, right=.98, top=.86, bottom=.23)
    places = np.arange(len(rows))
    for counts,offset,color,label in (
        (question,-.18,BLUE,'Question-only prompt'), (guideline,.18,TEAL,'Guideline prompt')
    ):
        ax.barh(places+offset,counts,height=.29,color=color,label=label)
        for y,value in zip(places+offset,counts):
            ax.text(value+(.004 if value>0 else -.004), y, f'{value:+.3f}', color=color,
                    ha='left' if value>0 else 'right', va='center', fontsize=7.7)
    ax.axvline(0, lw=.9, color=MUTED)
    ax.set(yticks=places, yticklabels=[r['backbone'] for r in rows], xlim=(-.23,.162),
           xticks=[-.20,-.15,-.10,-.05,0,.05,.10,.15], xlabel='Change in macro F1')
    ax.invert_yaxis()
    ax.xaxis.label.set_size(9)
    ax.tick_params(axis='both', length=0,labelsize=8.5)
    ax.spines[:].set_visible(False)
    ax.grid(axis='x', color=GRID, linewidth=.6)
    ax.set_axisbelow(True)
    ax.legend(loc='lower center', bbox_to_anchor=(.50,1.01), ncol=2, frameon=False, fontsize=8.2,
              handlelength=1.5, columnspacing=2)
    save(fig,'headache-bars')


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
    fig, ax = tree_canvas(2.28)
    tree_node(ax,.50,.88,.66,.15,'Do the arms share cases, endpoint and scoring?',dark=True)
    branch(ax,.50,.80,.61,[.177,.658])
    tree_node(ax,.177,.51,.31,.19,'No. Report each result\nwith its own test conditions.')
    tree_node(ax,.658,.51,.57,.19,'Yes. Are the backbone and permitted sources\nalso held fixed?')
    branch(ax,.658,.41,.24,[.481,.822])
    tree_node(ax,.481,.135,.322,.19,'Yes. Compare workflows\nor components.')
    tree_node(ax,.822,.135,.322,.19,'No. Compare the\ncomplete systems.')
    save(fig,'comparison-tree')


def count_tree(total,groups,filename,root_label,height=2.10):
    fig, ax = tree_canvas(height)
    step = 1/len(groups)
    positions = [(i+.5)*step for i in range(len(groups))]
    tree_node(ax,.50,.89,.48,.15,f'{root_label}  ({total})',dark=True)
    branch(ax,.50,.81,.64,positions)
    for x,(label,leaves) in zip(positions,groups):
        tree_node(ax,x,.55,step-.037,.17,f'{label}  ({sum(v for _,v in leaves)})',size=8.45)
        stem = x-step/2+.027
        y = [.355-i*.124 for i in range(len(leaves))]
        ax.plot([stem,stem],[.461,y[-1]],color='#8198a8',lw=.8)
        for (leaf,n),yy in zip(leaves,y):
            ax.plot([stem,stem+.037],[yy,yy],color='#8198a8',lw=.8)
            ax.text(stem+.043,yy,leaf,va='center',fontsize=8)
            ax.text(x+step/2-.031,yy,str(n),ha='right',va='center',
                    color=TEAL,fontweight='bold',fontsize=9)
    assert sum(v for _,leaves in groups for _,v in leaves)==total
    save(fig,filename)


def evidence_trees(reports):
    controlled = 'Same-model baseline or ablation'
    swapped = 'Same system run on several LLMs'
    compare = Counter((r['D10']==controlled,r['D11']==swapped) for r in reports)
    count_tree(len(reports), [
        ('Same-model baseline or ablation', [
            ('Backbone swapped',compare[True,True]),
            ('No swap shown',compare[True,False])]),
        ('No same-model baseline or ablation', [
            ('Backbone swapped',compare[False,True]),
            ('No swap shown',compare[False,False])]),
    ], 'comparator-coverage-tree', 'Selected reports', 1.80)

    safety = Counter((r['D6'],r['D9']) for r in reports)
    stages = [
        ('Retrospective evaluation','Retrospective'),
        ('Clinician case evaluation','Clinician case'),
        ('Prospective silent evaluation','Prospective silent'),
        ('Clinical practice','Clinical practice'),
    ]
    states = [
        ('Safety or error outcomes measured','Measured'),
        ('Safeguards described','Safeguards only'),
        ('Not Reported','Unreported'),
    ]
    count_tree(len(reports), [
        (name,[(short,safety[stage,state]) for state,short in states]) for stage,name in stages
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

    fig, ax = plt.subplots(figsize=(3.42, 1.40), layout='constrained')
    ax.barh(['Retained', 'Eligible', 'Staged or interactive', 'Action scored'], counts,
            color=[GRID, BLUE, '#559b97', TEAL], height=.67)
    for i, count in enumerate(counts):
        ax.text(count+2, i, str(count), va='center', fontweight='bold')
    ax.set(xlim=(0, 96), xticks=[])
    ax.invert_yaxis()
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, labelsize=8)
    save(fig, 'decision-audit-compact')

    fig, ax = plt.subplots(figsize=(7.16, 2.12), layout='constrained')
    count_matrix = np.zeros((3, 2), dtype=int)
    for i, design in enumerate(staged_designs):
        matches = {r['Report ID'] for r in staged if r['Patient information design'] == design}
        actions = {r['Report ID'] for r in clinical_action if r['Patient information design'] == design}
        count_matrix[i] = len(matches - actions), len(actions)
    assert count_matrix.tolist() == [[3, 0], [5, 4], [1, 1]]
    ax.imshow(count_matrix, cmap='BuGn', vmin=0, vmax=6, aspect='auto')
    ax.set(xticks=[0, 1], xticklabels=['Without an action score', 'With an action score'],
           yticks=[0, 1, 2], yticklabels=['Staged inputs', 'Simulated interaction', 'Real interaction'])
    ax.tick_params(length=0)
    for (i, j), value in np.ndenumerate(count_matrix):
        ax.text(j, i, value, ha='center', va='center', fontsize=14,
                color='white' if value >= 4 else INK, fontweight='bold')
    ax.spines[:].set_visible(False)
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

    fig, ax = plt.subplots(figsize=(3.42, 2.12), layout='constrained')
    for key, label, color, marker in [
        ('accuracy_among_definite_percent', 'Among definite answers', BLUE, 's'),
        ('correct_definite_percent', 'Across all assignments', TEAL, 'o'),
    ]:
        ax.plot(x, [float(row[key]) for row in stages], color=color, marker=marker,
                lw=1.7, markersize=4, label=label)
    ax.set(ylim=(0, 123), ylabel='Correct (%)', yticks=[0, 25, 50, 75, 100], xticks=list(x),
           xticklabels=['History', '+ Markers', '+ HLA-B27', '+ MRI'])
    ax.legend(loc='upper center', ncol=2, frameon=False, fontsize=7.3, columnspacing=.8)
    ax.tick_params(labelsize=8)
    ax.spines[['right', 'top']].set_visible(False)
    ax.grid(axis='y', color=GRID)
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
    fig, axes = plt.subplots(1, 2, figsize=(7.16, 2.15), layout='constrained')
    for ax, ident, title in zip(axes, ('P18', 'P90'), ('A  Headache red flags (90 vignettes)',
                                                    'B  ADAM run 01 (30 samples)')):
        data = np.array([int(by_id[ident][key+'_observed']) for key in
                         ('both_right', 'agent_only_correct', 'alternative_only_correct', 'both_wrong')]).reshape(2,2)
        assert data.sum() == int(by_id[ident]['n_common'])
        ax.imshow(data, cmap='BuGn', vmin=0, vmax=data.max()*1.15, aspect='auto')
        for (i, j), value in np.ndenumerate(data):
            ax.text(j, i, value, ha='center', va='center', fontweight='bold', fontsize=14,
                    color='white' if value >= .68*data.max() else INK)
        ax.set(xticks=[0,1], xticklabels=['Alternative right', 'Alternative wrong'],
               yticks=[0,1], yticklabels=['Agent right', 'Agent wrong'])
        ax.set_title(title, fontsize=9.5, loc='left', fontweight='bold')
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
    save(fig, 'shared-error-matrices')

    fig, ax = plt.subplots(figsize=(7.16, 2.48), layout='constrained')
    for y, (ident, label) in enumerate([
        ('P12','Delirium risk'), ('P18','Headache red flags'), ('P38','Evidence responses'),
        ('P79','Simulated diagnosis'), ('P90','ADAM run 01')]):
        row = by_id[ident]
        n = int(row['agent_errors'])
        lo, hi = (int(row[key]) for key in ('alternative_only_correct_min','alternative_only_correct_max'))
        color = TEAL if lo == hi else BLUE
        ax.plot([lo/n*100, hi/n*100], [y,y], color=color, lw=2.2, marker='o', markersize=4.5)
        fraction = f'{lo}/{n}' if lo == hi else f'{lo}–{hi}/{n}'
        ax.text(hi/n*100+2.5 if hi<n else 97, y, fraction, color=color, va='center',
                ha='left' if hi<n else 'right')
        ax.text(-3, y, label, ha='right', va='center', clip_on=False)
    ax.set(xlim=(-1, 102), yticks=[], xlabel='Agent errors the alternative handled correctly (%)')
    ax.invert_yaxis()
    ax.spines[['right', 'top', 'left']].set_visible(False)
    ax.grid(axis='x', color=GRID)
    save(fig, 'shared-error-ranges')


def frailty_pairs(rows):
    fig, (accuracy, failures) = plt.subplots(1, 2, figsize=(7.16, 2.4), sharey=True,
                                            gridspec_kw={'width_ratios': [1.2, 1]},
                                            layout='constrained')
    fields = [('accuracy', accuracy, 'Imputed accuracy (%)', 100),
              ('failures', failures, 'Missing scores out of 204', 1)]
    for metric, ax, title, scale in fields:
        for i, row in enumerate(rows):
            single = float(row[f'single_{metric}']) * scale
            agent = float(row[f'agent_{metric}']) * scale
            ax.hlines(i, single, agent, color=MUTED, lw=1.1)
            ax.scatter(single, i, s=25, facecolors='none', edgecolors=BLUE,
                       label='Single LLM' if i == 0 else None)
            ax.scatter(agent, i, s=20, color=TEAL, marker='D',
                       label='Agent' if i == 0 else None)
        ax.set_xlabel(title)
        ax.set_axisbelow(True)
        ax.grid(axis='x', color=GRID)
        ax.spines[['top', 'right', 'left']].set_visible(False)
        ax.tick_params(axis='y', length=0)
    accuracy.set(yticks=range(len(rows)), yticklabels=[row['backbone'] for row in rows])
    accuracy.invert_yaxis()
    accuracy.set_xlim(54, 89)
    failures.set_xlim(-2, 45)
    handles, labels = failures.get_legend_handles_labels()
    fig.legend(handles, labels, loc='outside upper right', ncol=2, frameon=False, fontsize=8)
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
