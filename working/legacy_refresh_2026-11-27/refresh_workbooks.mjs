import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob, SpreadsheetFile, Workbook} from '@oai/artifact-tool';

const root = process.cwd(), work = path.join(root, 'working/legacy_refresh_2026-11-27');
const output = path.join(root, 'outputs/legacy_refresh_2026-11-27');
const input = JSON.parse(await fs.readFile(path.join(work, 'inputs.json'), 'utf8'));
const records = input.records, definitions = input.definitions;
const manifest = JSON.parse(await fs.readFile(path.join(work, 'refresh_manifest.json'), 'utf8'));
const NR = 'Not Reported', BLUE = '#294E70', PALE = '#EAF0F6', INK = '#243247';
const col = n => {let s=''; for(n++; n; n=Math.floor((n-1)/26)) s=String.fromCharCode(65+(n-1)%26)+s; return s;};
const text = v => String(v ?? NR).replace(/[\x00-\x08\x0b\x0c\x0e-\x1f]/g, '');
const pdf = r => '../Agentic_AI_Clinical/Research_papers/' + encodeURIComponent(r.pdf_filename);
const quote = value => String(value).replaceAll('"','""');
const link = (target,label) => `=HYPERLINK("${quote(target)}","${quote(label)}")`;
const source = r => `${r.paper_id}, PDF pp. ${r.core_pages}; AI-assisted extraction; independent verification pending.`;
const cite = (r,v) => text(v)+'\nSource: '+source(r);
let pendingLinks=[];
const allLinks=[];
function setLink(s,cell,target,label){
  s.getRange(cell).values=[[label]];
  s.getRange(cell).format.font.color='#0563C1';
  pendingLinks.push({sheet:s.name,cell,target,label});
}
await fs.mkdir(output,{recursive:true});
await fs.mkdir(path.join(work,'previews'),{recursive:true});

if (process.argv[2] === 'before') {
  for (const item of manifest) {
    const wb = await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(root,item.backup)));
    console.log(path.basename(item.path), (await wb.inspect({kind:'sheet',include:'id,name',maxChars:1600})).ndjson);
    const image = await wb.render({sheetName:wb.worksheets.getItemAt(0).name,range:'A1:H7',scale:1.4,format:'png'});
    await fs.writeFile(path.join(work,'previews','before_'+path.basename(item.path,'.xlsx')+'.png'),new Uint8Array(await image.arrayBuffer()));
  }
  process.exit(0);
}

function sheet(wb,name){const s=wb.worksheets.add(name);s.showGridLines=false;return s;}
function header(s,range){s.getRange(range).format={fill:BLUE,font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},wrapText:true,verticalAlignment:'center',rowHeight:42};}
function grid(s,rows,widths,{headerRow=1,tableName=null}={}){
  const last=col(rows[0].length-1), end=headerRow+rows.length-1;
  const range=s.getRange(`A${headerRow}:${last}${end}`);
  range.values=rows.map(row=>row.map(v=>typeof v==='number'?v:text(v)));
  range.format={font:{name:'Arial',size:10,color:INK},wrapText:true,verticalAlignment:'top',rowHeight:50};
  header(s,`A${headerRow}:${last}${headerRow}`);
  widths.forEach((width,i)=>s.getRange(`${col(i)}${headerRow}:${col(i)}${end}`).format.columnWidth=width);
  for(let i=1;i<rows.length;i++){
    const lines=Math.max(...rows[i].map((v,j)=>String(v??'').split('\n').reduce((n,line)=>n+Math.max(1,Math.ceil(line.length/Math.max(8,widths[j]-3))),0)));
    s.getRange(`A${headerRow+i}:${last}${headerRow+i}`).format.rowHeight=Math.min(405,Math.max(36,lines*13+9));
  }
  if(tableName)s.tables.add(`A${headerRow}:${last}${end}`,true,tableName);
  s.freezePanes.freezeRows(headerRow);s.freezePanes.freezeColumns(2);
}
const previews=[];
async function finish(wb,name,ranges){
  wb.recalculate();
  const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!|#NULL!',options:{useRegex:true,maxResults:20},maxChars:1800});
  await fs.writeFile(path.join(work,'previews',name+'.inspect.ndjson'),errors.ndjson);
  for(const [tab,range] of ranges){
    const picture=await wb.render({sheetName:tab,range,scale:1.3,format:'png'});
    const filename=name.replace('.xlsx','')+'_'+tab.replace(/[^A-Za-z0-9]/g,'_')+'.png';
    await fs.writeFile(path.join(work,'previews',filename),new Uint8Array(await picture.arrayBuffer()));
    previews.push({workbook:name,sheet:tab,range,image:'previews/'+filename});
  }
  await (await SpreadsheetFile.exportXlsx(wb)).save(path.join(output,name));
  allLinks.push(...pendingLinks.map(r=>({workbook:name,...r})));pendingLinks=[];
  console.log('Saved',name);
}

// Preserve the included-list and per-report taxonomy roles, with current definitions.
{
  const wb=Workbook.create();
  const included=sheet(wb,'Included studies (85)');
  grid(included,[['Report ID','Source ID','Database','Published title','Year','Journal','Local PDF'],
    ...records.map(r=>[r.paper_id,r.source_id,r.database,r.published_title,Number(r.year),r.journal,'Open PDF'])],
    [13,18,15,72,10,36,18],{tableName:'IncludedReports85'});
  records.forEach((r,i)=>setLink(included,`G${i+2}`,pdf(r),'Open PDF'));
  const taxonomy=sheet(wb,'Taxonomy (14 dimensions)');
  const headers=['Report ID','Source ID','Published title',...definitions.map(d=>`${d[0]} ${d[1]}`),'Study design','Dataset / cohort units','Models and roles','Agent stage','Independent review','Source pages'];
  grid(taxonomy,[headers,...records.map(r=>[r.paper_id,r.source_id,r.published_title,...r.categories,r.study_design,r.cohort_summary,r.model_configuration,r.agency_stage,'Pending',source(r)])],
    [13,18,72,...definitions.map(()=>38),55,75,72,30,22,56],{tableName:'CurrentTaxonomy85'});
  const newer=sheet(wb,'New dimensions D10-D14');
  const nrows=[['Code','Dimension','Definition','Why it matters','Recorded categories','Any recorded category (of 85)','Not Reported (of 85)','Qualifying evidence scope'],
    ...definitions.slice(9).map((d,i)=>[d[0],d[1],d[2],d[4],Object.keys(input.counts[d[0]]).join('\n'),null,null,
      ['Two quantitative analyses; other categories are mechanisms, limitations or examples.','No qualifying paired error partition established.','Five mixed-provider designs; no isolated provider-effect test established.','Seven scoring-related comparisons; not all demonstrate rank stability.','No qualifying evaluator-context effect established.'][i]])];
  grid(newer,nrows,[12,35,64,64,49,20,20,66]);
  for(let i=0;i<5;i++){
    const c=col(12+i), rr=i+2, ref=`'Taxonomy (14 dimensions)'!$${c}$2:$${c}$86`;
    newer.getRange(`F${rr}`).formulas=[[`=COUNTA(${ref})-COUNTIF(${ref},"${NR}")`]];
    newer.getRange(`G${rr}`).formulas=[[`=COUNTIF(${ref},"${NR}")`]];
  }
  await finish(wb,'Included_Studies_and_Taxonomy.xlsx',[[included.name,'A1:G6'],[taxonomy.name,'A1:F5'],[newer.name,'A1:C6']]);
}

// Keep the professor-style paper-per-column extraction and all original field labels.
{
  const wb=Workbook.create(), s=sheet(wb,'Extraction');
  const fields=input.extraction_fields;
  const extra=[['Dataset names','dataset_names'],['Data collection','collection'],['Train / test split','split'],['Preprocessing','preprocessing'],['External validation','external_validation'],['Data access evidence','access_evidence'],['Agency stage','agency_stage'],['Model adaptation','adaptation'],['Planning and control','planning'],['Memory','memory'],['Tools','tools'],['Collaboration','collaboration'],['Human oversight','human_oversight'],['Safety and privacy','safety_privacy'],['Resource efficiency','efficiency'],['Author limitations','author_limitations'],['Review limitations','review_limitations'],['Reporting discrepancies','reporting_issue']];
  const allFields=[...fields,...extra.map(x=>({label:x[0],guidance:'Retain the source excerpt and locator. Missing reporting does not prove absence.',section:'Current evidence details'}))];
  function value(r,label){
    const old=input.original_metadata[r.paper_id]??{};
    const legacy=key=>old[key]??'Not extracted in the current source record; independent verification pending.';
    const mapped={
      'Paper ID':r.paper_id,'PDF link':'Open PDF','Extracted by':'AI-assisted source reconciliation','Checked by':'Independent check pending','Check status':'Not checked',
      'System / tested setup':cite(r,r.clinical_problem+'. '+r.agent_design+'. '+r.agency_stage),'Paper title':r.published_title,'Publication year':Number(r.year),'DOI':r.doi||NR,'Journal or conference':r.journal,
      'Data access':cite(r,r.access+'\n'+r.access_evidence),'Publication type':legacy('Publication type'),'Article language':legacy('Article language'),
      'Corresponding author':legacy('Corresponding author'),'Institution':legacy('Institution'),'Country':legacy('Country'),'Funding':legacy('Funding'),
      'Study aim':cite(r,r.clinical_problem),'Clinical specialty':legacy('Clinical specialty'),'Patient population':cite(r,r.cohort_summary),
      'Clinical input':cite(r,r.input_modality),'Model or clinical product':cite(r,r.model_configuration),'System structure':cite(r,r.agent_design+'\n'+r.planning+'\n'+r.tools),
      'Study design':cite(r,r.study_design),'Evaluation sample':cite(r,r.cohort_summary),'Comparison condition':cite(r,r.comparator),'Correctness':cite(r,r.findings),
      'Clinical meaning preservation':cite(r,r.categories[9]+'\n'+r.category_notes[9]),'Human-AI error complementarity':cite(r,r.categories[10]+'\n'+r.category_notes[10]),
      'Model-provider diversity':cite(r,r.categories[11]+'\n'+r.category_notes[11]),'Scoring-method dependence':cite(r,r.categories[12]+'\n'+r.category_notes[12]),
      'Evaluator-context dependence':cite(r,r.categories[13]+'\n'+r.category_notes[13]),'Other features or changes':cite(r,r.review_limitations),
      'Shared cases or linked reports':cite(r,['P52','P53'].includes(r.paper_id)?'P52/P53 may share the same 62-patient lung radiotherapy cohort. Cohort linkage remains unresolved.':'Cohort independence has not been adjudicated; no independent-patient count is inferred.'),
      'Extraction status':'Current 85-report extraction; independent verification pending','Questions for the checker':cite(r,r.reporting_issue+'\n'+r.review_limitations),
      'Models tested':cite(r,r.model_configuration),'Reason for model choice':cite(r,'Author-stated: '+r.author_rationale+'\nReview interpretation: '+r.reviewer_inference),'Results per model':cite(r,r.findings)
    };
    const key=extra.find(x=>x[0]===label)?.[1];
    return key?cite(r,r[key]):mapped[label]??legacy(label);
  }
  const rows=allFields.map((f,i)=>[f.section,f.label,'','',f.guidance,...records.map(r=>value(r,f.label))]);
  const widths=[20,34,3,3,65,...records.map(()=>65)];
  grid(s,rows,widths);
  // The first row is the report identity header, matching the existing layout.
  s.getRange('A1:E1').format.fill=BLUE;
  for(let i=0;i<records.length;i++){
    const c=col(i+5);s.getRange(`${c}1`).values=[[records[i].paper_id+' ('+records[i].database+' '+records[i].source_id+')']];
    setLink(s,`${c}2`,pdf(records[i]),'Open PDF');
    s.getRange(`${c}5`).dataValidation={rule:{type:'list',values:['Not checked','In progress','Checked']}};
  }
  header(s,`A1:${col(89)}1`);s.freezePanes.unfreeze();s.freezePanes.freezeRows(1);s.freezePanes.freezeColumns(5);
  for(let r=1;r<=allFields.length;r++)s.getRange(`B${r}:D${r}`).merge();
  const how=sheet(wb,'How to fill');
  const revisedNotes = {
    0:['How to fill this workbook','85 selected reports as of 27 November 2026. Current source-addressed extraction; independent review pending.'],
    7:['More paper columns','The current 85 reports occupy columns F:CL. To extend the extraction, copy the final populated column, update its report ID, PDF link and source evidence, and extend dependent summaries.'],
    8:['Feature rows','Rows 1-39 retain the original extraction fields. Rows 40-57 add current dataset, mechanism, oversight and limitation details.'],
    9:['Coverage rule','The current taxonomy retains all 14 adopted dimensions for every selected report. Frequency is a report count; missing reporting does not establish absence.'],
    25:['Populated extraction','This copy contains the current 85 selected reports. The original 38-report workbook is preserved in the dated backup.'],
    27:['Dimensions D10-D14','Rows 28-32 retain the adopted definitions and current category plus evidence notes, regardless of reporting frequency. Related evidence does not establish a qualifying controlled comparison.'],
    34:['Model choice and results (rows 37-39)','Current model configurations, author-stated selection reasons, review interpretations and within-report findings are synchronized with the 85-report extraction. Unreported rationale is not inferred.']
  };
  const notes=input.how_to_fill.map((row,i)=>revisedNotes[i]??row);
  notes.push(['Current categories','The taxonomy and category matrix use the adopted 14 dimensions. Missing reporting, Not evaluated, Not applicable and explicit No remain distinct.']);
  notes.push(['New metadata','Corresponding author, institution, country, funding and other unmatched legacy fields are retained for selected original reports. Unextracted fields for additions are marked Not extracted; they are not inferred from affiliations.']);
  notes.push(['Selection and study units','85 reports; zero pending selection decisions. Reports are not independent studies or patients. Formal risk-of-bias appraisal and linked-cohort adjudication remain outstanding.']);
  notes.push(['Source trail','Values are synchronized with the current extraction and include file-page locators. Original 38-report workbooks are preserved in the dated backup. Legacy filenames remain stable for existing links.']);
  grid(how,notes,[36,110]);
  await finish(wb,'Study_Feature_Extraction_38.xlsx',[[s.name,'B1:G10'],[how.name,'A1:B8']]);
}

{
  const wb=Workbook.create(), s=sheet(wb,'Category matrix (85)');
  const rows=[['Dimension','Definition','Primary category',...records.map(r=>r.paper_id),'Reports','Share of 85']];
  const formulas=[];
  definitions.forEach((d,i)=>{
    Object.keys(input.counts[d[0]]).forEach(category=>{
      const rr=rows.length+1;
      rows.push([d[0]+' '+d[1],d[2],category,...records.map(r=>r.categories[i]===category?'Yes':r.categories[i]===NR?NR:'No'),null,null]);
      formulas.push({row:rr,count:input.counts[d[0]][category]});
    });
  });
  grid(s,rows,[33,65,48,...records.map(()=>18),14,16]);
  for(const f of formulas){
    s.getRange(`CK${f.row}`).formulas=[[`=COUNTIF(D${f.row}:CJ${f.row},"Yes")`]];
    s.getRange(`CL${f.row}`).formulas=[[`=CK${f.row}/COUNTA($D$1:$CJ$1)`]];
  }
  s.getRange(`CL2:CL${rows.length}`).setNumberFormat('0.0%');
  s.getRange(`D2:CJ${rows.length}`).conditionalFormats.add('containsText',{text:'Yes',format:{fill:PALE,font:{color:BLUE,bold:true}}});
  s.getRange(`D2:CJ${rows.length}`).conditionalFormats.add('containsText',{text:NR,format:{fill:'#FFF1B8'}});
  s.freezePanes.unfreeze();s.freezePanes.freezeRows(1);s.freezePanes.freezeColumns(3);
  const papers=sheet(wb,'Papers');
  grid(papers,[['Report ID','Source ID','Published title','Year','Journal','Data access','DOI','Task group','Independent review','Source pages','PDF link'],
    ...records.map(r=>[r.paper_id,r.source_id,r.published_title,Number(r.year),r.journal,r.access,r.doi||NR,r.group,'Pending',source(r),'Open PDF'])],
    [13,18,72,10,36,38,40,36,23,58,18],{tableName:'MatrixPapers85'});
  records.forEach((r,i)=>setLink(papers,`K${i+2}`,pdf(r),'Open PDF'));
  const start=88;
  papers.getRange(`A${start}:C${start+3}`).values=[['Matrix meaning','Yes = the report is assigned this primary category. No = a different recorded primary category; it does not prove the feature is absent.',''],['Missing reporting','Not Reported is propagated across non-matching rows; its own category row is Yes. Each dimension assigns exactly one primary category per report.',''],['Evidence scope','Any recorded D10-D14 category may describe a mechanism, limitation or example. It is not necessarily a controlled effect. See the full taxonomy definitions and source notes.',''],['Review status','85 selected reports; independent screening/extraction, formal appraisal and cohort linkage remain outstanding.','']];
  papers.getRange(`B${start}:C${start+3}`).merge(true);papers.getRange(`A${start}:C${start+3}`).format={wrapText:true,rowHeight:65,font:{name:'Arial',size:10,color:INK}};
  await finish(wb,'Study_Taxonomy_Matrix_38.xlsx',[[s.name,'A1:G7'],[papers.name,'A1:E6']]);
}

{
  const wb=Workbook.create(),s=sheet(wb,'85 included reports');
  s.getRange('A1:J1').merge();s.getRange('A1').values=[['Selected-report PDF checklist: 85 reports']];s.getRange('A1:J1').format={font:{name:'Arial',size:14,bold:true,color:INK},rowHeight:30};
  s.getRange('A2:J2').merge();s.getRange('A2').values=[['All selected PDFs are available locally. Open the packaged copy, source record or DOI. Independent scientific verification remains pending.']];s.getRange('A2:J2').format={font:{name:'Arial',size:10,color:INK},wrapText:true,rowHeight:34};
  grid(s,[['Report ID','Published title','First author','Year','Journal','Source ID','Source record','DOI','Packaged PDF','I have it? (Yes/No)'],
    ...records.map(r=>[r.paper_id,r.published_title,r.authors.split(';')[0]+(r.authors.includes(';')?' et al.':''),Number(r.year),r.journal,r.source_id,'Source record',r.doi||NR,'Open local PDF','Yes'])],
    [13,72,50,10,36,18,18,42,20,24],{headerRow:4,tableName:'PDFChecklist85'});
  records.forEach((r,i)=>{
    const rr=i+5;setLink(s,`G${rr}`,r.source_url,'Source record');
    if(r.doi)setLink(s,`H${rr}`,'https://doi.org/'+r.doi,r.doi);
    setLink(s,`I${rr}`,pdf(r),'Open local PDF');
  });
  s.getRange('J5:J89').dataValidation={rule:{type:'list',values:['Yes','No']}};
  s.getRange('J5:J89').format.fill='#FFF1B8';
  await finish(wb,'Included_Paper_PDF_Links_38.xlsx',[[s.name,'A1:J8']]);
}
await fs.writeFile(path.join(work,'Preview_Index.json'),JSON.stringify(previews,null,2)+'\n');
await fs.writeFile(path.join(work,'Hyperlinks.json'),JSON.stringify(allLinks,null,2)+'\n');
