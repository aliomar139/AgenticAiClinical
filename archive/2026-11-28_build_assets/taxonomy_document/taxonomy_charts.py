"""Chart types for the taxonomy document: map, line, treemap, lollipop, bars, donuts, quadrant, stacked bars,
heatmap, evidence map and Sankey. Shared visual rules: Calibri, direct value labels, Not Reported shown with
hatching and a label (never colour alone), light grid, no top/right spines."""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, PathPatch, Wedge
from matplotlib.path import Path as MPath
import numpy as np

FONT = 'Calibri'
INK, MUTED, GRID, LAND, BORDER = '#0F172A', '#475569', '#E2E8F0', '#E9EEF5', '#CBD5E1'
NR_FILL, NR_EDGE = '#FFFFFF', '#64748B'
plt.rcParams.update({'font.family': FONT, 'font.size': 9, 'axes.edgecolor': BORDER, 'axes.labelcolor': INK,
                     'xtick.color': MUTED, 'ytick.color': INK, 'axes.titlesize': 10})
GEO = Path(__file__).resolve().parent / 'data/ne_110m_admin_0_countries.geojson'


def shades(hex_color, n):
    """n tints of one hue, darkest first (keeps every category distinguishable by lightness)."""
    base = np.array(matplotlib.colors.to_rgb(hex_color))
    if n == 1:
        return [hex_color]
    return [matplotlib.colors.to_hex(base + (1 - base) * t) for t in np.linspace(0, 0.68, n)]


def text_on(fill):
    r, g, b = matplotlib.colors.to_rgb(fill)
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return '#FFFFFF' if lum < 0.55 else INK


def clean(ax, grid_axis='x'):
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.grid(axis=grid_axis, color=GRID, lw=0.7)
    ax.set_axisbelow(True)


def save(fig, path):
    fig.savefig(path, dpi=300, facecolor='white', bbox_inches='tight', pad_inches=0.08)
    plt.close(fig)
    w, h = fig.get_size_inches()
    return path


def size_of(path):
    from PIL import Image
    im = Image.open(path)
    return round(im.size[0] / 300, 2), round(im.size[1] / 300, 2)


# ------------------------------------------------------------------------------------------------ map
CENTROIDS = {'China': (104, 35), 'USA': (-98, 39), 'Germany': (10.4, 51.2), 'Turkey': (35, 39), 'Israel': (35, 31.4),
             'Tunisia': (9.5, 34), 'Canada': (-106, 57)}
NE_NAME = {'USA': 'United States of America'}
LABEL_AT = {'China': (118, 18), 'USA': (-118, 22), 'Germany': (-12, 66), 'Turkey': (58, 52), 'Israel': (52, 21),
            'Tunisia': (-16, 30), 'Canada': (-128, 72)}


def world_map(counts, path, color='#1E3A5F'):
    geo = json.loads(GEO.read_text(encoding='utf-8'))
    fig, ax = plt.subplots(figsize=(6.6, 3.5))
    have = {NE_NAME.get(c, c) for c in counts}
    for f in geo['features']:
        name = f['properties']['ADMIN']
        if name == 'Antarctica':
            continue
        g = f['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for poly in polys:
            ring = np.array(poly[0])
            hit = name in have
            ax.add_patch(Polygon(ring, closed=True, fc='#DCE5F0' if hit else LAND, ec='#94A3B8' if hit else '#FFFFFF', lw=0.5 if hit else 0.3))
    mx = max(counts.values())
    for c, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        x, y = CENTROIDS[c]
        ax.scatter([x], [y], s=60 + 900 * n / mx, color=color, alpha=0.82, edgecolor='white', lw=1.0, zorder=3)
        lx, ly = LABEL_AT[c]
        ax.annotate(f'{c}  {n}', xy=(x, y), xytext=(lx, ly), fontsize=8.6, color=INK, fontweight='bold',
                    ha='center', va='center', zorder=4,
                    arrowprops=dict(arrowstyle='-', color='#64748B', lw=0.6, shrinkA=2, shrinkB=4))
    ax.set_xlim(-168, 180); ax.set_ylim(-40, 84); ax.set_aspect('equal'); ax.axis('off')
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ line
def timeline(points, undated, path, color='#2563EB'):
    """points: list of (year, month); cumulative line by month with direct labels."""
    start, end = min(points), max(points)
    months = []
    y, m = start
    while (y, m) <= end:
        months.append((y, m)); m += 1
        if m == 13:
            y, m = y + 1, 1
    per = [sum(1 for p in points if p == mm) for mm in months]
    cum = np.cumsum(per)
    x = np.arange(len(months))
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    ax.bar(x, per, color='#BFDBFE', width=0.62, label='Reports in the month', zorder=2)
    ax.plot(x, cum, color=color, lw=2.0, marker='o', ms=3.6, label='Cumulative reports', zorder=3)
    ax.annotate(f'{cum[-1]} reports', xy=(x[-1], cum[-1]), xytext=(x[-1] - 1.2, cum[-1] + 2.2), fontsize=8.6, color=color, fontweight='bold')
    names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    ax.set_xticks(x)
    ax.set_xticklabels([f"{names[mm - 1]}\n{yy}" if (mm == 1 or i == 0) else names[mm - 1] for i, (yy, mm) in enumerate(months)], fontsize=7.6)
    ax.set_ylabel('Reports', fontsize=8.6); ax.set_ylim(0, cum[-1] + 6)
    clean(ax, 'y')
    ax.legend(frameon=False, fontsize=8, loc='upper left')
    ax.text(0.015, 0.66, f'{undated} further reports print only the year', transform=ax.transAxes, ha='left', fontsize=7.8, color=MUTED)
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ treemap
def _squarify(values, x, y, w, h):
    """Squarified treemap (Bruls et al.). values sorted descending; returns rects (x, y, w, h)."""
    rects = []
    values = list(values)
    total = sum(values)
    values = [v * w * h / total for v in values]

    def worst(row, side):
        s = sum(row)
        return max(max(side * side * r / (s * s), (s * s) / (side * side * r)) for r in row)

    while values:
        side = min(w, h)
        row = [values.pop(0)]
        while values and worst(row + [values[0]], side) <= worst(row, side):
            row.append(values.pop(0))
        s = sum(row)
        if w >= h:
            cw = s / h; cy = y
            for r in row:
                rh = r / cw; rects.append((x, cy, cw, rh)); cy += rh
            x += cw; w -= cw
        else:
            ch = s / w; cx = x
            for r in row:
                rw = r / ch; rects.append((cx, y, rw, ch)); cx += rw
            y += ch; h -= ch
    return rects


DOMAIN_COLORS = ['#1E3A5F', '#1D4ED8', '#0F766E', '#A16207', '#6D28D9', '#BE185D', '#475569', '#15803D']
SHORT_DOMAIN = {'General and multi-specialty hospital care': 'General hospital care',
                'Internal medicine and chronic disease': 'Internal medicine',
                'Emergency, prehospital and critical care': 'Emergency and critical care',
                'Imaging and diagnostic services': 'Imaging and diagnostics',
                'Neurology and psychiatry': 'Neurology and psychiatry',
                'Surgery, procedures and transplantation': 'Surgery and transplant',
                "Women's health": "Women's health"}


def treemap(groups, path):
    """groups: list of (domain, [(specialty, [ids])]) ordered by size."""
    W, H = 6.6, 4.4
    fig = plt.figure(figsize=(W, H)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    sizes = [sum(len(i) for _, i in subs) for _, subs in groups]
    outer = _squarify(sizes, 0, 0, W, H)
    for k, ((dom, subs), (x, y, w, h)) in enumerate(zip(groups, outer)):
        col = DOMAIN_COLORS[k % len(DOMAIN_COLORS)]
        head = 0.24 if h > 0.6 else 0.0
        ax.add_patch(Rectangle((x, y), w, h, fc=col, ec='white', lw=2.2))
        n_dom = sum(len(i) for _, i in subs)
        full = f'{dom} ({n_dom})'
        short = f"{SHORT_DOMAIN.get(dom, dom)} ({n_dom})"
        if head:
            label = full if len(full) * 0.062 < w - 0.1 else short
            fs = 8.0 if len(label) * 0.062 < w - 0.1 else 7.0
            ax.text(x + 0.06, y + 0.13, label, color='white', fontsize=fs, fontweight='bold', va='center')
        subs_sorted = sorted(subs, key=lambda s: -len(s[1]))
        inner = _squarify([len(i) for _, i in subs_sorted], x + 0.05, y + head + 0.02, w - 0.1, h - head - 0.07)
        tint = shades(col, 3)[2]
        import textwrap
        for (spec, ids), (sx, sy, sw, sh) in zip(subs_sorted, inner):
            ax.add_patch(Rectangle((sx, sy), sw, sh, fc=tint, ec='white', lw=1.4))
            fs = 7.0 if sw > 0.8 else 6.4
            chars = max(5, int((sw - 0.1) / (0.0072 * fs)))
            lines = textwrap.wrap(spec, chars, break_long_words=False, break_on_hyphens=False)
            fits = all(len(l) <= chars for l in lines) and (len(lines) + 1) * 0.13 < sh - 0.08
            idt = '\n'.join(textwrap.wrap(', '.join(ids), chars, break_long_words=False))
            txt = '\n'.join(lines) + '\n' + idt if fits else idt
            ax.text(sx + 0.05, sy + 0.06, txt, fontsize=fs, color=INK, va='top', ha='left', linespacing=1.12)
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ lollipop
def lollipop(rows, path):
    """rows: list of (label, value, color); value out of 40."""
    fig, ax = plt.subplots(figsize=(6.6, 3.7))
    y = np.arange(len(rows))[::-1]
    for yi, (lab, v, c) in zip(y, rows):
        ax.hlines(yi, 0, v, color=c, lw=2.2)
        ax.plot(v, yi, 'o', color=c, ms=7.5, mec='white', mew=1.0)
        ax.text(v + 0.8, yi, f'{v}', va='center', fontsize=8.4, color=INK)
    ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], fontsize=8.3)
    ax.set_xlim(0, 44); ax.set_xticks([0, 10, 20, 30, 40]); ax.set_xlabel('Reports with a qualifying entry (of 40)', fontsize=8.4)
    ax.axvline(20, color='#94A3B8', lw=0.8, ls=(0, (3, 2)))
    ax.text(20.4, y[-1] - 0.75, 'half of the reports', fontsize=7.6, color=MUTED)
    clean(ax, 'x')
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ bars
def hbar(cats, path, color, title=None):
    """cats: list of dict(label, n, not_reported); sorted already; Not Reported hatched."""
    n = len(cats)
    fig, ax = plt.subplots(figsize=(6.6, 0.42 * n + 0.6))
    y = np.arange(n)[::-1]
    for yi, c in zip(y, cats):
        if c['not_reported']:
            ax.barh(yi, c['n'], color=NR_FILL, edgecolor=NR_EDGE, hatch='////', lw=0.9, height=0.62)
        else:
            ax.barh(yi, c['n'], color=color, height=0.62)
        ax.text(c['n'] + 0.3, yi, f"{c['n']}  ({c['n'] / 40:.0%})", va='center', fontsize=8.3, color=INK)
    ax.set_yticks(y); ax.set_yticklabels([c['label'] for c in cats], fontsize=8.5)
    ax.set_xlim(0, max(c['n'] for c in cats) * 1.28 + 1); ax.set_xlabel('Reports', fontsize=8.4)
    clean(ax, 'x')
    return save(fig, path)


def columns(cats, path, color, arrow_label=None):
    """Vertical columns in the given (ordinal) order."""
    fig, ax = plt.subplots(figsize=(6.0, 3.0))
    x = np.arange(len(cats))
    cols = shades(color, len(cats))[::-1] if arrow_label else [color] * len(cats)
    for xi, c, col in zip(x, cats, cols):
        ax.bar(xi, c['n'], color=col, width=0.6, edgecolor=color, lw=0.8)
        ax.text(xi, c['n'] + 0.4, f"{c['n']}", ha='center', fontsize=9, color=INK, fontweight='bold')
    import textwrap
    ax.set_xticks(x); ax.set_xticklabels(['\n'.join(textwrap.wrap(c['label'], 16)) for c in cats], fontsize=8.2)
    ax.set_ylabel('Reports', fontsize=8.4); ax.set_ylim(0, max(c['n'] for c in cats) * 1.25)
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    clean(ax, 'y')
    if arrow_label:
        ax.annotate('', xy=(len(cats) - 0.6, max(c['n'] for c in cats) * 1.17), xytext=(-0.4, max(c['n'] for c in cats) * 1.17),
                    arrowprops=dict(arrowstyle='->', color=MUTED, lw=0.9))
        ax.text((len(cats) - 1) / 2, max(c['n'] for c in cats) * 1.2, arrow_label, ha='center', va='bottom', fontsize=8, color=MUTED)
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ donut
def donut(cats, path, color, center):
    """Largest slice at 12 o'clock, direct labels with n and %, Not Reported hatched."""
    reported = [c for c in cats if not c['not_reported']]
    cols = shades(color, max(len(reported), 1))
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    ax.set_aspect('equal'); ax.axis('off')
    import textwrap
    start = 90.0
    total = sum(c['n'] for c in cats)
    k = 0
    labels = []
    for c in cats:
        span = 360 * c['n'] / total
        if c['not_reported']:
            w = Wedge((0, 0), 1.0, start - span, start, width=0.38, fc=NR_FILL, ec=NR_EDGE, hatch='////', lw=0.9)
        else:
            w = Wedge((0, 0), 1.0, start - span, start, width=0.38, fc=cols[k], ec='white', lw=1.5); k += 1
        ax.add_patch(w)
        mid = np.deg2rad(start - span / 2)
        text = '\n'.join(textwrap.wrap(c['label'], 26)) + f"\n{c['n']} ({c['n'] / total:.0%})"
        labels.append({'mid': mid, 'text': text, 'nr': c['not_reported'], 'lines': text.count('\n') + 1,
                       'side': 1 if np.cos(mid) >= 0 else -1, 'y': 1.25 * np.sin(mid)})
        start -= span
    # spread labels on each side so they never overlap (about 0.15 units per text line)
    for side in (1, -1):
        group = sorted([l for l in labels if l['side'] == side], key=lambda l: -l['y'])
        for i in range(1, len(group)):
            need = 0.075 * (group[i - 1]['lines'] + group[i]['lines']) + 0.05
            if group[i - 1]['y'] - group[i]['y'] < need:
                group[i]['y'] = group[i - 1]['y'] - need
        if group and group[-1]['y'] < -1.3:
            shift = -1.3 - group[-1]['y']
            for l in group:
                l['y'] += shift
    for l in labels:
        x0, y0 = 0.98 * np.cos(l['mid']), 0.98 * np.sin(l['mid'])
        ax.annotate(l['text'], xy=(x0, y0), xytext=(1.42 * l['side'], l['y']),
                    ha='left' if l['side'] > 0 else 'right', va='center', fontsize=8.2, color=INK,
                    style='italic' if l['nr'] else 'normal',
                    arrowprops=dict(arrowstyle='-', color='#94A3B8', lw=0.6))
    ax.text(0, 0.08, center[0], ha='center', va='center', fontsize=13, fontweight='bold', color=color)
    ax.text(0, -0.2, center[1], ha='center', va='center', fontsize=7.8, color=MUTED)
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-1.5, 1.5)
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ quadrant
def quadrant(cells, path, color):
    """cells: dict with keys both, rationale, config, neither -> list of ids."""
    import textwrap
    fig = plt.figure(figsize=(6.2, 3.9)); ax = fig.add_axes([0.16, 0.04, 0.82, 0.84]); ax.set_xlim(0, 2); ax.set_ylim(0, 2); ax.axis('off')
    tones = shades(color, 4)
    layout = {('Rationale stated', 'Configuration reported'): ('both', 0, 1, tones[0]),
              ('Rationale stated', 'Configuration not reported'): ('rationale', 1, 1, tones[2]),
              ('Rationale not stated', 'Configuration reported'): ('config', 0, 0, tones[2]),
              ('Rationale not stated', 'Configuration not reported'): ('neither', 1, 0, None)}
    for (_, _), (key, cx, cy, fill) in layout.items():
        ids = cells[key]
        if fill:
            ax.add_patch(Rectangle((cx + 0.02, cy + 0.02), 0.96, 0.96, fc=fill, ec='white', lw=2))
            tc = text_on(fill)
        else:
            ax.add_patch(Rectangle((cx + 0.02, cy + 0.02), 0.96, 0.96, fc=NR_FILL, ec=NR_EDGE, hatch='////', lw=0.9))
            tc = INK
        title = {'both': 'Rationale and configuration', 'rationale': 'Rationale only', 'config': 'Configuration only', 'neither': 'Neither (Not Reported)'}[key]
        ax.text(cx + 0.5, cy + 0.84, f'{len(ids)}', ha='center', fontsize=17, fontweight='bold', color=tc,
                bbox=dict(fc='white', ec='none', pad=1) if not fill else None)
        ax.text(cx + 0.5, cy + 0.66, title, ha='center', fontsize=8.6, color=tc, fontweight='bold',
                bbox=dict(fc='white', ec='none', pad=1) if not fill else None)
        ax.text(cx + 0.5, cy + 0.36, '\n'.join(textwrap.wrap(', '.join(ids), 30)), ha='center', va='center', fontsize=7.4, color=tc,
                bbox=dict(fc='white', ec='none', pad=1.5) if not fill else None)
    ax.text(0.5, 2.06, 'Configuration reported', ha='center', fontsize=8.6, color=MUTED)
    ax.text(1.5, 2.06, 'Configuration not reported', ha='center', fontsize=8.6, color=MUTED)
    ax.text(-0.05, 1.5, 'Rationale\nstated', ha='right', va='center', fontsize=8.6, color=MUTED)
    ax.text(-0.05, 0.5, 'Rationale\nnot stated', ha='right', va='center', fontsize=8.6, color=MUTED)
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ 100% stacked
def stacked(rows, path, color, xmax=40, xlabel='Reports (of 40)', palette=None):
    """rows: list of (label, cats). Stacked horizontal bars with counts in the segments and a colour key
    (swatch + category + n) printed under each bar, so no label depends on colour alone."""
    W = 6.6
    fig = plt.figure(figsize=(W, 1.05 * len(rows) + 0.55))
    # label column on the left, bars and keys on the right (in figure inches)
    lab_w, bar_x0, bar_w = 1.85, 1.95, W - 2.05
    H = fig.get_size_inches()[1]
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    sx = bar_w / xmax
    y = 0.18
    for lab, cats in rows:
        rep = [c for c in cats if not c['not_reported']]
        cols = shades(color, len(rep)); k = 0; left = bar_x0
        keys = []
        ax.text(lab_w, y + 0.17, lab, ha='right', va='center', fontsize=8.5, color=INK)
        for c in cats:
            w = c['n'] * sx
            if c['not_reported']:
                ax.add_patch(Rectangle((left, y), w, 0.34, fc=NR_FILL, ec=NR_EDGE, hatch='////', lw=0.8)); fill = None; tcol = INK
            else:
                fill = palette[c['label']] if palette else cols[k]; k += 1
                ax.add_patch(Rectangle((left, y), w, 0.34, fc=fill, ec='white', lw=1.2)); tcol = text_on(fill)
            if w > 0.22:
                ax.text(left + w / 2, y + 0.17, str(c['n']), ha='center', va='center', fontsize=8.4, color=tcol, fontweight='bold',
                        bbox=dict(fc='white', ec='none', pad=0.5, alpha=0.9) if fill is None else None)
            keys.append((fill, c['label'], c['n']))
            left += w
        # key line(s) under the bar
        kx, ky = bar_x0, y + 0.52
        for fill, label, n in keys:
            txt = f'{label} ({n})'
            tw = 0.058 * len(txt) + 0.24
            if kx + tw > W - 0.05:
                kx, ky = bar_x0, ky + 0.22
            if fill is None:
                ax.add_patch(Rectangle((kx, ky - 0.055), 0.11, 0.11, fc=NR_FILL, ec=NR_EDGE, hatch='////', lw=0.6))
            else:
                ax.add_patch(Rectangle((kx, ky - 0.055), 0.11, 0.11, fc=fill, ec=fill))
            ax.text(kx + 0.15, ky, txt, va='center', fontsize=7.7, color=MUTED, style='italic' if fill is None else 'normal')
            kx += tw
        y = ky + 0.36
    # axis
    ax.plot([bar_x0, bar_x0 + bar_w], [y - 0.05, y - 0.05], color=BORDER, lw=0.8)
    step = 10 if xmax >= 30 else 5
    for v in range(0, xmax + 1, step):
        xx = bar_x0 + v * sx
        ax.plot([xx, xx], [y - 0.05, y - 0.0], color=BORDER, lw=0.8)
        ax.text(xx, y + 0.1, str(v), ha='center', va='center', fontsize=7.8, color=MUTED)
    ax.text(bar_x0 + bar_w / 2, y + 0.3, xlabel, ha='center', va='center', fontsize=8.2, color=INK)
    ax.set_ylim(y + 0.45, 0)
    fig.set_size_inches(W, y + 0.45)
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ heatmap
def heatmap(rows, cols, matrix, path, color, xlabel, ylabel):
    import textwrap
    m = np.array(matrix)
    fig, ax = plt.subplots(figsize=(6.6, 0.36 * len(rows) + 1.6))
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list('seq', ['#FFFFFF', shades(color, 3)[2], color])
    ax.imshow(m, cmap=cmap, vmin=0, vmax=m.max(), aspect='auto')
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = m[i, j]
            ax.text(j, i, str(v) if v else '·', ha='center', va='center', fontsize=8.4,
                    color='#FFFFFF' if v > m.max() * 0.55 else (INK if v else '#94A3B8'), fontweight='bold' if v else 'normal')
    ax.set_xticks(range(len(cols))); ax.set_xticklabels(['\n'.join(textwrap.wrap(c, 13)) for c in cols], fontsize=7.6)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels(rows, fontsize=8.2)
    ax.xaxis.tick_top(); ax.xaxis.set_label_position('top')
    ax.set_xlabel(xlabel, fontsize=8.6, color=MUTED, labelpad=6); ax.set_ylabel(ylabel, fontsize=8.6, color=MUTED)
    ax.set_xticks(np.arange(-.5, len(cols)), minor=True); ax.set_yticks(np.arange(-.5, len(rows)), minor=True)
    ax.grid(which='minor', color='#FFFFFF', lw=1.5); ax.tick_params(which='minor', length=0); ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    return save(fig, path)


def evidence_map(ids, features, flags, path, color):
    """Reports (columns) by features (rows): filled square = reported, open = not described; totals on the right."""
    fig, ax = plt.subplots(figsize=(6.6, 0.34 * len(features) + 1.1))
    for i, f in enumerate(features):
        for j, p in enumerate(ids):
            yes = flags[f][p]
            ax.add_patch(Rectangle((j + 0.08, i + 0.12), 0.84, 0.76, fc=color if yes else '#FFFFFF', ec=color if yes else BORDER, lw=0.6))
        ax.text(len(ids) + 0.6, i + 0.5, f"{sum(flags[f][p] for p in ids)}/40", va='center', fontsize=8.2, color=INK)
    ax.set_xlim(0, len(ids) + 3.2); ax.set_ylim(len(features), 0)
    ax.set_yticks(np.arange(len(features)) + 0.5); ax.set_yticklabels(features, fontsize=8.4)
    ax.set_xticks(np.arange(len(ids)) + 0.5); ax.set_xticklabels(ids, rotation=90, fontsize=6.3)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.add_patch(Rectangle((0.08, -0.85), 0.84, 0.5, fc=color, ec=color, clip_on=False))
    ax.text(1.2, -0.6, 'reported', fontsize=7.8, va='center', color=MUTED)
    ax.add_patch(Rectangle((5.2, -0.85), 0.84, 0.5, fc='#FFFFFF', ec=BORDER, clip_on=False))
    ax.text(6.3, -0.6, 'not described', fontsize=7.8, va='center', color=MUTED)
    return save(fig, path)


# ------------------------------------------------------------------------------------------------ sankey
def sankey(stages, flows, path, palettes):
    """stages: list of [ (label, n) ] per column; flows: list of dicts {(a_label, b_label): n} between columns."""
    W, H = 6.6, 4.2
    fig = plt.figure(figsize=(W, H)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
    xs = [1.25, 3.25, 5.25]; nw = 0.16; top = 0.42; usable = H - top - 0.15
    pos = []
    for si, nodes in enumerate(stages):
        gap = 0.2 if 0 < si < len(stages) - 1 else 0.09
        total = sum(n for _, n in nodes)
        scale = (usable - gap * (len(nodes) - 1)) / total
        y = top; p = {}
        cols = shades(palettes[si], len(nodes))
        for k, (lab, n) in enumerate(nodes):
            h = n * scale; p[lab] = [y, y + h, y, y, cols[k], h]  # y0, y1, out cursor, in cursor
            ax.add_patch(Rectangle((xs[si], y), nw, h, fc=cols[k], ec='white', lw=0.6))
            if si == 0:
                ax.text(xs[si] - 0.06, y + h / 2, f'{lab} ({n})', ha='right', va='center', fontsize=7.8, color=INK)
            elif si == len(stages) - 1:
                ax.text(xs[si] + nw + 0.06, y + h / 2, f'{lab} ({n})', ha='left', va='center', fontsize=7.8, color=INK)
            else:
                ax.text(xs[si] + nw / 2, y - 0.03, f'{lab} ({n})', ha='center', va='bottom', fontsize=6.9, color=INK,
                        bbox=dict(fc='white', ec='none', pad=0.3, alpha=0.85))
            y += h + gap
        pos.append((p, scale))
    for si, fl in enumerate(flows):
        (pa, sa), (pb, sb) = pos[si], pos[si + 1]
        order_b = list(pb)
        for (a, b), n in sorted(fl.items(), key=lambda kv: (list(pa).index(kv[0][0]), order_b.index(kv[0][1]))):
            ha_, hb_ = n * sa, n * sb
            y0a = pa[a][2]; pa[a][2] += ha_
            y0b = pb[b][3]; pb[b][3] += hb_
            x0, x1 = xs[si] + nw, xs[si + 1]; mx = (x0 + x1) / 2
            verts = [(x0, y0a), (mx, y0a), (mx, y0b), (x1, y0b), (x1, y0b + hb_), (mx, y0b + hb_), (mx, y0a + ha_), (x0, y0a + ha_), (x0, y0a)]
            codes = [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.LINETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.CLOSEPOLY]
            ax.add_patch(PathPatch(MPath(verts, codes), fc=pa[a][4], ec='none', alpha=0.42))
            if n >= 3:
                ax.text(x0 + 0.12, y0a + ha_ / 2, str(n), va='center', fontsize=6.8, color=INK)
    heads = ['D4 Model and knowledge', 'D5 Agent design', 'D6 Clinical use']
    for x, t in zip(xs, heads):
        ax.text(x + nw / 2, 0.12, t, ha='center', fontsize=8.6, fontweight='bold', color=MUTED)
    return save(fig, path)
