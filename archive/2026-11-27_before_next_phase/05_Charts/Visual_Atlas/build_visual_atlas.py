"""Rebuild the review figures from the supplied workbooks without modifying them."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import textwrap
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.lines import Line2D
from matplotlib.patches import PathPatch, Polygon, Rectangle
from matplotlib.path import Path as MplPath
import numpy as np
import openpyxl


OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from historical_sources import historical_source
PDF = ROOT / "06_For_the_Doctor/Clinical_LLM_Agents_Visual_Atlas_38.pdf"
STUDIES = ROOT / "04_Included_Papers/Included_Studies_and_Taxonomy.xlsx"
EXTRACTION = ROOT / "04_Included_Papers/Study_Feature_Extraction_38.xlsx"
REVIEWS = ROOT / "02_Existing_Reviews/Existing_Review_Comparison.xlsx"
COUNTRIES = OUT / "Corresponding_Author_Countries.csv"
SOURCES = [STUDIES, EXTRACTION, REVIEWS, COUNTRIES]
HASHES = {str(p.relative_to(ROOT)): hashlib.sha256(historical_source(p).read_bytes()).hexdigest() for p in SOURCES}
NAVY, TEAL, GOLD = "#18364A", "#087F8C", "#D59537"
TEXT, MUTED, LIGHT, BG = "#253B4A", "#536572", "#DFE6E9", "#FCFBF8"
COLORS = [TEAL, "#347DA5", "#9B5573", "#987337", "#5E7589", "#576D45", "#77659D", "#BA5E42"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": TEXT,
                     "axes.labelcolor": TEXT, "xtick.color": MUTED, "ytick.color": MUTED,
                     "svg.fonttype": "none", "pdf.fonttype": 42, "axes.edgecolor": LIGHT})

wb = openpyxl.load_workbook(historical_source(STUDIES), read_only=True, data_only=True)
raw = list(wb["Taxonomy (14 dimensions)"].values)
studies = [dict(zip(raw[0], r)) for r in raw[1:] if re.fullmatch(r"P\d+", str(r[0]))]
ids = [r["P#"] for r in studies]
assert len(studies) == len(set(ids)) == 38
included_ids = {str(r[1]) for r in list(wb["Included studies (38)"].values)[1:] if r[1]}
assert included_ids == {str(r["Paper ID"]) for r in studies}
ext = list(openpyxl.load_workbook(historical_source(EXTRACTION), read_only=True, data_only=True)["Extraction"].values)
with COUNTRIES.open(encoding="utf-8", newline="") as stream:
    country_rows = list(csv.DictReader(stream))
country_records = {row["study_id"]: row for row in country_rows}
assert len(country_rows) == len(country_records) == 38
country_by_id = {}
for j, value in enumerate(ext[0]):
    match = re.match(r"(P\d+) \(PMID (\d+)\)", str(value))
    if match:
        assert match[1] not in country_by_id
        country_by_id[match[1]] = country_records[match[1]]["country"]
        assert country_records[match[1]]["pmid"] == match[2]
        study = next(r for r in studies if r["P#"] == match[1])
        assert str(study["Paper ID"]) == match[2]
assert set(country_by_id) == set(ids)
countries = Counter(country_by_id.values())
assert sum(countries.values()) == 38 and None not in countries
assert {ext[4][j] for j in range(5, 43)} == {"Not checked"}

DOM = "D1 Clinical domain"
APP = "D1 Application"
CARE = "D1 Care setting"
ARCH = "D5 Agent architecture"
SAFETY = "D9 Safety and oversight"
domain_counts = Counter(r[DOM] for r in studies)
app_counts = Counter(r[APP] for r in studies)
care_counts = Counter(r[CARE] for r in studies)
arch_counts = Counter(r[ARCH] for r in studies)
domains = sorted(domain_counts, key=lambda k: (-domain_counts[k], k))
apps = sorted(app_counts, key=lambda k: (-app_counts[k], k))
cares = sorted(care_counts, key=lambda k: (-care_counts[k], k))
domain_color = dict(zip(domains, COLORS))
short = {
    "Oncology and hematology": "Oncology and\nhematology",
    "Internal medicine and chronic disease": "Internal medicine\nand chronic disease",
    "Emergency, prehospital and critical care": "Emergency and\ncritical care",
    "General and multi-specialty hospital care": "General and\nmulti-specialty care",
    "Imaging and diagnostic services": "Imaging and\ndiagnostic services",
    "Surgery and perioperative care": "Surgery and\nperioperative care",
    "Neurology and psychiatry": "Neurology and\npsychiatry",
    "Women's health": "Women's\nhealth",
    "Documentation and reporting": "Documentation\nand reporting",
    "Patient communication and self-management": "Patient communication\nand self-management",
    "Treatment decision support": "Treatment\ndecision support",
    "Diagnosis and screening": "Diagnosis\nand screening",
    "Risk prediction and prognosis": "Risk prediction\nand prognosis",
    "Clinical question answering": "Clinical question\nanswering",
    "Monitoring and follow-up": "Monitoring and\nfollow-up",
    "Triage, dispatch and safety surveillance": "Triage, dispatch and\nsafety surveillance",
}
source_tax = "Source: File 2, Taxonomy (14 dimensions), study rows 2-39."
pending = "Current extraction snapshot: 13 Nov 2026. Independent check pending."
manifest, layout_issues = [], []


def figure(number, title, subtitle, source=source_tax, note=pending):
    fig = plt.figure(figsize=(16, 9), facecolor=BG)
    fig.text(.05, .952, "CLINICAL LLM AGENTS     38 INCLUDED STUDIES", fontsize=10, color=TEAL, weight="bold")
    fig.text(.95, .952, f"{number:02d} / 11", ha="right", fontsize=10, color=MUTED)
    fig.text(.05, .894, title, fontsize=25, color=NAVY, weight="bold")
    fig.text(.05, .847, subtitle, fontsize=11.5, color=MUTED)
    fig.add_artist(Line2D([.05, .95], [.821, .821], transform=fig.transFigure, color=LIGHT, lw=1))
    fig.text(.05, .062, source, fontsize=8.4, color=MUTED)
    fig.text(.05, .039, note, fontsize=8.4, color=MUTED)
    return fig


def save(fig, stem, chart_type, pdf):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    for obj in fig.findobj(matplotlib.text.Text):
        if not obj.get_visible() or not obj.get_text():
            continue
        b = obj.get_window_extent(renderer)
        if b.x0 < -1 or b.y0 < -1 or b.x1 > width + 1 or b.y1 > height + 1:
            layout_issues.append({"chart": stem, "text": obj.get_text()})
    fig.savefig(OUT / f"{stem}.png", dpi=300, facecolor=BG)
    fig.savefig(OUT / f"{stem}.svg", facecolor=BG)
    pdf.savefig(fig, facecolor=BG)
    manifest.append({"file": stem, "type": chart_type})
    plt.close(fig)


def matrix_counts(rows, a, a_keys, b, b_keys):
    counts = Counter((r[a], r[b]) for r in rows)
    result = np.array([[counts[x, y] for y in b_keys] for x in a_keys])
    assert int(result.sum()) == len(rows)
    assert list(result.sum(axis=1)) == [sum(r[a] == x for r in rows) for x in a_keys]
    assert list(result.sum(axis=0)) == [sum(r[b] == x for r in rows) for x in b_keys]
    return result


domain_app = matrix_counts(studies, DOM, domains, APP, apps)
care_arch = matrix_counts(studies, CARE, cares, ARCH, ["Single agent", "Multi-agent"])
summary = {"studies": 38, "countries_as_extracted": dict(countries),
           "clinical_domains": dict(domain_counts), "primary_applications": dict(app_counts),
           "care_settings": dict(care_counts), "architecture": dict(arch_counts)}

with PdfPages(PDF, metadata={"Title": "Clinical LLM Agents: Visual Atlas of 38 Studies",
                             "Author": "", "Subject": "Figures from the 13 Nov 2026 extraction snapshot"}) as pdf:
    # 01: Geography is the corresponding author's institution, not the patient/data location.
    map_counts = countries.copy()
    map_counts["China"] += map_counts.pop("China (Hong Kong)", 0)
    map_names = {"USA": "United States of America", "Germany": "Germany", "China": "China",
                 "Turkey": "Turkey", "Israel": "Israel", "Tunisia": "Tunisia", "South Korea": "South Korea"}
    boundary_counts = {map_names[k]: v for k, v in map_counts.items()}
    assert sum(boundary_counts.values()) == 38
    geo = json.loads((OUT / "assets/ne_110m_admin_0_countries.geojson").read_text(encoding="utf-8"))
    assert set(boundary_counts) <= {f["properties"]["ADMIN"] for f in geo["features"]}
    fig = figure(1, "Where the included research is concentrated",
                 "Corresponding-author institutional affiliation. One affiliation assigned per paper (n = 38).",
                 "Sources: Extraction!F1:AQ1 and F15:AQ15. Country outlines: Natural Earth, 1:110m (public domain).",
                 "China shading combines mainland China (18) and Hong Kong (1). This is an affiliation map, not a patient/data-location map. Check pending.")
    ax = fig.add_axes([.045, .20, .665, .57], facecolor="#ECF3F5")
    cmap = LinearSegmentedColormap.from_list("concentration", ["#D8EFF0", "#087F8C", "#163E59"])
    norm = Normalize(vmin=1, vmax=max(boundary_counts.values()))
    for f in geo["features"]:
        name = f["properties"]["ADMIN"]
        if name == "Antarctica":
            continue
        count = boundary_counts.get(name)
        geometry = f["geometry"]
        polygons = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
        for polygon in polygons:
            ax.add_patch(Polygon(polygon[0], facecolor=cmap(norm(count)) if count else "#DFE5E6",
                                 edgecolor=BG, lw=.45))
    ax.set(xlim=(-173, 180), ylim=(-57, 83), aspect="equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    # Approximate country-level label anchors; these do not encode institution/city locations.
    for label, xy, target in [("USA 10", (-99, 38), (-125, 7)), ("Germany 3", (10, 51), (-8, 75)),
                               ("Tunisia 1", (10, 34), (-27, 8)), ("Turkey 2", (35, 39), (54, 61)),
                               ("Israel 2", (35, 31), (62, 6)), ("China 19*", (103, 35), (97, 59)),
                               ("South Korea 1", (128, 36), (144, 12))]:
        ax.annotate(label, xy=xy, xytext=target, fontsize=9, weight="bold", ha="center",
                    bbox={"boxstyle": "round,pad=.3", "facecolor": BG, "edgecolor": LIGHT},
                    arrowprops={"arrowstyle": "-", "color": MUTED, "lw": .8})
    cax = fig.add_axes([.075, .16, .32, .015])
    cb = fig.colorbar(matplotlib.cm.ScalarMappable(norm=norm, cmap=cmap), cax=cax, orientation="horizontal")
    cb.set_ticks([1, 5, 10, 15, 19])
    cb.ax.tick_params(labelsize=9, length=0)
    cb.set_label("Included papers per mapped country", fontsize=9)
    fig.text(.42, .161, "Gray: no included affiliation", fontsize=9, color=MUTED)
    side = fig.add_axes([.735, .18, .22, .60])
    side.axis("off")
    side.text(0, 1, "Affiliations as extracted", fontsize=12, weight="bold", color=NAVY)
    for i, (country, n) in enumerate(countries.most_common()):
        y = .88 - i * .091
        side.text(0, y, "Hong Kong (China)" if country == "China (Hong Kong)" else country, fontsize=11)
        side.text(1, y, f"{n}   {n/38:.1%}", ha="right", fontsize=11, weight="bold")
    side.text(0, .02, "* 18 mainland China + 1 Hong Kong\nCounts reflect this selected review sample.", fontsize=9, color=MUTED, linespacing=1.7)
    save(fig, "01_Geographic_concentration_map", "Choropleth map", pdf)

    # 02: An empty intersection is a real zero for this selected sample.
    fig = figure(2, "Clinical domains and applications",
                 "Evidence heatmap. Each cell counts studies assigned to that domain and primary application (n = 38).")
    ax = fig.add_axes([.24, .25, .65, .52])
    hm_cmap = LinearSegmentedColormap.from_list("heat", ["#EFF3F2", "#70BCBC", "#07505E"])
    im = ax.imshow(domain_app, cmap=hm_cmap, vmin=0, vmax=max(1, domain_app.max()), aspect="auto")
    heat_labels = {"Patient communication and self-management": "Patient\ncommunication and\nself-management",
                   "Triage, dispatch and safety surveillance": "Triage, dispatch\nand safety\nsurveillance"}
    ax.set_xticks(range(len(apps)), [heat_labels.get(k, short[k]) for k in apps], fontsize=9)
    ax.set_yticks(range(len(domains)), [f"{short[k]}  ({domain_counts[k]})" for k in domains], fontsize=10)
    ax.tick_params(length=0, pad=9)
    for i in range(len(domains)):
        for j in range(len(apps)):
            n = domain_app[i, j]
            ax.text(j, i, str(n) if n else "-", ha="center", va="center", fontsize=12,
                    weight="bold" if n else "normal", color="white" if n >= 3 else TEXT if n else "#A6B3B9")
    ax.set_xticks(np.arange(-.5, len(apps), 1), minor=True)
    ax.set_yticks(np.arange(-.5, len(domains), 1), minor=True)
    ax.grid(which="minor", color=BG, lw=3)
    ax.tick_params(which="minor", length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    cax = fig.add_axes([.925, .30, .012, .39])
    cb = fig.colorbar(im, cax=cax)
    cb.set_label("Studies", fontsize=10)
    cb.set_ticks(range(int(domain_app.max()) + 1))
    fig.text(.24, .135, "Numbers in parentheses are domain totals. Dash = no included study in that intersection.", fontsize=10, color=MUTED)
    fig.canvas.draw()
    ticks = ax.get_xticklabels()
    assert all(not a.get_window_extent().overlaps(b.get_window_extent()) for a, b in zip(ticks, ticks[1:]))
    save(fig, "02_Domain_application_heatmap", "Heatmap", pdf)

    # 03: A binary treemap keeps rectangle areas exactly proportional to counts.
    fig = figure(3, "How the clinical domains divide the sample",
                 "Treemap. Rectangle area represents the number of included papers. One primary domain per study.")
    ax = fig.add_axes([.05, .13, .90, .65])
    ax.set(xlim=(0, 14), ylim=(0, 6))
    ax.axis("off")
    rectangles = []

    def treemap(items, x, y, w, h):
        if len(items) == 1:
            rectangles.append((items[0], x, y, w, h))
            return
        total = sum(domain_counts[k] for k in items)
        cut = min(range(1, len(items)), key=lambda i: abs(sum(domain_counts[k] for k in items[:i]) - total / 2))
        ratio = sum(domain_counts[k] for k in items[:cut]) / total
        if w >= h:
            treemap(items[:cut], x, y, w * ratio, h)
            treemap(items[cut:], x + w * ratio, y, w * (1 - ratio), h)
        else:
            treemap(items[:cut], x, y + h * (1 - ratio), w, h * ratio)
            treemap(items[cut:], x, y, w, h * (1 - ratio))

    treemap(domains, 0, 0, 14, 6)
    for k, x, y, w, h in rectangles:
        assert abs(w * h / 84 - domain_counts[k] / 38) < 1e-10
        patch = Rectangle((x, y), w, h, facecolor=domain_color[k], edgecolor=BG, lw=4)
        ax.add_patch(patch)
        size = 16 if domain_counts[k] >= 4 else 12
        content = (f"{k}\n1 paper ({1/38:.1%})" if domain_counts[k] == 1 else
                   f"{short[k]}\n\n{domain_counts[k]} papers\n{domain_counts[k]/38:.1%}")
        label = ax.text(x + w/2, y + h/2, content,
                        ha="center", va="center", color="white", fontsize=size, weight="bold", linespacing=1.35)
        fig.canvas.draw()
        assert patch.get_window_extent().contains(*label.get_window_extent().get_points()[0]), (k, w, h, label.get_window_extent(), patch.get_window_extent())
        assert patch.get_window_extent().contains(*label.get_window_extent().get_points()[1]), (k, w, h, label.get_window_extent(), patch.get_window_extent())
    save(fig, "03_Clinical_domain_treemap", "Treemap", pdf)

    # 04: Architecture values are mutually exclusive in the current workbook.
    assert set(arch_counts) == {"Single agent", "Multi-agent"}
    fig = figure(4, "Single-agent systems are more common in this sample",
                 "Donut chart. Agent architecture as currently coded (n = 38).",
                 note="Architecture labels come from the current extraction. Independent source-paper verification is pending.")
    ax = fig.add_axes([.07, .16, .46, .61])
    ax.pie([arch_counts["Single agent"], arch_counts["Multi-agent"]], startangle=90, counterclock=False,
           colors=[TEAL, GOLD], wedgeprops={"width": .28, "edgecolor": BG, "linewidth": 4})
    ax.text(0, .10, "38", ha="center", fontsize=45, weight="bold", color=NAVY)
    ax.text(0, -.20, "included papers", ha="center", fontsize=13, color=MUTED)
    for i, (label, color) in enumerate(zip(["Single agent", "Multi-agent"], [TEAL, GOLD])):
        y = .65 - i * .24
        fig.text(.58, y, label, color=color, fontsize=18, weight="bold")
        fig.text(.58, y - .072, f"{arch_counts[label]} of 38 papers   ({arch_counts[label]/38:.1%})", fontsize=24, color=NAVY)
    save(fig, "04_Agent_architecture_donut", "Donut chart", pdf)

    # 05: Care settings are primary assignments, not operational deployment evidence.
    fig = figure(5, "Care settings represented by the studies",
                 "Pie chart. One primary care-setting assignment per paper (n = 38). This does not establish real-world deployment.")
    ax = fig.add_axes([.06, .16, .47, .61])
    values = [care_counts[k] for k in cares]
    wedges, texts, autotexts = ax.pie(values, colors=COLORS[:len(cares)], startangle=90, counterclock=False,
                                     autopct=lambda p: f"{p:.1f}%", pctdistance=.75,
                                     wedgeprops={"edgecolor": BG, "linewidth": 3},
                                     textprops={"color": "white", "fontsize": 13, "weight": "bold"})
    for i, k in enumerate(cares):
        y = .715 - i * .09
        fig.add_artist(Rectangle((.58, y - .012), .012, .018, transform=fig.transFigure, color=COLORS[i]))
        fig.text(.61, y, k, fontsize=13, va="center")
        fig.text(.93, y, str(care_counts[k]), fontsize=16, va="center", ha="right", weight="bold")
    fig.text(.61, .16, "Counts total 38. Percentages use all included studies.", fontsize=10, color=MUTED)
    save(fig, "05_Care_setting_pie", "Pie chart", pdf)

    # 06: Every ribbon preserves an exact integer intersection count.
    fig = figure(6, "How clinical domains connect to applications",
                 "Alluvial diagram. Ribbon width represents paper count, linking each study's primary domain and application.")
    ax = fig.add_axes([.05, .13, .90, .65])
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    scale, gap = .78 / 38, .022

    def positions(keys, counts):
        pos, top = {}, .97
        for k in keys:
            height = counts[k] * scale
            pos[k] = [top - height, top]
            top -= height + gap
        return pos

    left, right = positions(domains, domain_counts), positions(apps, app_counts)
    l_offset = {k: v[0] for k, v in left.items()}
    r_offset = {k: v[0] for k, v in right.items()}
    for i, d in enumerate(domains):
        for j, a in enumerate(apps):
            count = int(domain_app[i, j])
            if not count:
                continue
            h = count * scale
            y0, y1 = l_offset[d], r_offset[a]
            vertices = [(.265, y0), (.42, y0), (.58, y1), (.735, y1), (.735, y1+h),
                        (.58, y1+h), (.42, y0+h), (.265, y0+h), (.265, y0)]
            codes = [MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4, MplPath.LINETO,
                     MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4, MplPath.CLOSEPOLY]
            ax.add_patch(PathPatch(MplPath(vertices, codes), facecolor=domain_color[d], alpha=.55, edgecolor="none"))
            l_offset[d] += h
            r_offset[a] += h
    for d in domains:
        lo, hi = left[d]
        assert abs(l_offset[d] - hi) < 1e-10
        ax.add_patch(Rectangle((.25, lo), .015, hi-lo, color=domain_color[d]))
        ax.text(.237, (lo+hi)/2, f"{short[d]}  ({domain_counts[d]})", ha="right", va="center", fontsize=10)
    label_y = {a: sum(right[a]) / 2 for a in apps}
    for a, b in zip(reversed(apps[:-1]), reversed(apps[1:])):
        label_y[a] = max(label_y[a], label_y[b] + .065)
    right_labels = []
    for a in apps:
        lo, hi = right[a]
        assert abs(r_offset[a] - hi) < 1e-10
        ax.add_patch(Rectangle((.735, lo), .015, hi-lo, color=NAVY))
        ax.plot([.75, .768], [(lo+hi)/2, label_y[a]], color=MUTED, lw=.6)
        right_labels.append(ax.text(.774, label_y[a], f"{short[a]}  ({app_counts[a]})", ha="left", va="center", fontsize=10))
    fig.canvas.draw()
    assert all(not a.get_window_extent().overlaps(b.get_window_extent()) for a, b in zip(right_labels, right_labels[1:]))
    fig.text(.05, .79, "PRIMARY CLINICAL DOMAIN", fontsize=9, weight="bold", color=MUTED)
    fig.text(.75, .79, "PRIMARY APPLICATION", fontsize=9, weight="bold", color=MUTED)
    save(fig, "06_Domain_to_application_alluvial", "Alluvial diagram", pdf)

    # 07: Exactly 38 tiles; there are no invented studies to complete the grid.
    year_counts = Counter(int(r["Year"]) for r in studies)
    assert sum(year_counts.values()) == 38
    fig = figure(7, "Most included papers were published in 2026",
                 "Waffle chart. Each square represents one included paper. Search window: 2023-2026.")
    ax = fig.add_axes([.06, .18, .49, .57])
    ax.set(xlim=(-.2, 8.1), ylim=(-.2, 5.1), aspect="equal")
    ax.axis("off")
    tiles = [2026] * year_counts[2026] + [2025] * year_counts[2025]
    assert len(tiles) == 38 and set(year_counts) == {2025, 2026}
    for i, year in enumerate(tiles):
        ax.add_patch(Rectangle((i % 8, 4 - i // 8), .82, .82, facecolor=TEAL if year == 2026 else GOLD))
    fig.text(.61, .61, f"{year_counts[2026]} / 38", fontsize=48, weight="bold", color=TEAL)
    fig.text(.61, .54, f"Published in 2026 ({year_counts[2026]/38:.1%})", fontsize=18)
    fig.text(.61, .39, f"{year_counts[2025]} papers in 2025 ({year_counts[2025]/38:.1%})", color=GOLD, fontsize=18, weight="bold")
    fig.text(.61, .29, "No included papers from 2023 or 2024.\nThese counts describe the selected review sample.", fontsize=12, color=MUTED, linespacing=1.8)
    save(fig, "07_Publication_year_waffle", "Waffle chart", pdf)

    # 08: Bubble area, rather than diameter, scales with study count.
    fig = figure(8, "Agent architecture across care settings",
                 "Bubble matrix. Bubble area represents paper count. Numbers give exact counts (n = 38).",
                 note="Care setting is the primary assignment. Architecture coding awaits independent source-paper verification.")
    ax = fig.add_axes([.27, .19, .46, .54])
    for i, care in enumerate(cares):
        for j, arch in enumerate(["Single agent", "Multi-agent"]):
            n = care_arch[i, j]
            if n:
                ax.scatter(j, i, s=n*210, c=TEAL if j == 0 else GOLD, alpha=.9, edgecolors=BG, linewidth=2)
                ax.text(j if n >= 3 else j + .11, i, str(n), color="white" if n >= 3 else TEXT,
                        weight="bold", fontsize=13 if n >= 3 else 11, ha="center" if n >= 3 else "left", va="center")
            else:
                ax.text(j, i, "0", ha="center", va="center", color=MUTED, fontsize=12)
    ax.set(xlim=(-.6, 1.6), ylim=(len(cares)-.4, -.6))
    ax.set_xticks([0, 1], [f"Single agent (n = {arch_counts['Single agent']})", f"Multi-agent (n = {arch_counts['Multi-agent']})"])
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(cares)), [f"{k}  ({care_counts[k]})" for k in cares])
    ax.tick_params(length=0, pad=14)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=LIGHT, linewidth=.7)
    ax.set_facecolor(BG)
    for spine in ax.spines.values():
        spine.set_visible(False)
    legend = fig.add_axes([.79, .26, .16, .38])
    legend.axis("off")
    legend.set(xlim=(0, 1), ylim=(0, 1))
    legend.text(.5, 1.03, "Bubble area = papers", ha="center", fontsize=10, color=MUTED)
    for y, n in zip([.77, .45, .13], [1, 5, 10]):
        legend.scatter(.35, y, s=n*210, color=LIGHT)
        legend.text(.73, y, str(n), va="center", fontsize=11)
    save(fig, "08_Care_setting_architecture_bubbles", "Bubble matrix", pdf)

    # 09: Include the 27 clinical reviews and retain the historical-context exclusion.
    review_wb = openpyxl.load_workbook(REVIEWS, read_only=True, data_only=True)
    review_raw = list(review_wb["Systematic reviews"].values)
    review_rows = [r for r in review_raw[1:] if r[4] != "Historical context only"]
    assert len(review_rows) == 27
    assert {v for r in review_rows for v in r[7:16]} <= {None, "X"}
    coverage = np.array([[int(v == "X") for v in r[7:16]] for r in review_rows])
    expected_coverage = [r[1] for r in list(review_wb["Coverage summary"].values)[1:10]]
    assert list(coverage.sum(axis=0)) == expected_coverage
    dim_names = ["D1\nPurpose", "D2\nInputs", "D3\nOutputs", "D4\nModel", "D5\nDesign", "D6\nIntegration", "D7\nStudy", "D8\nOutcomes", "D9\nSafety"]
    fig = figure(9, "Which dimensions existing reviews cover",
                 "Coverage heatmap. Filled cells reproduce the review workbook's X marks. 27 clinical reviews; historical context excluded.",
                 "Source: File 1, Systematic reviews!A2:Q28 and Coverage summary!A2:C10.",
                 "Blank cells mean no coverage recorded in this workbook. Coverage coding awaits independent check; no clinical-quality score is implied.")
    ax = fig.add_axes([.23, .13, .62, .63])
    ax.imshow(coverage, cmap=LinearSegmentedColormap.from_list("binary", ["#EDF0EE", TEAL]), vmin=0, vmax=1, aspect="auto")
    ax.set_yticks(range(27), [f"{r[0]}  {r[1]} ({r[2]})" for r in review_rows], fontsize=8.4)
    ax.set_xticks(range(9), [f"{dim_names[j]}\n{coverage[:,j].sum()}/27" for j in range(9)], fontsize=9)
    ax.xaxis.tick_top()
    ax.tick_params(length=0, pad=7)
    ax.set_xticks(np.arange(-.5, 9), minor=True)
    ax.set_yticks(np.arange(-.5, 27), minor=True)
    ax.grid(which="minor", color=BG, lw=1.5)
    ax.tick_params(which="minor", length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.add_artist(Rectangle((.88, .57), .015, .02, transform=fig.transFigure, color=TEAL))
    fig.text(.88, .54, "Coverage\nrecorded", fontsize=10, va="top", linespacing=1.5)
    fig.add_artist(Rectangle((.88, .40), .015, .02, transform=fig.transFigure, facecolor="#EDF0EE", edgecolor=LIGHT))
    fig.text(.88, .37, "No coverage\nrecorded", fontsize=10, va="top", linespacing=1.5)
    summary["review_coverage"] = dict(zip([r[0] for r in list(review_wb["Coverage summary"].values)[1:10]], coverage.sum(axis=0).tolist()))
    save(fig, "09_Existing_review_coverage_heatmap", "Heatmap", pdf)

    # 10: Keep 'Not reported' distinct from a measured absence or a negative result.
    new_keys = raw[0][24:29]
    new = np.array([[int(r[k] == "Reported") for r in studies] for k in new_keys])
    assert {r[k] for r in studies for k in new_keys} <= {"Reported", "Not reported"}
    expected_new = [r[5] for r in list(wb["New dimensions D10–D14"].values)[1:6]]
    assert list(new.sum(axis=1)) == expected_new
    fig = figure(10, "The proposed dimensions are rarely reported",
                 "Study-by-dimension dot matrix. One circle per study in each row, using the review's strict operational definitions.",
                 "Sources: File 2, Taxonomy!Y2:AC39 and New dimensions D10-D14, rows 2-6.",
                 "Gray means Not reported under the review definition, not proof of absence. Full-text coding dated 13 Nov 2026; independent check pending.")
    ax = fig.add_axes([.28, .25, .61, .47])
    labels = ["D10  Clinical meaning\npreservation", "D11  Human-AI error\ncomplementarity", "D12  Model-provider\ndiversity", "D13  Scoring-method\ndependence", "D14  Evaluator-context\ndependence"]
    for i in range(5):
        ax.scatter(range(38), [i]*38, s=64, c=[TEAL if v else LIGHT for v in new[i]], edgecolors=BG, linewidth=.5)
        ax.text(39, i, f"{new[i].sum()}/38", ha="left", va="center", fontsize=13, weight="bold")
    ax.set(xlim=(-1, 42), ylim=(4.7, -.8), facecolor=BG)
    ax.set_yticks(range(5), labels, fontsize=11)
    ax.set_xticks(range(38), ids, rotation=90, fontsize=8)
    ax.tick_params(length=0, pad=10)
    for spine in ax.spines.values():
        spine.set_visible(False)
    positive = [(ids[j], i) for i, j in zip(*np.where(new == 1))]
    assert positive == [("P24", 2)]
    j = ids.index("P24")
    ax.annotate("P24", xy=(j, 2), xytext=(j, 1.45), ha="center", color=TEAL, fontsize=10, weight="bold",
                arrowprops={"arrowstyle": "-", "color": TEAL})
    fig.text(.28, .15, "Teal = Reported     Gray = Not reported     Right-hand number = studies meeting the definition", fontsize=10, color=MUTED)
    summary["new_dimensions_reported"] = dict(zip([f"D{i}" for i in range(10, 15)], new.sum(axis=1).tolist()))
    save(fig, "10_Proposed_dimensions_dot_matrix", "Dot matrix", pdf)

    # 11: Multi-label safety fields may overlap and must never be pie slices.
    safety_counts = Counter()
    for r in studies:
        tokens = [s.strip() for s in r[SAFETY].split(",")]
        assert len(tokens) == len(set(tokens))
        safety_counts.update(tokens)
    keys = sorted((k for k in safety_counts if k != "Not reported"), key=lambda k: (-safety_counts[k], k))
    assert set(keys) == {"Human oversight", "Hallucination", "Privacy", "Patient safety/harm", "Error analysis", "Bias/fairness"}
    fig = figure(11, "Safety topics tagged in the extraction",
                 "Lollipop chart. A paper can receive several tags, so counts overlap. Tags do not establish that a safeguard was tested.",
                 note="PROVISIONAL: D9 safety tags are keyword-assisted and require source-paper verification. Independent check pending.")
    ax = fig.add_axes([.25, .23, .59, .50])
    for i, k in enumerate(keys):
        n = safety_counts[k]
        ax.plot([0, n], [i, i], color=LIGHT, lw=4, solid_capstyle="round")
        ax.scatter(n, i, s=220, c=TEAL, zorder=3)
        ax.text(n+1, i, f"{n} / 38  ({n/38:.1%})", va="center", fontsize=12, weight="bold")
    ax.set(ylim=(len(keys)-.4, -.6), xlim=(0, 38), facecolor=BG)
    ax.set_yticks(range(len(keys)), keys, fontsize=12)
    ax.set_xticks([0, 10, 20, 30, 38])
    ax.set_xlabel("Included papers with the tag", labelpad=13)
    ax.grid(axis="x", color=LIGHT, lw=.7)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=9)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.text(.25, .13, f"Safety field coded Not reported in {safety_counts['Not reported']} of 38 studies. No missing value was converted to zero.", fontsize=10, color=MUTED)
    summary["safety_tags_provisional"] = dict(safety_counts)
    save(fig, "11_Safety_topics_lollipop", "Lollipop chart", pdf)

assert len(manifest) == 11
assert not layout_issues, layout_issues
for p in SOURCES:
    assert hashlib.sha256(p.read_bytes()).hexdigest() == HASHES[str(p.relative_to(ROOT))], f"Source changed: {p}"

# Keep study-level data with stable IDs so every figure can be traced back to the workbooks.
with (OUT / "chart_source_data.csv").open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["Study ID", "PMID", "Title", "Year", "DOI", "Corresponding-author country (as extracted)",
                                           "Clinical domain", "Primary application", "Primary care setting", "Architecture (current coding)",
                                           "Safety tags (provisional)", *[f"D{i}" for i in range(10, 15)], "Independent check status"])
    writer.writeheader()
    for r in studies:
        writer.writerow({"Study ID": r["P#"], "PMID": r["Paper ID"], "Title": r["Title"], "Year": r["Year"], "DOI": r["DOI"],
                         "Corresponding-author country (as extracted)": country_by_id[r["P#"]], "Clinical domain": r[DOM],
                         "Primary application": r[APP], "Primary care setting": r[CARE], "Architecture (current coding)": r[ARCH],
                         "Safety tags (provisional)": r[SAFETY], **{f"D{i}": r[k] for i, k in zip(range(10, 15), new_keys)},
                         "Independent check status": "Not checked"})
(OUT / "chart_summary_and_checks.json").write_text(json.dumps({"summary": summary, "charts": manifest,
    "source_sha256": HASHES, "checks": {"study_ids_reconciled": True, "geography_complete": True,
    "cross_tabs_reconciled": True, "review_summary_reconciled": True, "new_dimension_summary_reconciled": True,
    "treemap_areas_reconciled": True, "alluvial_flows_reconciled": True, "text_within_canvas": True,
    "source_files_unchanged": True}}, indent=2), encoding="utf-8")

notes = """# Visual atlas of 38 clinical LLM-agent studies

The PDF is in `06_For_the_Doctor/Clinical_LLM_Agents_Visual_Atlas_38.pdf`.
Each numbered figure here is available as a 300 dpi PNG and an SVG with editable text.
The eleven figures use ten chart types: map, heatmap, treemap, donut, pie,
alluvial diagram, waffle, bubble matrix, dot matrix and lollipop. The heatmap
appears twice to answer two different questions.

## Figure guide

1. Geographic concentration: corresponding-author institutional affiliation.
2. Domain/application heatmap: exact intersections of primary classifications.
3. Clinical domain treemap: rectangle area proportional to paper count.
4. Architecture donut: single-agent versus multi-agent current coding.
5. Care-setting pie: one primary care-setting assignment per study.
6. Alluvial diagram: primary domain to primary application, preserving all 38 studies.
7. Publication-year waffle: one square per paper, 32 from 2026 and six from 2025.
8. Bubble matrix: primary care setting by architecture; bubble area proportional to count.
9. Review-coverage heatmap: the 27 clinical reviews and nine existing dimensions.
10. Proposed-dimension dot matrix: all 38 studies under strict D10-D14 definitions.
11. Safety lollipop: overlapping provisional tags, using 38 as each denominator.

## Sources and counting rules

- `04_Included_Papers/Included_Studies_and_Taxonomy.xlsx`,
  `Included studies (38)` and `Taxonomy (14 dimensions)`, study rows 2-39;
  `New dimensions D10-D14`, rows 2-6 (the sheet name uses an en dash).
- `04_Included_Papers/Study_Feature_Extraction_38.xlsx`,
  `Extraction!F1:AQ1` (IDs) and `F5:AQ5` (checking status).
- `05_Charts/Visual_Atlas/Corresponding_Author_Countries.csv` preserves the
  13 Nov 2026 corresponding-author institutional country assignments. These
  assignments remain provisional; unresolved quotations in the evidence workbook
  are not used to infer replacement country labels.
- `02_Existing_Reviews/Existing_Review_Comparison.xlsx`,
  `Systematic reviews!A2:Q28` and `Coverage summary!A2:C10`.
  R28 is historical context and is excluded, leaving 27 reviews.
- Base map: Natural Earth, 1:110m admin-0 countries, public domain.
  https://www.naturalearthdata.com/about/terms-of-use/
  https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_0_countries.geojson

Geography uses one extracted institutional country/region per paper, not all
coauthor affiliations, patient countries, dataset origins or collaboration links.
The table preserves all eight source entries: China 18, USA 10, Germany 3,
Turkey 2, Israel 2, Tunisia 1, South Korea 1, China (Hong Kong) 1.
The country-scale map combines the Hong Kong entry with China's shading (19),
and explicitly displays the 18+1 breakdown. Gray means no included affiliation
in this sample, not an absence of research. Boundaries follow the Natural Earth
base map and do not encode this review's position on territorial claims.

The taxonomy gives each paper one primary domain, application and care setting;
these are the only classifications used for proportional part-to-whole figures.
Simplified display labels map to the full source strings in chart_source_data.csv.
Year shares describe the selected sample and are not growth rates for the field.
The alluvial links join classification assignments, not a patient pathway or a
causal transition. Individual links can be read exactly from the heatmap.

D10-D14 use the strict full-text coding in File 2, not obsolete keyword counts.
Reported counts are 0, 0, 1, 0, 0; P24 is the D12 study. Not reported is preserved
as Not reported and must not be interpreted as proof that a feature is absent.
Review heatmap cells reproduce X marks; an unfilled cell means coverage is not
recorded in that workbook, not a clinical quality judgment.

All figures use the 13 Nov 2026 extraction snapshot. All extraction columns have
Not checked status. Architecture labels reproduce the existing coding. Safety
tags are keyword-assisted and provisional; a mention does not prove a control
was implemented or tested. Neither the source papers nor eligibility decisions
were re-audited for this visualization task. The existing explanation flags
inconsistent E8 application and unavailable full texts, so inclusion changes
could change these counts.

## Reproduce and check

Run `python -X utf8 05_Charts/Visual_Atlas/build_visual_atlas.py` from the project root.
Requires the already available matplotlib, numpy and openpyxl packages. It reads
the original workbooks without saving changes. The local Natural Earth asset
allows regeneration without network access. Assertions check IDs, denominators,
cross-tab margins, coverage totals, strict D10-D14 counts, treemap areas and
alluvial widths. Source SHA-256 values and summaries are recorded in the JSON.
CSV cells reproduce source text, including provisional tags and check status.
"""
(OUT / "README.md").write_text(notes, encoding="utf-8")
print(json.dumps({"pdf": str(PDF), "charts": len(manifest), "types": [c["type"] for c in manifest], "checks": "passed"}))
