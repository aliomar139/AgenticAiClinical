"""Rebuild charts_34/ (eight PNG charts and chart_counts.csv) from the new-dimensions workbook.

Usage, from the repository root:
    python tools/build_dimension_charts.py
"""

import csv
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import openpyxl

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / 'Agentic_AI_Clinical/New_Dimensions_Data_Models_Metrics_34_12months.xlsx'
OUT = ROOT / 'Agentic_AI_Clinical/charts_34'
SIZE_ORDER = ['<100', '100–999', '1,000–9,999', '≥10,000', 'not found']


def column(wb, sheet, header, multi=False):
    ws = wb[sheet]
    heads = [c.value for c in ws[1]]
    i = heads.index(header)
    values = [ws.cell(r, i + 1).value for r in range(2, ws.max_row + 1) if ws.cell(r, 1).value]
    assert len(values) == 34, (sheet, header, len(values))
    if multi:
        return [part.strip() for v in values for part in str(v).split(';') if part.strip()]
    return [str(v) for v in values]


def bars(name, title, counts, note, order=None):
    items = [(k, counts[k]) for k in order if k in counts] if order else counts.most_common()
    fig, ax = plt.subplots(figsize=(10, max(3, .42 * len(items) + 1.4)))
    labels, values = zip(*items)
    ax.barh(range(len(items)), values, color='#2b6f9e')
    ax.set_yticks(range(len(items)), labels)
    ax.invert_yaxis()
    for y, v in enumerate(values):
        ax.text(v + .1, y, str(v), va='center', fontsize=9)
    ax.spines[['top', 'right']].set_visible(False)
    ax.set_xlabel('Reports')
    fig.suptitle(title, x=.01, ha='left', fontweight='bold')
    ax.set_title(note, loc='left', fontsize=9, color='#475569')
    fig.tight_layout()
    fig.savefig(OUT / f'{name}.png', dpi=200)
    plt.close(fig)
    return [(name, k, '', v) for k, v in items]


def main():
    wb = openpyxl.load_workbook(WORKBOOK, data_only=True)
    rows = []
    rows += bars('data_access', 'Access to the evaluated data', Counter(column(wb, '2 Datasets', 'Access')),
                 '34 reports · one category per report')
    rows += bars('dataset_size', 'Size of the largest evaluation set', Counter(column(wb, '2 Datasets', 'Size group')),
                 '34 reports · units differ (patients, cases, calls, questions) and are not summed', SIZE_ORDER)
    rows += bars('data_country', 'Country of the evaluated data', Counter(column(wb, '2 Datasets', 'Country of data')),
                 '34 reports · from explicit data-source statements, not author affiliation')
    rows += bars('data_source', 'Type of evaluated data source', Counter(column(wb, '2 Datasets', 'Data source type')),
                 '34 reports · one category per report')
    rows += bars('model_reason', 'Stated reason for the model choice',
                 Counter(column(wb, '3 Models and rationale', 'Reason group')), '34 reports · not found is a reporting gap')
    rows += bars('models', 'Named model families', Counter(column(wb, '3 Models and rationale', 'Named families (chart; multiple)', True)),
                 'Multi-label: a report can name several families')
    rows += bars('metric_families', 'Outcome metric families',
                 Counter(column(wb, '4 Metrics by family', 'Metric families (multiple)', True)),
                 'Multi-label: a report can use several families')
    settings = column(wb, '5 Setting, people, I-O', 'Care setting / context')
    people = column(wb, '5 Setting, people, I-O', 'People who took part')
    pairs = Counter(zip(settings, people))
    srows, pcols = sorted(set(settings)), sorted(set(people), key=lambda p: (p == 'not found', p))
    grid = [[pairs[(s, p)] for p in pcols] for s in srows]
    fig, ax = plt.subplots(figsize=(13, .55 * len(srows) + 2.4))
    ax.imshow(grid, cmap='Blues', aspect='auto')
    ax.set_xticks(range(len(pcols)), pcols, rotation=35, ha='right', fontsize=9)
    ax.set_yticks(range(len(srows)), srows, fontsize=9)
    for i, line in enumerate(grid):
        for j, v in enumerate(line):
            ax.text(j, i, v, ha='center', va='center', color='white' if v > 4 else '#163047', fontsize=9)
    fig.suptitle('Care setting × evaluation participants', x=.01, ha='left', fontweight='bold')
    ax.set_title('34 reports · exact combinations; setting is the clinical context, not the stage of use (D6)',
                 loc='left', fontsize=9, color='#475569')
    fig.tight_layout()
    fig.savefig(OUT / 'setting_people.png', dpi=200)
    plt.close(fig)
    rows += [('setting_people', s, p, pairs[(s, p)]) for s in srows for p in pcols]
    with open(OUT / 'chart_counts.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Chart', 'Category', 'Secondary category', 'Count'])
        w.writerows(rows)
    print(len(rows), 'count rows; 8 charts written to', OUT)


if __name__ == '__main__':
    main()
