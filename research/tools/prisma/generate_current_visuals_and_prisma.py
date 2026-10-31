#!/usr/bin/env python3
"""Generate updated visuals, provisional PRISMA diagram, source tables, and consolidated PDF
for the current 130-report clinical AI extraction cohort and compact 46-group taxonomy.

Authoritative sources:
- outputs/feature_extraction/Current_Extraction_Cohort.json
- outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx
- outputs/doctor_format_v2/Clinical_AI_Doctor_Format_Yes_No_v2.xlsx
- research/evidence/Active_Compact_Taxonomy.json
- research/relevance_audit/Extraction_Cleanup_Applied.md
- outputs/Prisma/supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json
"""
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle
import numpy as np
import openpyxl
import pandas as pd
import seaborn as sns

# ReportLab imports for consolidated PDF
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter, landscape, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    HRFlowable, Image as RLImage, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
    Spacer, Table, TableStyle
)

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "outputs" / "current_visuals_and_prisma"
FIG_DIR = OUT_DIR / "figures"
TABLE_DIR = OUT_DIR / "source_tables"

FIG_DIR.mkdir(parents=True, exist_ok=True)
TABLE_DIR.mkdir(parents=True, exist_ok=True)

# Cohesive accessible color palette
NAVY = "#1B365D"       # Primary Agentic
AMBER = "#D97706"      # Secondary Clinical LLM / Warning / Unclear
DARK = "#1E293B"       # Body text / Dark slate
SLATE = "#475569"      # Subtitles / Secondary text
LIGHT_BG = "#F8FAFC"   # Panel backgrounds
BORDER = "#CBD5E1"     # Box borders

# Value coding colors
COLOR_YES = "#2563EB"      # Professional Blue (Yes)
COLOR_NO = "#DC2626"       # Red (No)
COLOR_NR = "#94A3B8"       # Cool Grey (NR)
COLOR_UNCLEAR = "#F59E0B"  # Amber (Unclear)
COLOR_NA = "#E2E8F0"       # Light Slate (N/A)

COLOR_PRIMARY = "#1B365D"   # Primary Agentic (100)
COLOR_SECONDARY = "#D97706" # Secondary Clinical LLM (30)
COLOR_REVIEW = "#059669"    # Systematic Reviews (23)

TOPIC_ORDER = [
    "Diagnosis and clinical reasoning",
    "Clinical documentation, extraction and handoffs",
    "Triage, emergency and acute-care decisions",
    "Treatment planning and prescribing",
    "Clinical prediction and screening",
    "Patient communication, history taking and ongoing care",
    "Clinical calculations and device workflows",
    "Clinical evidence retrieval and data access"
]

TOPIC_SHORT = {
    "Diagnosis and clinical reasoning": "Diagnosis & Reasoning",
    "Clinical documentation, extraction and handoffs": "Documentation & Handoffs",
    "Triage, emergency and acute-care decisions": "Triage & Acute Care",
    "Treatment planning and prescribing": "Treatment & Prescribing",
    "Clinical prediction and screening": "Prediction & Screening",
    "Patient communication, history taking and ongoing care": "Patient Communication",
    "Clinical calculations and device workflows": "Calculations & Devices",
    "Clinical evidence retrieval and data access": "Evidence Retrieval & Access"
}


def load_data():
    """Load authoritative data from Excel workbooks and JSON cohorts."""
    wb_v2 = openpyxl.load_workbook(
        ROOT / "outputs/doctor_format_v2/Clinical_AI_Doctor_Format_Yes_No_v2.xlsx",
        data_only=True
    )
    ws_prim = wb_v2["Primary study values"]
    ws_rev = wb_v2["Review values"]

    with open(ROOT / "outputs/feature_extraction/Current_Extraction_Cohort.json", "r", encoding="utf-8") as f:
        cohort = json.load(f)

    with open(ROOT / "research/evidence/Active_Compact_Taxonomy.json", "r", encoding="utf-8") as f:
        taxonomy = json.load(f)

    with open(ROOT / "outputs/Prisma/supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json", "r", encoding="utf-8") as f:
        prisma_decisions = json.load(f)

    # Parse primary study values (130 reports)
    reports = []
    for c in range(6, 136):
        pid = ws_prim.cell(1, c).value
        pdf = ws_prim.cell(2, c).value
        title = ws_prim.cell(3, c).value
        topic = ws_prim.cell(4, c).value
        group = ws_prim.cell(5, c).value
        year = ws_prim.cell(6, c).value
        specialty = ws_prim.cell(13, c).value
        reports.append({
            "col": c,
            "id": pid,
            "title": title,
            "topic": topic,
            "group": group,
            "year": int(year) if year else None,
            "specialty": specialty
        })

    # Parse 46 features
    features = []
    cur_dim = ""
    for r in range(19, 65):
        dim = ws_prim.cell(r, 1).value
        if dim:
            cur_dim = dim
        fname = ws_prim.cell(r, 2).value
        comp = ws_prim.cell(r, 5).value

        row_vals = [ws_prim.cell(r, c).value for c in range(6, 136)]
        row_prim = [ws_prim.cell(r, c).value for c in range(6, 136) if ws_prim.cell(5, c).value == "Primary"]
        row_sec = [ws_prim.cell(r, c).value for c in range(6, 136) if ws_prim.cell(5, c).value == "Secondary"]
        row_rev = [ws_rev.cell(r, c).value for c in range(6, 29)]

        features.append({
            "row": r,
            "dimension": cur_dim,
            "name": fname,
            "components": comp,
            "all_counts": Counter(row_vals),
            "prim_counts": Counter(row_prim),
            "sec_counts": Counter(row_sec),
            "rev_counts": Counter(row_rev),
            "values_by_col": {c: ws_prim.cell(r, c).value for c in range(6, 136)}
        })

    return {
        "cohort": cohort,
        "taxonomy": taxonomy,
        "prisma_decisions": prisma_decisions,
        "reports": reports,
        "features": features,
        "ws_prim": ws_prim,
        "ws_rev": ws_rev
    }


def export_source_tables(data):
    """Export machine-readable CSV and JSON tables for every figure and summary."""
    reports = data["reports"]
    features = data["features"]
    cohort = data["cohort"]

    # Table 0: PRISMA Count Reconciliation
    t0_rows = [
        {"Stage": "Database Identification", "Item": "PubMed records identified (2023-2026)", "Count": 868, "Status": "Documented", "Source": "PubMed Search Records"},
        {"Stage": "Database Identification", "Item": "IEEE Xplore records identified (2023-2026)", "Count": 1092, "Status": "Documented", "Source": "IEEE Search Records"},
        {"Stage": "Database Identification", "Item": "SpringerLink open access records identified", "Count": 212, "Status": "Documented", "Source": "Springer Search Records"},
        {"Stage": "Database Identification", "Item": "Scopus database search", "Count": "Not run", "Status": "Not run (no institutional access)", "Source": "Search Log"},
        {"Stage": "Database Identification", "Item": "Total database search records identified", "Count": 2172, "Status": "Audited", "Source": "Search Strategies & Export Counts"},
        {"Stage": "Database Deduplication", "Item": "Duplicates removed before screening", "Count": 88, "Status": "Audited", "Source": "Merge ledger"},
        {"Stage": "Database Deduplication", "Item": "Other record types / invalid removed", "Count": 9, "Status": "Audited", "Source": "Merge ledger"},
        {"Stage": "Database Screening", "Item": "Records screened on title", "Count": 2075, "Status": "Audited", "Source": "Title/Abstract Register"},
        {"Stage": "Database Screening", "Item": "Title exclusions (E1 659; E2 151; E3 64; E5 137)", "Count": 1011, "Status": "Audited", "Source": "Title/Abstract Register"},
        {"Stage": "Database Screening", "Item": "Records screened on abstract", "Count": 1064, "Status": "Audited", "Source": "Title/Abstract Register"},
        {"Stage": "Database Screening", "Item": "Abstract exclusions (incl. 4 screening duplicates)", "Count": 342, "Status": "Audited", "Source": "Title/Abstract Register"},
        {"Stage": "Database Screening", "Item": "Scope exclusions (RAG-only non-agentic first pass)", "Count": 467, "Status": "Audited", "Source": "Title/Abstract Register"},
        {"Stage": "Database Retrieval", "Item": "First-pass database reports sought", "Count": 255, "Status": "Audited", "Source": "Retrieval Ledger"},
        {"Stage": "Database Retrieval", "Item": "Reopened database records from cross-checks", "Count": 9, "Status": "Audited (3 title, 3 abstract, 3 scope)", "Source": "Decision Register"},
        {"Stage": "Database Retrieval", "Item": "Total database reports sought", "Count": 264, "Status": "Audited (255 + 9)", "Source": "Decision Register"},
        {"Stage": "Database Retrieval", "Item": "Database reports not retrieved", "Count": 134, "Status": "Audited", "Source": "Decision Register"},
        {"Stage": "Database Eligibility", "Item": "Database reports assessed for eligibility", "Count": 130, "Status": "Audited (264 - 134)", "Source": "Decision Register"},
        {"Stage": "Database Eligibility", "Item": "Database reports excluded on full text", "Count": 42, "Status": "Audited (E7 29, E2 5, E5 5, E3 2, E6 1)", "Source": "Decision Register"},
        {"Stage": "Database Inclusion", "Item": "Database reports included in historical primary", "Count": 88, "Status": "Audited (130 - 42)", "Source": "Decision Register"},
        {"Stage": "Other Sources", "Item": "Supplementary source entries (46 pilot + 48 downloads)", "Count": 94, "Status": "Audited", "Source": "Supplementary Ledger"},
        {"Stage": "Other Sources", "Item": "Linked to database records (23) or repeated (1)", "Count": 24, "Status": "Audited", "Source": "Supplementary Ledger"},
        {"Stage": "Other Sources", "Item": "Additional reports tracked to review", "Count": 70, "Status": "Audited (94 - 24)", "Source": "Supplementary Ledger"},
        {"Stage": "Other Sources", "Item": "Other-source reports not retrieved", "Count": 1, "Status": "Audited (incomplete preview)", "Source": "Decision Register"},
        {"Stage": "Other Sources", "Item": "Other-source reports assessed for eligibility", "Count": 69, "Status": "Audited (70 - 1)", "Source": "Decision Register"},
        {"Stage": "Other Sources", "Item": "Other-source reports excluded on full text", "Count": 41, "Status": "Audited (E7 18, E2 10, E5 9, E3 3, E4 1)", "Source": "Decision Register"},
        {"Stage": "Other Sources", "Item": "Other-source reports included in historical primary", "Count": 28, "Status": "Audited (69 - 41)", "Source": "Decision Register"},
        {"Stage": "Combined Historical Primary", "Item": "Historical included primary reports", "Count": 116, "Status": "Historical cohort (88 DB + 28 Other)", "Source": "All Decisions JSON"},
        {"Stage": "Purposive Secondary Candidates", "Item": "Candidates assessed for clinical LLM comparison", "Count": 26, "Status": "Audited", "Source": "Secondary Assessment"},
        {"Stage": "Purposive Secondary Candidates", "Item": "Core secondary clinical LLM reports", "Count": 24, "Status": "Pre-audit baseline", "Source": "Secondary Assessment"},
        {"Stage": "Purposive Secondary Candidates", "Item": "Related language-model comparator (P027 OPT-125M)", "Count": 1, "Status": "Retained separately", "Source": "Secondary Assessment"},
        {"Stage": "Purposive Secondary Candidates", "Item": "Held for implementation clarification (P030 GPT-4o)", "Count": 1, "Status": "Held separately", "Source": "Secondary Assessment"},
        {"Stage": "31-Oct-2026 Audit Reconciled Primary", "Item": "Historical primary reports audited", "Count": 116, "Status": "Reconciled base", "Source": "Extraction Cleanup Applied"},
        {"Stage": "31-Oct-2026 Audit Reconciled Primary", "Item": "Retained in active primary clinical-agent cohort", "Count": 100, "Status": "Active primary", "Source": "Current Extraction Cohort"},
        {"Stage": "31-Oct-2026 Audit Reconciled Primary", "Item": "Transferred from primary to secondary comparison", "Count": 6, "Status": "Moved to secondary", "Source": "Relevance Audit CSV"},
        {"Stage": "31-Oct-2026 Audit Reconciled Primary", "Item": "Removed: Methods/background only", "Count": 5, "Status": "Excluded from clinical synthesis", "Source": "Relevance Audit CSV"},
        {"Stage": "31-Oct-2026 Audit Reconciled Primary", "Item": "Removed: Held for scope/implementation clarification", "Count": 5, "Status": "Unresolved eligibility hold", "Source": "Relevance Audit CSV"},
        {"Stage": "31-Oct-2026 Audit Reconciled Secondary", "Item": "Active secondary comparison reports (24 core + 6 transferred)", "Count": 30, "Status": "Active secondary", "Source": "Current Extraction Cohort"},
        {"Stage": "Active Extraction Cohort", "Item": "Total active research reports in synthesis", "Count": 130, "Status": "100 Primary + 30 Secondary", "Source": "Current Extraction Cohort"},
        {"Stage": "Separate Evidence Cohorts", "Item": "Systematic reviews & meta-analyses (2023+)", "Count": 23, "Status": "Separate Related Work cohort", "Source": "Doctor Format Review Values"},
        {"Stage": "Separate Evidence Cohorts", "Item": "Methods/background papers preserved", "Count": 5, "Status": "Preserved outside clinical synthesis", "Source": "Removed from Active Extraction"},
        {"Stage": "Separate Evidence Cohorts", "Item": "Eligibility holds pending resolution (5 primary + 1 secondary)", "Count": 6, "Status": "Unresolved eligibility", "Source": "Removed from Active Extraction"},
        {"Stage": "Unresolved Investigation Linkage", "Item": "Confirmed unique clinical investigations / trials", "Count": "Unresolved", "Status": "Report-to-study linkage pending", "Source": "PRISMA Record Limits"},
        {"Stage": "Unresolved Independent Extraction", "Item": "Independently verified extraction reports", "Count": 0, "Status": "130/130 Not checked; Checked by blank", "Source": "Doctor Format Workbook"}
    ]
    pd.DataFrame(t0_rows).to_csv(TABLE_DIR / "Table0_PRISMA_Count_Reconciliation.csv", index=False)
    with open(TABLE_DIR / "Table0_PRISMA_Count_Reconciliation.json", "w", encoding="utf-8") as f:
        json.dump(t0_rows, f, indent=2)

    # Table 1: Active Reports by Topic (Figure 1 source)
    t1_rows = []
    for t in TOPIC_ORDER:
        prim = sum(1 for r in reports if r["topic"] == t and r["group"] == "Primary")
        sec = sum(1 for r in reports if r["topic"] == t and r["group"] == "Secondary")
        tot = prim + sec
        pct = (tot / 130.0) * 100
        t1_rows.append({
            "topic": t,
            "short_topic": TOPIC_SHORT[t],
            "primary_reports": prim,
            "secondary_reports": sec,
            "total_reports": tot,
            "percent_of_cohort": round(pct, 2),
            "denominator": 130
        })
    pd.DataFrame(t1_rows).to_csv(TABLE_DIR / "Table1_Reports_by_Topic.csv", index=False)
    with open(TABLE_DIR / "Table1_Reports_by_Topic.json", "w", encoding="utf-8") as f:
        json.dump(t1_rows, f, indent=2)

    # Table 2: Publication Years by Group (Figure 2 source)
    t2_rows = []
    for yr in [2023, 2024, 2025, 2026]:
        prim = sum(1 for r in reports if r["year"] == yr and r["group"] == "Primary")
        sec = sum(1 for r in reports if r["year"] == yr and r["group"] == "Secondary")
        tot = prim + sec
        pct = (tot / 130.0) * 100
        t2_rows.append({
            "year": yr,
            "primary_reports": prim,
            "secondary_reports": sec,
            "total_reports": tot,
            "percent_of_cohort": round(pct, 2),
            "denominator": 130
        })
    pd.DataFrame(t2_rows).to_csv(TABLE_DIR / "Table2_Publication_Years.csv", index=False)
    with open(TABLE_DIR / "Table2_Publication_Years.json", "w", encoding="utf-8") as f:
        json.dump(t2_rows, f, indent=2)

    # Table 3: Reporting Coverage Across 46 Groups (Figure 3 source)
    t3_rows = []
    for f in features:
        c_all = f["all_counts"]
        c_prim = f["prim_counts"]
        c_sec = f["sec_counts"]
        y = c_all.get("Yes", 0)
        n = c_all.get("No", 0)
        nr = c_all.get("NR", 0)
        unc = c_all.get("Unclear", 0)
        na = c_all.get("N/A", 0)
        tot = y + n + nr + unc + na
        app_den = 130 - na
        pct_all = (y / 130.0) * 100
        pct_app = (y / app_den * 100) if app_den > 0 else 0.0

        t3_rows.append({
            "row_index": f["row"],
            "dimension": f["dimension"],
            "feature": f["name"],
            "components": f["components"],
            "yes_all": y,
            "no_all": n,
            "nr_all": nr,
            "unclear_all": unc,
            "na_all": na,
            "total_reports": tot,
            "pct_yes_all": round(pct_all, 2),
            "applicable_denominator": app_den,
            "pct_yes_applicable": round(pct_app, 2),
            "yes_primary": c_prim.get("Yes", 0),
            "nr_primary": c_prim.get("NR", 0),
            "unclear_primary": c_prim.get("Unclear", 0),
            "na_primary": c_prim.get("N/A", 0),
            "yes_secondary": c_sec.get("Yes", 0),
            "nr_secondary": c_sec.get("NR", 0),
            "unclear_secondary": c_sec.get("Unclear", 0),
            "na_secondary": c_sec.get("N/A", 0),
            "yes_reviews_benchmark": f["rev_counts"].get("Yes", 0)
        })
    pd.DataFrame(t3_rows).to_csv(TABLE_DIR / "Table3_Coverage_46_Comparison_Groups.csv", index=False)
    with open(TABLE_DIR / "Table3_Coverage_46_Comparison_Groups.json", "w", encoding="utf-8") as f:
        json.dump(t3_rows, f, indent=2)

    # Table 4: Topic by Feature Heatmap (Figure 4 source)
    t4_rows = []
    topic_cols = {t: [r["col"] for r in reports if r["topic"] == t] for t in TOPIC_ORDER}
    for f in features:
        row_dict = {
            "dimension": f["dimension"],
            "feature": f["name"]
        }
        for t in TOPIC_ORDER:
            cols = topic_cols[t]
            yes_cnt = sum(1 for c in cols if f["values_by_col"][c] == "Yes")
            pct = (yes_cnt / len(cols)) * 100.0 if cols else 0.0
            row_dict[t] = round(pct, 2)
            row_dict[f"{t}_count"] = f"{yes_cnt}/{len(cols)}"
        t4_rows.append(row_dict)
    pd.DataFrame(t4_rows).to_csv(TABLE_DIR / "Table4_Topic_Feature_Heatmap_Matrix.csv", index=False)
    with open(TABLE_DIR / "Table4_Topic_Feature_Heatmap_Matrix.json", "w", encoding="utf-8") as f:
        json.dump(t4_rows, f, indent=2)

    # Table 5: Safety and Outcomes Coverage (Figure 5 source)
    safety_outcome_fnames = [
        "Human oversight / accountability",
        "Safety / recovery",
        "Explanation / traceability",
        "Privacy / consent / security",
        "Fairness / access",
        "Output quality",
        "Efficiency / resource use",
        "Task / tool performance",
        "Consistency",
        "Communication / readability",
        "User experience / wellbeing",
        "Patient evaluation"
    ]
    t5_rows = []
    for fn in safety_outcome_fnames:
        feat = next(f for f in features if f["name"] == fn)
        c_all = feat["all_counts"]
        c_prim = feat["prim_counts"]
        c_sec = feat["sec_counts"]
        t5_rows.append({
            "dimension": feat["dimension"],
            "feature": fn,
            "primary_yes": c_prim.get("Yes", 0),
            "primary_nr": c_prim.get("NR", 0),
            "primary_unclear": c_prim.get("Unclear", 0),
            "primary_na": c_prim.get("N/A", 0),
            "primary_pct_yes": round(c_prim.get("Yes", 0) / 100.0 * 100, 2),
            "secondary_yes": c_sec.get("Yes", 0),
            "secondary_nr": c_sec.get("NR", 0),
            "secondary_unclear": c_sec.get("Unclear", 0),
            "secondary_na": c_sec.get("N/A", 0),
            "secondary_pct_yes": round(c_sec.get("Yes", 0) / 30.0 * 100, 2),
            "total_yes": c_all.get("Yes", 0),
            "total_nr": c_all.get("NR", 0),
            "total_unclear": c_all.get("Unclear", 0),
            "total_na": c_all.get("N/A", 0),
            "total_pct_yes": round(c_all.get("Yes", 0) / 130.0 * 100, 2)
        })
    pd.DataFrame(t5_rows).to_csv(TABLE_DIR / "Table5_Safety_and_Outcomes_Coverage.csv", index=False)
    with open(TABLE_DIR / "Table5_Safety_and_Outcomes_Coverage.json", "w", encoding="utf-8") as f:
        json.dump(t5_rows, f, indent=2)

    # Table 6: AD01-AD05 Proposed Additions Coverage (Figure 6 source)
    ad_rows = []
    for f in features:
        if f["dimension"] == "Research additions":
            c_all = f["all_counts"]
            c_prim = f["prim_counts"]
            c_sec = f["sec_counts"]
            c_rev = f["rev_counts"]
            ad_rows.append({
                "code": f["name"].split(":")[0].strip(),
                "feature": f["name"],
                "primary_yes": c_prim.get("Yes", 0),
                "primary_nr": c_prim.get("NR", 0),
                "primary_unclear": c_prim.get("Unclear", 0),
                "primary_na": c_prim.get("N/A", 0),
                "primary_pct_all": round(c_prim.get("Yes", 0) / 100.0 * 100, 2),
                "primary_pct_app": round(c_prim.get("Yes", 0) / (100 - c_prim.get("N/A", 0)) * 100, 2) if (100 - c_prim.get("N/A", 0)) > 0 else 0.0,
                "secondary_yes": c_sec.get("Yes", 0),
                "secondary_nr": c_sec.get("NR", 0),
                "secondary_unclear": c_sec.get("Unclear", 0),
                "secondary_na": c_sec.get("N/A", 0),
                "secondary_pct_all": round(c_sec.get("Yes", 0) / 30.0 * 100, 2),
                "secondary_pct_app": round(c_sec.get("Yes", 0) / (30 - c_sec.get("N/A", 0)) * 100, 2) if (30 - c_sec.get("N/A", 0)) > 0 else 0.0,
                "review_yes": c_rev.get("Yes", 0),
                "review_total": 23,
                "total_active_yes": c_all.get("Yes", 0),
                "total_active_nr": c_all.get("NR", 0),
                "total_active_unclear": c_all.get("Unclear", 0),
                "total_active_na": c_all.get("N/A", 0)
            })
    pd.DataFrame(ad_rows).to_csv(TABLE_DIR / "Table6_AD01_AD05_Coverage.csv", index=False)
    with open(TABLE_DIR / "Table6_AD01_AD05_Coverage.json", "w", encoding="utf-8") as f:
        json.dump(ad_rows, f, indent=2)

    print("Successfully exported all source tables to CSV and JSON.")


def save_plot(fig, filename_base):
    """Save plot as high-resolution PNG (300 dpi) and SVG."""
    png_path = FIG_DIR / f"{filename_base}.png"
    svg_path = FIG_DIR / f"{filename_base}.svg"
    print(f"Writing {filename_base}.png (300 dpi)...")
    fig.savefig(png_path, dpi=300, facecolor="white", bbox_inches="tight")
    print(f"Writing {filename_base}.svg...")
    fig.savefig(svg_path, facecolor="white", bbox_inches="tight")
    svg_path.write_text('\n'.join(line.rstrip() for line in svg_path.read_text(encoding='utf8').splitlines())+'\n', encoding='utf8')
    fig.savefig(FIG_DIR / f"{filename_base}.pdf", facecolor="white", bbox_inches="tight")
    plt.close(fig)


def draw_figure_0_prisma(data):
    """Figure 0: PRISMA 2020 Provisional Flow Diagram for the 130-report extraction cohort."""
    fig, ax = plt.subplots(figsize=(15, 17))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    # Title & Subtitle
    ax.text(50, 98.5, "PRISMA 2020 Flow Diagram: Clinical AI Agents & LLM Applications",
            ha="center", va="top", fontsize=17, weight="bold", color=NAVY)
    ax.text(50, 96.2, "Provisional report-level selection flow reconciled to 31 October 2026 relevance audit.\nUnique investigation linkage (n = unresolved) and independent extraction verification remain pending.",
            ha="center", va="top", fontsize=9.5, color=SLATE, multialignment="center")

    def draw_box(x, y, w, h, title, lines, fill_color="#F8FAFC", edge_color=BORDER, title_color=DARK):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.0",
                             linewidth=1.2, edgecolor=edge_color, facecolor=fill_color)
        ax.add_patch(box)
        ax.text(x + w / 2, y + h - 1.2, title, ha="center", va="top", fontsize=9.2, weight="bold", color=title_color)
        if lines:
            text_str = "\n".join(lines)
            ax.text(x + w / 2, y + h - 3.2, text_str, ha="center", va="top", fontsize=8.0, color=DARK, linespacing=1.25)

    def draw_arrow(x1, y1, x2, y2, color=SLATE):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=12,
                                     linewidth=1.2, color=color))

    # STAGE BANNERS ON LEFT
    stages = [
        ("IDENTIFICATION", 88, NAVY),
        ("SCREENING", 68, "#0284C7"),
        ("RETRIEVAL & ELIGIBILITY", 47, "#D97706"),
        ("RECONCILIATION & AUDIT", 27, "#7C3AED"),
        ("INCLUSION IN SYNTHESIS", 9, "#059669")
    ]
    for name, y_pos, col in stages:
        ax.text(2.2, y_pos, name, rotation=90, ha="center", va="center", fontsize=8.5, weight="bold", color=col)
        ax.plot([4.2, 4.2], [y_pos - 7, y_pos + 7], color=col, linewidth=2.5)

    # 1. IDENTIFICATION
    # Database Box
    draw_box(6, 85, 42, 9, "DATABASE IDENTIFICATION (n = 2,172)", [
        "PubMed (2023-2026): n = 868",
        "IEEE Xplore (2023-2026): n = 1,092",
        "SpringerLink (Open Access): n = 212",
        "Scopus: Not run (no institutional access)"
    ], fill_color="#EFF6FF", edge_color="#3B82F6", title_color=NAVY)

    # Other Sources Box
    draw_box(52, 85, 42, 9, "OTHER / SUPPLEMENTARY SOURCES (n = 94)", [
        "Preselected test/pilot papers: n = 46",
        "Additional downloaded reports: n = 48",
        "Purposive collection from feature test & imports;",
        "not an exhaustive independent search."
    ], fill_color="#FFFBEB", edge_color="#F59E0B", title_color="#B45309")

    # 2. DEDUPLICATION & PRE-SCREENING
    draw_arrow(27, 85, 27, 80)
    draw_arrow(27, 76.5, 38, 76.5)
    # Deduplication removed
    draw_box(38, 74, 25, 6, "Removed before screening (n = 97)", [
        "Duplicate records: n = 88",
        "Invalid / non-research types: n = 9"
    ], fill_color="#FEF2F2", edge_color="#EF4444", title_color="#B91C1C")

    # Other sources linking
    draw_arrow(73, 85, 73, 80)
    draw_arrow(73, 76.5, 60, 76.5)
    draw_box(52, 73.5, 33, 6.5, "Linked / repeated entries (n = 24)", [
        "Linked to database search: n = 23",
        "(9 reopened earlier exclusions; 14 linked)",
        "Repeated in download batch: n = 1"
    ], fill_color="#FEF2F2", edge_color="#EF4444", title_color="#B91C1C")

    # 3. TITLE & ABSTRACT SCREENING
    draw_box(6, 70, 30, 6, "Title screening (n = 2,075)", [
        "Database records screened after deduplication"
    ], fill_color="#F0F9FF", edge_color="#0284C7")
    draw_arrow(21, 70, 21, 65)

    draw_arrow(36, 73, 40, 73)
    draw_box(40, 70, 26, 6, "Title exclusions (n = 1,011)", [
        "E1 (Off-topic): 659; E2 (Non-primary): 151",
        "E3 (Exam/Education): 64; E5 (Data): 137"
    ], fill_color="#FEF2F2", edge_color="#EF4444", title_color="#B91C1C")

    draw_box(6, 59, 30, 6, "Abstract screening (n = 1,064)", [
        "Records passing title screening"
    ], fill_color="#F0F9FF", edge_color="#0284C7")
    draw_arrow(21, 59, 21, 53)

    draw_arrow(36, 62, 40, 62)
    draw_box(40, 58, 27, 7.5, "Abstract exclusions (n = 809)", [
        "First-pass abstract exclusions: n = 342",
        "(Includes 4 duplicates found in screening)",
        "Scope exclusions (RAG-only): n = 467",
        "(Non-agentic static retrieval first pass)"
    ], fill_color="#FEF2F2", edge_color="#EF4444", title_color="#B91C1C")

    # Other sources tracked
    draw_box(70, 64, 25, 6, "Additional reports (n = 70)", [
        "Unique supplementary reports",
        "(94 entries - 24 linked/repeats)"
    ], fill_color="#FFFBEB", edge_color="#F59E0B")
    draw_arrow(82.5, 64, 82.5, 56)

    # 4. RETRIEVAL & ELIGIBILITY
    draw_box(6, 47, 34, 6, "Database reports sought (n = 264)", [
        "255 first-pass pool + 9 reopened records",
        "(Reopened: 3 title, 3 abstract, 3 scope)"
    ], fill_color="#F8FAFC", edge_color=BORDER)
    draw_arrow(23, 47, 23, 41)

    draw_arrow(40, 50, 44, 50)
    draw_box(44, 47, 24, 6, "Not retrieved (n = 134)", [
        "Full-text unavailable / paywall",
        "institutional request unfulfilled"
    ], fill_color="#F1F5F9", edge_color="#94A3B8")

    draw_box(70, 50, 25, 6, "Other reports sought (n = 70)", [
        "Full-text available locally in library"
    ], fill_color="#F8FAFC", edge_color=BORDER)
    draw_arrow(82.5, 50, 82.5, 41)

    draw_arrow(70, 48, 64, 48)
    draw_box(44, 38.5, 24, 5.5, "Not retrieved (n = 1)", [
        "Incomplete preview file",
        "(ATCMD-Bench)"
    ], fill_color="#F1F5F9", edge_color="#94A3B8")

    # Reports Assessed
    draw_box(6, 35, 34, 6, "Database assessed (n = 130)", [
        "Full-text evaluated against criteria",
        "(122 original + 8 reopened with full text)"
    ], fill_color="#EFF6FF", edge_color="#3B82F6")
    draw_arrow(23, 35, 23, 29)

    draw_box(70, 35, 25, 6, "Other assessed (n = 69)", [
        "Full-text evaluated (70 sought - 1)"
    ], fill_color="#FFFBEB", edge_color="#F59E0B")
    draw_arrow(82.5, 35, 82.5, 29)

    # Full text exclusions
    draw_box(41, 31, 28, 6.5, "Full-text exclusions (n = 83)", [
        "Database route: 42 excluded",
        "Other sources: 41 excluded",
        "Reasons: E7 (No agent) 47; E2 15; E5 14; E3 5; E4 1; E6 1"
    ], fill_color="#FEF2F2", edge_color="#EF4444", title_color="#B91C1C")
    draw_arrow(40, 37, 41, 35.5)
    draw_arrow(70, 37, 69, 35.5)

    # Historical 116 Primary + 24 Secondary Purposive
    draw_box(6, 23, 34, 6, "Historical primary cohort (n = 116)", [
        "88 Database route + 28 Other sources route"
    ], fill_color="#F0FDF4", edge_color="#22C55E", title_color="#15803D")

    draw_box(70, 23, 25, 6, "Purposive secondary (n = 24)", [
        "26 candidates: 24 core LLM retained,",
        "1 comparator (P027), 1 hold (P030)"
    ], fill_color="#FFFBEB", edge_color="#F59E0B", title_color="#B45309")

    # 5. RECONCILIATION AUDIT (31 OCTOBER 2026)
    draw_arrow(23, 23, 23, 16)
    draw_arrow(82.5, 23, 82.5, 16)

    # Reconciled Primary
    draw_box(6, 11, 40, 5, "RECONCILED PRIMARY COHORT: n = 100", [
        "116 historical - 6 transferred - 5 methods - 5 holds",
        "All 100 evaluate clinical multi-agent / tool-using systems."
    ], fill_color="#EFF6FF", edge_color=NAVY, title_color=NAVY)

    # Transfer arrow
    draw_arrow(36, 13.5, 54, 13.5, color="#7C3AED")
    ax.text(45, 14.5, "6 Transferred to Secondary\n(Non-agentic / edge LLM)", ha="center", va="bottom", fontsize=7.2, color="#7C3AED", weight="bold")

    # Reconciled Secondary
    draw_box(54, 11, 41, 5, "RECONCILED SECONDARY COHORT: n = 30", [
        "24 historical core + 6 transferred from primary",
        "Evaluates clinical single-LLM / prompting comparators."
    ], fill_color="#FFFBEB", edge_color=AMBER, title_color=AMBER)

    # Inactive Box (Methods + Holds)
    draw_box(6, 1.5, 40, 8, "EXCLUDED / HELD FROM SYNTHESIS (n = 10)", [
        "Methods/Background Only (n = 5): R0020, R0055, R0093, R0097, R0102",
        "(Retained for infrastructure, IR or training benchmarks)",
        "Eligibility Holds Pending Resolution (n = 5): R0017, R0025, R0054, R0083, R0090",
        "(Hold for implementation vs demonstration clarification)"
    ], fill_color="#FEF3C7", edge_color="#D97706", title_color="#92400E")
    draw_arrow(23, 11, 23, 9.5, color="#D97706")

    # Active Total Synthesis Box
    draw_box(54, 1.5, 41, 8, "ACTIVE RESEARCH REPORT SYNTHESIS: N = 130", [
        "100 Primary Agentic + 30 Secondary Clinical LLM Reports",
        "Covering 8 clinical topics across 46 comparison groups.",
        "SEPARATE BENCHMARK: 23 Systematic Reviews (2023+).",
        "UNRESOLVED: Unique study linkage & independent checking."
    ], fill_color="#ECFDF5", edge_color="#059669", title_color="#065F46")
    draw_arrow(74.5, 11, 74.5, 9.5, color="#059669")

    save_plot(fig, "PRISMA_2020_Provisional_Flowchart")


def draw_figure_1_topics(data):
    """Figure 1: Active reports by topic, separated into primary and secondary."""
    reports = data["reports"]
    topic_data = []
    for t in TOPIC_ORDER:
        prim = sum(1 for r in reports if r["topic"] == t and r["group"] == "Primary")
        sec = sum(1 for r in reports if r["topic"] == t and r["group"] == "Secondary")
        topic_data.append({
            "topic": TOPIC_SHORT[t],
            "full_topic": t,
            "Primary": prim,
            "Secondary": sec,
            "Total": prim + sec
        })

    df = pd.DataFrame(topic_data)

    fig, ax = plt.subplots(figsize=(12, 7.5))
    y_pos = np.arange(len(df))
    bar_height = 0.58

    bars_prim = ax.barh(y_pos, df["Primary"], height=bar_height, label="Primary Agentic Reports (n = 100)",
                        color=NAVY, edgecolor="white", linewidth=0.8)
    bars_sec = ax.barh(y_pos, df["Secondary"], left=df["Primary"], height=bar_height,
                       label="Secondary Clinical LLM Reports (n = 30)", color=AMBER, edgecolor="white", linewidth=0.8)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(df["topic"], fontsize=10.5, weight="medium", color=DARK)
    ax.invert_yaxis()
    ax.set_xlabel("Number of active research reports", fontsize=11, weight="bold", color=DARK, labelpad=8)
    ax.set_xlim(0, 35)
    ax.xaxis.set_major_locator(ticker.MultipleLocator(5))
    ax.xaxis.set_minor_locator(ticker.MultipleLocator(1))

    # Grid and spines
    ax.grid(axis="x", linestyle="--", alpha=0.5, color="#CBD5E1")
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)

    # Annotations on bars
    for i, row in df.iterrows():
        p_val = row["Primary"]
        s_val = row["Secondary"]
        tot = row["Total"]
        pct = (tot / 130.0) * 100

        # Primary label
        if p_val >= 3:
            ax.text(p_val / 2, i, f"{p_val}", ha="center", va="center", color="white", fontsize=9.5, weight="bold")
        # Secondary label
        if s_val >= 2:
            ax.text(p_val + s_val / 2, i, f"{s_val}", ha="center", va="center", color="white", fontsize=9.5, weight="bold")
        # Total at end
        ax.text(tot + 0.6, i, f"{tot} ({pct:.1f}%)", ha="left", va="center", color=DARK, fontsize=10, weight="bold")

    # Titles and notes
    ax.set_title("Active Research Reports by Clinical Topic (N = 130)", loc="left", fontsize=15, weight="bold", color=NAVY, pad=24)
    ax.text(0, 1.025, "Stratified by analysis group: 100 primary agentic reports vs. 30 secondary clinical-LLM comparators across 8 clinical domains.",
            transform=ax.transAxes, fontsize=9.5, color=SLATE)

    ax.legend(loc="lower right", frameon=True, facecolor=LIGHT_BG, edgecolor=BORDER, fontsize=10)
    fig.tight_layout()
    save_plot(fig, "Fig1_Active_Reports_by_Topic")


def draw_figure_2_years(data):
    """Figure 2: Publication years by analysis group (2023-2026)."""
    reports = data["reports"]
    years = [2023, 2024, 2025, 2026]
    prim_counts = [sum(1 for r in reports if r["year"] == yr and r["group"] == "Primary") for yr in years]
    sec_counts = [sum(1 for r in reports if r["year"] == yr and r["group"] == "Secondary") for yr in years]
    tot_counts = [p + s for p, s in zip(prim_counts, sec_counts)]

    x = np.arange(len(years))
    width = 0.36

    fig, ax = plt.subplots(figsize=(10, 6.5))

    rects1 = ax.bar(x - width/2, prim_counts, width, label="Primary Agentic (n = 100)", color=NAVY, edgecolor="white", linewidth=0.8)
    rects2 = ax.bar(x + width/2, sec_counts, width, label="Secondary Clinical LLM (n = 30)", color=AMBER, edgecolor="white", linewidth=0.8)

    ax.set_xticks(x)
    ax.set_xticklabels([f"{yr}\n(Total: {t})" for yr, t in zip(years, tot_counts)], fontsize=10.5, color=DARK, weight="medium")
    ax.set_ylabel("Number of reports", fontsize=11, weight="bold", color=DARK, labelpad=8)
    ax.set_ylim(0, 85)
    ax.yaxis.set_major_locator(ticker.MultipleLocator(10))

    ax.grid(axis="y", linestyle="--", alpha=0.5, color="#CBD5E1")
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)

    # Value labels
    for rect in rects1:
        h = rect.get_height()
        if h > 0:
            ax.text(rect.get_x() + rect.get_width()/2, h + 1.2, f"{int(h)}", ha="center", va="bottom", fontsize=10, weight="bold", color=NAVY)
    for rect in rects2:
        h = rect.get_height()
        if h > 0:
            ax.text(rect.get_x() + rect.get_width()/2, h + 1.2, f"{int(h)}", ha="center", va="bottom", fontsize=10, weight="bold", color=AMBER)

    # Annotation of growth
    ax.annotate(f"Collected primary reports\n{100 * prim_counts[-1] / sum(prim_counts):.0f}% published in 2026",
                xy=(3 - width/2, prim_counts[-1]), xytext=(1.6, 68),
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.2),
                fontsize=9.5, weight="bold", color=NAVY,
                bbox=dict(boxstyle="round,pad=0.4", facecolor="#EFF6FF", edgecolor="#3B82F6", lw=1))

    ax.set_title("Publication Years by Analysis Group (2023–2026, N = 130)", loc="left", fontsize=15, weight="bold", color=NAVY, pad=24)
    ax.text(0, 1.025, "Authoritative extraction years: 2026 reports include early-access preprints and peer-reviewed 2026 conference proceedings.",
            transform=ax.transAxes, fontsize=9.5, color=SLATE)

    ax.legend(loc="upper left", frameon=True, facecolor=LIGHT_BG, edgecolor=BORDER, fontsize=10)
    fig.tight_layout()
    save_plot(fig, "Fig2_Publication_Years_by_Group")


def draw_figure_3_coverage_46(data):
    """Figure 3: Reporting coverage across the 46 comparison groups (horizontal stacked bars)."""
    features = data["features"]
    # Group features by dimension in original order
    dims = []
    seen = set()
    for f in features:
        if f["dimension"] not in seen:
            dims.append(f["dimension"])
            seen.add(f["dimension"])

    feat_names = [f["name"] for f in features]
    yes_vals = [f["all_counts"].get("Yes", 0) for f in features]
    no_vals = [f["all_counts"].get("No", 0) for f in features]
    nr_vals = [f["all_counts"].get("NR", 0) for f in features]
    unc_vals = [f["all_counts"].get("Unclear", 0) for f in features]
    na_vals = [f["all_counts"].get("N/A", 0) for f in features]

    # Calculate percentages of N = 130
    y_pos = np.arange(len(features))

    fig, ax = plt.subplots(figsize=(15, 20))
    bar_height = 0.68

    p_yes = ax.barh(y_pos, yes_vals, height=bar_height, label="Yes (Reported / Described)", color=COLOR_YES)
    p_no = ax.barh(y_pos, no_vals, left=yes_vals, height=bar_height, label="No (Explicitly Absent)", color=COLOR_NO)
    left_nr = [y + n for y, n in zip(yes_vals, no_vals)]
    p_nr = ax.barh(y_pos, nr_vals, left=left_nr, height=bar_height, label="NR (Not Reported)", color=COLOR_NR)
    left_unc = [l + nr for l, nr in zip(left_nr, nr_vals)]
    p_unc = ax.barh(y_pos, unc_vals, left=left_unc, height=bar_height, label="Unclear / Ambiguous", color=COLOR_UNCLEAR)
    left_na = [l + u for l, u in zip(left_unc, unc_vals)]
    p_na = ax.barh(y_pos, na_vals, left=left_na, height=bar_height, label="N/A (Not Applicable)", color=COLOR_NA)

    ax.set_yticks(y_pos)
    # Include dimension indicator on feature labels
    labels_with_dim = [f"{f['name']}" for f in features]
    ax.set_yticklabels(labels_with_dim, fontsize=9, color=DARK)
    ax.invert_yaxis()
    ax.set_xlabel("Number of active reports (N = 130)", fontsize=11, weight="bold", color=DARK, labelpad=8)
    ax.set_xlim(0, 142)
    ax.xaxis.set_major_locator(ticker.MultipleLocator(20))
    ax.xaxis.set_minor_locator(ticker.MultipleLocator(5))

    ax.grid(axis="x", linestyle="--", alpha=0.5, color="#CBD5E1")
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)

    # Annotate Yes count and % at right
    for i, (y, na, f) in enumerate(zip(yes_vals, na_vals, features)):
        app_den = 130 - na
        pct_all = (y / 130.0) * 100
        pct_app = (y / app_den * 100) if app_den > 0 else 0
        if na > 0:
            annot = f"{y}/130 ({pct_all:.0f}%) | {pct_app:.0f}% app"
        else:
            annot = f"{y}/130 ({pct_all:.0f}%)"
        ax.text(131.5, i, annot, va="center", ha="left", fontsize=8.2, color=DARK, weight="bold" if y > 100 else "normal")

    # Add subtle background shading for alternating dimensions
    cur_d = ""
    start_idx = 0
    dim_ranges = []
    for idx, f in enumerate(features):
        if f["dimension"] != cur_d:
            if cur_d != "":
                dim_ranges.append((cur_d, start_idx, idx - 1))
            cur_d = f["dimension"]
            start_idx = idx
    dim_ranges.append((cur_d, start_idx, len(features) - 1))

    for d_name, s, e in dim_ranges:
        # Draw dimension indicator on the far left
        mid_y = (s + e) / 2
        ax.text(-0.5, mid_y, d_name[:18], ha="right", va="center", fontsize=8, weight="bold", color=NAVY, transform=ax.get_yaxis_transform())

    ax.set_title("Reporting Coverage Across 46 Compact Taxonomy Comparison Groups (N = 130)", loc="left", fontsize=15, weight="bold", color=NAVY, pad=24)
    ax.text(0, 1.018, "Exact counts of Yes, No, NR, Unclear, and N/A across all 130 active research reports. Grouped 'Yes' denotes >= 1 component reported, not efficacy or completeness.",
            transform=ax.transAxes, fontsize=9.2, color=SLATE)

    ax.legend(loc="upper right", bbox_to_anchor=(0.99, 1.02), ncol=5, frameon=True, facecolor=LIGHT_BG, edgecolor=BORDER, fontsize=8.8)
    fig.tight_layout()
    save_plot(fig, "Fig3_Reporting_Coverage_46_Groups")


def draw_figure_4_heatmap(data):
    """Figure 4: Topic-by-feature reporting heatmap (8 Clinical Topics x 46 Groups)."""
    reports = data["reports"]
    features = data["features"]
    topic_cols = {t: [r["col"] for r in reports if r["topic"] == t] for t in TOPIC_ORDER}

    matrix = np.zeros((len(features), len(TOPIC_ORDER)))
    for r_idx, f in enumerate(features):
        for c_idx, t in enumerate(TOPIC_ORDER):
            cols = topic_cols[t]
            yes_cnt = sum(1 for c in cols if f["values_by_col"][c] == "Yes")
            pct = (yes_cnt / len(cols)) * 100.0 if cols else 0.0
            matrix[r_idx, c_idx] = pct

    fig, ax = plt.subplots(figsize=(14, 18))

    cmap = sns.color_palette("Blues", as_cmap=True)
    sns.heatmap(matrix, cmap=cmap, vmin=0, vmax=100, annot=True, fmt=".0f",
                annot_kws={"size": 7.5, "weight": "medium"},
                linewidths=0.5, linecolor="#CBD5E1",
                cbar_kws={"label": "Reporting Prevalence (% of Reports with 'Yes')", "shrink": 0.6, "pad": 0.02},
                ax=ax)

    col_labels = [f"{TOPIC_SHORT[t]}\n(n = {len(topic_cols[t])})" for t in TOPIC_ORDER]
    ax.set_xticklabels(col_labels, rotation=25, ha="right", fontsize=9.5, weight="medium", color=DARK)

    row_labels = [f"{f['name']}" for f in features]
    ax.set_yticklabels(row_labels, rotation=0, fontsize=8.5, color=DARK)

    ax.set_title("Topic-by-Feature Reporting Heatmap Across 46 Comparison Groups", loc="left", fontsize=15, weight="bold", color=NAVY, pad=24)
    ax.text(0, 1.02, "Values indicate the percentage (%) of reports within each topic that report 'Yes' (at least one component described/evaluated). N = 130 reports.",
            transform=ax.transAxes, fontsize=9.5, color=SLATE)

    fig.tight_layout()
    save_plot(fig, "Fig4_Topic_by_Feature_Heatmap")


def draw_figure_5_safety_outcomes(data):
    """Figure 5: Detailed coverage of Safety, Oversight, and Patient Outcomes (12 features)."""
    features = data["features"]
    safety_outcome_fnames = [
        ("Human oversight / accountability", "Safety & Governance"),
        ("Safety / recovery", "Safety & Governance"),
        ("Explanation / traceability", "Safety & Governance"),
        ("Privacy / consent / security", "Safety & Governance"),
        ("Fairness / access", "Safety & Governance"),
        ("Output quality", "Outcomes"),
        ("Efficiency / resource use", "Outcomes"),
        ("Task / tool performance", "Outcomes"),
        ("Consistency", "Outcomes"),
        ("Communication / readability", "Outcomes"),
        ("User experience / wellbeing", "Outcomes"),
        ("Patient evaluation", "Outcomes")
    ]

    plot_data = []
    for fn, dim in safety_outcome_fnames:
        feat = next(f for f in features if f["name"] == fn)
        prim_yes = feat["prim_counts"].get("Yes", 0)
        sec_yes = feat["sec_counts"].get("Yes", 0)
        plot_data.append({
            "name": fn,
            "dimension": dim,
            "prim_pct": (prim_yes / 100.0) * 100.0,
            "sec_pct": (sec_yes / 30.0) * 100.0,
            "prim_cnt": prim_yes,
            "sec_cnt": sec_yes,
            "total_cnt": prim_yes + sec_yes,
            "total_pct": ((prim_yes + sec_yes) / 130.0) * 100.0
        })

    df = pd.DataFrame(plot_data)

    fig, ax = plt.subplots(figsize=(13, 8.5))
    y = np.arange(len(df))
    height = 0.38

    rects1 = ax.barh(y - height/2, df["prim_pct"], height=height, label="Primary Agentic (n = 100)", color=NAVY, edgecolor="white")
    rects2 = ax.barh(y + height/2, df["sec_pct"], height=height, label="Secondary Clinical LLM (n = 30)", color=AMBER, edgecolor="white")

    ax.set_yticks(y)
    ax.set_yticklabels(df["name"], fontsize=10.5, color=DARK, weight="medium")
    ax.invert_yaxis()
    ax.set_xlabel("Reporting prevalence (% with 'Yes')", fontsize=11, weight="bold", color=DARK, labelpad=8)
    ax.set_xlim(0, 110)
    ax.xaxis.set_major_locator(ticker.MultipleLocator(10))

    ax.grid(axis="x", linestyle="--", alpha=0.5, color="#CBD5E1")
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)

    # Annotations
    for i, row in df.iterrows():
        p_pct = row["prim_pct"]
        s_pct = row["sec_pct"]
        p_cnt = row["prim_cnt"]
        s_cnt = row["sec_cnt"]
        ax.text(p_pct + 1.2, i - height/2, f"{p_cnt}/100 ({p_pct:.0f}%)", va="center", ha="left", fontsize=8.8, color=NAVY, weight="bold")
        ax.text(s_pct + 1.2, i + height/2, f"{s_cnt}/30 ({s_pct:.0f}%)", va="center", ha="left", fontsize=8.8, color=AMBER, weight="bold")

    # Group dividers and labels
    ax.axhline(4.5, color="#94A3B8", linestyle=":", linewidth=1.2)
    ax.text(108, 2.0, "SAFETY & GOVERNANCE\n(5 Features)", ha="right", va="center", fontsize=10, weight="bold", color=SLATE)
    ax.text(108, 8.0, "MEASURED OUTCOMES\n(7 Features)", ha="right", va="center", fontsize=10, weight="bold", color=SLATE)

    ax.set_title("Reporting Coverage of Safety, Oversight, and Patient Outcomes", loc="left", fontsize=15, weight="bold", color=NAVY, pad=24)
    ax.text(0, 1.025, "Comparison of Primary Agentic Systems (n = 100) vs. Secondary Clinical LLM Applications (n = 30). Denominator: total reports in each group.",
            transform=ax.transAxes, fontsize=9.5, color=SLATE)

    ax.legend(loc="lower right", frameon=True, facecolor=LIGHT_BG, edgecolor=BORDER, fontsize=10)
    fig.tight_layout()
    save_plot(fig, "Fig5_Safety_Oversight_Patient_Outcomes")


def draw_figure_6_ad_features(data):
    """Figure 6: Reporting coverage of Proposed Research Additions AD01–AD05."""
    features = data["features"]
    ad_feats = [f for f in features if f["dimension"] == "Research additions"]

    codes = ["AD01", "AD02", "AD03", "AD04", "AD05"]
    short_names = [
        "AD01: Clinical meaning preservation",
        "AD02: Human–AI error complementarity",
        "AD03: Model-provider diversity",
        "AD04: Scoring-method dependence",
        "AD05: Evaluator-context dependence"
    ]

    p_yes = [f["prim_counts"].get("Yes", 0) for f in ad_feats]
    s_yes = [f["sec_counts"].get("Yes", 0) for f in ad_feats]
    r_yes = [f["rev_counts"].get("Yes", 0) for f in ad_feats]

    p_pct = [y / 100.0 * 100 for y in p_yes]
    s_pct = [y / 30.0 * 100 for y in s_yes]
    r_pct = [y / 23.0 * 100 for y in r_yes]

    x = np.arange(len(codes))
    width = 0.26

    fig, ax = plt.subplots(figsize=(12, 7))

    rects1 = ax.bar(x - width, p_pct, width, label="Primary Agentic Reports (n = 100)", color=NAVY, edgecolor="white")
    rects2 = ax.bar(x, s_pct, width, label="Secondary Clinical LLM (n = 30)", color=AMBER, edgecolor="white")
    rects3 = ax.bar(x + width, r_pct, width, label="Systematic Reviews Benchmark (n = 23)", color=COLOR_REVIEW, edgecolor="white")

    ax.set_xticks(x)
    ax.set_xticklabels([f"{c}\n{n.split(':')[1].strip()}" for c, n in zip(codes, short_names)], fontsize=9.5, color=DARK, weight="medium")
    ax.set_ylabel("Reporting prevalence (% with 'Yes')", fontsize=11, weight="bold", color=DARK, labelpad=8)
    ax.set_ylim(0, 35)
    ax.yaxis.set_major_locator(ticker.MultipleLocator(5))

    ax.grid(axis="y", linestyle="--", alpha=0.5, color="#CBD5E1")
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)

    # Annotations
    for rect, cnt, tot in zip(rects1, p_yes, [100]*5):
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, h + 0.6, f"{cnt}/{tot}\n({h:.0f}%)", ha="center", va="bottom", fontsize=8.5, weight="bold", color=NAVY)
    for rect, cnt, tot in zip(rects2, s_yes, [30]*5):
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, h + 0.6, f"{cnt}/{tot}\n({h:.0f}%)", ha="center", va="bottom", fontsize=8.5, weight="bold", color=AMBER)
    for rect, cnt, tot in zip(rects3, r_yes, [23]*5):
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, h + 0.6, f"{cnt}/{tot}\n({h:.0f}%)", ha="center", va="bottom", fontsize=8.5, color=COLOR_REVIEW)

    ax.set_title("Reporting Coverage of Proposed Research Additions (AD01–AD05)", loc="left", fontsize=15, weight="bold", color=NAVY, pad=24)
    ax.text(0, 1.025, "Primary n = 100; secondary n = 30. Review bars show retained mappings (n = 23), not a complete absence or novelty assessment.",
            transform=ax.transAxes, fontsize=9.5, color=SLATE)

    ax.legend(loc="upper right", frameon=True, facecolor=LIGHT_BG, edgecolor=BORDER, fontsize=9.5)
    fig.tight_layout()
    save_plot(fig, "Fig6_Research_Additions_AD01_AD05")


def generate_consolidated_pdf():
    """Generate a multi-page consolidated PDF with all figures, captions, tables, and notes."""
    pdf_path = OUT_DIR / "Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf"
    print(f"Generating consolidated PDF: {pdf_path.name}...")

    # Landscape Letter for beautiful figure layouts
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=landscape(letter),
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=HexColor(NAVY),
        alignment=0,
        spaceAfter=6
    )
    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10.5,
        leading=14,
        textColor=HexColor(SLATE),
        spaceAfter=15
    )
    h2_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=16,
        textColor=HexColor(NAVY),
        spaceBefore=10,
        spaceAfter=6
    )
    caption_style = ParagraphStyle(
        "FigCaption",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=11.5,
        textColor=HexColor(DARK),
        spaceBefore=6,
        spaceAfter=10
    )
    body_style = ParagraphStyle(
        "BodyDark",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=12.5,
        textColor=HexColor(DARK),
        spaceAfter=6
    )

    story = []

    # Title & Executive Summary
    story.append(Paragraph("Systematic Review of Clinical AI Agents & LLM Applications", title_style))
    story.append(Paragraph("Consolidated Visuals, Reconciled PRISMA Flow, and Methodological Synthesis Supporting Material<br/><b>Authoritative Cohort:</b> 130 Active Research Reports (100 Primary, 30 Secondary) | 46 Comparison Groups | Date: 31 October 2026", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=HexColor(NAVY), spaceAfter=12))

    exec_summary_text = (
        "<b>Executive Summary & Cohort Reconciliation:</b> This report presents the updated graphical, statistical, "
        "and methodological artifacts following the 31 October 2026 relevance audit and compact taxonomy restructuring. "
        "The active research synthesis cohort comprises <b>130 active reports (100 primary agentic and 30 secondary clinical LLM)</b>, "
        "reconciled from the previous 116-primary cohort via the retention of 100 primary reports, the transfer of 6 reports to secondary comparison, "
        "and the exclusion of 5 methods-only papers and 5 pending eligibility holds. A purposive cohort of 24 core secondary reports is retained (totaling 30 secondary). "
        "An independent benchmark of <b>23 systematic reviews and meta-analyses (2023–2026)</b> is maintained strictly separate. "
        "All 46 compact comparison groups are populated. However, <i>independent double-extraction checking (130/130 Not checked)</i> and "
        "<i>unique study-to-report linkage remain incomplete</i>; all visual findings must be interpreted as provisional evidence."
    )
    story.append(Paragraph(exec_summary_text, body_style))
    story.append(Spacer(1, 10))

    # Figure 0: PRISMA Diagram
    story.append(Paragraph("<b>Figure 0: PRISMA 2020 Provisional Flow Diagram</b>", h2_style))
    prisma_img = str(FIG_DIR / "PRISMA_2020_Provisional_Flowchart.png")
    story.append(RLImage(prisma_img, width=9.2*inch, height=5.2*inch))
    story.append(Paragraph("<b>Figure 0 Caption:</b> PRISMA 2020 provisional flow diagram tracking document counts from identification through screening, retrieval, eligibility assessment, and the 31 October 2026 relevance audit reconciliation. Database searches across PubMed (868), IEEE Xplore (1,092), and SpringerLink (212) identified 2,172 records (Scopus unexecuted due to access limits). Supplementary sources contributed 94 entries (46 pilot + 48 downloads; 24 linked/repeats). Across both routes, 334 reports were sought, 135 were not retrieved, and 199 were assessed on full text (83 excluded: E7=47, E2=15, E5=14, E3=5, E4=1, E6=1). The historical 116 primary cohort reconciles to 100 retained primary, 6 transferred to secondary, 5 methods-only, and 5 eligibility holds. Active secondary reports total 30 (24 core + 6 transferred). Active synthesis cohort N = 130 reports. Systematic reviews (n = 23), methods papers (n = 5), and holds (n = 5) remain separate. Unique investigation linkage and independent checking remain unresolved.", caption_style))
    story.append(PageBreak())

    # Figure 1: Reports by Topic
    story.append(Paragraph("<b>Figure 1: Active Research Reports by Clinical Topic</b>", h2_style))
    fig1_img = str(FIG_DIR / "Fig1_Active_Reports_by_Topic.png")
    story.append(RLImage(fig1_img, width=8.5*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 1 Caption:</b> Active research reports across the eight clinical topic categories (N = 130), stratified into Primary Agentic Reports (n = 100, navy bars) and Secondary Clinical LLM Reports (n = 30, amber bars). Diagnosis and clinical reasoning is the largest domain (n = 29; 24 primary, 5 secondary), followed by Clinical documentation, extraction and handoffs (n = 26; 9 primary, 17 secondary), Triage, emergency and acute-care decisions (n = 18; 18 primary, 0 secondary), Treatment planning and prescribing (n = 18; 14 primary, 4 secondary), Clinical prediction and screening (n = 18; 15 primary, 3 secondary), Patient communication (n = 15; 15 primary, 0 secondary), Calculations and devices (n = 4; 4 primary, 0 secondary), and Evidence retrieval and data access (n = 2; 1 primary, 1 secondary). Denominator: N = 130 active reports.", caption_style))
    story.append(PageBreak())

    # Figure 2: Publication Years
    story.append(Paragraph("<b>Figure 2: Publication Years by Analysis Group (2023–2026)</b>", h2_style))
    fig2_img = str(FIG_DIR / "Fig2_Publication_Years_by_Group.png")
    story.append(RLImage(fig2_img, width=8.2*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 2 Caption:</b> Distribution of publication years across analysis groups from 2023 through 2026 (N = 130). The collected primary reports number 0, 9, 22 and 69 in 2023, 2024, 2025 and 2026; secondary reports number 2, 8, 8 and 12. These counts describe the selected sample, not the growth rate of the entire research field. Tanno uses its first online publication year, 2024 (issue year 2025). Denominator: N = 130 reports.", caption_style))
    story.append(PageBreak())

    # Figure 3: Reporting Coverage Across 46 Groups
    story.append(Paragraph("<b>Figure 3: Reporting Coverage Across 46 Comparison Groups</b>", h2_style))
    fig3_img = str(FIG_DIR / "Fig3_Reporting_Coverage_46_Groups.png")
    story.append(RLImage(fig3_img, width=8.5*inch, height=5.2*inch))
    story.append(Paragraph("<b>Figure 3 Caption:</b> Reporting coverage across all 46 comparison groups in the compact clinical AI taxonomy (N = 130). Horizontal stacked bars show exact counts for Yes (reported/described, blue), No (explicitly absent, red), NR (not reported, grey), Unclear (amber), and N/A (not applicable, light slate). High reporting (>90%) characterizes foundational setup features: Patient population (130/130), System architecture (130/130), Study design (130/130), Evaluation method (130/130), Output quality (122/130), Model and version (121/130), and Care setting (124/130). Severe sparsity (<20%) is observed in translational features: Observed use / adoption (14/130), Patient evaluation (16/130), User experience (21/130), Fairness / access (23/130), and proposed additions AD01–AD05 (1 to 18 reports). Coding rule: grouped 'Yes' requires >= 1 component reported; it does not establish efficacy, implementation fidelity, or study quality.", caption_style))
    story.append(PageBreak())

    # Figure 4: Heatmap
    story.append(Paragraph("<b>Figure 4: Topic-by-Feature Reporting Heatmap</b>", h2_style))
    fig4_img = str(FIG_DIR / "Fig4_Topic_by_Feature_Heatmap.png")
    story.append(RLImage(fig4_img, width=8.2*inch, height=5.2*inch))
    story.append(Paragraph("<b>Figure 4 Caption:</b> Heatmap of reporting prevalence (% of reports within topic coded as 'Yes') across 8 clinical topics and 46 comparison groups. Sample sizes: Diagnosis (n=29), Documentation (n=26), Triage (n=18), Treatment (n=18), Prediction (n=18), Patient Communication (n=15), Calculations & Devices (n=4), Evidence Retrieval (n=2). Critical topic-level divergences emerge: Safety/recovery reporting is high in Triage (83%) and Communication (87%), but low in Prediction (33%) and Calculations (25%). Clinical record access is prominent in Documentation (85%) but negligible in simulated outpatient reasoning. Denominators: topic-specific sample sizes (n = 2 to 29).", caption_style))
    story.append(PageBreak())

    # Figure 5: Safety and Outcomes
    story.append(Paragraph("<b>Figure 5: Coverage of Safety, Oversight, and Patient Outcomes</b>", h2_style))
    fig5_img = str(FIG_DIR / "Fig5_Safety_Oversight_Patient_Outcomes.png")
    story.append(RLImage(fig5_img, width=8.5*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 5 Caption:</b> Stratified comparison of reporting prevalence between Primary Agentic (n = 100) and Secondary Clinical LLM (n = 30) reports across 12 safety, governance, and outcome features. While technical output quality (93% primary, 97% secondary) and human oversight mechanisms (88% primary, 80% secondary) are widely discussed, direct patient evaluations (10% primary, 20% secondary), user wellbeing (9% primary, 40% secondary), and fairness/access (18% primary, 17% secondary) are rarely evaluated. Denominators: Primary n = 100, Secondary n = 30.", caption_style))
    story.append(PageBreak())

    # Figure 6: AD01-AD05
    story.append(Paragraph("<b>Figure 6: Reporting Coverage of Proposed Research Additions (AD01–AD05)</b>", h2_style))
    fig6_img = str(FIG_DIR / "Fig6_Research_Additions_AD01_AD05.png")
    story.append(RLImage(fig6_img, width=8.5*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 6 Caption:</b> Reporting coverage of proposed research additions AD01–AD05 in Primary reports (n = 100), Secondary reports (n = 30), and the Systematic Reviews benchmark (n = 23). AD01 (Clinical meaning preservation) is reported in 10 primary (10%) and 8 secondary (27%) reports; AD02 (Human–AI error complementarity) is reported in 0 primary and 1 secondary report (3%); AD03 (Model-provider diversity) in 4 primary (4%) and 1 secondary report (3%); AD04 (Scoring-method dependence) in 11 primary (11%) and 3 secondary (10%) reports; and AD05 (Evaluator-context dependence) in 7 primary (7%) and 2 secondary (7%) reports. The retained mappings contain 0/23 Yes values for each addition. This identifies candidate synthesis questions; it does not establish absence from all reviews or complete novelty.", caption_style))

    doc.build(story)
    print(f"Consolidated PDF built successfully at {pdf_path}.")


def main():
    print("=== Step 1: Loading authoritative data ===")
    data = load_data()
    print(f"Loaded {len(data['reports'])} reports and {len(data['features'])} comparison groups.")

    print("\n=== Step 2: Exporting machine-readable source tables ===")
    export_source_tables(data)

    print("\n=== Step 3: Generating Figure 0 (PRISMA 2020 Provisional Flowchart) ===")
    draw_figure_0_prisma(data)

    print("\n=== Step 4: Generating Figure 1 (Active Reports by Topic) ===")
    draw_figure_1_topics(data)

    print("\n=== Step 5: Generating Figure 2 (Publication Years by Group) ===")
    draw_figure_2_years(data)

    print("\n=== Step 6: Generating Figure 3 (Reporting Coverage Across 46 Groups) ===")
    draw_figure_3_coverage_46(data)

    print("\n=== Step 7: Generating Figure 4 (Topic-by-Feature Heatmap) ===")
    draw_figure_4_heatmap(data)

    print("\n=== Step 8: Generating Figure 5 (Safety and Outcomes Coverage) ===")
    draw_figure_5_safety_outcomes(data)

    print("\n=== Step 9: Generating Figure 6 (Research Additions AD01-AD05) ===")
    draw_figure_6_ad_features(data)

    print("\n=== Step 10: Building Consolidated PDF ===")
    generate_consolidated_pdf()

    print("\n=== All visuals, PRISMA materials, and tables successfully created! ===")


if __name__ == "__main__":
    main()
