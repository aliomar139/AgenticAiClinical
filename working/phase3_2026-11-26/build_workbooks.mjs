import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';

const root=process.cwd(), work=path.join(root,'working/phase3_2026-11-26');
const out=path.join(root,'Agentic_AI_Clinical');
const data=JSON.parse(await fs.readFile(path.join(work,'analysis.json'),'utf8'));
const R=data.records, N=R.length;
const palette={ink:'#243247',blue:'#294E70',pale:'#EAF0F6',yellow:'#FFF1B8',purple:'#E9DDF2',red:'#F6DDDB',green:'#DDEDE4'};
const NR='Not Reported';
const manifest=[];
const sheetMaps=new WeakMap();
function col(n){let s='';for(n++;n;n=Math.floor((n-1)/26))s=String.fromCharCode(65+(n-1)%26)+s;return s;}
function text(s){return String(s??NR).replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g,'');}
function title(s,value,end='D'){
  s.getRange(`A2:${end}2`).merge();s.getRange('A2').values=[[value]];
  s.getRange(`A2:${end}2`).format.font={name:'Arial',size:14,bold:true,color:palette.ink};
  s.getRange(`A2:${end}2`).format.rowHeight=28;
}
function base(w,name){if(!sheetMaps.has(w))sheetMaps.set(w,new Map());const m=sheetMaps.get(w);if(m.has(name))return m.get(name);const s=w.worksheets.add(name);s.showGridLines=false;m.set(name,s);return s;}
function header(s,range){s.getRange(range).format={fill:palette.blue,font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},wrapText:true,verticalAlignment:'center',horizontalAlignment:'center',rowHeight:34};}
function table(w,name,headers,rows,widths){
  const s=base(w,name), last=col(headers.length-1), end=rows.length+5;
  title(s,name);
  s.getRange('A3:D3').merge();s.getRange('A3').values=[['85 selected reports. Extraction requires independent verification; file-page sources and SLR interpretations are distinguished.']];
  s.getRange('A3:D3').format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,rowHeight:30};
  const values=[headers,...rows.map(r=>r.map(v=>typeof v==='number'?v:text(v)))];
  s.getRange(`A5:${last}${end}`).values=values;
  s.getRange(`A5:${last}${end}`).format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,verticalAlignment:'top'};
  widths.forEach((v,i)=>s.getRange(`${col(i)}5:${col(i)}${end}`).format.columnWidth=v);
  header(s,`A5:${last}5`);
  for(let i=0;i<rows.length;i++){
    let lines=2;
    rows[i].forEach((v,j)=>{let z=String(v??'');lines=Math.max(lines,z.split('\n').reduce((n,t)=>n+Math.max(1,Math.ceil(t.length/Math.max(8,widths[j]-3))),0));});
    // Source cells are bounded and widths retain readable type; Excel caps rows at 409 points.
    s.getRange(`A${i+6}:${last}${i+6}`).format.rowHeight=Math.min(400,Math.max(34,lines*14+10));
  }
  s.tables.add(`A5:${last}${end}`,true,`T_${name.replace(/[^A-Za-z0-9]/g,'')}`);
  s.freezePanes.freezeRows(5);s.freezePanes.freezeColumns(headers.length>2?2:1);
  return s;
}
function chart(s,source,pos,titleText,format='0'){
  const c=s.charts.add('bar',s.getRange(source));c.setPosition(...pos);c.title=titleText;
  c.titleTextStyle.fontSize=12;c.titleTextStyle.typeface='Arial';
  c.legend={position:'top',textStyle:{typeface:'Arial',fontSize:10}};
  c.xAxis={axisType:'textAxis',textStyle:{typeface:'Arial',fontSize:10}};
  c.yAxis={numberFormatCode:format,numberFormatSourceLinked:false,textStyle:{typeface:'Arial',fontSize:10}};
  for(let i=0;i<c.series.items.length;i++)c.series.items[i].fill=[palette.blue,'#8195A8','#AA715C'][i%3];
  return c;
}
function summary(w,name){
  const s=base(w,name);title(s,'Agentic AI in clinical applications');
  s.getRange('A4:D7').values=[['Corpus',N,'Status','Selection closed; verification pending'],['Open candidate decisions',0,'Unit','Reports, not independent studies'],['Independent review','Pending','Date','2026-11-27'],['Primary task groups',Object.keys(data.groups).length,'Scope','Phase 3 extraction and analysis']];
  s.getRange('A4:D7').format={font:{name:'Arial',size:10,color:palette.ink},rowHeight:27};
  s.getRange('A4:A7').format.font.bold=true;s.getRange('C4:C7').format.font.bold=true;
  s.getRange('B4:B7').format.horizontalAlignment='center';
  ['A','B','C','D','E','F','G','H','I','J','K','L'].forEach((c,i)=>s.getRange(`${c}1:${c}38`).format.columnWidth=[29,24,28,45,3,18,18,18,18,18,18,18][i]);
  s.getRange('A10:C10').values=[['Evaluation-data access','Reports','Share of reports']];header(s,'A10:C10');
  const cats=Object.keys(data.access_counts);cats.forEach((v,i)=>{
    const rr=i+11;s.getRange(`A${rr}`).values=[[v]];
    if(name==='Overview')s.getRange(`B${rr}`).formulas=[[`=COUNTIF(Datasets!$F$6:$F$90,A${rr})`]];
    else s.getRange(`B${rr}`).formulas=[[`=COUNTIF('D7 Evaluation design'!$H$23:$H$107,A${rr})`]];
    s.getRange(`C${rr}`).formulas=[[`=B${rr}/$B$4`]];
  });
  s.getRange('A10:C15').format.wrapText=true;s.getRange('A11:C15').format.rowHeight=34;s.getRange('C11:C15').setNumberFormat('0.0%');
  chart(s,'A10:B15',['F10','M25'],'Access to evaluated data (reports)');
  s.getRange('A18:D18').merge();s.getRange('A18').values=[['Read before comparing reported results']];s.getRange('A18:D18').format.font={name:'Arial',size:11,bold:true,color:palette.ink};
  const notes=[
    '85 reports retained. User closed 132 candidates: 104 not retrieved and 28 unresolved-eligibility exclusions.',
    'No cross-paper performance league table. Compare numerical effects within matched tasks and protocols.',
    'P52/P53 may share 62 patients. Do not add cohort sizes across reports or repeated outputs.',
    'Not Reported means no qualifying information established here, not that a feature is absent.',
    'AI-assisted extraction, single review pass. A separate human verification remains pending.'
  ];
  notes.forEach((v,i)=>{const rr=19+i*3;s.getRange(`A${rr}:D${rr+1}`).merge();s.getRange(`A${rr}`).values=[[v]];s.getRange(`A${rr}:D${rr+1}`).format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,rowHeight:22};});
  return s;
}

if(process.argv[2]!=='category'){
const full=Workbook.create();
// Create all referenced sheets before setting cross-sheet formulas.
['Overview','Full taxonomy','Registry','Datasets','Models','Benchmarking','Group comparisons','Within-paper charts','Definitions','Extraction method'].forEach(n=>base(full,n));
const overview=summary(full,'Overview');
const matrix=base(full,'Full taxonomy');
const registry=table(full,'Registry',['Paper ID','Published title','Year','DOI','PDF filename','Authors','Publication','Academic reference','Task group','Decision','PDF link','Source ID','Independent review','Core PDF pages'],
R.map(r=>[r.paper_id,r.published_title,Number(r.year),r.doi||NR,r.pdf_filename,r.authors,r.journal,r.academic_reference,r.group,'Include','Open PDF',r.source_id,'Pending',r.core_pages]),[12,68,10,38,58,74,38,82,36,24,16,18,23,25]);
const datasets=table(full,'Datasets',['Paper ID','Published title','Dataset or cohort names','Sample sizes and units','Origin / clinical domain','Access classification','Real / constructed sources','Input modality','Collection / selection source','Training, validation and testing source','Preprocessing source','External validation source','Access / availability source','Dataset limitation (SLR)','Reporting issue','Core PDF pages'],
R.map(r=>[r.paper_id,r.published_title,r.dataset_names,r.cohort_summary,r.clinical_problem,r.access,r.origin,r.input_modality,r.collection,r.split,r.preprocessing,r.external_validation,r.access_evidence,r.review_limitations,r.reporting_issue,r.core_pages]),[12,68,60,78,36,35,38,36,80,80,80,80,80,70,70,25]);
const models=table(full,'Models',['Paper ID','Published title','Models and roles','Author-reported selection rationale','SLR interpretation','Inputs','Principal output','Agent architecture','Agency stage','Adaptation source','Planning / control source','Memory source','Tools source','Collaboration source','Human oversight reported or discussed','Safety / privacy reported or discussed','Resource / efficiency source','Clinical applicability and limitation','Core PDF pages'],
R.map(r=>[r.paper_id,r.published_title,r.model_configuration,r.author_rationale,r.reviewer_inference,r.input_modality+'. '+r.dataset_names,r.categories[2],r.agent_design,r.agency_stage,r.adaptation,r.planning,r.memory,r.tools,r.collaboration,r.human_oversight,r.safety_privacy,r.efficiency,r.review_limitations,r.core_pages]),[12,68,78,80,78,58,40,35,42,80,80,80,80,80,80,80,80,70,25]);
const bench=table(full,'Benchmarking',['Paper ID','Published title','Task group','Clinical problem','Model / approach','Agent architecture','Dataset','Evaluation and analysis units','Reported findings','Advantages (SLR interpretation)','Limitations / comparability','Resource source','Reporting issue','Results PDF pages'],
[...R].sort((a,b)=>a.group.localeCompare(b.group)||Number(a.paper_id.slice(1))-Number(b.paper_id.slice(1))).map(r=>[r.paper_id,r.published_title,r.group,r.clinical_problem,r.model_configuration,r.agent_design,r.dataset_names,r.study_design+' '+r.cohort_summary,r.findings,r.reviewer_inference,r.review_limitations,r.efficiency,r.reporting_issue,r.result_pages]),[12,68,36,38,78,36,64,88,98,78,78,80,78,25]);
const comparisons=table(full,'Group comparisons',['Task group','Shared problem','Matched evidence and informative contrasts','Comparability restrictions','Analytical conclusion','Paper IDs'],
data.comparisons.map(r=>[...r,data.groups[r[0]]]),[38,64,96,96,96,65]);
const within=base(full,'Within-paper charts');title(within,'Matched comparisons reported by the original papers','N');
within.getRange('A3:N3').merge();within.getRange('A3').values=[['No new model experiments were run. Percentages below retain each paper’s own outcome, sample and protocol.']];
within.getRange('A1:N66').format.font={name:'Arial',size:10,color:palette.ink};
within.getRange('A1:N66').format.columnWidth=15;
const panels=[
 {row:5,title:'P6 expert concordance (%)',h:['Workflow','Concordance (%)'],v:[['Simple RAG',71.5],['Iterative RAG',75.7],['Full context',75.8],['Skill RAG',79.0],['Skill agent',80.1]],note:'469 adjudicated question pairs. Same primary backbone; agent versus skill-RAG was not significant overall. PDF pp. 1-2.',pos:['E5','N18']},
 {row:21,title:'P13 CheXpert-F1',h:['Generation stages','CheXpert-F1'],v:[['One stage',0.7154],['Two stages',0.7123],['Three stages',0.7038]],note:'321 IU X-Ray test samples. More stages did not improve this metric; adjacent author prose contains an inconsistent superiority claim. PDF p. 7.',pos:['E21','N34']},
 {row:37,title:'P11 internal validation AUC',h:['Configuration','AUC'],v:[['Random forest',0.7857],['GPT-5 MDT + context',0.8419]],note:'230 internal-validation patients. GPT-5 MDT+context versus random forest was not significant (p=.18); MDT-only increments were not significant. PDF p. 1.',pos:['E37','N50']},
 {row:53,title:'P99 incorrect calculation responses (%)',h:['Backbone','Base','Task tools'],v:[['Llama',88,16],['GPT',64,4.8]],note:'Matched calculation augmentation study. Lower is better. These are fictional calculation vignettes, not measured patient-error rates. PDF pp. 1,4-6.',pos:['E53','N66']}
];
for(const p of panels){
  const end=col(p.h.length-1), rr=p.row;
  within.getRange(`A${rr}:${end}${rr+p.v.length}`).values=[p.h,...p.v];header(within,`A${rr}:${end}${rr}`);
  within.getRange(`A${rr+1}:A${rr+p.v.length}`).format.columnWidth=28;within.getRange(`A${rr+1}:${end}${rr+p.v.length}`).format.rowHeight=28;
  within.getRange(`A${rr+7}:C${rr+12}`).merge();within.getRange(`A${rr+7}`).values=[[p.note]];within.getRange(`A${rr+7}:C${rr+12}`).format={wrapText:true,verticalAlignment:'top',rowHeight:21};
  chart(within,`A${rr}:${end}${rr+p.v.length}`,p.pos,p.title,rr===21||rr===37?'0.00':'0.0');
}
const patterns=[
 'Diagnostic reasoning and risk prediction are among the largest primary task groups; intended users and clinical decisions differ.',
 'Clinical text is the largest input category. Voice and biological or genetic inputs are represented by fewer reports.',
 'Output form crosses clinical task groups: reports, dialogue, decisions, structured data and executable actions need different checks.',
 'LLM workflows coexist with specialist prediction models and symbolic constraints; model roles and information access can confound comparisons.',
 'Fixed role-staged teams are more frequent than dynamically coordinated teams; an agent label alone does not establish autonomy.',
 'Retrospective and clinician case evaluations dominate. Routine practice and silent prospective studies have different clinical implications.',
 'Real clinical sources are common, but their use inside a constructed diagnostic encounter does not establish real-world workflow effectiveness.',
 'Technical and mixed process endpoints are common. Patient benefit is not inferred from model accuracy, satisfaction or task completion.',
 'Error outcomes and safeguards are separate evidence levels; privacy descriptions do not establish complete security or clinical safety.',
 'Meaning-specific quantitative analyses are distinguished from qualitative examples, mechanisms and discussion of limitations.',
 'No qualifying paired human-only, AI-only and shared-error partition was established; aggregate assisted performance is insufficient.',
 'Mixed-provider designs exist, while model capacity, roles, agent counts or symbolic constraints also change; isolated diversity effects remain unestablished.',
 'A subset compares matching rules, judges or adjudicated references. Retain score definitions, agreement denominators and rank stability.',
 'Interrater disagreement is not a qualifying context-effect test. Evaluation of the same outputs by clearly defined context groups remains a gap.'
];
const defs=table(full,'Definitions',['Code','Dimension','Definition','Categories / subcategories','Scientific importance and coding rule','Research questions','Observed pattern and research gap'],data.definitions.map((d,i)=>[...d,patterns[i]]),[12,38,90,82,100,22,100]);
const methods=table(full,'Extraction method',['Topic','Rule or interpretation'],[
 ['Corpus','85 selected reports. On 27 November 2026, the user closed all 132 pending candidates: 104 not retrieved and 28 unresolved-eligibility exclusions. All remain outside taxonomy denominators. Independent verification and cohort linkage checks remain pending.'],
 ['Source precedence','Unchanged local published PDFs take precedence. Bibliography comes from the Phase 2 registry. Historical extraction was reused only for retained reports and rechecked at relevant source locations. New field excerpts retain file-page references.'],
 ['Reviewer status','AI-assisted extraction and methodological interpretation. Independent second extraction and clinical verification are pending for all 85 reports. No human reviewer is impersonated.'],
 ['Missingness','Not Reported means no qualifying statement established in the supplied PDF. It does not mean absence. Not Applicable is reserved for a genuinely inapplicable field. Missing numbers are never replaced by zero.'],
 ['Evidence and inference','Source descriptions and reported findings are separated from explicitly labelled SLR interpretations. Author selection rationales are not inferred from general statements of model strengths. Source passages may describe future work; they are not automatically coded as implemented features.'],
 ['Percentages','One primary classification per report per dimension. Frequency / 85 reports. Subfeatures described in evidence can overlap; displayed primary categories sum to 85. This denominator is a report count, not unique patients or independent studies.'],
 ['Memory','Case retrieval, within-episode state, persistent cross-case learning and longitudinal patient memory are different mechanisms. Retrieved case memory alone does not prove reliable longitudinal memory.'],
 ['Autonomy','Role-staged prompting is retained under the approved inclusion scope but distinguished from model-directed tool execution and dynamic team coordination. Development-stage agency is separate from runtime clinical autonomy.'],
 ['Conventional AI and machine learning','AI is the broad class of computational systems performing tasks associated with intelligence. Machine learning estimates patterns from data. Deep learning uses multilayer neural representations; these predictors can be invoked as agent tools.'],
 ['Generative AI and LLMs','Generative AI produces content; an LLM generates or evaluates language-conditioned outputs. A standalone prompted LLM does not by itself establish agentic control. An agent adds goal-directed interaction with state, tools or other agents; the degree of control is coded from the implemented workflow.'],
 ['Rare features','D10-D14 retained for scientific relevance. Low observed frequency is not an exclusion rule or a novelty claim. P24 is not counted as a controlled provider-diversity test.'],
 ['Five proposed dimensions','Personalization is nested under D1/D3/D5; uncertainty/calibration under D8/D9; drift under D7/D9; counterfactual reasoning under D5/D8; longitudinal memory reliability under D5/D10. They are not adopted as five unsupported standalone dimensions.'],
 ['Professor reference','Systematic_ReviewO.pdf (five-page workbook export) and matching XLSX were opened. Adapted elements: paper columns, grouped dimension rows, extraction instructions, review-status fields, merged color sections and frozen identifiers. Unrelated conversational-agent content and random reviewer assignments were omitted.'],
 ['Benchmarking','Within-paper numerical contrasts preserve dataset, endpoint and protocol. Across-report groups are qualitative unless a compatible protocol is demonstrated. No incompatible metrics are pooled and no universal ranking is constructed.'],
 ['Dataset access','Access classification concerns evaluated research data, not source-code availability. Open data, credentialed clinical data, restricted institutional data, mixed access and unresolved sharing are kept separate. Released derived data need not imply release of raw patient records.'],
 ['Scope boundary','No PRISMA reconciliation, manuscript drafting or final PDF packaging was performed in Phase 3. Current workbook links point to the preserved research-papers folder; Phase 6 must update links when packaging the final folder.']
],[32,140]);

const matrixRows=[];
const add=(sec,dim,sub,field,rule,values)=>matrixRows.push([sec,dim,sub,field,rule,...values.map(text)]);
add('Study metadata','','','Paper ID','Preserve existing IDs.',R.map(r=>r.paper_id));
add('','','','Published title','Exact printed title; filename is separate.',R.map(r=>r.published_title));
add('','','','Year','Publication metadata.',R.map(r=>r.year));
add('','','','DOI','Not Reported if not established.',R.map(r=>r.doi||NR));
add('','','','PDF filename / link','Original basename preserved; hyperlink opens unchanged PDF.',R.map(r=>r.pdf_filename));
add('','','','Academic reference','Title, authors, venue, year and DOI.',R.map(r=>r.academic_reference));
add('','','','Eligibility','Selection closed by user; independent verification remains pending.',R.map(()=> 'Include'));
add('','','','Extraction / checking','Separate source extraction from independent verification.',R.map(()=> 'AI-assisted source extraction; independent review Pending'));
add('','','','Agency stage','Distinguish development/data synthesis from clinical inference.',R.map(r=>r.agency_stage));
add('','','','Core source pages','PDF file pages, not journal pagination.',R.map(r=>r.core_pages));
for(let i=0;i<14;i++){
 const d=data.definitions[i];const sec=i<3?'Clinical context':i<6?'System and use':i<9?'Evaluation and safety':'Evaluation robustness';
 add(sec,d[0],d[1],'Primary category',d[2],R.map(r=>r.categories[i]));
 add('',d[0],'','Evidence / qualification',d[4],R.map(r=>r.category_notes[i]+' ['+r.category_sources[i]+']'));
}
const fieldrows=[
 ['Datasets','Names and cohorts','Dataset names','dataset_names'],['','Sample and units','Do not add source populations to evaluation samples.','cohort_summary'],['','Data access','Availability of evaluated data.','access'],
 ['','Collection','Primary source passage.','collection'],['','Train / validation / test','Preserve patient/sample/output unit.','split'],['','Preprocessing','Primary source passage.','preprocessing'],['','External validation','External evaluation, not just multicentre origin.','external_validation'],
 ['Models and mechanisms','Models and roles','Distinguish proposed components and comparators.','model_configuration'],['','Author rationale','No inferred author intent.','author_rationale'],['','Adaptation','Training, fine-tuning, in-context or prompt adaptation.','adaptation'],
 ['','Planning','Control and action selection, as described.','planning'],['','Memory','No feature absence inferred from missing reporting.','memory'],['','Tools','Source-described operations and external resources.','tools'],
 ['','Collaboration','Agent-role interaction versus fixed ensemble.','collaboration'],['','Human control','Observed or discussed oversight must be read in context.','human_oversight'],['','Privacy and safety','Safeguards are distinct from measured risk.','safety_privacy'],
 ['Benchmarking','Reported findings','Original study results, not experiments in this review.','findings'],['','Compute','Reported latency/tokens/resources only.','efficiency'],['','Limitations','Source-specific review interpretation.','review_limitations'],['','Reporting issues','Keep unresolved contradictions visible.','reporting_issue']
];
fieldrows.forEach(v=>add(v[0],'',v[1],v[1],v[2],R.map(r=>r[v[3]])));
const mc=col(N+4), mr=matrixRows.length;
matrix.getRange(`A1:${mc}${mr}`).values=matrixRows;
matrix.getRange(`A1:${mc}${mr}`).format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,verticalAlignment:'top'};
[12,12,18,24,35,...Array(N).fill(56)].forEach((v,i)=>matrix.getRange(`${col(i)}1:${col(i)}${mr}`).format.columnWidth=v);
matrix.getRange(`F1:${mc}1`).format={fill:palette.blue,font:{name:'Arial',size:11,bold:true,color:'#FFFFFF'},rowHeight:26};
for(let ri=1;ri<=mr;ri++){
 const vals=matrixRows[ri-1];let lines=2;
 vals.forEach((v,j)=>{const ww=j<5?[12,12,18,24,35][j]:56;lines=Math.max(lines,String(v).split('\n').reduce((n,t)=>n+Math.max(1,Math.ceil(t.length/(ww-4))),0));});
 matrix.getRange(`A${ri}:${mc}${ri}`).format.rowHeight=Math.min(400,Math.max(30,lines*13+8));
 if(ri>10&&ri<=38&&ri%2===1)matrix.getRange(`F${ri}:${mc}${ri}`).format.fill=palette.pale;
}
matrix.getRange(`F2:${mc}2`).format.rowHeight=150;
for(const [start,end,color] of [[1,10,palette.yellow],[11,16,palette.pale],[17,22,palette.purple],[23,28,palette.red],[29,38,palette.green],[39,45,palette.pale],[46,54,palette.purple],[55,mr,palette.red]]){
 matrix.getRange(`A${start}:E${end}`).format.fill=color;
 if(end>start){matrix.getRange(`A${start}:A${end}`).merge();matrix.getRange(`A${start}`).values=[[start===1?'Study metadata':start===11?'Clinical context':start===17?'System and use':start===23?'Evaluation and safety':start===29?'Evaluation robustness':start===39?'Datasets':start===46?'Models and mechanisms':'Benchmarking']];}
}
matrix.freezePanes.freezeRows(2);matrix.freezePanes.freezeColumns(5);
matrix.tabColor=palette.blue;overview.tabColor=palette.blue;
full.recalculate();
await fs.mkdir(out,{recursive:true});
await (await SpreadsheetFile.exportXlsx(full)).save(path.join(out,'Full_taxonomy.xlsx'));
manifest.push({file:'Full_taxonomy.xlsx',sheets:[...sheetMaps.get(full).keys()],matrixRows:mr});
console.log('Saved Full_taxonomy.xlsx');
await fs.writeFile(path.join(work,'full_manifest.json'),JSON.stringify(manifest,null,2));
if(process.argv[2]==='full')process.exit(0);
}

const category=Workbook.create();
base(category,'Summary');
for(let i=0;i<14;i++)base(category,`${data.definitions[i][0]} ${['Clinical purpose','Inputs','Outputs','Model and knowledge','Agent design','Clinical use','Evaluation design','Outcomes','Safety','Meaning preservation','Error complementarity','Provider diversity','Scoring dependence','Evaluator context'][i]}`);
summary(category,'Summary');
for(let i=0;i<14;i++){
 console.log('Building category',i+1);
 const s=category.worksheets.getItemAt(i+1), d=data.definitions[i];title(s,`${d[0]} ${d[1]}`);
 s.getRange('A3:H3').merge();s.getRange('A3').values=[[d[2]]];s.getRange('A3:H3').format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,rowHeight:32};
 s.getRange('B4').values=[['Reports']];s.getRange('C4').formulas=[['=COUNTA(A23:A107)']];
 s.getRange('D4:H4').merge();s.getRange('D4').values=[['Frequency / report count. One primary category per report; subfeatures in evidence may overlap. Not Reported is not absence.']];
 s.getRange('D4:H4').format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,rowHeight:32};
 s.getRange('B6:D6').values=[['Primary category','Frequency','Share of reports']];header(s,'B6:D6');
 const cats=Object.keys(data.counts[d[0]]);cats.forEach((v,j)=>{
   const rr=7+j;s.getRange(`B${rr}`).values=[[v]];s.getRange(`C${rr}`).formulas=[[`=COUNTIF($C$23:$C$107,B${rr})`]];s.getRange(`D${rr}`).formulas=[[`=C${rr}/$C$4`]];
 });
 s.getRange(`B7:D${6+cats.length}`).format={font:{name:'Arial',size:10,color:palette.ink},rowHeight:36,wrapText:true};s.getRange(`D7:D${6+cats.length}`).setNumberFormat('0.0%');
 s.getRange('A22:H107').values=[['Paper ID','Published title','Primary category','Subcategory / characteristics','Supporting evidence / qualification','Source PDF pages','Comparative observation','Evaluation-data access'],...R.map(r=>[r.paper_id,r.published_title,r.categories[i],i===4?r.agency_stage:i===6?r.cohort_summary:i===3?r.model_configuration:r.clinical_problem,r.category_notes[i],r.category_sources[i],i<9?r.review_limitations:'No absence or novelty claim is made from unestablished reporting.',r.access].map(text))];
 s.getRange('A22:H107').format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,verticalAlignment:'top'};
 [12,48,28,46,65,23,48,28].forEach((v,j)=>s.getRange(`${col(j)}1:${col(j)}107`).format.columnWidth=v);
 header(s,'A22:H22');
 for(let j=0;j<N;j++){
  const vals=s.getRange(`A${j+23}:H${j+23}`).values[0];const widths=[12,48,28,46,65,23,48,28];let lines=2;
  vals.forEach((v,k)=>lines=Math.max(lines,String(v).split('\n').reduce((n,t)=>n+Math.max(1,Math.ceil(t.length/(widths[k]-4))),0)));
  s.getRange(`A${j+23}:H${j+23}`).format.rowHeight=Math.min(400,Math.max(54,lines*14+10));
 }
 s.tables.add('A22:H107',true,`Category${i+1}`);s.freezePanes.freezeRows(2);s.freezePanes.freezeColumns(2);
 // Categories are controlled by the synchronized extraction, not an inline Excel dropdown.
 if([3,4,5,6,8].includes(i))chart(s,`B6:C${6+cats.length}`,['E6','H19'],`${d[0]} reports by primary category`);
 // Definition and importance remain beside each dimension, not only in a separate dictionary.
 s.getRange('B111:H112').merge();s.getRange('B111').values=[[`Scientific importance: ${d[4]} Research questions: ${d[5]}.`]];s.getRange('B111:H112').format={font:{name:'Arial',size:10,color:palette.ink},wrapText:true,rowHeight:25};
}
console.log('Recalculating category workbook');
category.recalculate();
console.log('Recalculated; testing category change');
if(process.argv[3]!=='test'){
 await fs.mkdir(out,{recursive:true});
 await (await SpreadsheetFile.exportXlsx(category)).save(path.join(out,'Taxonomy_By_Category.xlsx'));
 manifest.push({file:'Taxonomy_By_Category.xlsx',sheets:[...sheetMaps.get(category).keys()],recalculationTest:{initialRecalculation:'passed',mutation:'Runtime assertion during source-cell update; not verified'}});
 await fs.writeFile(path.join(work,'workbook_manifest.json'),JSON.stringify(manifest,null,2));
 console.log('Saved Taxonomy_By_Category.xlsx; initial formula calculation completed');
 process.exit(0);
}
// Exercise an actual dependent recalculation, restore the source value, then export.
const test=category.worksheets.getItemAt(5), first=R[0].categories[4];
const keys=Object.keys(data.counts.D5), target=keys.find(v=>v!==first), rowTarget=7+keys.indexOf(target);
const before=test.getRange(`C${rowTarget}`).values[0][0];
console.log('Before mutation',before,'target',target);
test.getRange('C23').values=[[target]];category.recalculate();
const changed=test.getRange(`C${rowTarget}`).values[0][0];
if(changed!==before+1)throw new Error(`COUNTIF did not recalculate: ${before} -> ${changed}`);
test.getRange('C23').values=[[first]];category.recalculate();
if(test.getRange(`C${rowTarget}`).values[0][0]!==before)throw new Error('Restored category did not recalculate');
await (await SpreadsheetFile.exportXlsx(category)).save(path.join(out,'Taxonomy_By_Category.xlsx'));
manifest.push({file:'Taxonomy_By_Category.xlsx',sheets:[...sheetMaps.get(category).keys()],recalculationTest:{before,changed,restored:before}});
await fs.writeFile(path.join(work,'workbook_manifest.json'),JSON.stringify(manifest,null,2));
console.log('Saved Taxonomy_By_Category.xlsx; mutation/recalculation/restore passed');
