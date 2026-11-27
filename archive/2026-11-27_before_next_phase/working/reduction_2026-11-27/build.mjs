import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.cwd(),work=path.resolve(process.env.REDUCTION_WORKDIR??path.join(root,'working/reduction_2026-11-27')),out=path.join(root,'Agentic_AI_Clinical');
const d=JSON.parse(await fs.readFile(path.join(work,'deliverables.json'),'utf8'));
const ix=d.selected_indices, ids=d.selected_ids, rec=d.recommended;
const count=ix.length,featureCount=d.features.filter(f=>f.retained).length;
const outputNames=d.output_names??{analysis:'Reduction_Analysis.xlsx',full:'Full_Taxonomy_Reduced_8.xlsx'};
const col=n=>{let s='';for(n++;n;n=Math.floor((n-1)/26))s=String.fromCharCode(65+(n-1)%26)+s;return s;};
const pal={ink:'#243247',blue:'#294E70',pale:'#EAF0F6',amber:'#FFF1B8',gray:'#D9D9D9'};
const origin='Source: Full_taxonomy.xlsx, Full taxonomy; Systematic_Review_Our_Work.xlsx, Sheet1 and Sheet2; 27 November 2026.';
function base(w,name){const s=w.worksheets.add(name);s.showGridLines=false;return s;}
function format(s,range){s.getRange(range).format={font:{name:'Arial',size:10,color:pal.ink},wrapText:true,verticalAlignment:'top'};}
function title(s,text,last='D'){s.getRange(`A2:${last}2`).merge();s.getRange('A2').values=[[text]];s.getRange(`A2:${last}2`).format={font:{name:'Arial',size:14,bold:true,color:pal.ink},rowHeight:28};}
function head(s,range){s.getRange(range).format={fill:pal.blue,font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},wrapText:true,horizontalAlignment:'center',verticalAlignment:'center',rowHeight:40};}
function table(w,name,headers,rows,widths){
 const s=base(w,name),last=col(headers.length-1),end=rows.length+5;
 format(s,`A1:${last}${end}`);title(s,name,last);
 s.getRange(`A3:${last}3`).merge();s.getRange('A3').values=[[origin]];s.getRange(`A3:${last}3`).format.rowHeight=28;
 s.getRange(`A5:${last}${end}`).values=[headers,...rows];
 widths.forEach((width,i)=>s.getRange(`${col(i)}1:${col(i)}${end}`).format.columnWidth=width);
 head(s,`A5:${last}5`);
 rows.forEach((row,i)=>{let lines=1;row.forEach((v,j)=>{lines=Math.max(lines,String(v??'').split('\n').reduce((n,t)=>n+Math.max(1,Math.ceil(t.length/Math.max(8,widths[j]-3))),0));});s.getRange(`A${i+6}:${last}${i+6}`).format.rowHeight=Math.min(360,Math.max(36,lines*14+10));});
 s.tables.add(`A5:${last}${end}`,true,`T_${name.replace(/[^A-Za-z0-9]/g,'')}`);
 s.freezePanes.freezeRows(5);s.freezePanes.freezeColumns(2);
 return s;
}
async function exportChecked(w,filename,previews){
 w.recalculate();
 console.log((await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:10},maxChars:1000})).ndjson);
 if(!process.argv.includes('--no-preview'))for(const [name,range,suffix]of previews){const png=await w.render({sheetName:name,range,scale:1.1,format:'png'});await fs.writeFile(path.join(work,suffix+'.png'),new Uint8Array(await png.arrayBuffer()));}
 await(await SpreadsheetFile.exportXlsx(w)).save(path.join(out,filename));
}

const w=Workbook.create(),summary=base(w,'Reduction');
format(summary,'A1:D43');title(summary,`Selected comparison: ${count} reports and ${featureCount} category questions`);
summary.getRange('A3:D3').merge();summary.getRange('A3').values=[['Proposal dated 27 November 2026. Full review inventory: 85 eligible reports.']];summary.getRange('A3:D3').format.rowHeight=26;
[48,20,20,84].forEach((v,i)=>summary.getRange(`${col(i)}1:${col(i)}43`).format.columnWidth=v);
const fullPairs=[];for(let i=0;i<d.n;i++)for(let j=0;j<i;j++)fullPairs.push(d.method_similarity[i][j]);
const metrics=[
 ['Reports',85,count,'A selected comparison subset. Review eligibility records remain at 85 reports.'],
 ['Binary category questions',70,featureCount,`All ${featureCount} retained questions have at least two Yes-coded reports in the selected subset.`],
 ['Questions occurring in at least 9 of 85 reports',26,featureCount,`${d.rare_removed} questions are below the full-corpus cutoff; ${d.additional_profile_removed} additional common questions are omitted.`],
 ['Original extraction fields retained in the matrix',58,48,'D10-D14 are omitted from this compact view and remain in the full extraction.'],
 ['Minimum populated detail fields',Math.min(...d.info_counts),rec.min_info,'Availability is counted across 18 dataset, model, mechanism and result fields.'],
 ['Mean populated detail fields',d.baseline_information_mean,rec.mean_info,'A populated entry can describe plans or discussion. This count is not a study-quality or risk-of-bias rating.'],
 ['Mean D2-D9 profile match',fullPairs.reduce((a,b)=>a+b,0)/fullPairs.length,rec.mean_similarity,'Equal-weight agreement between known primary classifications. D1 is excluded so clinical topics can differ.'],
 ['Lowest D2-D9 match between selected reports',Math.min(...fullPairs),rec.min_similarity,d.presentation?.min_pair_note??'Every selected pair satisfies the 37.5% lower bound. Shared Not Reported entries are excluded.'],
 ['Clinical task groups',11,new Set(ix.map(i=>d.profiles[i][0])).size,d.presentation?.topics_note??'Treatment recommendation, diagnostic reasoning, risk prediction, and patient education/support; two reports each.'],
 ['Independent verification','Pending','Pending','The selection uses the current extraction; independent source verification is still pending.']
];
summary.getRange('A5:D15').values=[['Measure','Full inventory','Focused subset','Interpretation'],...metrics];head(summary,'A5:D5');summary.getRange('A6:D15').format.rowHeight=48;
metrics.forEach((row,i)=>summary.getRange(`A${i+6}:D${i+6}`).format.rowHeight=Math.max(48,Math.ceil(String(row[3]).length/90)*14+12));
summary.getRange('B11:C11').setNumberFormat('0.00');summary.getRange('B12:C13').setNumberFormat('0.0%');
const notes=d.presentation?.notes??[
 ['Selected reports',ids.join(', ')],
 ['Selection rule','At least 13 of 18 detail fields populated; every D2-D9 pair at least 37.5% matched; at least three clinical topics represented twice; at least 20 common categories represented twice.'],
 ['Why eight reports','Eight is the minimum count under those stated rules. Among minimum-count solutions, populated extraction fields are maximized, followed by category coverage and profile centrality. These are analyst-selected thresholds, not universal reporting standards.'],
 ['Seven-report alternative','The stronger-match alternative retains 16 common categories, has at least 50% pairwise agreement, and averages 61.3% agreement. It gives up four category questions supported by the eight-report proposal.'],
 ['Three shared characteristics','All eight reports are classified as clinical-text input, LLM workflow, and role-staged teams. Their Yes/No rows describe shared context rather than discriminate between these reports.'],
 ['Rare dimensions','D10: 8/85; D11: 0/85; D12: 5/85; D13: 7/85; D14: 0/85 with qualifying classifications. Preserve these in supplementary extraction and discuss the gaps.'],
 ['Use in the review','Treat the reduced files as a focused comparison. Any change to review eligibility requires its own documented rationale and corresponding updates to the review methods and flow diagram.'],
 ['Sources',origin],
 ['Reporting guidance','Page et al. (2021), PRISMA 2020 explanation and elaboration, item 13a: report how studies are grouped and selected for each synthesis. https://pmc.ncbi.nlm.nih.gov/articles/PMC8005925/']
];
notes.forEach(([label,text],i)=>{const r=18+i*3;summary.getRange(`A${r}`).values=[[label]];summary.getRange(`A${r}`).format.font.bold=true;summary.getRange(`B${r}:D${r+1}`).merge();summary.getRange(`B${r}`).values=[[text]];summary.getRange(`A${r}:D${r+1}`).format.rowHeight=Math.max(24,(Math.ceil(text.length/125)*14+14)/2);});

const getStats=indices=>{const p=[];for(let i=0;i<indices.length;i++)for(let j=0;j<i;j++)p.push(d.method_similarity[indices[i]][indices[j]]);return [p.reduce((a,b)=>a+b,0)/p.length,Math.min(...p)];};
const options=[];
const addOption=(label,indices,questions,note)=>{const [mean,min]=getStats(indices);const fields=indices.map(i=>d.info_counts[i]);options.push([label,indices.length,questions,Math.min(...fields),fields.reduce((a,b)=>a+b,0)/fields.length,mean,min,new Set(indices.map(i=>d.profiles[i][0])).size,note,indices.length===85?'Full inventory in Papers':indices.map(i=>d.ids[i]).join(', ')]);};
addOption('Full inventory',Array.from({length:85},(_,i)=>i),70,'Complete eligible inventory; proposed subsets are comparison views, not eligibility exclusions.');
if(d.presentation?.options){
 for(const option of d.presentation.options)addOption(option.label,option.indices,option.questions,option.note);
}else{
addOption('8 reports: proposed',ix,20,'Four clinical topics, two reports each; retains 20 of the 26 common full-corpus category questions with two examples each.');
addOption('7 reports: stronger match',d.aggressive.selected_indices,16,'At least 50% pairwise D2-D9 agreement. Lower coverage of the common taxonomy.');
const richer=d.coherent_scenarios.find(x=>x.status==='optimal'&&x.minimum_info===14&&x.minimum_similarity===.375&&x.target_features===18);
addOption('8 reports: richer extraction',richer.selected_indices,18,'At least 14/18 populated fields, but two fewer retained category questions.');
const looser=d.coherent_scenarios.find(x=>x.status==='optimal'&&x.minimum_info===14&&x.minimum_similarity===.25&&x.target_features===21);
addOption('7 reports: looser match',looser.selected_indices,21,'More populated fields and common questions, but some pairs match only 25% of known D2-D9 classifications.');
const coverage=d.scenarios.find(x=>x.status==='optimal'&&x.threshold===9&&x.reps===2&&x.minimum_info===14&&x.minimum_within_similarity===0);
addOption('8 reports: coverage only',coverage.selected_indices,26,'Keeps all common questions twice, without requiring cross-topic similarity; some pairs have no matching classifications.');
}
const alt=table(w,'Alternatives',['Option','Reports','Category questions','Min populated /18','Mean populated /18','Mean profile match','Lowest pair match','Clinical topics','Tradeoff','Paper IDs'],options,[34,12,18,18,18,18,18,16,94,72]);alt.getRange(`F6:G${options.length+5}`).setNumberFormat('0.0%');alt.getRange(`E6:E${options.length+5}`).setNumberFormat('0.00');

const order=new Map(ix.map((x,i)=>[x,i]));
const pp=[...d.papers].sort((a,b)=>Number(b.selected)-Number(a.selected)||(a.selected?order.get(a.index)-order.get(b.index):a.rank-b.rank));
const papers=table(w,'Papers',['Paper ID','Published title','Comparison status','Clinical task','Populated fields /18','Availability','Nearest selected report','D2-D9 match to nearest','Selection rationale','Unpopulated detail fields'],pp.map(p=>[p.paper_id,p.title,p.selected?'Focused subset':'Full review only',p.task,p.populated_fields,p.population_rate,p.nearest_selected,p.nearest_selected_similarity,p.rationale,p.missing_fields||'None']),[13,78,26,38,20,18,23,23,90,62]);
papers.getRange('F6:F90').setNumberFormat('0.0%');papers.getRange('H6:H90').setNumberFormat('0.0%');
const feat=[...d.features].sort((a,b)=>Number(b.retained)-Number(a.retained)||Number(a.dimension.slice(1))-Number(b.dimension.slice(1))||b.full_yes-a.full_yes);
const features=table(w,'Features',['Feature ID','Dimension','Category question','Full Yes /85','Full No /85','Full Unsure /85','Full prevalence',`Subset Yes /${count}`,`Subset No /${count}`,`Subset Unsure /${count}`,'Decision'],feat.map(f=>[f.feature_id,f.dimension,f.feature,f.full_yes,f.full_no,f.full_unknown,f.prevalence,f.selected_yes,f.selected_no,f.selected_unknown,f.decision]),[14,14,62,18,18,20,20,20,20,22,94]);features.getRange('G6:G75').setNumberFormat('0.0%');
const sim=base(w,'Similarity'),simLast=col(count),simEnd=count+4,simNoteStart=simEnd+3;format(sim,`A1:${simLast}${simNoteStart+7}`);title(sim,`D2-D9 profile agreement across ${count} selected reports`,'I');
sim.getRange(`A4:${simLast}${simEnd}`).values=[['Paper ID',...ids],...ix.map((i,k)=>[ids[k],...ix.map(j=>d.method_similarity[i][j])])];head(sim,`A4:${simLast}4`);sim.getRange(`A5:A${simEnd}`).format.font.bold=true;sim.getRange(`B5:${simLast}${simEnd}`).setNumberFormat('0%');sim.getRange(`A4:${simLast}${simEnd}`).format.rowHeight=28;sim.getRange(`A1:${simLast}${simEnd}`).format.columnWidth=count>12?10:16;sim.getRange(`B5:${simLast}${simEnd}`).conditionalFormats.add('colorScale',{colors:['#FFFFFF','#D4E3F2','#77A8D4'],thresholds:[0,.5,1]});sim.freezePanes.freezeRows(4);sim.freezePanes.freezeColumns(1);
const simNotes=d.presentation?.similarity_notes??[['Definition','Matching known primary classifications divided by jointly reported D2-D9 classifications. Clinical topic D1 is excluded.'],['Interpretation','This is taxonomy-profile agreement, not statistical correlation, clinical equivalence, shared cohorts, or evidence that effect estimates can be pooled.'],['Common profile','Clinical-text input; LLM workflow; role-staged teams.'],['Source',origin]];
simNotes.forEach(([label,text],i)=>{let r=simNoteStart+i*2;sim.getRange(`A${r}`).values=[[label]];sim.getRange(`A${r}`).format.font.bold=true;sim.getRange(`B${r}:I${r+1}`).merge();sim.getRange(`B${r}`).values=[[text]];sim.getRange(`A${r}:I${r+1}`).format.rowHeight=26;});
console.log((await w.inspect({kind:'table',range:'Reduction!A5:C13',include:'values,formulas',tableMaxRows:9,tableMaxCols:3,maxChars:2000})).ndjson);
await exportChecked(w,outputNames.analysis,[['Reduction','A1:D15','reduction_summary'],['Alternatives',`A5:J${options.length+5}`,'reduction_alternatives'],['Papers','A5:F13','reduction_papers'],['Features','A5:K10','reduction_features'],['Similarity','A2:I12','reduction_similarity']]);

const full=Workbook.create(),s=base(full,'Full taxonomy');
const sourceRows=[...d.source_rows_retained].sort((a,b)=>a-b);
const vals=sourceRows.map(r=>[...d.source_values[r-1].slice(0,5),...ix.map(i=>r===3?Number(d.source_values[r-1][i+5]):d.source_values[r-1][i+5])]);
const last=col(vals[0].length-1);format(s,`A1:${last}${vals.length}`);s.getRange(`A1:${last}${vals.length}`).values=vals;
s.getRange(`A1:${last}${vals.length}`).format.borders={preset:'all',style:'thin',color:'#B7B7B7'};
const widths=[18,7,28,24,42];widths.forEach((v,i)=>s.getRange(`${col(i)}1:${col(i)}${vals.length}`).format.columnWidth=v);s.getRange(`F1:${last}${vals.length}`).format.columnWidth=62;
s.getRange(`E1:E${vals.length}`).format.fill=pal.gray;s.getRange('E1').values=[['Selected comparison: '+count+' of 85 reports. Source: Full_taxonomy.xlsx, Full taxonomy. Selection rationale: '+outputNames.analysis+'.']];
const groups=[[1,10,'Study metadata','#F1C232','#FFD966','#000000'],[11,16,'Clinical context','#1155CC','#C9DAF8','#FFFFFF'],[17,22,'System and use','#8E7CC3','#B4A7D6','#000000'],[23,28,'Evaluation and safety','#B40862','#965D7B','#FFFFFF'],[29,35,'Datasets','#1155CC','#C9DAF8','#FFFFFF'],[36,44,'Models and mechanisms','#8E7CC3','#B4A7D6','#000000'],[45,48,'Benchmarking','#F1C232','#FFD966','#000000']];
for(const [start,end,label,strong,pale,ink]of groups){s.getRange(`A${start}:D${end}`).format={fill:pale,font:{name:'Arial',size:10,bold:true,color:start===23?'#FFFFFF':'#000000'},wrapText:true,verticalAlignment:'center',horizontalAlignment:'center'};s.getRange(`A${start}:A${end}`).merge();s.getRange(`A${start}`).values=[[label]];s.getRange(`A${start}:A${end}`).format={fill:strong,font:{name:'Arial',size:10,bold:true,color:ink},wrapText:true,verticalAlignment:'center',horizontalAlignment:'center'};}
for(let r=1;r<=10;r++){const label=vals[r-1][3];s.getRange(`B${r}:D${r}`).clear({applyTo:'contents'});s.getRange(`B${r}:D${r}`).merge();s.getRange(`B${r}`).values=[[label]];}
for(let r=11;r<=28;r+=2){s.getRange(`B${r}:B${r+1}`).clear({applyTo:'contents'});s.getRange(`B${r}:B${r+1}`).merge();s.getRange(`B${r}`).values=[[vals[r-1][1]]];s.getRange(`C${r}:C${r+1}`).merge();}
for(let r=29;r<=48;r++){const label=vals[r-1][3];s.getRange(`B${r}:D${r}`).clear({applyTo:'contents'});s.getRange(`B${r}:D${r}`).merge();s.getRange(`B${r}`).values=[[label]];}
for(let r=1;r<=48;r++){let lines=1;for(const v of vals[r-1].slice(5))lines=Math.max(lines,String(v??'').split('\n').reduce((n,t)=>n+Math.max(1,Math.ceil(t.length/67)),0));lines=Math.max(lines,Math.ceil(String(s.getRange(`E${r}`).values[0][0]).length/44));s.getRange(`A${r}:${last}${r}`).format.rowHeight=Math.min(400,Math.max(36,lines*14+12));}
s.getRange(`F1:${last}1`).format={fill:'#FFD966',font:{name:'Arial',size:11,bold:true,color:'#1155CC'},verticalAlignment:'center',horizontalAlignment:'center'};s.getRange(`F3:${last}3`).setNumberFormat('0');s.freezePanes.freezeRows(1);s.freezePanes.freezeColumns(5);
await exportChecked(full,outputNames.full,[['Full taxonomy','A1:H4','reduced_full_opening'],['Full taxonomy','A11:H16','reduced_full_dimensions'],['Full taxonomy',`${col(vals[0].length-4)}45:${last}48`,'reduced_full_last']]);
await fs.writeFile(path.join(work,'paper_output_order.json'),JSON.stringify(pp.map(p=>p.paper_id)));
console.log('Exported analysis and reduced full-text taxonomy.');
