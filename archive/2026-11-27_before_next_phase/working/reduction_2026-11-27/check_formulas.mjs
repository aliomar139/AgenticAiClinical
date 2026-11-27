import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.cwd(),work=path.resolve(process.env.REDUCTION_WORKDIR??path.join(root,'working/reduction_2026-11-27'));
const data=JSON.parse(await fs.readFile(path.join(work,'carbon_data.json'),'utf8'));
const details=JSON.parse(await fs.readFile(path.join(work,'deliverables.json'),'utf8'));
const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(root,'Agentic_AI_Clinical',details.output_names?.compact??'Systematic_Review_Reduced_8.xlsx')));
const results=[];
for(const name of ['Sheet1','Sheet2']){
 const s=w.worksheets.getItem(name),cell=s.getRange('F'+data.binary_ranges[0][0]),check=s.getRange('F'+data.validation);
 const original=cell.values[0][0];w.recalculate();const before=check.values[0][0];
 cell.values=[['Invalid code']];w.recalculate();const invalid=check.values[0][0];
 cell.values=[[original]];w.recalculate();const restored=check.values[0][0];
 if(before!==true||invalid!==false||restored!==true)throw Error(JSON.stringify({name,before,invalid,restored}));
 results.push({sheet:name,valid_before:before,invalid_code_detected:!invalid,valid_after_restore:restored});
}
await fs.writeFile(path.join(work,'formula_validation.json'),JSON.stringify(results,null,2));
console.log(JSON.stringify(results));
