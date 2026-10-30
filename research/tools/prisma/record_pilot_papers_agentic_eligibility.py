"""Record source-based eligibility assessments without recoding the feature test."""
import collections
import hashlib
import json
import re
import unicodedata
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]

# Each decision is based on the supplied methods/evaluation, rather than its title.
# Anchors locate short, page-specific source passages and are validated below.
DECISIONS = {
    'P003': ('Exclude', 'Simulated consultations evaluate an ambient ASR-to-GPT-4 note/letter pipeline. A model-directed action or tool-selection loop is not established.', 'Clinical documentation remains useful context; absence of reported agency is the exclusion basis, not low clinical value.', ['pipeline of AI models', 'Converting the transcript']),
    'P004': ('Exclude', 'GPT-4 produces clinical summaries from fixed prompts and the first generated output. There is no evaluated agent-directed clinical workflow.', 'This is an empirical mixed-methods documentation study, not a review.', ['The same prompts were used', 'first output of ChatGPT']),
    'P005': ('Exclude', 'Four LLMs receive case-specific treatment prompts independently; investigators combine treatment lists for tumor-board assessment. This is not implemented multi-agent collaboration or agent-directed tool use.', 'Do not confuse combining independent model outputs with a clinical agent team.', ['These adapted templates', 'Treatment options from the 4 LLMs']),
    'P008': ('Exclude', 'The reported DAX Copilot workflow records an encounter and drafts a note for physician editing. Clinical-time agent planning, tool selection or coordinated reasoning roles are not established.', 'Proprietary implementation details are limited; this judgment concerns evidence in the report, not a claim about every DAX product capability.', ['typical DAXC workflow', 'a preliminary clinical note is drafted']),
    'P012': ('Retain', 'Recipient, Inquirer and Department agents coordinate repeated symptom inquiry and patient-specific department recommendations, evaluated on clinical triage cases.', 'Offline/multi-turn triage evaluation; separate it from demonstrated benefit in deployed patient care.', ['Our system employs three specialized agents', '3,360 real-world cases']),
    'P017': ('Retain', 'An orchestrator selects clinical actions, updates dual memory and backtracks when evidence is missing. The main evaluation covers patient-specific MedChain referral, testing, diagnosis and treatment workflows.', 'Extract the clinical workflow/dialogue subsets separately from ancillary exam and biomedical QA results.', ['orchestrator O selects the backtracking', 'two-thirds of the cases']),
    'P018': ('Exclude', 'QUIXXS transcribes, compresses transcript segments with a domain-specific prompt and joins summaries into a psychiatric report. The evaluated pipeline does not establish agent-directed control.', 'Six simulated interviews provide empirical documentation evidence; they do not establish a runtime agent.', ['Every segment is compressed', 'sequentially linked together']),
    'P022': ('Retain', 'LLMs choose which patient examinations, laboratory results and imaging information to obtain before diagnosing and planning treatment in the MIMIC-CDM environment.', 'Retain the interactive information-gathering evaluation; distinguish the full-information second-reader comparison.', ['iteratively gather and synthesize', '2,400 real patient cases']),
    'P023': ('Retain', 'Four clinical-role agents coordinate triage, prescribing and management with RxNorm and web-search tools; a clinician evaluates outputs on simulated ED cases.', 'Small simulated case series with one expert reviewer; eligibility does not establish low risk of bias.', ['Every agent has the ability to search the web', 'randomly selected 43 cases']),
    'P025': ('Exclude', 'The intervention is clinician-triggered inline text autocompletion; clinicians accept or override model suggestions. An agent controller is not established.', 'Preserve the existing note about inconsistent clinician/date counts; it is a separate extraction issue, not the exclusion reason.', ['autocompletion mechanism', 'terminating at a sentence boundary']),
    'P027': ('Exclude', 'A multimodal encoder-decoder generates draft radiograph reports from images and clinical data, with radiologist review. Event-triggered inference is not evidence of an agent.', 'Prospective clinical evaluation remains valid background for documentation; the review criterion is agentic implementation.', ['multimodalencoder-decoder', 'performsinferencetogeneratedraftAIreports']),
    'P028': ('Retain', 'A ReAct orchestrator selects tools from patient state, can escalate emergencies and perform critique-triggered remediation; clinical-task evaluation uses patient-disjoint MIMIC-derived cases.', 'Architectural/retrospective evaluation, not proof of real-world safety; retain the distinction between learned triage head and LLM orchestration.', ['ORCHESTRATOR LLM', 'patient-disjoint from the evaluation cases']),
    'P029': ('Exclude', 'Nurses enter patient information and a one-line description; a ChatGPT API produces a nursing record that nurses revise. No model-directed clinical action sequence is demonstrated.', 'Virtual-patient clinical documentation task; do not label it a non-empirical paper.', ['nurses provided a brief', 'click the']),
    'P030': ('Exclude', 'The implemented evaluation is a preprocessed CKD classification pipeline. The report does not establish an LLM agent coordinating clinical reasoning, tools or actions.', 'Keep reporting and validation concerns separate from this mechanism-based exclusion.', ['chi-squared feature selection', '20% reserved for testing']),
    'P035': ('Exclude', 'AI Consult makes prompted GPT-4o reviews at predefined EHR events and returns severity, rationale and advice. Event-triggered alerts do not establish model-selected tools, planning or agent interaction.', 'This is a substantial live clinical evaluation. Exclusion is from the agentic-only synthesis, not a judgment that its clinical findings are unimportant.', ['predefined events', 'reliance on a prompted general model']),
    'P042': ('Retain', 'Retrieval, decision and chat agents select and navigate clinical triage flowcharts through patient-dependent question/answer interactions.', 'Synthetic patient conversations and flowchart-task evaluation; do not infer prospective clinical effectiveness.', ['Decision agent interprets patient input', 'large synthetic datasets']),
    'P045': ('Exclude', 'The reported scribe converts speech to structured drafts using predefined templates, followed by physician review. No agent-directed runtime mechanism is established.', 'Large-scale routine-care documentation evaluation; architectural evidence, not sample size, decides this exclusion.', ['predefined clinical templates', 'Clinicians may edit']),
    'P048': ('Exclude', 'The evaluated Suki system transcribes encounters and summarizes them into specialty-specific notes. Agent planning, adaptive tools or collaborative agent reasoning are not established.', 'Commercial/proprietary components are incompletely specified; the criterion is not demonstrated in the supplied report.', ['This scribing process involves', 'summarizes audio-recorded medical interactions']),
    'P051': ('Exclude', 'The intervention transcribes consultation audio and uses GPT-4 with a predefined unchanged prompt to generate a structured report; clinicians review the output.', 'Randomized simulation of a clinical documentation task, not an agent evaluation.', ['Based on a predefined prompt', 'remained unchanged']),
    'P052': ('Exclude', 'Researchers supply differential-diagnosis, testing, final-diagnosis and management prompts in a predetermined sequence. The model does not direct its own clinical information-gathering workflow.', 'Conversational history and successive prompts alone do not establish agentic control.', ['each portion of the clinical workflow', 'successive prompt']),
    'P055': ('Exclude', 'The study compares prompted LLM recommendations with a separately performed Google search. Follow-up prompt refinement is investigator-directed, not an implemented agent workflow.', 'Clinical case benchmark, not excluded simply because it is a benchmark; the missing implemented agency is primary.', ['Could there be other diagnoses', 'Google search for comparison']),
    'P056': ('Exclude', 'DeepSeek and comparator models answer standardized diagnosis/treatment prompts. Reasoning-model inference alone does not establish a clinical agent.', 'Retain the distinction between intrinsic reasoning and implemented tool/environment control.', ['standardized prompting', '125 patient cases']),
    'P057': ('Retain', 'The report describes coordinated intake, diagnosis, triage and treatment agents, memory/API integration and human-review escalation, with an empirical synthetic-case comparison.', 'Retain as reported, with major reporting/authentication limitations: underlying foundation model/version and reproducible implementation are insufficiently specified. Reported empirical claims are not independently verified.', ['Coordinator Agent:', 'Each metric was calculated over 150']),
    'P059': ('Retain', 'The actual supplied paper is Lu et al. TRIAGE AGENT: heterogeneous clinical-role agents debate triage decisions with self-confidence/early stopping and clinical-case evaluations.', 'Filename/frontmatter say Schmidgall AgentClinic, but PDF and Markdown body contain Lu et al. TRIAGE AGENT. Code the supplied body; do not count AgentClinic as an additional report.', ['Meng Lu', 'Experiments on three ESI clinical triage test sets']),
    'P063': ('Exclude', 'Students generate dental radiology reports with ChatGPT using a standardized checklist prompt. The implementation does not establish model-directed agent actions.', 'Educational participation is a secondary scope issue; the primary reason is the fixed prompted mechanism.', ['standardized prompt derived from a diagnostic checklist', '100 dental students']),
    'P064': ('Exclude', 'Flamingo-CXR is a fine-tuned vision-language report generator with clinician assessment/editing. The evaluated generator does not establish agent-directed tools or reasoning coordination.', 'Preserve its human-AI error-complementarity findings in the broader feature test; they are not automatically eligible agent-study evidence.', ['fine-tuning the Flamingo', 'human radiologists']),
    'P065': ('Exclude', 'The reported ambient scribe generates draft notes for physician review and quality scoring. No implemented clinical-time agent control is established.', 'Limited architecture disclosure means agent eligibility is not demonstrated; do not infer hidden commercial capabilities.', ['capturing patient-physician conversations', 'reviewed, modified, and approved']),
    'P066': ('Exclude', 'The report mentions multi-agent prompting during development but does not specify a reproducible evaluated runtime controller, agent roles/interactions or conditional action mechanism for the deployed discharge-report service.', 'The clinical documentation evaluation is empirical. Exclude for an unestablished agentic mechanism, not because discharge summaries are non-clinical. Preserve all existing AD01 evidence unchanged.', ['multi-agent frameworks tailored', 'Upon clinician activation']),
    'P067': ('Exclude', 'The actual completed study uses Whisper and Claude note structuring with fixed prompt templates and physician review. No model-directed clinical agent is established.', 'Assess Fuster-Casanovas et al. 2026, DOI 10.2196/80549, as printed in the body, despite older protocol metadata in the filename/frontmatter. Do not exclude it as a protocol.', ['Prompt templates and output constraints', 'remained unchanged throughout']),
    'P070': ('Retain', 'Expert agents are adaptively activated as patient evidence changes, maintaining case state and memory; evaluation includes staged clinical cases and hospital MDT cases.', 'Separate reconstructed benchmarks, metric validation and the reported hospital-case evaluation; metadata/authenticity remains unverified.', ['adaptively activates a sparse set', '200 real hospital']),
    'P072': ('Retain', 'A controller dynamically schedules specialized consultation agents, checks task completion and directs patient history-taking/triage, with task and clinician evaluation.', 'Clinical pre-consultation simulation/benchmark evidence; do not equate task-completion scores with patient benefit.', ['A Controller agent coordinates', 'Physician evaluation']),
    'P073': ('Retain', 'Distinct doctor agents revise patient-specific differential diagnoses through a supervised conversation; vendor composition is evaluated on rare-disease and diagnostic cases.', 'A fixed conversation protocol can still implement multi-agent reasoning. Keep this distinct from independent one-shot model outputs and human-authored prompt sequences.', ['three doctor', 'supervising agent']),
    'P074': ('Retain', 'Specialist and examination agents produce evidence-linked hypotheses; verifier feedback updates agent weights and drives iterative diagnostic consensus, evaluated on clinical cases.', 'Offline clinical diagnostic evaluation; metadata and reported performance are not independently authenticated.', ['consensus process iterates', 'curated 983 cases']),
    'R0342': ('Exclude', 'MedAgentBrief uses a fixed draft/refine/verify sequence over clinical notes. The reported FHIR retrieval and LangChain orchestration do not establish agent-selected actions or coordinated autonomous roles.', 'Prospective patient-specific documentation evaluation remains useful context. Self-labeling as agentic is insufficient under the same rule applied to other fixed pipelines.', ['3-stage process', 'Nosubstantivepromptrevisions']),
    'R0616': ('Exclude', 'Native and RAG-enhanced LLMs are evaluated for medication review, with the native Claude model selected for the intervention. An implemented agent controller is not established.', 'Patient-specific prescribing support is in scope clinically; the mechanism fails the agentic criterion.', ['native) model was the adopted model', 'We evaluated outputs from native LLMs']),
    'R0736': ('Retain', 'The methods specify query decomposition, retrieval and repeated critique/refinement/retrieval; an LLM judges whether output is sufficient. This is conditional feedback control, not static RAG alone.', 'This supersedes the original RAG-only screening classification for this supplementary full-text assessment. Specialty labels partly use an LLM-derived reference; record that appraisal concern separately.', ['iterative loops of critique', 'determine whether it was sufficient']),
    'R0854': ('Exclude', 'The study reformats hepatitis guidelines and compares GPT-4 prompting/RAG configurations. Agent-directed clinical actions, conditional retrieval control or multi-agent reasoning are not established.', 'Guideline question-answering accuracy remains contextual evidence; high performance is not an eligibility criterion.', ['prompt engineering', 'text-based lists']),
}


def normalized(text):
    return re.sub(r'\s+', ' ', re.sub(r'#{1,6}\s*', ' ', unicodedata.normalize('NFKC', text))).strip()


def main():
    register = json.loads((ROOT / 'outputs/Prisma/supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json').read_text(encoding='utf-8'))
    records_by_id = {r['report_id']: r for r in register['reports']}
    evidence_records, missing = [], []
    assert len(DECISIONS) == 37
    for rid, (decision, finding, limits, anchors) in DECISIONS.items():
        r = records_by_id[rid]
        path = ROOT / r['markdown']
        text = path.read_text(encoding='utf-8')
        parts = re.split(r'<!--\s*Page\s+(\d+)\s*-->', text)
        pages = [(int(parts[i]), normalized(parts[i+1])) for i in range(1, len(parts), 2)]
        pdf = ROOT / r['pdf']
        reader = PdfReader(pdf)
        assert len(reader.pages) == len(pages), (rid, 'PDF/Markdown page count differs')
        passages = []
        for anchor in anchors:
            pattern = re.compile(r'\s*'.join(re.escape(char) for char in unicodedata.normalize('NFKC', anchor) if not char.isspace()), re.I)
            found = next(((num, body, pattern.search(body)) for num, body in pages if pattern.search(body)), None)
            if not found:
                missing.append((rid, anchor))
                continue
            num, body, match = found
            start, end = max(0, match.start()-75), min(len(body), match.end()+230)
            excerpt = body[start:end]
            assert excerpt in dict(pages)[num]
            passages.append(dict(pdf_page=num, anchor=anchor, excerpt=excerpt,
                                 normalization='Unicode NFKC, Markdown headings removed, whitespace collapsed'))
        evidence_records.append(dict(report_id=rid, pilot_id=r['pilot_id'], title=r['title'],
                                     recommendation=decision, exclusion_code='E7' if decision == 'Exclude' else None,
                                     clinical_task='Patient-specific clinical task or associated clinical documentation evaluation',
                                     empirical_evaluation='Reported in supplied full report; not independently verified',
                                     finding=finding, limits=limits, evidence=passages,
                                     markdown=r['markdown'], pdf=r['pdf'],
                                     markdown_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                                     pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(), pdf_pages=len(reader.pages),
                                     assessment_method='AI-assisted targeted full-text methods and evaluation assessment; no independent human adjudication or risk-of-bias score'))
    assert not missing, ('Missing source anchors', missing)
    result = dict(scope='Patient-specific clinical support; implemented LLM-agent mechanism; empirical evaluation.',
                  agentic_rule='Model-directed tool/action selection, conditional reasoning/retrieval feedback, or interacting clinical reasoning agents. Independent model outputs, fixed human prompts and fixed ASR/RAG/generation pipelines alone do not establish agency.',
                  counting_note='Retain/exclude are working source-based recommendations. Unreported agency is not a claim that a proprietary product can never be agentic.',
                  counts=dict(collections.Counter(r['recommendation'] for r in evidence_records)),
                  original_feature_test_changed=False, records=evidence_records)
    (ROOT / 'outputs/Prisma/supporting_records/evidence/Pilot_Papers_Agentic_Eligibility_Assessment.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    lines = ['# Eligibility assessment of the 37 preselected reports', '',
             f"Assessed all 37: {result['counts'].get('Retain', 0)} retain recommendations and {result['counts'].get('Exclude', 0)} exclusions under E7 (agentic mechanism not established in the evaluated system). These are AI-assisted source assessments, not independent human adjudication or risk-of-bias judgments.", '',
             'Patient-specific clinical support and empirical evaluation are necessary but do not by themselves establish an agent. Conditional tool/action selection, retrieval/refinement governed by an output-sufficiency check, and interacting clinical reasoning agents qualify. A fixed multi-agent conversation can qualify when agents revise reasoning in response to one another. Transcription, RAG or serial prompts alone do not.', '',
             'No PDFs, Markdown sources, original 46-paper feature values or task-workbook decisions were changed. The broader feature test can retain useful findings from papers excluded from this narrower agentic-only review. In particular, AD01-AD05 findings and definitions remain unchanged.', '',
             '## Decisions and source evidence', '',
             '| Report | Decision | Finding | Evidence pages |', '| --- | --- | --- | --- |']
    for r in evidence_records:
        pages = ', '.join(str(n) for n in sorted({e['pdf_page'] for e in r['evidence']}))
        lines.append(f"| [{r['report_id']}](../../../{r['markdown']}) | {r['recommendation']} | {r['finding']} | {pages} |")
    lines += ['', '## Important distinctions', '',
              '- R0736 (Gaber): retain the conditional critique/refinement/retrieval workflow. Its methods describe an LLM judging output sufficiency, which changes the earlier RAG-only screening interpretation.',
              '- P059: the supplied PDF is Lu et al. TRIAGE AGENT, not the AgentClinic title in the filename/frontmatter. The actual body was assessed; no additional AgentClinic report was invented.',
              '- P067: the body is the completed Fuster-Casanovas et al. study (10.2196/80549). Its exclusion concerns the fixed ASR/LLM pipeline, not an assumption that it is only a protocol.',
              '- P057: retain the reported synthetic-case agent evaluation with major reporting limitations. Foundation-model specification, implementation reproducibility and empirical authenticity still require checking. Weak reporting is not automatically a scientific exclusion.',
              '- P066 and R0342: clinical report generation is in scope, but the supplied descriptions do not establish the required runtime agent mechanism. Their existing feature-test evidence remains intact.', '',
              '## Assessment notes for each report', '']
    for r in evidence_records:
        lines += [f"### {r['report_id']}: {r['title']}", '', f"**{r['recommendation']}**" + (' (E7).' if r['exclusion_code'] else '.'), '', r['finding'], '', r['limits'], '']
        for e in r['evidence']:
            lines += [f"PDF page {e['pdf_page']} (normalized source passage):", '', '> ' + e['excerpt'], '']
    lines += ['[Structured evidence and source hashes](Pilot_Papers_Agentic_Eligibility_Assessment.json) - [Combined register](../records/All_Reports_Primary_and_Secondary_Decisions.md)', '']
    (ROOT / 'outputs/Prisma/supporting_records/evidence/Pilot_Papers_Agentic_Eligibility_Assessment.md').write_text('\n'.join(lines), encoding='utf-8')
    print(json.dumps(dict(assessed=len(evidence_records), counts=result['counts'], evidence_passages=sum(len(r['evidence']) for r in evidence_records), all_pdf_page_counts_match=True), indent=2))


if __name__ == '__main__':
    main()
