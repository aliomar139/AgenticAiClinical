import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.cwd(),work=path.join(root,'working/phase3_2026-11-26');
const file=process.argv[2], name=process.argv[3], range=process.argv[4];
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(root,'Agentic_AI_Clinical',file)));
if(name==='help'){console.log(wb.help('chart',{search:'barDirection|direction|orientation',include:'index,examples,notes',maxChars:1800}).ndjson);process.exit(0);}
if(name==='axishelp'){console.log(wb.help('chart.yAxis',{include:'index,examples,notes',maxChars:6000}).ndjson);process.exit(0);}
const preview=await wb.render({sheetName:name,range,scale:1,format:'png'});
await fs.mkdir(path.join(work,'previews'),{recursive:true});
const target=path.join(work,'previews',file.replace('.xlsx','')+'_'+name.replace(/[^a-zA-Z0-9]/g,'_')+'_'+range.replace(':','-')+'.png');
await fs.writeFile(target,new Uint8Array(await preview.arrayBuffer()));console.log(target);
