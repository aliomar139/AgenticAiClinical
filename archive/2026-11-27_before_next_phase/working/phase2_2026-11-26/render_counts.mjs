import fs from 'node:fs/promises';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.cwd();
const work=`${root}/working/phase2_2026-11-26`;
for (const [name,file] of [['before',`${work}/backup/01_Search_and_PRISMA/Screening_Records_542.xlsx`],['after',`${root}/01_Search_and_PRISMA/Screening_Records_542.xlsx`]]) {
  console.log('Importing',name);
  try {
    const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(file));
    console.log('Rendering',name);
    const blob=await wb.render({sheetName:'PRISMA counts',range:'A1:B15',scale:1.5,format:'png'});
    await fs.writeFile(`${work}/prisma_counts_${name}.png`,new Uint8Array(await blob.arrayBuffer()));
    console.log('Rendered',name);
  } catch (error) {
    console.error('Render failed:',String(error.message).slice(0,500));
    process.exitCode=1;
  }
}
