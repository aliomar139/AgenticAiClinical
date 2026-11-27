import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.cwd(),out=path.join(root,'working/selection_closure_2026-11-27/previews');
await fs.mkdir(out,{recursive:true});
for(const [file,sheet,range,name] of [
 ['01_Search_and_PRISMA/Screening_Records_542.xlsx','PRISMA counts','A1:B15','screening_counts'],
 ['Agentic_AI_Clinical/Full_taxonomy.xlsx','Overview','A1:D7','full_summary'],
 ['Agentic_AI_Clinical/Taxonomy_By_Category.xlsx','Summary','A1:D7','category_summary'],
 ['04_Included_Papers/Included_Studies_and_Taxonomy.xlsx','Taxonomy (14 dimensions)','AC31:AD38','historical_taxonomy_notes'],
 ['04_Included_Papers/Study_Taxonomy_Matrix_38.xlsx','Papers','J31:K38','historical_matrix_notes']
]){
 const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(root,file)));
 const blob=await wb.render({sheetName:sheet,range,scale:1,format:'png'});
 await fs.writeFile(path.join(out,name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log('Rendered',name);
}
