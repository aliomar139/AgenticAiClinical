import fs from 'node:fs/promises';
import path from 'node:path';
import { FileBlob, SpreadsheetFile, Workbook } from '@oai/artifact-tool';

const root = process.cwd();
const work = path.join(root, 'working/professor_format_2026-11-27');
const data = JSON.parse(await fs.readFile(path.join(work, 'data.json'), 'utf8'));
const col = n => { let s=''; for(n++;n;n=Math.floor((n-1)/26)) s=String.fromCharCode(65+(n-1)%26)+s; return s; };

if(process.argv.includes('--reference')) {
  const ref = await SpreadsheetFile.importXlsx(await FileBlob.load('C:/Users/user/Desktop/Systematic_ReviewO.xlsx'));
  const png = await ref.render({sheetName:'Sheet1',range:'A7:H10',scale:1.4,format:'png'});
  await fs.writeFile(path.join(work,'reference.png'),new Uint8Array(await png.arrayBuffer()));
  console.log(ref.help('*', {search:'hyperlink',include:'index,examples,notes',maxChars:3500}).ndjson);
  process.exitCode=0;
} else {

const wb = Workbook.create();
const s = wb.worksheets.add('Full taxonomy');
const last = col(data.values[0].length-1);
s.showGridLines = false;
const all = s.getRange(`A1:${last}58`);
all.values = data.values;
all.format = {font:{name:'Arial',size:10,color:'#000000'},wrapText:true,verticalAlignment:'top',fill:'#FFFFFF'};
all.format.borders={preset:'all',style:'thin',color:'#B7B7B7'};
// The five descriptor columns and study columns follow the professor's matrix.
const widths=[16,7,23,22,36];
widths.forEach((width,i)=>s.getRange(`${col(i)}1:${col(i)}58`).format.columnWidth=width);
s.getRange(`F1:${last}58`).format.columnWidth=62;
s.getRange('E1:E58').format={fill:data.palette.E7,font:{name:'Arial',size:10,color:'#000000'},wrapText:true,verticalAlignment:'center'};
s.getRange('E1').values=[['Preserve existing IDs. Source: '+data.source+'.']];

const groups=[
  [1,10,'Study metadata',data.palette.A7,data.palette.B7,'#000000'],
  [11,16,'Clinical context',data.palette.A22,data.palette.B22,'#FFFFFF'],
  [17,22,'System and use',data.palette.A64,data.palette.B64,'#000000'],
  [23,28,'Evaluation and safety',data.palette.A78,data.palette.B78,'#FFFFFF'],
  [29,38,'Evaluation robustness',data.palette.A78,data.palette.B78,'#FFFFFF'],
  [39,45,'Datasets',data.palette.A22,data.palette.B22,'#FFFFFF'],
  [46,54,'Models and mechanisms',data.palette.A64,data.palette.B64,'#000000'],
  [55,58,'Benchmarking',data.palette.A7,data.palette.B7,'#000000'],
];
for(const [start,end,title,strong,pale,ink] of groups) {
  s.getRange(`A${start}:D${end}`).format={fill:pale,font:{name:'Arial',size:10,bold:true,color:'#000000'},wrapText:true,verticalAlignment:'center',horizontalAlignment:'center'};
  if(start===23 || start===29) s.getRange(`B${start}:D${end}`).format.font.color='#FFFFFF';
  s.getRange(`A${start}:A${end}`).merge();
  s.getRange(`A${start}`).values=[[title]];
  s.getRange(`A${start}:A${end}`).format={fill:strong,font:{name:'Arial',size:10,bold:true,color:ink},verticalAlignment:'center',horizontalAlignment:'center',wrapText:true};
  s.getRange(`A${start}:${last}${start}`).format.borders={top:{style:'medium',color:'#777777'}};
}
// Merge only repeated or empty descriptors; preserve every extracted data cell.
for(let r=1;r<=10;r++) {
  const label=data.values[r-1][3];
  s.getRange(`B${r}:D${r}`).clear({applyTo:'contents'});
  s.getRange(`B${r}:D${r}`).merge();s.getRange(`B${r}`).values=[[label]];
}
for(let r=11;r<=38;r+=2) {
  const dimension=data.values[r-1][1], label=data.values[r-1][2];
  s.getRange(`B${r}:B${r+1}`).clear({applyTo:'contents'});
  s.getRange(`B${r}:B${r+1}`).merge();s.getRange(`B${r}`).values=[[dimension]];
  s.getRange(`C${r}:C${r+1}`).merge();s.getRange(`C${r}`).values=[[label]];
}
for(let r=39;r<=58;r++) {
  const label=data.values[r-1][3];
  s.getRange(`B${r}:D${r}`).clear({applyTo:'contents'});
  s.getRange(`B${r}:D${r}`).merge();s.getRange(`B${r}`).values=[[label]];
}
for(let r=1;r<=58;r++) {
  let longest=1;
  for(const v of data.values[r-1].slice(5)) {
    const lines=String(v??'').split('\n').reduce((n,line)=>n+Math.max(1,Math.ceil(line.length/67)),0);
    longest=Math.max(longest,lines);
  }
  const instructionLines=Math.ceil(String(s.getRange(`E${r}`).values[0][0]??'').length/38);
  s.getRange(`A${r}:${last}${r}`).format.rowHeight=Math.min(400,Math.max(36,Math.max(longest,instructionLines)*14+12));
}
s.getRange(`F1:${last}1`).format={fill:'#FFD966',font:{name:'Arial',size:11,bold:true,color:'#000000'},horizontalAlignment:'center',verticalAlignment:'center'};
s.getRange(`F1:${last}1`).format.rowHeight=54;
s.getRange(`F3:${last}3`).values=[data.values[2].slice(5).map(v=>Number(v))];
s.getRange(`F3:${last}3`).setNumberFormat('0');
s.getRange(`F3:${last}3`).format.horizontalAlignment='center';
for(const cell of Object.keys(data.links)) {
  s.getRange(cell).format.font={name:'Arial',size:10,color:'#1155CC',underline:'single'};
}
// Native PDF hyperlinks are attached after export: HYPERLINK calculation is
// unsupported by this runtime, so the source text stays literal and intact.
s.getRange(`F1:${last}1`).format.font.color='#1155CC';
s.freezePanes.freezeRows(1);s.freezePanes.freezeColumns(5);
wb.recalculate();
console.log((await wb.inspect({kind:'table',range:'Full taxonomy!D1:H4',include:'values,formulas',tableMaxRows:4,tableMaxCols:5,maxChars:2000})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:20},maxChars:1500})).ndjson);
for(const [name,range] of [['opening','A1:H4'],['dimensions','A11:H16'],['mechanisms','A49:G51'],['last_reports','CJ55:CL58'],['evaluation','A23:G28']]) {
  const png=await wb.render({sheetName:'Full taxonomy',range,scale:1.2,format:'png'});
  await fs.writeFile(path.join(work,`${name}.png`),new Uint8Array(await png.arrayBuffer()));
}
const output=path.join(root,'Agentic_AI_Clinical/Systematic_Review_Our_Work.xlsx');
await (await SpreadsheetFile.exportXlsx(wb)).save(output);
console.log(JSON.stringify({output,reports:data.values[0].length-5,fields:58}));
}
