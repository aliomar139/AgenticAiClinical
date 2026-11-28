"""Draw the taxonomy decomposition figures for the 40 selected reports and write their data.

Usage (from the repository root):
    python tools/build_taxonomy_document.py <output_dir>
    node tools/build_taxonomy_document.js <output_dir> Agentic_AI_Clinical/paper/Taxonomy_Decomposition_40_Reports.docx

The first step reads Agentic_AI_Clinical/Full_taxonomy.xlsx and writes taxonomy_data.json and one PNG per figure
into <output_dir>. The second step builds the Word document from those files (requires the npm package `docx`).
"""
import json
import re
import sys
import textwrap
from collections import OrderedDict
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, PathPatch
from matplotlib.path import Path as MPath
import openpyxl
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'Agentic_AI_Clinical/Full_taxonomy.xlsx'

# Palette: "Research Lab / University Department" profile (institutional navy, blue, amber) plus teal.
SECTIONS = OrderedDict([
    ('Clinical context', {'dims': ['D1', 'D2', 'D3'], 'color': '#1E3A5F', 'tint': '#DCE5F0'}),
    ('System and use', {'dims': ['D4', 'D5', 'D6'], 'color': '#1D4ED8', 'tint': '#DBE7FE'}),
    ('Evaluation and safety', {'dims': ['D7', 'D8', 'D9'], 'color': '#0F766E', 'tint': '#D5F0EC'}),
    ('Model and comparison reporting', {'dims': ['D10', 'D11', 'D12', 'D13'], 'color': '#A16207', 'tint': '#F6EBD3'}),
])
INK, MUTED, BORDER, LEAF, NR = '#0F172A', '#475569', '#CBD5E1', '#F8FAFC', '#64748B'
FONT = 'Calibri'

# Clinical specialty: descriptive grouping by the report's clinical setting (not a coded dimension).
SPECIALTY = OrderedDict([
    ('Oncology and hematology', [('Hematology', ['P6', 'P17']), ('Medical and surgical oncology', ['P26', 'P33', 'P98']),
                                 ('Surgical oncology (preoperative frailty)', ['P21']), ('Radiation oncology', ['P56']),
                                 ('Thoracic oncology (lung cancer risk)', ['P68'])]),
    ('General and multi-specialty hospital care', [('Multi-specialty diagnosis', ['P10', 'P67']), ('General medicine', ['P23', 'P38']),
                                                   ('Internal medicine (hospital summaries)', ['P25']),
                                                   ('Hospital admission diagnosis', ['P50']), ('Hospital order sets', ['P92'])]),
    ('Internal medicine and chronic disease', [('Endocrinology (diabetes)', ['P8']), ('General medicine (management)', ['P20']),
                                               ('Gastroenterology and hepatology', ['P22', 'P36', 'P83']),
                                               ('Nephrology', ['P30']), ('Rheumatology', ['P31'])]),
    ('Emergency, prehospital and critical care', [('Critical care', ['P12', 'P24']), ('Vascular emergencies', ['P9']),
                                                  ('Neurology (acute stroke)', ['P15']), ('Emergency medical services', ['P43'])]),
    ('Imaging and diagnostic services', [('Ophthalmology', ['P14', 'P35']), ('Radiology', ['P13', 'P29']),
                                         ('Audiology', ['P7'])]),
    ('Neurology and psychiatry', [('Neurology (headache)', ['P18']), ('Neurology (electrodiagnosis)', ['P37']),
                                  ('Vestibular disorders', ['P41']), ('Psychiatry', ['P69'])]),
    ('Surgery, procedures and transplantation', [('Cardiac surgery', ['P11']), ('Interventional cardiology', ['P16']),
                                                 ('Organ transplantation', ['P57'])]),
    ("Women's health", [('Gynecology', ['P45'])]),
])


def pnum(p):
    return int(p[1:])


def read_book():
    wb = openpyxl.load_workbook(BOOK, read_only=True, data_only=True)
    ft = list(wb['Full taxonomy'].iter_rows(values_only=True))
    ids = [v for v in ft[0][5:] if v and re.fullmatch(r'P\d+', str(v))]
    col = {p: 5 + i for i, p in enumerate(ids)}
    defs = {r[0]: r for r in wb['Definitions'].iter_rows(min_row=6, values_only=True) if r[0]}
    dims = OrderedDict()
    for i in range(13):
        code = f'D{i + 1}'
        row = ft[10 + 2 * i]
        assert row[1] == code, (code, row[1])
        values = {p: row[col[p]] for p in ids}
        d = defs[code]
        dims[code] = {'code': code, 'name': d[1], 'definition': d[2], 'categories_text': d[3], 'rule': d[4],
                      'rqs': d[5], 'values': values}
    reg = list(wb['Registry'].iter_rows(values_only=True))
    head = list(reg[4])
    index = {}
    for r in reg[5:]:
        if r[0] in col:
            rec = dict(zip(head, r))
            first = str(rec['Authors']).split(';')[0].strip()
            surname = first.split()[-1] if first else ''
            index[r[0]] = {'id': r[0], 'title': rec['Published title'], 'year': rec['Year'], 'first_author': surname,
                           'authors_n': len(str(rec['Authors']).split(';')), 'venue': rec['Publication'],
                           'doi': rec['DOI'], 'task': rec['Task group']}
    assert sorted(index) == sorted(ids) and len(ids) == 40
    return ids, dims, index


def is_nr(label):
    return str(label).lower().startswith('not reported')


def categories(dim):
    groups = OrderedDict()
    for p, v in dim['values'].items():
        groups.setdefault(v, []).append(p)
    items = [(k, sorted(v, key=pnum)) for k, v in groups.items()]
    items.sort(key=lambda kv: (is_nr(kv[0]), -len(kv[1]), kv[0]))
    return items


# ----------------------------------------------------------------------------------------------------------- drawing
def wrap(text, width):
    return textwrap.wrap(str(text), width=width, break_long_words=False) or ['']


def leaf_lines(papers, chars):
    return textwrap.wrap(', '.join(papers), width=chars, break_long_words=False)


def draw_tree(tree, path, root_color, root_tint, title_lines):
    """tree = {'label': str, 'children': [node]}; node has 'label' and either 'papers' or 'children'."""
    depth = 1
    def d(n, k=0):
        return k if 'papers' in n else max(d(c, k + 1) for c in n['children'])
    depth = d(tree)                               # number of internal levels below the root (1 or 2)
    W = 6.6
    if depth == 1:
        cols = [(0.05, 1.30), (1.60, 2.05)]
    else:
        cols = [(0.05, 1.00), (1.25, 1.65), (3.15, 1.95)]
    leaf_x = cols[-1][0] + cols[-1][1] + 0.24
    leaf_w = W - leaf_x - 0.05
    chars = max(18, int(leaf_w * 17.0))
    lh, pad, gap = 0.128, 0.058, 0.065

    leaves = []
    def collect(n, level):
        if 'papers' in n:
            lines = leaf_lines(n['papers'], chars)
            h = len(lines) * lh + 2 * pad
            node_lines = wrap(f"{n['label']} ({len(n['papers'])})", int(cols[level][1] * 15.5))
            h = max(h, len(node_lines) * lh + 2 * pad)
            leaves.append((n, lines, h, node_lines))
            n['_h'] = h
        else:
            for c in n['children']:
                collect(c, level + 1)
    for c in tree['children']:
        collect(c, 1)
    total = sum(h for _, _, h, _ in leaves) + gap * (len(leaves) - 1)
    # extra spacing between top-level groups
    groups = len(tree['children'])
    total += 0.08 * (groups - 1)
    H = total + 0.22
    fig = plt.figure(figsize=(W, H), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    plt.rcParams['font.family'] = FONT

    y = 0.11
    def place(n, level):
        nonlocal y
        if 'papers' in n:
            n['_y0'], n['_y1'] = y, y + n['_h']; y += n['_h'] + gap
        else:
            for c in n['children']:
                place(c, level + 1)
            n['_y0'], n['_y1'] = n['children'][0]['_y0'], n['children'][-1]['_y1']
        n['_yc'] = (n['_y0'] + n['_y1']) / 2
    for i, c in enumerate(tree['children']):
        if i:
            y += 0.08
        place(c, 1)
    tree['_yc'] = (tree['children'][0]['_y0'] + tree['children'][-1]['_y1']) / 2

    def box(x, yc, w, lines, fill, edge, color, bold=False, dashed=False, italic=False, size=8.2, align='center'):
        h = len(lines) * lh + 2 * pad
        p = FancyBboxPatch((x, yc - h / 2), w, h, boxstyle='round,pad=0,rounding_size=0.06', fc=fill, ec=edge,
                           lw=0.9 if not dashed else 1.0, ls=(0, (3, 2)) if dashed else '-')
        ax.add_patch(p)
        tx = x + w / 2 if align == 'center' else x + 0.08
        ax.text(tx, yc, '\n'.join(lines), ha=align, va='center', fontsize=size, color=color,
                fontweight='bold' if bold else 'normal', style='italic' if italic else 'normal', linespacing=1.18)
        return h

    def link(x0, y0, x1, y1):
        mx = (x0 + x1) / 2
        verts = [(x0, y0), (mx, y0), (mx, y1), (x1, y1)]
        ax.add_patch(PathPatch(MPath(verts, [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4]),
                               fc='none', ec='#94A3B8', lw=0.8))

    rx, rw = cols[0]
    box(rx, tree['_yc'], rw, title_lines, root_color, root_color, '#FFFFFF', bold=True, size=8.8)

    def render(n, level, parent_xy):
        x, w = cols[level]
        nr = is_nr(n['label'])
        count = len(n['papers']) if 'papers' in n else sum(len(l[0]['papers']) for l in leaves if _under(l[0], n))
        lines = wrap(f"{n['label']} ({count})", int(w * 15.5))
        link(parent_xy[0], parent_xy[1], x, n['_yc'])
        if nr:
            box(x, n['_yc'], w, lines, '#FFFFFF', NR, MUTED, dashed=True, italic=True)
        else:
            box(x, n['_yc'], w, lines, root_tint, root_color, INK, bold=(level == 1 and depth == 2))
        if 'papers' in n:
            ll = leaf_lines(n['papers'], chars)
            link(x + w, n['_yc'], leaf_x, n['_yc'])
            box(leaf_x, n['_yc'], leaf_w, ll, LEAF if not nr else '#FFFFFF', BORDER if not nr else NR, INK,
                dashed=nr, size=8.0, align='left')
        else:
            for c in n['children']:
                render(c, level + 1, (x + w, n['_yc']))

    def _under(leaf, node):
        if leaf is node:
            return True
        return any(_under(leaf, c) for c in node.get('children', []))

    for c in tree['children']:
        render(c, 1, (rx + rw, tree['_yc']))
    fig.savefig(path, dpi=300, facecolor='white')
    plt.close(fig)
    return round(W, 2), round(H, 2)


def draw_overview(dims, path, present):
    W = 6.6
    rows = sum(len(s['dims']) for s in SECTIONS.values())
    lh = 0.36
    H = rows * lh + 0.10 * (len(SECTIONS) - 1) + 0.3
    fig = plt.figure(figsize=(W, H), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    plt.rcParams['font.family'] = FONT
    root_x, root_w, sec_x, sec_w, dim_x, dim_w = 0.05, 1.15, 1.45, 1.80, 3.55, 3.00
    def rbox(x, yc, w, h, text, fc, ec, color, bold=False, size=8.4, align='center'):
        ax.add_patch(FancyBboxPatch((x, yc - h / 2), w, h, boxstyle='round,pad=0,rounding_size=0.06', fc=fc, ec=ec, lw=0.9))
        ax.text(x + w / 2 if align == 'center' else x + 0.09, yc, text, ha=align, va='center', fontsize=size, color=color,
                fontweight='bold' if bold else 'normal', linespacing=1.15)
    def link(x0, y0, x1, y1):
        mx = (x0 + x1) / 2
        ax.add_patch(PathPatch(MPath([(x0, y0), (mx, y0), (mx, y1), (x1, y1)],
                                     [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4]), fc='none', ec='#94A3B8', lw=0.8))
    y = 0.15
    sec_pos = []
    for si, (sname, s) in enumerate(SECTIONS.items()):
        if si:
            y += 0.10
        ys = []
        for code in s['dims']:
            yc = y + lh / 2
            label = f"{code}  {dims[code]['name']}"
            rbox(dim_x, yc, dim_w, lh - 0.07, label, s['tint'], s['color'], INK, size=8.2, align='left')
            ax.text(dim_x + dim_w - 0.09, yc, f"{present[code]}/40", ha='right', va='center', fontsize=8.0, color=MUTED)
            ys.append(yc); y += lh
        yc = (ys[0] + ys[-1]) / 2
        sec_pos.append(yc)
        rbox(sec_x, yc, sec_w, 0.46, chr(10).join(wrap(sname, 20)), s['color'], s['color'], '#FFFFFF', bold=True, size=8.4)
        for v in ys:
            link(sec_x + sec_w, yc, dim_x, v)
    ryc = (sec_pos[0] + sec_pos[-1]) / 2
    rbox(root_x, ryc, root_w, 0.62, 'Clinical LLM\nagent taxonomy\n(40 reports)', INK, INK, '#FFFFFF', bold=True, size=8.6)
    for v in sec_pos:
        link(root_x + root_w, ryc, sec_x, v)
    fig.savefig(path, dpi=300, facecolor='white'); plt.close(fig)
    return round(W, 2), round(H, 2)


def read_country_date(ids):
    import csv
    rows = {r['Paper ID']: r for r in csv.DictReader(open(ROOT / 'docs/research/Report_Country_Date.csv', encoding='utf-8'))}
    assert sorted(rows) == sorted(ids)
    return rows


def read_mechanisms(ids):
    ws = openpyxl.load_workbook(ROOT / 'Agentic_AI_Clinical/Full_taxonomy_Form.xlsx', read_only=True).active
    rows = list(ws.iter_rows(values_only=True))
    col = {rows[0][c]: c for c in range(5, len(rows[0])) if rows[0][c] in ids}
    feats = ['Adaptation', 'Planning', 'Memory', 'Tools', 'Collaboration', 'Human control', 'Privacy and safety']
    out = {}
    for r in rows[100:125]:
        if r[2] in feats:
            out[r[2]] = {p: r[col[p]] == 'Yes' for p in ids}
    assert list(out) == feats, list(out)
    return out


D6_ORDER = ['Retrospective evaluation', 'Clinician case evaluation', 'Prospective silent evaluation', 'Clinical practice']
CHART = {'D1': 'hbar', 'D2': 'hbar', 'D3': 'hbar', 'D4': 'donut', 'D5': 'columns', 'D6': 'ordinal', 'D7': 'donut',
         'D8': 'hbar', 'D9': 'donut', 'D10': 'donut', 'D11': 'hbar', 'D12': 'donut', 'D13': 'quadrant'}
CHART_NAME = {'hbar': 'Horizontal bar chart', 'donut': 'Donut chart', 'columns': 'Column chart', 'ordinal': 'Ordered column chart',
              'quadrant': 'Two-by-two matrix'}


def main(out):
    import taxonomy_charts as tc
    out.mkdir(parents=True, exist_ok=True)
    ids, dims, index = read_book()
    section_of = {d: (n, s) for n, s in SECTIONS.items() for d in s['dims']}
    present = {}
    for code, dim in dims.items():
        cats = categories(dim)
        if code == 'D10':
            present[code] = sum(len(p) for c, p in cats if c != 'No baseline without the agent design')
        elif code == 'D11':
            present[code] = sum(len(p) for c, p in cats if c in ('Same system run on several LLMs', 'Several LLMs, not swapped within one system'))
        else:
            present[code] = sum(len(p) for c, p in cats if not is_nr(c))
    figures = []

    def add(key, path, kind):
        w, h = tc.size_of(path)
        figures.append({'key': key, 'file': path.name, 'w': w, 'h': h, 'kind': kind})

    # overview tree and coverage lollipop
    draw_overview(dims, out / 'fig_overview.png', present)
    add('overview', out / 'fig_overview.png', 'Tree diagram')
    rows = [(f"{c}  {dims[c]['name']}", present[c], section_of[c][1]['color']) for c in dims]
    tc.lollipop(rows, out / 'fig_coverage.png')
    add('coverage', out / 'fig_coverage.png', 'Lollipop chart')

    # landscape: map, timeline, specialty treemap
    cd = read_country_date(ids)
    countries = {}
    for p in ids:
        countries[cd[p]['Country']] = countries.get(cd[p]['Country'], 0) + 1
    tc.world_map(countries, out / 'fig_map.png')
    add('map', out / 'fig_map.png', 'Proportional-symbol map')
    pts = [(int(cd[p]['Year']), int(cd[p]['Month'])) for p in ids if cd[p]['Month']]
    undated = sum(1 for p in ids if not cd[p]['Month'])
    tc.timeline(pts, undated, out / 'fig_timeline.png')
    add('timeline', out / 'fig_timeline.png', 'Line and column chart')
    spec_ids = sorted([p for g in SPECIALTY.values() for _, ps in g for p in ps], key=pnum)
    assert spec_ids == sorted(ids, key=pnum), set(ids) ^ set(spec_ids)
    groups = sorted(SPECIALTY.items(), key=lambda kv: -sum(len(i) for _, i in kv[1]))
    tc.treemap(groups, out / 'fig_specialty.png')
    add('specialty', out / 'fig_specialty.png', 'Treemap')

    # one chart per dimension
    data_dims = []
    for code, dim in dims.items():
        sname, s = section_of[code]
        cats = [{'label': c, 'n': len(p), 'papers': p, 'not_reported': is_nr(c)} for c, p in categories(dim)]
        kind = CHART[code]
        f = out / f'fig_{code}.png'
        if kind == 'hbar':
            tc.hbar(cats, f, s['color'])
        elif kind == 'columns':
            tc.columns(cats, f, s['color'])
        elif kind == 'ordinal':
            order = {c: i for i, c in enumerate(D6_ORDER)}
            assert set(order) == {c['label'] for c in cats}
            tc.columns(sorted(cats, key=lambda c: order[c['label']]), f, s['color'], arrow_label='increasing exposure to clinical care')
        elif kind == 'donut':
            sub = 'with a baseline' if code == 'D10' else ('two or more LLMs' if code == 'D11' else 'with an entry')
            tc.donut(cats, f, s['color'], (f"{present[code]}/40", sub))
        elif kind == 'quadrant':
            by = {c['label']: c['papers'] for c in cats}
            tc.quadrant({'both': by.get('Rationale and configuration reported', []), 'rationale': by.get('Rationale only', []),
                         'config': by.get('Configuration only', []), 'neither': by.get('Not Reported', [])}, f, s['color'])
        add(code, f, CHART_NAME[kind])
        data_dims.append({'code': code, 'name': dim['name'], 'definition': dim['definition'], 'rule': dim['rule'],
                          'rqs': dim['rqs'], 'section': sname, 'color': s['color'], 'present': present[code], 'chart': CHART_NAME[kind],
                          'source': 'Background reviews' if int(code[1:]) <= 9 else 'Added (not coded per study in the reviews)',
                          'categories': cats})

    # section views
    rep_rows = []
    for code in ['D9', 'D10', 'D11', 'D12', 'D13']:
        rep_rows.append((code + '  ' + dims[code]['name'], [{'label': c, 'n': len(p), 'not_reported': is_nr(c)} for c, p in categories(dims[code])]))
    tc.stacked(rep_rows, out / 'fig_reporting.png', '#A16207')
    add('reporting', out / 'fig_reporting.png', '100% stacked bar chart')
    mech = read_mechanisms(ids)
    order_ids = sorted(ids, key=pnum)
    tc.evidence_map(order_ids, list(mech), mech, out / 'fig_mechanisms.png', '#1D4ED8')
    add('mechanisms', out / 'fig_mechanisms.png', 'Evidence map')

    def grp(c):
        return c if c in ('China', 'USA', 'Germany') else 'Other countries'
    host_rows = []
    for g in ['China', 'USA', 'Germany', 'Other countries']:
        members = [p for p in ids if grp(cd[p]['Country']) == g]
        cnt = OrderedDict()
        for lab in ['Local / on-premise', 'Cloud API', 'Mixed hosting', 'Web chat interface', 'Not Reported']:
            n = sum(1 for p in members if dims['D12']['values'][p] == lab)
            if n:
                cnt[lab] = n
        host_rows.append((f'{g} ({len(members)})', [{'label': k, 'n': v, 'not_reported': is_nr(k)} for k, v in cnt.items()]))
    host_cols = dict(zip(['Local / on-premise', 'Cloud API', 'Mixed hosting', 'Web chat interface'], tc.shades('#A16207', 4)))
    tc.stacked(host_rows, out / 'fig_hosting_country.png', '#A16207', xmax=20, xlabel='Reports', palette=host_cols)
    add('hosting_country', out / 'fig_hosting_country.png', 'Stacked bar chart')

    # cross views: heatmap D1 x D5, Sankey D4 -> D5 -> D6, tree D10 x D11
    d1 = [c for c, _ in categories(dims['D1'])]
    d5 = [c for c, _ in categories(dims['D5'])]
    mat = [[sum(1 for p in ids if dims['D1']['values'][p] == r and dims['D5']['values'][p] == c) for c in d5] for r in d1]
    tc.heatmap(d1, d5, mat, out / 'fig_D1_D5.png', '#1E3A5F', 'D5 System and agent design', 'D1 Clinical purpose')
    add('D1_D5', out / 'fig_D1_D5.png', 'Heatmap')
    st = [[(c, len(p)) for c, p in categories(dims[k])] for k in ('D4', 'D5', 'D6')]
    st[2] = sorted(st[2], key=lambda x: D6_ORDER.index(x[0]))
    fl = []
    for a, b in (('D4', 'D5'), ('D5', 'D6')):
        f = {}
        for p in ids:
            key = (dims[a]['values'][p], dims[b]['values'][p])
            f[key] = f.get(key, 0) + 1
        fl.append(f)
    tc.sankey(st, fl, out / 'fig_sankey.png', ['#1D4ED8', '#0F766E', '#A16207'])
    add('sankey', out / 'fig_sankey.png', 'Sankey diagram')
    sankey_flows = [[[a, b, n] for (a, b), n in f.items()] for f in fl]

    def cross(a, b, title, color, tint, fname):
        children = []
        for c, ps in categories(dims[a]):
            sub = OrderedDict()
            for p in ps:
                sub.setdefault(dims[b]['values'][p], []).append(p)
            subs = sorted(sub.items(), key=lambda kv: (is_nr(kv[0]), -len(kv[1]), kv[0]))
            children.append({'label': c, 'children': [{'label': k, 'papers': sorted(v, key=pnum)} for k, v in subs]})
        draw_tree({'label': title, 'children': children}, out / fname, color, tint, wrap(title, 15))
        add(fname[4:-4], out / fname, 'Tree diagram')
        return [{'label': c['label'], 'children': [{'label': k['label'], 'papers': k['papers']} for k in c['children']]} for c in children]
    cross_d10_d11 = cross('D10', 'D11', 'D10 attribution by D11 backbone use', '#A16207', '#F6EBD3', 'fig_D10_D11.png')

    data = {'sections': [{'name': n, 'dims': s['dims'], 'color': s['color']} for n, s in SECTIONS.items()],
            'dimensions': data_dims,
            'specialty': [{'group': g, 'subs': [{'label': s, 'papers': ps} for s, ps in subs]} for g, subs in groups],
            'countries': sorted(countries.items(), key=lambda kv: -kv[1]),
            'country_of': {p: cd[p]['Country'] for p in ids},
            'dates': {'with_month': len(pts), 'year_only': undated,
                      'published': sum(1 for p in ids if cd[p]['Date basis'].startswith('Published')),
                      'accepted': sum(1 for p in ids if cd[p]['Date basis'] == 'Accepted'),
                      'first': list(min(pts)), 'last': list(max(pts))},
            'mechanisms': {f: sum(v.values()) for f, v in mech.items()},
            'host_rows': [[lab, [[c['label'], c['n']] for c in cats]] for lab, cats in host_rows],
            'heatmap': {'rows': d1, 'cols': d5, 'matrix': mat},
            'sankey': sankey_flows,
            'cross': {'D10_D11': cross_d10_d11},
            'index': [index[p] for p in sorted(ids, key=pnum)], 'figures': figures}
    (out / 'taxonomy_data.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print('figures', len(figures), '| present', present, '| countries', countries)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]))
