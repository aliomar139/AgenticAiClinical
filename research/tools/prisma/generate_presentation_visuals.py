#!/usr/bin/env python3
"""Create four presentation figures from the current SLR project records.

Extraction-derived figures count text currently entered in the 140 report columns.
Those entries are draft and remain Not checked; they are not findings about clinical
frequency, effectiveness, or prevalence. The script recreates PNG (300 dpi) and PDF
versions in outputs/presentation/.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "outputs" / "presentation"
BLUE = "#1F4E78"
PALE = "#EAF2F8"
DARK = "#243746"
ORANGE = "#D97706"
GREY = "#667085"


def load_extraction():
    path = ROOT / "outputs" / "feature_extraction" / "Clinical_AI_Feature_Extraction_Form.xlsx"
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb["Extraction"]
    rows = list(ws.iter_rows(min_row=1, max_row=115, min_col=1, max_col=145, values_only=True))
    reports = []
    for col in range(5, 145):
        reports.append({
            "id": rows[0][col],
            "specialty": str(rows[17][col] or "").strip(),
            "architecture": str(rows[42][col] or "").strip(),
            "values": {r: str(rows[r - 1][col] or "").strip() for r in range(1, 116)},
        })
    return reports


def save_figure(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    print(f"Writing {name} PNG", flush=True)
    fig.savefig(OUT / f"{name}.png", dpi=300, facecolor="white")
    print(f"Writing {name} PDF", flush=True)
    fig.savefig(OUT / f"{name}.pdf", facecolor="white")
    plt.close(fig)


def draw_prisma():
    fig, ax = plt.subplots(figsize=(13, 12))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.text(.5, .985, "PRISMA 2020 report selection", ha="center", va="top", fontsize=18, weight="bold", color=DARK)
    ax.text(.5, .955, "Document counts; linkage to unique investigations is unresolved", ha="center", va="top", fontsize=10, color=GREY)
    main = [
        ("Database records identified", "n = 2,172"),
        ("Records screened after duplicate and record-type removal", "n = 2,075"),
        ("Records after title screening", "n = 1,064"),
        ("Reports remaining after abstract and scope exclusions", "n = 255"),
        ("Database reports sought, including reopened records", "n = 264"),
        ("All reports sought (database + other sources)", "n = 334"),
        ("Reports assessed after retrieval", "n = 199"),
        ("Reports included in the primary synthesis", "n = 116"),
    ]
    side = {
        1: "Removed before screening\nDuplicates: 88\nOther record types: 9",
        2: "Title exclusions\nn = 1,011",
        3: "Abstract exclusions\nn = 342\nRAG-only scope exclusions: 467",
        4: "Reopened database reports\nn = 9",
        5: "Additional reports from other sources\nn = 70",
        6: "Not retrieved\nn = 135",
        7: "Full-text exclusions\nn = 83",
    }
    ys = [.90, .79, .68, .57, .46, .35, .24, .13]
    xmain, wmain, h = .10, .49, .062
    for label, y, color in [("IDENTIFICATION", .90, BLUE), ("SCREENING", .68, "#4F78A5"), ("ELIGIBILITY", .35, "#4F78A5"), ("INCLUSION", .13, "#3B7A57")]:
        ax.text(.035, y, label, rotation=90, ha="center", va="center", fontsize=8, weight="bold", color=color)
    for i, ((label, count), y) in enumerate(zip(main, ys)):
        color = "#DCEAF5" if i < 7 else "#DDEEDB"
        box = FancyBboxPatch((xmain, y-h/2), wmain, h, boxstyle="round,pad=0.012,rounding_size=0.008", linewidth=1.2, edgecolor=BLUE if i < 7 else "#3B7A57", facecolor=color)
        ax.add_patch(box)
        ax.text(xmain+.02, y+.012, label, ha="left", va="center", fontsize=9.1, color=DARK, weight="medium")
        ax.text(xmain+wmain-.02, y-.014, count, ha="right", va="center", fontsize=9.2, color=BLUE if i < 7 else "#2F6848", weight="bold")
        if i < len(ys)-1:
            ax.add_patch(FancyArrowPatch((xmain+wmain/2, y-h/2-.006), (xmain+wmain/2, ys[i+1]+h/2+.006), arrowstyle="-|>", mutation_scale=12, linewidth=1, color=GREY))
        if i in side:
            sx, sw = .68, .27
            sb = FancyBboxPatch((sx, y-.040), sw, .080, boxstyle="round,pad=0.009,rounding_size=0.006", linewidth=.9, edgecolor="#CBD5E1", facecolor="#F8FAFC")
            ax.add_patch(sb)
            ax.text(sx+.012, y, side[i], ha="left", va="center", fontsize=8.2, color=DARK, linespacing=1.28)
            ax.add_patch(FancyArrowPatch((xmain+wmain+.005, y), (sx-.006, y), arrowstyle="-|>", mutation_scale=10, linewidth=.8, color="#94A3B8"))
    ax.text(.10, .045, "Reconciliation: 2,172 − 88 − 9 = 2,075; 334 sought − 135 not retrieved = 199 assessed; 199 − 83 = 116 included.", fontsize=8.3, color=GREY, wrap=True)
    fig.subplots_adjust(left=.02, right=.98, top=.97, bottom=.04)
    save_figure(fig, "PRISMA_2020_Flowchart")


def draw_taxonomy():
    source = ROOT / "research" / "evidence" / "Taxonomy_Feature_Definitions_and_Decisions.json"
    data = json.loads(source.read_text(encoding="utf-8"))
    counts = Counter(f.get("dimension", "Unassigned") for f in data["fields"])
    # The five research-led proposed dimensions are a separate count from the nine taxonomy dimensions.
    proposed = {"Clinical meaning preservation", "Human–AI error complementarity", "Model-provider diversity", "Scoring-method dependence", "Evaluator-context dependence"}
    core = {k: v for k, v in counts.items() if k not in proposed}
    labels = list(core.keys()) + ["Research-led additions (AD01–AD05)"]
    values = list(core.values()) + [len(proposed)]
    fig, ax = plt.subplots(figsize=(10, 6.8))
    colors = [BLUE] * len(core) + [ORANGE]
    y = list(range(len(labels)))
    ax.barh(y, values, color=colors, height=.68)
    ax.set_yticks(y, labels)
    ax.invert_yaxis(); ax.set_xlabel("Number of defined features")
    ax.set_title("Taxonomy dimensions", loc="left", fontsize=17, weight="bold", color=DARK, pad=18)
    ax.text(0, 1.02, "94 retained entries: 89 core features across nine dimensions plus five research-led additions", transform=ax.transAxes, fontsize=9.5, color=GREY)
    ax.grid(axis="x", color="#E6EAF0", linewidth=.8); ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    for yi, val in zip(y, values): ax.text(val+.18, yi, str(val), va="center", fontsize=9, color=DARK)
    ax.set_xlim(0, max(values)+2)
    fig.tight_layout()
    save_figure(fig, "Taxonomy_Dimensions_Distribution")


def architecture_category(text):
    t = text.lower()
    multi = bool(re.search(r"multi[ -]?agent|agent team|multiple agents|team of agents|agent-based team", t))
    agent = bool(re.search(r"agent", t))
    pipeline = bool(re.search(r"pipeline|fixed sequence|fixed workflow|workflow", t))
    if multi and pipeline: return "Hybrid / team workflow"
    if multi: return "Multi-agent team"
    if agent and pipeline: return "Single agent + workflow"
    if agent: return "Single agent"
    if pipeline: return "Fixed pipeline / workflow"
    if t and t.lower() not in {"not reported", "not stated", "not applicable"}: return "Standalone / other"
    return "Unspecified in draft"


def specialty_groups(text):
    t = text.lower()
    groups = []
    terms = {
        "Oncology": r"oncolog|cancer|tumou?r",
        "Radiology": r"radiolog|imaging",
        "Emergency care": r"emergency|triage|urgent care",
        "Primary care": r"primary care|family medicine|ambulatory",
        "Cardiology": r"cardiolog|cardiac",
        "Neurology": r"neurolog|stroke",
        "Surgery": r"surg|operative",
    }
    for name, pattern in terms.items():
        if re.search(pattern, t): groups.append(name)
    return groups or ["Other / unspecified"]


def draw_heatmap(reports):
    specialties = ["Radiology", "Oncology", "Emergency triage", "Inpatient / EHR workflow"]
    architectures = ["Single-agent tool use", "Multi-agent debate / collaboration", "Memory-augmented RAG"]
    matrix = {s: Counter() for s in specialties}
    for report in reports:
        values = report["values"]
        specialty_text = report["specialty"].lower()
        setting_text = values.get(19, "").lower()
        system_text = " ".join(values.get(r, "") for r in [43, *range(67, 82), 61, 62, 63]).lower()
        report_specialties = []
        if re.search(r"radiolog|imaging", specialty_text): report_specialties.append("Radiology")
        if re.search(r"oncolog|cancer|tumou?r", specialty_text): report_specialties.append("Oncology")
        if re.search(r"emergency|triage|urgent care", specialty_text): report_specialties.append("Emergency triage")
        if re.search(r"inpatient|ward|ehr|electronic health record", setting_text):
            report_specialties.append("Inpatient / EHR workflow")
        report_architectures = []
        retrieval = bool(re.search(r"\brag\b|retriev|search", system_text))
        memory = bool(re.search(r"memory|long[- ]term state|persistent state", system_text))
        multi = bool(re.search(r"multi[ -]?agent|multiagent|agent team|team of agents|debate|collaborat", system_text))
        single_tool = bool(re.search(r"single[ -]?agent|one agent", system_text)) and bool(re.search(r"tool|api|function call|browser", system_text))
        if single_tool: report_architectures.append("Single-agent tool use")
        if multi: report_architectures.append("Multi-agent debate / collaboration")
        if retrieval and memory: report_architectures.append("Memory-augmented RAG")
        for specialty in report_specialties:
            for architecture in report_architectures:
                matrix[specialty][architecture] += 1
    values = [[matrix[s][a] for a in architectures] for s in specialties]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    sns.heatmap(values, annot=True, fmt="d", cmap="Blues", linewidths=.5, linecolor="white", cbar_kws={"label": "Draft report mentions"}, xticklabels=architectures, yticklabels=specialties, ax=ax)
    ax.set_title("Agentic architecture by specialty", loc="left", fontsize=16, weight="bold", color=DARK, pad=18)
    ax.text(0, 1.02, "Provisional keyword coding of unchecked extraction text; category counts can overlap.", transform=ax.transAxes, fontsize=9, color=GREY)
    ax.set_xlabel("Architecture category parsed from draft system and agent fields")
    ax.set_ylabel("Specialty / setting parsed from draft clinical fields")
    ax.tick_params(axis="x", rotation=20, labelsize=8); ax.tick_params(axis="y", rotation=0, labelsize=9)
    fig.tight_layout()
    save_figure(fig, "Agentic_Architecture_by_Specialty")


def draw_evaluation(reports):
    design_fields = [50, 52, 53, 55]
    safety_fields = [57, 58, 77, 78, 81, 89]
    patterns = [
        ("Retrospective / benchmark", r"retrospective|benchmark|stored data|historical|held[- ]out|mimic"),
        ("Simulated clinical setting", r"simulat|vignette|synthetic case|scenario|mock ehr"),
        ("Clinician-in-loop / workflow", r"clinician[- ]in[- ]the[- ]loop|human[- ]in[- ]the[- ]loop|clinician review|clinician use|clinical workflow|patient care"),
        ("Prospective / live implementation", r"prospective|live deployment|real[- ]world|implementation|pilot use"),
        ("Human review / override", r"human review|clinician review|oversight|override|attestation"),
        ("Escalation / safe stopping", r"escalat|referral|stop(ping)? rule|human help|handoff to clinician"),
        ("Failure recovery / guardrails", r"fail[- ]safe|recovery|fallback|guardrail|safety gate|safeguard"),
        ("Audit / privacy / security", r"audit log|logging|monitoring|privacy|security control|access control"),
    ]
    counts = []
    for idx, (label, pattern) in enumerate(patterns):
        rx = re.compile(pattern, re.I)
        total = 0
        for report in reports:
            rows = design_fields if idx < 4 else safety_fields
            text = " ".join(report["values"].get(r, "") for r in rows)
            if rx.search(text): total += 1
        counts.append((label, total))
    labels, vals = zip(*counts)
    fig, ax = plt.subplots(figsize=(10, 6.7))
    y = list(range(len(labels)))
    colors = [BLUE] * 4 + [ORANGE] * 4
    ax.barh(y, vals, color=colors, height=.67)
    ax.set_yticks(y, labels); ax.invert_yaxis(); ax.set_xlim(0, max(vals, default=0)+10)
    ax.set_xlabel("Reports with a matching phrase in draft fields (out of 140)")
    ax.set_title("Clinical evaluation designs and safety mechanisms", loc="left", fontsize=16, weight="bold", color=DARK, pad=18)
    ax.text(0, 1.02, "Unverified keyword counts; mentions do not establish effectiveness or implementation.", transform=ax.transAxes, fontsize=9, color=GREY)
    ax.grid(axis="x", color="#E6EAF0", linewidth=.8); ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    for yi, val in zip(y, vals): ax.text(val+.3, yi, f"{val}/140", va="center", fontsize=9, color=DARK)
    fig.tight_layout()
    save_figure(fig, "Clinical_Evaluation_Metrics_Summary")


def main():
    global ROOT, OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Project root (defaults to this script's repository root)")
    args = parser.parse_args()
    ROOT = args.root.resolve(); OUT = ROOT / "outputs" / "presentation"
    sns.set_theme(style="whitegrid", font="DejaVu Sans", rc={"axes.titleweight": "bold"})
    print("Reading extraction", flush=True)
    reports = load_extraction()
    if len(reports) != 140: raise SystemExit(f"Expected 140 report columns, found {len(reports)}")
    print("Drawing PRISMA", flush=True); draw_prisma()
    print("Drawing taxonomy", flush=True); draw_taxonomy()
    print("Drawing architecture heatmap", flush=True); draw_heatmap(reports)
    print("Drawing evaluation chart", flush=True); draw_evaluation(reports)
    print(f"Created four figures (PNG 300 dpi and PDF) in {OUT}")


if __name__ == "__main__":
    main()







