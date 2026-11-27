import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.cwd(),work=path.join(root,'working/selection_closure_2026-11-27');
const all=JSON.parse(await fs.readFile(path.join(work,'workbook_patches.json'),'utf8'));
await fs.mkdir(path.join(work,'artifact_edits'),{recursive:true});
for(const [file,sheets] of Object.entries(all)){
 if(process.argv[2]&&path.basename(file)!==process.argv[2])continue;
 const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(work,'backup',file)));
 for(const [name,cells] of Object.entries(sheets))for(const [addr,value] of Object.entries(cells)){
  const s=wb.worksheets.getItem(name);
  if(value&&typeof value==='object')s.getRange(addr).formulas=[[value.formula]];
  else s.getRange(addr).values=[[value]];
 }
 wb.recalculate();
 await (await SpreadsheetFile.exportXlsx(wb)).save(path.join(work,'artifact_edits',path.basename(file)));
 console.log('Authored closure cells:',file);
}
