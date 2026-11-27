import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook,SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
const root=process.cwd(),work=path.resolve(process.env.CARBON_WORKDIR??path.join(root,'working/professor_format_2026-11-27'));
const finalFile=path.resolve(process.env.CARBON_FINAL_PATH??path.join(root,'Agentic_AI_Clinical/Systematic_Review_Our_Work.xlsx'));
const data=JSON.parse(await fs.readFile(path.join(work,'carbon_data.json'),'utf8'));
const col=n=>{let s='';for(n++;n;n=Math.floor((n-1)/26))s=String.fromCharCode(65+(n-1)%26)+s;return s;};
if(process.argv.includes('--render')){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(finalFile));
 for(const name of ['Sheet1','Sheet2']){
   for(const [suffix,range]of [['opening','A1:H3'],['coding','A16:H22'],['text',`A${data.last_field-3}:H${data.last_field}`]]){
     const p=await w.render({sheetName:name,range,scale:1.5,format:'png'});
     await fs.writeFile(path.join(work,`carbon_${name}_${suffix}.png`),new Uint8Array(await p.arrayBuffer()));
   }
 }
 console.log((await w.inspect({kind:'table',range:'Sheet2!F16:H20',include:'values',tableMaxRows:5,tableMaxCols:3,maxChars:1600})).ndjson);
}else if(process.argv.includes('--reference')){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load('C:/Users/user/Desktop/Systematic_ReviewO.xlsx'));
 const p=await w.render({sheetName:'Sheet2',range:'A23:H26',scale:1.5,format:'png'});
 await fs.writeFile(path.join(work,'reference_sheet2.png'),new Uint8Array(await p.arrayBuffer()));
}else{
 const w=Workbook.create();
 for(const spec of data.sheets){
   const s=w.worksheets.add(spec.name),last=col(spec.end-spec.start+4);
   const values=data.rows.map((r,i)=>[null,null,i<6&&i>2?r.label:null,i<3?r.label:null,r.instruction,...r.values.slice(spec.start,spec.end)]);
   for(let i=6;i<data.last_field;i++)values[i][2]=data.rows[i].label;
   values[data.concluded-1][0]='Concluded?';
   values[data.validation-1][4]='Column validation';
   s.getRange(`A1:${last}${data.validation}`).values=values;
   s.getRange('A2').values=[[data.instruction]];
   for(const g of data.groups)s.getRange(`A${g.start}`).values=[[g.label]];
   for(const d of data.dimensions)s.getRange(`B${d.start}`).values=[[d.label]];
   for(let ci=5;ci<spec.end-spec.start+5;ci++){
     const c=col(ci);
     const clauses=data.binary_ranges.map(([a,b])=>`COUNTIF(${c}${a}:${c}${b},"Yes")+COUNTIF(${c}${a}:${c}${b},"No")+COUNTIF(${c}${a}:${c}${b},"Unsure")=${b-a+1}`);
     s.getRange(`${c}${data.validation}`).formulas=[[`=AND(COUNTA(${c}1:${c}${data.last_field})=${data.last_field},${clauses.join(',')})`]];
   }
   const rr=data.validation+2;
   s.getRange(`B${rr}:B${rr+8}`).values=[['Yes'],[null],['No'],[null],['Total'],[null],['Execution'],[null],['Concluded with errors']];
   s.getRange(`B${rr+1}`).formulas=[[`=COUNTIF(F${data.concluded}:${last}${data.concluded},"Yes")`]];
   s.getRange(`B${rr+3}`).formulas=[[`=COUNTIF(F${data.concluded}:${last}${data.concluded},"No")`]];
   s.getRange(`B${rr+5}`).formulas=[[`=COUNTA(F1:${last}1)`]];
   s.getRange(`B${rr+7}`).formulas=[[`=B${rr+1}/B${rr+5}`]];s.getRange(`B${rr+7}`).setNumberFormat('0.0%');
   s.getRange(`B${rr+9}`).formulas=[[`=COUNTIF(F${data.validation}:${last}${data.validation},FALSE)`]];
 }
 w.recalculate();
 console.log((await w.inspect({kind:'table',range:`Sheet1!E${data.concluded}:H${data.validation}`,include:'values,formulas',tableMaxRows:2,tableMaxCols:4,maxChars:1000})).ndjson);
 console.log((await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:10},maxChars:1000})).ndjson);
 await(await SpreadsheetFile.exportXlsx(w)).save(path.join(work,'carbon_values.xlsx'));
}
