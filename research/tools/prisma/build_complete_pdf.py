# Enhanced PDF generator with complete dossier pages
import json
from pathlib import Path
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable, Image as RLImage, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
    Spacer, Table, TableStyle
)
import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "outputs" / "current_visuals_and_prisma"
FIG_DIR = OUT_DIR / "figures"
TABLE_DIR = OUT_DIR / "source_tables"

NAVY = "#1B365D"
AMBER = "#D97706"
DARK = "#1E293B"
SLATE = "#475569"
LIGHT_BG = "#F8FAFC"
BORDER = "#CBD5E1"

def build_complete_pdf():
    pdf_path = OUT_DIR / "Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf"
    print(f"Re-generating complete consolidated PDF: {pdf_path.name}...")

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=landscape(letter),
        leftMargin=36,
        rightMargin=36,
        topMargin=32,
        bottomMargin=32
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=22,
        textColor=HexColor(NAVY),
        spaceAfter=4
    )
    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=13.5,
        textColor=HexColor(SLATE),
        spaceAfter=10
    )
    h2_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=15,
        textColor=HexColor(NAVY),
        spaceBefore=0,
        spaceAfter=5
    )
    caption_style = ParagraphStyle(
        "FigCaption",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.2,
        leading=11,
        textColor=HexColor(DARK),
        spaceBefore=4,
        spaceAfter=4
    )
    body_style = ParagraphStyle(
        "BodyDark",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=11.5,
        textColor=HexColor(DARK),
        spaceAfter=5
    )
    tbl_hdr_style = ParagraphStyle(
        "TableHdr",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.0,
        leading=10,
        textColor=white,
        alignment=1
    )
    tbl_cell_style = ParagraphStyle(
        "TableCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.5,
        leading=9.5,
        textColor=HexColor(DARK)
    )
    tbl_cell_bold = ParagraphStyle(
        "TableCellB",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9.5,
        textColor=HexColor(NAVY)
    )

    story = []

    # PAGE 1: COVER & EXECUTIVE RECONCILIATION SUMMARY
    story.append(Paragraph("Systematic Review of Clinical AI Agents & LLM Applications", title_style))
    story.append(Paragraph("<b>Consolidated Evidence Dossier: Visuals, Reconciled PRISMA Flow & Methodological Synthesis</b><br/>"
                           "Authoritative Extraction Cohort: 130 Active Research Reports (100 Primary, 30 Secondary) | 46 Comparison Groups | Date: 31 October 2026", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=HexColor(NAVY), spaceAfter=8))

    story.append(Paragraph("<b>1. Executive Summary & Audit Reconciliation</b>", h2_style))
    exec_summary = (
        "This dossier establishes the reconciled graphical, statistical, and methodological evidence base following the "
        "31 October 2026 relevance audit and compact taxonomy restructuring. The active research extraction cohort contains "
        "<b>130 research reports</b> (100 primary clinical-agent reports and 30 secondary clinical-LLM comparators), evaluating implemented AI "
        "systems across 8 clinical domains and 46 comparison groups.<br/><br/>"
        "<b>Reconciliation of the Historical 116-Primary Cohort:</b> Within the previously reported 116 primary reports, "
        "the audit establishes: (1) <b>100 retained primary reports</b> meeting full agentic and patient-care criteria; "
        "(2) <b>6 reports transferred</b> to secondary clinical-LLM comparison due to prompt-only, single-model, or edge architecture; "
        "(3) <b>5 methods-only reports removed</b> from clinical synthesis (retained as technical/IR background); and "
        "(4) <b>5 reports held on eligibility hold</b> pending scope or implementation clarification. The 24 purposive secondary "
        "clinical-LLM reports remain, uniting with the 6 transferred reports to yield <b>30 secondary reports</b>.<br/><br/>"
        "<b>Separation of Evidence Classes:</b> A benchmark of <b>23 systematic reviews and meta-analyses (2023–2026)</b> is maintained "
        "strictly separate from original research reports. Historical 46-paper pilot results and their original denominators are preserved in archive. "
        "<b>Provisional Status:</b> Independent double-extraction checking (130/130 Not checked) and report-to-study linkage remain incomplete; "
        "counts represent distinct documents rather than confirmed unique clinical investigations."
    )
    story.append(Paragraph(exec_summary, body_style))
    story.append(Spacer(1, 6))

    # Summary Statistics Table on Page 1
    story.append(Paragraph("<b>Authoritative Cohort & Taxonomy Summary</b>", ParagraphStyle("Hdr3", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9, leading=11, textColor=HexColor(NAVY), spaceAfter=4)))

    summary_data = [
        [Paragraph("Evidence Cohort / Dimension", tbl_hdr_style), Paragraph("Count", tbl_hdr_style), Paragraph("Status / Reconciliation Rule", tbl_hdr_style), Paragraph("Authority / Source Reference", tbl_hdr_style)],
        [Paragraph("Active Primary Agentic Reports", tbl_cell_bold), Paragraph("100", tbl_cell_style), Paragraph("Evaluates clinical agentic/multi-agent tool-using systems", tbl_cell_style), Paragraph("Doctor Format v2; Cohort JSON", tbl_cell_style)],
        [Paragraph("Active Secondary Clinical LLM Reports", tbl_cell_bold), Paragraph("30", tbl_cell_style), Paragraph("24 core purposive + 6 transferred from primary cohort", tbl_cell_style), Paragraph("Doctor Format v2; Cohort JSON", tbl_cell_style)],
        [Paragraph("Total Active Research Reports", tbl_cell_bold), Paragraph("130", tbl_cell_style), Paragraph("Active synthesis set across 8 clinical topics", tbl_cell_style), Paragraph("Doctor Format v2; Cohort JSON", tbl_cell_style)],
        [Paragraph("Systematic Reviews & Meta-Analyses", tbl_cell_bold), Paragraph("23", tbl_cell_style), Paragraph("Kept separate; Related Work & prior review benchmark (2023+)", tbl_cell_style), Paragraph("Review Values Sheet (Doctor v2)", tbl_cell_style)],
        [Paragraph("Methods-Only Background Reports", tbl_cell_bold), Paragraph("5", tbl_cell_style), Paragraph("R0020, R0055, R0093, R0097, R0102 (Removed from synthesis)", tbl_cell_style), Paragraph("Relevance Audit CSV", tbl_cell_style)],
        [Paragraph("Eligibility Holds Pending Clarification", tbl_cell_bold), Paragraph("5", tbl_cell_style), Paragraph("R0017, R0025, R0054, R0083, R0090 (Pending implementation audit)", tbl_cell_style), Paragraph("Relevance Audit CSV", tbl_cell_style)],
        [Paragraph("Compact Comparison Groups", tbl_cell_bold), Paragraph("46", tbl_cell_style), Paragraph("73 atomic fields mapped to 46 groups; 19 descriptive metadata", tbl_cell_style), Paragraph("Active_Compact_Taxonomy.json", tbl_cell_style)],
        [Paragraph("Unique Clinical Investigations / Trials", tbl_cell_bold), Paragraph("Unresolved", tbl_cell_style), Paragraph("Report-to-study linkage pending; possible overlapping cohorts", tbl_cell_style), Paragraph("PRISMA Decisions Register", tbl_cell_style)],
        [Paragraph("Independent Double-Extraction Checking", tbl_cell_bold), Paragraph("0 / 130", tbl_cell_style), Paragraph("All 130 reports marked 'Not checked'; Checked by blank", tbl_cell_style), Paragraph("Detailed & Doctor Workbooks", tbl_cell_style)]
    ]

    t_summary = Table(summary_data, colWidths=[2.2*inch, 0.8*inch, 3.8*inch, 2.7*inch])
    t_summary.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), HexColor(NAVY)),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, HexColor(BORDER)),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor('#FFFFFF'), HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_summary)
    story.append(PageBreak())

    # PAGE 2: FIGURE 0 (PRISMA FLOWCHART)
    story.append(Paragraph("<b>Figure 0: PRISMA 2020 Provisional Flow Diagram (Reconciled Cohort)</b>", h2_style))
    prisma_img = str(FIG_DIR / "PRISMA_2020_Provisional_Flowchart.png")
    story.append(RLImage(prisma_img, width=9.0*inch, height=5.0*inch))
    story.append(Paragraph("<b>Figure 0 Caption:</b> PRISMA 2020 provisional flow diagram tracking document counts from identification through screening, retrieval, eligibility assessment, and the 31 October 2026 relevance audit reconciliation. Database searches across PubMed (868), IEEE Xplore (1,092), and SpringerLink (212) identified 2,172 records (Scopus unexecuted due to access limits). Supplementary sources contributed 94 entries (46 pilot + 48 downloads; 24 linked/repeats). Across both routes, 334 reports were sought, 135 were not retrieved, and 199 were assessed on full text (83 excluded: E7=47, E2=15, E5=14, E3=5, E4=1, E6=1). The historical 116 primary cohort reconciles to 100 retained primary, 6 transferred to secondary, 5 methods-only, and 5 eligibility holds. Active secondary reports total 30 (24 core + 6 transferred). Active synthesis cohort N = 130 reports. Systematic reviews (n = 23), methods papers (n = 5), and holds (n = 5) remain separate. Unique investigation linkage and independent checking remain unresolved.", caption_style))
    story.append(PageBreak())

    # PAGE 3: FIGURE 1 (TOPICS)
    story.append(Paragraph("<b>Figure 1: Active Research Reports by Clinical Topic</b>", h2_style))
    fig1_img = str(FIG_DIR / "Fig1_Active_Reports_by_Topic.png")
    story.append(RLImage(fig1_img, width=8.5*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 1 Caption:</b> Active research reports across the eight clinical topic categories (N = 130), stratified into Primary Agentic Reports (n = 100, navy bars) and Secondary Clinical LLM Reports (n = 30, amber bars). Diagnosis and clinical reasoning is the largest domain (n = 29; 24 primary, 5 secondary), followed by Clinical documentation, extraction and handoffs (n = 26; 9 primary, 17 secondary), Triage, emergency and acute-care decisions (n = 18; 18 primary, 0 secondary), Treatment planning and prescribing (n = 18; 14 primary, 4 secondary), Clinical prediction and screening (n = 18; 15 primary, 3 secondary), Patient communication (n = 15; 15 primary, 0 secondary), Calculations and devices (n = 4; 4 primary, 0 secondary), and Evidence retrieval and data access (n = 2; 1 primary, 1 secondary). Denominator: N = 130 active reports.", caption_style))
    story.append(PageBreak())

    # PAGE 4: FIGURE 2 (YEARS)
    story.append(Paragraph("<b>Figure 2: Publication Years by Analysis Group (2023–2026)</b>", h2_style))
    fig2_img = str(FIG_DIR / "Fig2_Publication_Years_by_Group.png")
    story.append(RLImage(fig2_img, width=8.2*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 2 Caption:</b> Distribution of publication years across analysis groups from 2023 through 2026 (N = 130). The collected primary reports number 0, 9, 22 and 69 in 2023, 2024, 2025 and 2026; secondary reports number 2, 8, 8 and 12. These counts describe the selected sample, not the growth rate of the entire research field. Tanno uses its first online publication year, 2024 (issue year 2025). Denominator: N = 130 reports.", caption_style))
    story.append(PageBreak())

    # PAGE 5: FIGURE 3 (COVERAGE 46)
    story.append(Paragraph("<b>Figure 3: Reporting Coverage Across 46 Comparison Groups</b>", h2_style))
    fig3_img = str(FIG_DIR / "Fig3_Reporting_Coverage_46_Groups.png")
    story.append(RLImage(fig3_img, width=8.4*inch, height=5.1*inch))
    story.append(Paragraph("<b>Figure 3 Caption:</b> Reporting coverage across all 46 comparison groups in the compact clinical AI taxonomy (N = 130). Horizontal stacked bars show exact counts for Yes (reported/described, blue), No (explicitly absent, red), NR (not reported, grey), Unclear (amber), and N/A (not applicable, light slate). High reporting (>90%) characterizes foundational setup features: Patient population (130/130), System architecture (130/130), Study design (130/130), Evaluation method (130/130), Output quality (122/130), Model and version (121/130), and Care setting (124/130). Severe sparsity (<20%) is observed in translational features: Observed use / adoption (14/130), Patient evaluation (16/130), User experience (21/130), Fairness / access (23/130), and proposed additions AD01–AD05 (1 to 18 reports). Coding rule: grouped 'Yes' requires >= 1 component reported; it does not establish efficacy, implementation fidelity, or study quality.", caption_style))
    story.append(PageBreak())

    # PAGE 6: FIGURE 4 (HEATMAP)
    story.append(Paragraph("<b>Figure 4: Topic-by-Feature Reporting Heatmap</b>", h2_style))
    fig4_img = str(FIG_DIR / "Fig4_Topic_by_Feature_Heatmap.png")
    story.append(RLImage(fig4_img, width=8.2*inch, height=5.1*inch))
    story.append(Paragraph("<b>Figure 4 Caption:</b> Heatmap of reporting prevalence (% of reports within topic coded as 'Yes') across 8 clinical topics and 46 comparison groups. Sample sizes: Diagnosis (n=29), Documentation (n=26), Triage (n=18), Treatment (n=18), Prediction (n=18), Patient Communication (n=15), Calculations & Devices (n=4), Evidence Retrieval (n=2). Critical topic-level divergences emerge: Safety/recovery reporting is high in Triage (83%) and Communication (87%), but low in Prediction (33%) and Calculations (25%). Clinical record access is prominent in Documentation (85%) but negligible in simulated outpatient reasoning. Denominators: topic-specific sample sizes (n = 2 to 29).", caption_style))
    story.append(PageBreak())

    # PAGE 7: FIGURE 5 (SAFETY & OUTCOMES)
    story.append(Paragraph("<b>Figure 5: Coverage of Safety, Oversight, and Patient Outcomes</b>", h2_style))
    fig5_img = str(FIG_DIR / "Fig5_Safety_Oversight_Patient_Outcomes.png")
    story.append(RLImage(fig5_img, width=8.5*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 5 Caption:</b> Stratified comparison of reporting prevalence between Primary Agentic (n = 100) and Secondary Clinical LLM (n = 30) reports across 12 safety, governance, and outcome features. While technical output quality (93% primary, 97% secondary) and human oversight mechanisms (88% primary, 80% secondary) are widely discussed, direct patient evaluations (10% primary, 20% secondary), user wellbeing (9% primary, 40% secondary), and fairness/access (18% primary, 17% secondary) are rarely evaluated. Denominators: Primary n = 100, Secondary n = 30.", caption_style))
    story.append(PageBreak())

    # PAGE 8: FIGURE 6 (AD01-AD05)
    story.append(Paragraph("<b>Figure 6: Reporting Coverage of Proposed Research Additions (AD01–AD05)</b>", h2_style))
    fig6_img = str(FIG_DIR / "Fig6_Research_Additions_AD01_AD05.png")
    story.append(RLImage(fig6_img, width=8.5*inch, height=4.8*inch))
    story.append(Paragraph("<b>Figure 6 Caption:</b> Reporting coverage of proposed research additions AD01–AD05 in Primary reports (n = 100), Secondary reports (n = 30), and the Systematic Reviews benchmark (n = 23). AD01 (Clinical meaning preservation) is reported in 10 primary (10%) and 8 secondary (27%) reports; AD02 (Human–AI error complementarity) is reported in 0 primary and 1 secondary report (3%); AD03 (Model-provider diversity) in 4 primary (4%) and 1 secondary report (3%); AD04 (Scoring-method dependence) in 11 primary (11%) and 3 secondary (10%) reports; and AD05 (Evaluator-context dependence) in 7 primary (7%) and 2 secondary (7%) reports. The retained mappings contain 0/23 Yes values for each addition. This identifies candidate synthesis questions; it does not establish absence from all reviews or complete novelty.", caption_style))
    story.append(PageBreak())

    # PAGE 9: TOPIC SUMMARY TABLE
    story.append(Paragraph("<b>Topic Summary Table: Scope and Representative Reports Across 8 Clinical Topics</b>", h2_style))
    story.append(Paragraph("Active extraction cohort (N = 130) organized by clinical topic. Primary and secondary reports are co-located within each topic.", body_style))

    topic_summary_data = [
        [Paragraph("Clinical Topic", tbl_hdr_style), Paragraph("Reports (P / S / Tot)", tbl_hdr_style), Paragraph("Clinical Focus & Core Tasks", tbl_hdr_style), Paragraph("Representative Reports & Systems", tbl_hdr_style)],
        [
            Paragraph("Diagnosis and clinical reasoning", tbl_cell_bold),
            Paragraph("24 / 5 / <b>29</b><br/>(22.3%)", tbl_cell_style),
            Paragraph("Multi-agent differential diagnosis, multimodal diagnostic reasoning, clinical case simulation.", tbl_cell_style),
            Paragraph("<b>R0005</b>: ClinVerse multi-agent environment (Chen 2026)<br/><b>R0010</b>: ClinicalAgents dual-memory orchestration (Ge 2026)<br/><b>R0115</b>: Mixed-vendor multi-agent diagnosis (Yuan 2026)<br/><b>R0134</b>: Secondary LLM diagnostic accuracy (Gao 2024)", tbl_cell_style)
        ],
        [
            Paragraph("Clinical documentation, extraction and handoffs", tbl_cell_bold),
            Paragraph("9 / 17 / <b>26</b><br/>(20.0%)", tbl_cell_style),
            Paragraph("Automated discharge summary generation, EHR extraction, nursing handoff, multi-modal chart synthesis.", tbl_cell_style),
            Paragraph("<b>R0002</b>: MedPAO-VL multimodal clinical report agent (Vaidya 2026)<br/><b>R0023</b>: GLLaucoMed secure documentation agent (Solages 2026)<br/><b>R0121</b>: Psychiatric interview documentation (Gülegen 2026)<br/><b>R0140</b>: Hospital discharge report automation (Trejo 2025)", tbl_cell_style)
        ],
        [
            Paragraph("Triage, emergency and acute-care decisions", tbl_cell_bold),
            Paragraph("18 / 0 / <b>18</b><br/>(13.8%)", tbl_cell_style),
            Paragraph("Emergency department acuity triage, critical escalation protocols, acute bedside decision support.", tbl_cell_style),
            Paragraph("<b>R0007</b>: Disparity laundering in emergency triage (Wang 2026)<br/><b>R0008</b>: Collaborative medical triage under uncertainty (Cheng 2025)<br/><b>R0009</b>: Emergency department triage agents (Gaber 2025)<br/><b>R0111</b>: TRIAGEAGENT protocol-guided escalation (Sun 2025)", tbl_cell_style)
        ],
        [
            Paragraph("Treatment planning and prescribing", tbl_cell_bold),
            Paragraph("14 / 4 / <b>18</b><br/>(13.8%)", tbl_cell_style),
            Paragraph("Oncology treatment sequencing, guideline-adherent pharmacotherapy, drug interaction prevention.", tbl_cell_style),
            Paragraph("<b>R0004</b>: Multi-agent tumor board chair personas (Bai 2026)<br/><b>R0006</b>: OpenGray oncology guideline compliance (Nusrat 2026)<br/><b>R0082</b>: Multimodal personalized treatment agent (Ren 2025)<br/><b>R0105</b>: EcoRxAgent economically conscious prescribing (Li 2024)", tbl_cell_style)
        ],
        [
            Paragraph("Clinical prediction and screening", tbl_cell_bold),
            Paragraph("15 / 3 / <b>18</b><br/>(13.8%)", tbl_cell_style),
            Paragraph("Sepsis early warning, cardiovascular risk stratification, diabetic retinopathy screening.", tbl_cell_style),
            Paragraph("<b>R0001</b>: Incentivizing tool-use for clinical risk (Hu 2026)<br/><b>R0018</b>: MoMA mixture of multimodal agents for screening (Gao 2025)<br/><b>R0048</b>: ClinNoteAgents risk prediction (Lee 2025)<br/><b>R0079</b>: Autonomous workflow for clinical detection (Park 2025)", tbl_cell_style)
        ],
        [
            Paragraph("Patient communication and history taking", tbl_cell_bold),
            Paragraph("15 / 0 / <b>15</b><br/>(11.5%)", tbl_cell_style),
            Paragraph("Dynamic clinical anamnesis, conversational patient education, post-discharge chronic care guidance.", tbl_cell_style),
            Paragraph("<b>R0015</b>: Medical guideline-grounded conversational agents (Zhenzhu 2024)<br/><b>R0019</b>: Prostate cancer patient education agent (Hao 2025)<br/><b>R0024</b>: Planner-executor multimodal anamnesis (Sakiyama 2026)", tbl_cell_style)
        ],
        [
            Paragraph("Clinical calculations and device workflows", tbl_cell_bold),
            Paragraph("4 / 0 / <b>4</b><br/>(3.1%)", tbl_cell_style),
            Paragraph("Arterial blood gas interpretation, bedside formula calculation, surgical equipment telemetry.", tbl_cell_style),
            Paragraph("<b>R0039</b>: Multi-agent clinical formula calculation (Klang 2026)<br/><b>R0067</b>: LLM clinical calculator tool use (Kumar 2024)<br/><b>R0069</b>: ABG arterial blood gas interpretation agents (Meka 2024)", tbl_cell_style)
        ],
        [
            Paragraph("Clinical evidence retrieval and data access", tbl_cell_bold),
            Paragraph("1 / 1 / <b>2</b><br/>(1.5%)", tbl_cell_style),
            Paragraph("Graph-augmented clinical guideline retrieval, hepatological knowledge query execution.", tbl_cell_style),
            Paragraph("<b>R0081</b>: Self-correcting Agentic Graph RAG (Hu 2025)<br/><b>R0128</b>: Hepatological clinical query optimization (Kresevic 2024)", tbl_cell_style)
        ]
    ]
    verified = json.loads((OUT_DIR / "source_tables/Topic_Representatives_Verified.json").read_text(encoding="utf8"))
    topic_summary_data = [topic_summary_data[0]] + [[Paragraph(x["topic"], tbl_cell_bold), Paragraph(f'{x["primary"]} / {x["secondary"]} / <b>{x["total"]}</b>', tbl_cell_style), Paragraph(x["tasks"], tbl_cell_style), Paragraph("<br/>".join(x["pdf_examples"]), tbl_cell_style)] for x in verified]
    t_topics = Table(topic_summary_data, colWidths=[1.8*inch, 1.1*inch, 3.2*inch, 3.4*inch])
    t_topics.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), HexColor(NAVY)),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, HexColor(BORDER)),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor('#FFFFFF'), HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_topics)
    story.append(PageBreak())

    # PAGE 10: RESEARCH GAP TABLE
    story.append(Paragraph("<b>Research-Gap Table: Connecting Proposed Additions (AD01–AD05) to Extracted Evidence</b>", h2_style))
    story.append(Paragraph("Structured analysis connecting proposed comparison additions to extracted empirical evidence, review coverage, and limitations.", body_style))

    gap_data = [
        [Paragraph("Addition / Gap", tbl_hdr_style), Paragraph("Core Research Question", tbl_hdr_style), Paragraph("Extracted Empirical Finding", tbl_hdr_style), Paragraph("Prior Review Coverage", tbl_hdr_style), Paragraph("Methodological Limitations", tbl_hdr_style)],
        [
            Paragraph("<b>AD01: Clinical meaning preservation</b>", tbl_cell_bold),
            Paragraph("Do generated clinical summaries preserve critical clinical qualifiers (negations, chronology, certainty)?", tbl_cell_style),
            Paragraph("Discrepancies in admission chronology in <b>12/27 discharge reports (44%)</b> (Trejo 2025). Omission of negative psychiatric history (Gülegen 2026). Diagnostic uncertainty unpreserved (Grolleau 2026).", tbl_cell_style),
            Paragraph("0/23 Yes values in retained review mappings. Broader concepts may be covered; complete novelty is not established.", tbl_cell_style),
            Paragraph("Small report sample (n=27). Qualitative coding varies across clinical specialties. Subtype rates not systematically differentiated.", tbl_cell_style)
        ],
        [
            Paragraph("<b>AD02: Human–AI error complementarity</b>", tbl_cell_bold),
            Paragraph("Do clinicians and AI models make distinct, non-overlapping errors that enable synergistic safety netting?", tbl_cell_style),
            Paragraph("Among cases with clinically significant errors, <b>72.7% in MIMIC-CXR and 59.7% in IND1</b> had errors in only one source (human or AI), not both (Tanno 2024).", tbl_cell_style),
            Paragraph("0/23 Yes values in retained review mappings. Broader concepts may be covered; complete novelty is not established.", tbl_cell_style),
            Paragraph("Evaluated only on radiological report generation. Non-overlapping errors do not prove that human-AI interaction successfully filters errors.", tbl_cell_style)
        ],
        [
            Paragraph("<b>AD03: Model-provider diversity</b>", tbl_cell_bold),
            Paragraph("Does deploying agents from heterogeneous model vendors improve diagnostic reasoning over single-vendor teams?", tbl_cell_style),
            Paragraph("On 40 complex MME diagnostic cases, mixed-provider team achieved <b>40% Recall@1 vs. 35%</b> for the best single-provider team (Yuan 2026).", tbl_cell_style),
            Paragraph("0/23 Yes values in retained review mappings. Broader concepts may be covered; complete novelty is not established.", tbl_cell_style),
            Paragraph("Small benchmark cohort (40 cases). Higher API costs, latency, and integration complexity unmeasured. Evaluated only in diagnosis.", tbl_cell_style)
        ],
        [
            Paragraph("<b>AD04: Scoring-method dependence</b>", tbl_cell_bold),
            Paragraph("Do comparative advantages between clinical AI architectures persist under different clinical evaluation metrics?", tbl_cell_style),
            Paragraph("On MME cases, mixed-provider score shifted from <b>40% under the original grading protocol to 30% under BioLORD semantic matching</b> (Yuan 2026), while ranking remained stable.", tbl_cell_style),
            Paragraph("0/23 Yes values in retained review mappings. Broader concepts may be covered; complete novelty is not established.", tbl_cell_style),
            Paragraph("Few studies test multiple formal clinical scoring rubrics on identical output pools. Absolute vs. rank sensitivity remains undifferentiated.", tbl_cell_style)
        ],
        [
            Paragraph("<b>AD05: Evaluator-context dependence</b>", tbl_cell_bold),
            Paragraph("Do clinical evaluators from different geographical or institutional contexts reach divergent safety conclusions?", tbl_cell_style),
            Paragraph("For IND1 dataset, Indian raters found fewer clinically significant errors in AI than original reports, whereas US raters found the <b>reverse pattern</b> (Tanno 2024).", tbl_cell_style),
            Paragraph("0/23 Yes values in retained review mappings. Broader concepts may be covered; complete novelty is not established.", tbl_cell_style),
            Paragraph("Tested only across two clinician cohorts (US vs. India). Underlying practice standards, liability environments, and guidelines conflated.", tbl_cell_style)
        ]
    ]
    t_gap = Table(gap_data, colWidths=[1.6*inch, 1.8*inch, 2.5*inch, 1.8*inch, 1.8*inch])
    t_gap.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), HexColor(NAVY)),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, HexColor(BORDER)),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor('#FFFFFF'), HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_gap)
    story.append(PageBreak())

    # PAGE 11: METHODOLOGICAL LIMITATIONS & REMAINING TASKS
    story.append(Paragraph("<b>Remaining Methodological Tasks & Audit Trail</b>", h2_style))
    story.append(Paragraph("Critical appraisal checklist and remaining tasks required before completing the full systematic literature review.", body_style))

    tasks_data = [
        [Paragraph("Task Area", tbl_hdr_style), Paragraph("Specific Open Issue / Required Action", tbl_hdr_style), Paragraph("Current State & Documented Evidence", tbl_hdr_style), Paragraph("Priority & Planned Resolution", tbl_hdr_style)],
        [
            Paragraph("<b>1. Independent Double-Checking</b>", tbl_cell_bold),
            Paragraph("Dual independent extraction verification across all 130 active reports.", tbl_cell_style),
            Paragraph("All 130 reports currently marked <code>Not checked</code>; <code>Checked by</code> is blank. Single-extractor draft entries.", tbl_cell_style),
            Paragraph("<b>Critical:</b> Implement blinded second-reader protocol for all 46 groups before final meta-synthesis.", tbl_cell_style)
        ],
        [
            Paragraph("<b>2. Study-to-Report Linkage</b>", tbl_cell_bold),
            Paragraph("Resolve multi-report publications describing identical trials or patient cohorts.", tbl_cell_style),
            Paragraph("Potential overlap: R0032/R0033 and R0135/R0136; linkage remains unresolved. Total unique clinical investigations is currently <b>unresolved</b>.", tbl_cell_style),
            Paragraph("<b>High:</b> Establish trial registry / clinical cohort linkage matrix to prevent statistical double-counting.", tbl_cell_style)
        ],
        [
            Paragraph("<b>3. Adjudication of Eligibility Holds</b>", tbl_cell_bold),
            Paragraph("Final eligibility decision on 5 primary holds and 1 secondary hold.", tbl_cell_style),
            Paragraph("R0017 (openCHA), R0025 (n8n maternal), R0054 (DR. INFO), R0083 (treatment), R0090 (MRI), P030 (GPT-4o).", tbl_cell_style),
            Paragraph("<b>High:</b> Independent clinical adjudication on demonstration vs. evaluated clinical performance.", tbl_cell_style)
        ],
        [
            Paragraph("<b>4. Formal Critical Appraisal</b>", tbl_cell_bold),
            Paragraph("Risk-of-bias assessment tailored to clinical AI/LLM studies (e.g., modified QUADAS-2 / PROBAST).", tbl_cell_style),
            Paragraph("Relevance audit verified eligibility and taxonomy fit; formal study-quality / risk-of-bias scoring not yet conducted.", tbl_cell_style),
            Paragraph("<b>High:</b> Apply standardized risk-of-bias tool evaluating data leakage, evaluator blinding, and reference standards.", tbl_cell_style)
        ],
        [
            Paragraph("<b>5. Search Documentation Limits</b>", tbl_cell_bold),
            Paragraph("Scopus search execution and undocumented author contact logs.", tbl_cell_style),
            Paragraph("Scopus was not run due to lack of institutional access; ResearchGate author requests undocumented.", tbl_cell_style),
            Paragraph("<b>Medium:</b> Explicitly declare Scopus limitation in PRISMA documentation; do not invent undocumented author communications.", tbl_cell_style)
        ],
        [
            Paragraph("<b>6. Quantitative & Qualitative Synthesis</b>", tbl_cell_bold),
            Paragraph("Meta-analytic synthesis of comparable clinical diagnostic, triage, and extraction outcomes.", tbl_cell_style),
            Paragraph("46 comparison groups provide structured Yes/No coverage; quantitative pooling across heterogeneous metrics pending.", tbl_cell_style),
            Paragraph("<b>Medium:</b> Perform subgroup narrative synthesis stratified by clinical specialty, agent autonomy level, and care setting.", tbl_cell_style)
        ]
    ]
    t_tasks = Table(tasks_data, colWidths=[2.0*inch, 2.5*inch, 2.6*inch, 2.4*inch])
    t_tasks.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), HexColor(NAVY)),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, HexColor(BORDER)),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor('#FFFFFF'), HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_tasks)

    doc.build(story)
    expand_dense_pages(pdf_path)
    print(f"Complete 11-page consolidated PDF built successfully at {pdf_path}.")


def expand_dense_pages(pdf_path):
    """Keep portrait source figures legible without stretching into landscape pages."""
    from io import BytesIO
    from PIL import Image
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    original = PdfReader(str(pdf_path))
    replacements = {
        1: ('PRISMA_2020_Provisional_Flowchart', 'Figure 0: Provisional PRISMA flow',
            'Historical primary route: 334 sought, 135 not retrieved, 199 assessed, 83 excluded and 116 retained before the audit. The audit partitions 116 into 100 primary, six transferred, five methods-only and five pending. Active extraction is 100 primary plus 30 secondary reports; five audit holds and one earlier secondary hold remain separate. Reports are not confirmed unique studies.'),
        4: ('Fig3_Reporting_Coverage_46_Groups', 'Figure 3: Coverage of 46 comparison groups',
            'Denominator: 130 active reports. Yes means at least one component was reported; No requires explicit absence of all applicable components. NR, Unclear and N/A remain distinct. Percentages use all reports and, where labelled, 130 minus N/A. Reporting coverage does not establish effectiveness or study quality.'),
        5: ('Fig4_Topic_by_Feature_Heatmap', 'Figure 4: Topic-by-feature reporting heatmap',
            'Cells show Yes divided by the number of active reports in that topic. Topic sizes range from two to 29 reports; comparisons involving the smallest groups are descriptive and unstable. NR is not evidence of capability absence. All extraction remains provisional.')
    }
    writer = PdfWriter()
    for index, page in enumerate(original.pages):
        if index not in replacements:
            writer.add_page(page)
            continue
        stem, title, caption = replacements[index]
        image = FIG_DIR / (stem + '.png')
        iw, ih = Image.open(image).size
        width = iw / 300 * 72 + 72
        image_height = ih / 300 * 72
        paragraph = Paragraph(caption, ParagraphStyle('ExpandedCaption', fontName='Helvetica', fontSize=10, leading=13))
        _, ph = paragraph.wrap(width-72, 200)
        height = image_height + ph + 105
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=(width, height))
        c.setFont('Helvetica-Bold', 14)
        c.drawString(36, height-30, title)
        c.drawImage(str(image), 36, ph+45, width=width-72, height=image_height)
        paragraph.drawOn(c, 36, 30)
        c.save()
        buffer.seek(0)
        writer.add_page(PdfReader(buffer).pages[0])
    temporary = pdf_path.with_suffix('.reviewed.tmp.pdf')
    with temporary.open('wb') as f:
        writer.write(f)
    temporary.replace(pdf_path)

if __name__ == "__main__":
    build_complete_pdf()
