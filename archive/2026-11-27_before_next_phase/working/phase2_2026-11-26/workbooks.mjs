import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';

const root = process.cwd();
const work = path.join(root,'working/phase2_2026-11-26');
const payload = JSON.parse(await fs.readFile(path.join(work,'workbook_patches.json'),'utf8'));
const output = path.join(work,'artifact_edits');
await fs.mkdir(output,{recursive:true});
for (const [file,sheets] of Object.entries(payload.cell_patches)) {
  const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(work,'backup',file)));
  for (const [name,cells] of Object.entries(sheets)) {
    const sheet = workbook.worksheets.getItem(name);
    for (const [address,value] of Object.entries(cells)) {
      if (value && typeof value==='object' && 'formula' in value) {
        sheet.getRange(address).formulas = [[value.formula]];
      } else {
        sheet.getRange(address).values = [[value]];
      }
    }
  }
  workbook.recalculate();
  if (file.startsWith('01_')) {
    console.log((await workbook.inspect({kind:'region',sheetId:'PRISMA counts',range:'A1:C15',maxChars:3000,tableMaxRows:15,tableMaxCols:3})).ndjson);
  }
  const xlsx = await SpreadsheetFile.exportXlsx(workbook);
  await xlsx.save(path.join(output,path.basename(file)));
  console.log('Authored cell updates:',file);
}
