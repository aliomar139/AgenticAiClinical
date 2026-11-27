import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.cwd(),work=path.join(root,'working/phase3_2026-11-26');
const file=process.argv[2];
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(root,'Agentic_AI_Clinical',file)));
const manifest=JSON.parse(await fs.readFile(path.join(work,file.startsWith('Full')?'full_manifest.json':'workbook_manifest.json'),'utf8'));
const names=manifest.find(v=>v.file===file).sheets;
await fs.mkdir(path.join(work,'previews'),{recursive:true});
for(const name of names){
  let range='A1:H25';
  if(file.startsWith('Full'))range=({'Overview':'A1:M32','Full taxonomy':'A1:H5','Registry':'A2:F7','Datasets':'A2:H7','Models':'A2:H7','Benchmarking':'A2:I7','Group comparisons':'A2:F7','Within-paper charts':'A1:N20','Definitions':'A2:F7','Extraction method':'A2:B9'})[name];
  else if(name==='Summary')range='A1:M32';
  const p=await wb.render({sheetName:name,range,scale:1,format:'png'});
  await fs.writeFile(path.join(work,'previews',file.replace('.xlsx','')+'_'+name.replace(/[^a-zA-Z0-9]/g,'_')+'.png'),new Uint8Array(await p.arrayBuffer()));
  console.log('Rendered',name);
}
if(file.startsWith('Full'))for(const range of ['A21:N36','A37:N52','A53:N66']){
  const p=await wb.render({sheetName:'Within-paper charts',range,scale:1,format:'png'});
  await fs.writeFile(path.join(work,'previews','Full_Within_'+range.replace(':','-')+'.png'),new Uint8Array(await p.arrayBuffer()));
}
