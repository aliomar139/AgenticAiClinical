// Build the taxonomy decomposition Word document from the output of build_taxonomy_document.py.
// Usage: node tools/build_taxonomy_document.js <figure_dir> <output.docx>   (requires the npm package `docx`)
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, HeadingLevel, PageBreak, Header, Footer, PageNumber, BorderStyle, LevelFormat,
  TableOfContents, TabStopType, VerticalAlign,
} = require('docx');

const [figDir, outFile] = process.argv.slice(2);
if (!figDir || !outFile) { console.error('usage: node build_taxonomy_document.js <figure_dir> <output.docx>'); process.exit(1); }
const data = JSON.parse(fs.readFileSync(path.join(figDir, 'taxonomy_data.json'), 'utf8'));
const fig = Object.fromEntries(data.figures.map(f => [f.key, f]));

// Design tokens (Research Lab palette; Georgia headings, Calibri body)
const C = { navy: '1E3A5F', ink: '0F172A', muted: '475569', border: 'CBD5E1', zebra: 'F1F5F9', head: '1E3A5F' };
const HEAD_FONT = 'Georgia', BODY_FONT = 'Calibri';
const PAGE_W = 11906, MARGIN = 1134, CONTENT = PAGE_W - 2 * MARGIN; // A4, 2 cm margins
const MAX_W_IN = 6.5, MAX_H_IN = 8.2;

const p = (text, opts = {}) => new Paragraph({ children: [new TextRun({ text, ...opts.run })], ...opts.para });
const runs = (parts) => parts.map(x => typeof x === 'string' ? new TextRun(x) : new TextRun(x));
const body = (parts, extra = {}) => new Paragraph({ children: runs([].concat(parts)), spacing: { after: 120 }, ...extra });
const bullet = (parts) => new Paragraph({ children: runs([].concat(parts)), numbering: { reference: 'bullets', level: 0 }, spacing: { after: 60 } });
const h1 = (text, pageBreak = true) => new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: pageBreak, children: [new TextRun(text)] });
const h2 = (text, pageBreak = false) => new Paragraph({ heading: HeadingLevel.HEADING_2, pageBreakBefore: pageBreak, children: [new TextRun(text)] });

let figNo = 0, tabNo = 0;
function figure(key, caption, alt) {
  const f = fig[key];
  let w = Math.min(f.w, MAX_W_IN), h = f.h * w / f.w;
  if (h > MAX_H_IN) { w = w * MAX_H_IN / h; h = MAX_H_IN; }
  figNo += 1;
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 60 },
      children: [new ImageRun({
        type: 'png', data: fs.readFileSync(path.join(figDir, f.file)),
        transformation: { width: Math.round(w * 96), height: Math.round(h * 96) },
        altText: { title: `Figure ${figNo}`, description: alt, name: f.file },
      })],
    }),
    new Paragraph({ style: 'Caption', children: [new TextRun({ text: `Figure ${figNo}. `, bold: true }), new TextRun(caption)] }),
  ];
}

const cellBorder = { style: BorderStyle.SINGLE, size: 4, color: C.border };
const borders = { top: cellBorder, bottom: cellBorder, left: cellBorder, right: cellBorder };
function table(headers, rows, widths, caption, compact = false, newPage = false) {
  const total = widths.reduce((a, b) => a + b, 0);
  const scale = CONTENT / total; const cols = widths.map(w => Math.round(w * scale));
  cols[cols.length - 1] += CONTENT - cols.reduce((a, b) => a + b, 0);
  const cell = (text, i, header, zebra, opts = {}) => new TableCell({
    width: { size: cols[i], type: WidthType.DXA }, borders, verticalAlign: VerticalAlign.CENTER,
    shading: header ? { fill: C.head, type: ShadingType.CLEAR, color: 'auto' } : (zebra ? { fill: C.zebra, type: ShadingType.CLEAR, color: 'auto' } : undefined),
    margins: compact ? { top: 25, bottom: 25, left: 90, right: 90 } : { top: 60, bottom: 60, left: 100, right: 100 },
    children: [new Paragraph({ alignment: opts.align || AlignmentType.LEFT, children: [new TextRun({
      text: String(text), bold: header, color: header ? 'FFFFFF' : (opts.color || C.ink), italics: opts.italics === true, size: opts.size || (compact ? 17 : 19) })] })],
  });
  tabNo += 1;
  const out = [];
  if (caption) out.push(new Paragraph({ style: 'Caption', keepNext: true, pageBreakBefore: newPage, spacing: { before: 160, after: 80 },
    children: [new TextRun({ text: `Table ${tabNo}. `, bold: true }), new TextRun(caption)] }));
  out.push(new Table({
    width: { size: CONTENT, type: WidthType.DXA }, columnWidths: cols,
    rows: [new TableRow({ tableHeader: true, children: headers.map((h, i) => typeof h === 'object' ? cell(h.text, i, true, false, h) : cell(h, i, true, false, {})) }),
      ...rows.map((r, ri) => new TableRow({ cantSplit: true, children: r.map((v, i) => typeof v === 'object' ? cell(v.text, i, false, ri % 2 === 1, v) : cell(v, i, false, ri % 2 === 1, {})) }))],
  }));
  out.push(new Paragraph({ spacing: { after: 120 }, children: [] }));
  return out;
}

// ------------------------------------------------------------------------------------------------ content
// Plain-language text. Definitions and coding notes keep the meaning of the workbook's Definitions sheet.
const PLAIN = {
  D1: ['What clinical problem the system addresses, who is meant to use it, and in which care setting.',
       'Tasks differ in how directly they lead to a clinical action and in how much harm an error can cause.'],
  D2: ['The types of data the system receives, such as text, tables, images or voice, including data prepared for the agents.',
       'When a system takes images or other non-text data, a separate specialist tool often reads them, so the LLM may only see that tool\'s text output.'],
  D3: ['The main output of the system and how users interact with it.',
       'Generated text, actions the system carries out and clinical results that were checked are different kinds of output, so we keep them apart.'],
  D4: ['Which language models the system uses, for which roles, and how it gets its medical knowledge (prompting, retrieval or fine-tuning).',
       'Differences in the model, retrieval, tuning or tools can explain a result that looks like an effect of the agent design.'],
  D5: ['How the agents are organised: who controls the workflow, how specialist agents interact, and how the system plans, remembers and uses tools.',
       'A fixed sequence of steps is coded differently from a system in which the model decides the next step. We also record whether the agents act during development or during clinical use.'],
  D6: ['The closest the system came to real clinical use in this report. This can differ from how the authors plan to deploy it.',
       'Testing on past data, or running the system in the background without showing its output to clinicians, does not show that it changed patient care.'],
  D7: ['How the system was tested: the study design, where the data came from, how cases were chosen, what the system was compared with and how it was validated.',
       'Counts are reports, not separate studies or patients. Source populations, test sets and repeated outputs are kept apart.'],
  D8: ['The kinds of results the study measured.',
       'Accuracy, recall, F1, AUC and expert ratings measure different things, so each metric keeps its own unit and direction.'],
  D9: ['Whether the report measures errors or harm, and what it says about safeguards, human control, privacy and security.',
       'Describing a safeguard does not show that it works, and running a model locally does not on its own make a system secure.'],
  D10: ['Whether the study compares the agent with the same LLM used without the agent parts, through a same-model baseline or an ablation. Only then can a gain be credited to the agent design.',
        'If the agent beats a different or newer model, part of the gain may come from the model itself.'],
  D11: ['Whether the same agent system is tested with two or more LLMs, or whether different LLMs only appear in separate roles or as comparators.',
        'A result from one model may not hold for another. Running the same system on several models shows how much the result depends on the model.'],
  D12: ['Where the LLM of the tested system runs: on local or hospital servers, through a cloud API, or through a web chat interface.',
        'Hosting decides whether patient data leave the hospital and whether other teams can control and repeat the setup. A statement that a model could run locally is not counted as local hosting.'],
  D13: ['Whether the authors say why they chose the LLM and report its settings, such as the temperature, or a dated model version or access period.',
        'Without the reason and the settings, other teams cannot repeat or compare the results. Settings used only to create training data are not counted.'],
};
const SOURCE = (d) => d.source.startsWith('Added') ? 'Added by our team; the reviews do not code it for each study.' : 'Taken from the 27 background reviews.';

const dims = data.dimensions;
const D = Object.fromEntries(dims.map(d => [d.code, d]));
const content = [];
const center = (t) => ({ text: String(t), align: AlignmentType.CENTER });
const catText = (d) => d.categories.map(c => `${c.label} (${c.n})`).join('; ');
const numbered = (parts) => new Paragraph({ children: runs([].concat(parts)), numbering: { reference: 'numbers', level: 0 }, spacing: { after: 60 } });

// Cover
content.push(
  new Paragraph({ spacing: { before: 1800, after: 120 }, children: [new TextRun({ text: 'Taxonomy of clinical LLM agents', font: HEAD_FONT, size: 52, bold: true, color: C.navy })] }),
  new Paragraph({ spacing: { after: 360 }, children: [new TextRun({ text: 'Charts and tables for the 40 selected reports across 13 dimensions', font: HEAD_FONT, size: 30, color: C.muted })] }),
  new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.navy, space: 6 } }, spacing: { after: 240 }, children: [] }),
  body([{ text: 'Project: ', bold: true }, 'Agentic AI in clinical care (systematic literature review)']),
  body([{ text: 'Data: ', bold: true }, 'Full_taxonomy.xlsx, Full_taxonomy_Form.xlsx and Report_Country_Date.csv (40 reports, dimensions D1 to D13)']),
  body([{ text: 'Date: ', bold: true }, '28 November 2026']),
  body([{ text: 'Status: ', bold: true }, 'Coded by one reviewer from the published PDFs. A second, independent check is still to be done.']),
);

content.push(h1('Contents'), new TableOfContents('Contents', { hyperlink: true, headingStyleRange: '1-2' }));

// About
content.push(
  h1('About this document'),
  body('This document shows the 40 selected reports in charts and tables. It has four parts:'),
  numbered('The taxonomy: its 13 dimensions and how complete each one is.'),
  numbered('The reports at a glance: where and when they appeared, and in which clinical specialties.'),
  numbered('One page for each dimension, with a chart and a table of report IDs.'),
  numbered('Views that combine two or three dimensions.'),
  body('Dimensions D1 to D9 come from the 27 background reviews. Our team added D10 to D13, because the reviews do not code them for each study and each one appears in at least 20 of the 40 reports.', { spacing: { before: 120, after: 120 } }),
  h2('How to read the charts'),
  bullet([{ text: 'Each chart type fits its data. ', bold: true }, 'Bars rank categories, donuts show parts of a whole (five categories or fewer) and ordered columns show stages. A map shows countries, a line shows time and a treemap shows groups inside groups.']),
  bullet([{ text: 'Every chart shows its counts. ', bold: true }, 'The table after it lists the report IDs (P numbers) in each category, and Appendix A gives the title, first author, year and country of each report.']),
  bullet([{ text: 'Hatching and an italic label mean Not Reported. ', bold: true }, 'We found no clear statement in the report. It does not mean the system lacks the feature.']),
  bullet([{ text: 'Each report has one main category per dimension, ', bold: true }, 'so the categories of a dimension add up to 40. The counts describe these 40 reports only, not the whole field.']),
);

// Overview
content.push(h1('Taxonomy overview'),
  body('The 13 dimensions fall into four sections. All 40 reports have an entry for D1 to D8, while the reporting dimensions D9 to D13 are filled for 26 to 31 reports.'),
  ...figure('overview', 'The taxonomy: four sections, 13 dimensions and the number of reports with an entry for each (out of 40).',
    'Tree with the taxonomy at the root, its four sections and their 13 dimensions, each with a report count.'),
  h2('Coverage by dimension', true),
  ...figure('coverage', 'Reports with an entry for each dimension. The dashed line marks half of the reports (20).',
    'Lollipop chart: D1 to D8 have 40 of 40 reports, D9 has 30, D10 31, D11 27, D12 26 and D13 27.'),
  ...table(['Code', 'Dimension', 'Section', 'Origin', center('Present')],
    dims.map(d => [d.code, d.name, d.section, d.source.startsWith('Added') ? 'Added' : 'Reviews', center(`${d.present}/40`)]),
    [800, 3300, 2600, 1300, 1000], 'The 13 dimensions. "Present" counts reports with an entry: for D10, a comparison without the agent design; for D11, two or more LLMs.'),
);

// Study landscape
const countryRows = data.countries.map(([c, n]) => [c, center(n), data.index.filter(r => data.country_of[r.id] === c).map(r => r.id).join(', ')]);
const dt = data.dates;
const mon = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'];
content.push(h1('The reports at a glance'),
  h2('Where the research groups are'),
  body(`The 40 reports come from research groups in ${data.countries.length} countries, and most come from China (${data.countries[0][1]}) or the USA (${data.countries[1][1]}). Each report is assigned to the country of its corresponding or senior research group. Report_Country_Date.csv gives the source page for every country.`),
  ...figure('map', 'Country of each report\'s research group. Circle size shows the number of reports.',
    'World map with circles sized by report count: ' + data.countries.map(([c, n]) => `${c} ${n}`).join(', ') + '.'),
  ...table(['Country', center('Reports'), 'Report IDs'], countryRows, [2200, 1100, 5600], 'Reports by country of the research group.'),
  h2('When the reports appeared', true),
  body(`${dt.with_month} reports print a month, from ${mon[dt.first[1] - 1]} ${dt.first[0]} to ${mon[dt.last[1] - 1]} ${dt.last[0]}. We use the publication date when the report prints one (${dt.published} reports) and the acceptance date otherwise (${dt.accepted}). ${words[dt.year_only] ? words[dt.year_only][0].toUpperCase() + words[dt.year_only].slice(1) : dt.year_only} reports print only the year. Most of the reports appeared in 2026.`),
  ...figure('timeline', 'Reports per month, with the running total. The date is the publication date, or the acceptance date when no publication date is printed.',
    `Line and column chart: the running total grows from 1 report in ${mon[dt.first[1] - 1]} ${dt.first[0]} to ${dt.with_month} in ${mon[dt.last[1] - 1]} ${dt.last[0]}, with most reports from April 2026 on.`),
  h2('Clinical specialty', true),
  body('This view places each report in the clinical domain and specialty where the system was tested. It helps you find reports, but it is not one of the 13 coded dimensions. Small boxes show only the report IDs; the table on the next page names every specialty.'),
  ...figure('specialty', 'Clinical domain and specialty of the 40 reports. Box size shows the number of reports.',
    'Treemap of eight clinical domains: ' + data.specialty.map(g => `${g.group} (${g.subs.reduce((a, s) => a + s.papers.length, 0)})`).join(', ') + '.'),
);
const specRows = [];
data.specialty.forEach(g => g.subs.forEach((s, i) => specRows.push([i === 0 ? g.group : '', s.label, center(s.papers.length), s.papers.join(', ')])));
content.push(...table(['Domain', 'Specialty', center('n'), 'Reports'], specRows, [2700, 3000, 600, 2600], 'Clinical domain and specialty of each report.', true, true));

// One page per dimension
const dimPage = (d, first) => [
  h2(`${d.code}  ${d.name}`, !first),
  body([{ text: 'What it records. ', bold: true }, PLAIN[d.code][0]]),
  body([{ text: 'How we coded it. ', bold: true }, PLAIN[d.code][1]]),
  body([{ text: 'Research questions: ', bold: true }, String(d.rqs), '.   ', { text: 'Source: ', bold: true }, SOURCE(d)]),
  ...figure(d.code, `${d.code} ${d.name}: number of reports in each category (n = 40).`, `${d.chart} for ${d.code} ${d.name}: ${catText(d)}.`),
  ...table(['Category', center('Reports'), 'Report IDs'],
    d.categories.map(c => [c.not_reported ? { text: c.label, italics: true, color: C.muted } : c.label, center(c.n), c.papers.join(', ')]),
    [3300, 1000, 4600], `${d.code} ${d.name}: report IDs in each category.`),
];
const mechRows = Object.entries(data.mechanisms).map(([f, n]) => [f, center(`${n}/40`)]);
data.sections.forEach(sec => {
  content.push(h1(sec.name));
  if (sec.name === 'Model and comparison reporting') {
    content.push(body('This chart puts the five reporting dimensions side by side. Each bar adds up to 40 reports, and the legend under each bar names its categories.'),
      ...figure('reporting', 'Categories of D9 to D13 for the 40 reports. Hatched parts are Not Reported.',
        'Stacked bar chart, one bar for each of D9 to D13: ' + ['D9', 'D10', 'D11', 'D12', 'D13'].map(c => `${c}: ${catText(D[c])}`).join(' | ') + '.'));
  }
  sec.dims.forEach((code, k) => {
    const first = k === 0 && sec.name !== 'Model and comparison reporting';
    content.push(...dimPage(D[code], first));
    if (code === 'D12') {
      const hr = data.host_rows.map(([lab, cats]) => [lab, cats.map(([c, n]) => `${c} ${n}`).join('; ')]);
      content.push(h2('Model hosting by country', true),
        body('This chart splits D12 by the country of the research group. Turkey, Israel, Tunisia and Canada form "Other countries", because each has only one or two reports.'),
        ...figure('hosting_country', 'D12 model hosting by country of the research group. Hatched parts are Not Reported.',
          'Stacked bar chart of hosting by country: ' + hr.map(r => `${r[0]}: ${r[1]}`).join(' | ') + '.'),
        ...table(['Country', 'Hosting categories'], hr, [2400, 6500], 'D12 model hosting by country.'));
    }
  });
  if (sec.name === 'System and use') {
    content.push(h2('Agent mechanisms reported', true),
      body('This map shows which agent mechanisms each report describes, based on the Yes/No form. Each column is a report and each row is a mechanism; a filled square means the report describes that mechanism.'),
      ...figure('mechanisms', 'Agent mechanisms described in each report (filled square: described; empty square: not described).',
        'Evidence map of 40 reports and 7 mechanisms: ' + mechRows.map(r => `${r[0]} ${r[1].text}`).join(', ') + '.'),
      ...table(['Mechanism', center('Reports')], mechRows, [6000, 2900], 'Number of reports that describe each mechanism.'));
  }
});

// Cross-dimension views
const hm = data.heatmap;
const crossRows = (cross) => {
  const rows = [];
  cross.forEach(c => c.children.forEach((s, i) => rows.push([i === 0 ? c.label : '', s.label, center(s.papers.length), s.papers.join(', ')])));
  return rows;
};
const flowRows = data.sankey.flat().map(([a, b, n]) => [a, b, center(n)]);
content.push(h1('Cross-dimension views'),
  body('These three views combine dimensions. Each report appears once in each view.'),
  h2('Clinical purpose (D1) by agent design (D5)'),
  body('Each cell shows how many reports have that clinical purpose and that agent design. A dot means none.'),
  ...figure('D1_D5', 'D1 clinical purpose by D5 agent design (number of reports in each cell).',
    'Heatmap of ' + hm.rows.length + ' clinical purposes by ' + hm.cols.length + ' agent designs. The largest cells are treatment recommendation with role-staged teams (4) and diagnostic reasoning with single tool-using agents (4).'),
  h2('From model to agent design to clinical use (D4, D5, D6)', true),
  body('The diagram follows each report from its model and knowledge type (D4) to its agent design (D5) and then to its stage of clinical use (D6). The width of each band shows the number of reports.'),
  ...figure('sankey', 'The 40 reports from D4 model and knowledge to D5 agent design and D6 clinical use.',
    'Sankey diagram from three D4 categories through six D5 designs to four D6 stages of clinical use.'),
  ...table(['From', 'To', center('Reports')], flowRows, [4000, 4000, 900], 'Flows in the diagram: D4 to D5, then D5 to D6.', true, true),
  h2('Attribution of agentic gain (D10) by backbone use (D11)', true),
  body('This view supports RQ3. It shows which reports compare the agent with the same model, and which of those also test the system on several LLMs.'),
  ...figure('D10_D11', 'D10 attribution of agentic gain, split by D11 backbone model comparison.',
    'Two-level tree: each D10 category splits into D11 categories, with report IDs.'),
  ...table(['D10 category', 'D11 category', center('n'), 'Reports'], crossRows(data.cross.D10_D11), [2600, 2800, 600, 2900], 'D10 by D11.'),
);

// Appendix
content.push(h1('Appendix A. Report index'),
  body('Report IDs follow the project registry. Full references and PDF links are in the Registry sheet of Full_taxonomy.xlsx, and Report_Country_Date.csv gives the countries and dates with their source pages.'),
  ...table(['ID', 'First author, year', 'Title', 'Task group', 'Country'],
    data.index.map(r => [r.id, `${r.first_author}${r.authors_n > 1 ? ' et al.' : ''}, ${r.year}`, { text: r.title, size: 16 }, { text: r.task, size: 16 }, { text: data.country_of[r.id], size: 16 }]),
    [620, 1600, 4500, 1500, 900], 'The 40 selected reports.'),
);

// ------------------------------------------------------------------------------------------------ document
const doc = new Document({
  creator: 'Agentic AI clinical review team',
  title: 'Taxonomy of clinical LLM agents: decomposition of 40 reports',
  description: 'Charts, maps and tables of the 13-dimension taxonomy for the 40 selected reports',
  features: { updateFields: true },
  styles: {
    default: { document: { run: { font: BODY_FONT, size: 22, color: C.ink }, paragraph: { spacing: { line: 276 } } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: HEAD_FONT, size: 34, bold: true, color: C.navy }, paragraph: { spacing: { before: 0, after: 200 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: HEAD_FONT, size: 27, bold: true, color: C.navy }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: 'Caption', name: 'Caption', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: BODY_FONT, size: 19, italics: false, color: C.muted }, paragraph: { spacing: { before: 40, after: 200 } } },
    ],
  },
  numbering: { config: [{ reference: 'numbers', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] }, { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: 16838 }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } }, titlePage: true },
    headers: { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: 'Taxonomy of clinical LLM agents · 40 reports', size: 16, color: C.muted })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: C.muted })] })] }) },
    children: content,
  }],
});
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(outFile, buf); console.log('wrote', outFile, '| figures', figNo, '| tables', tabNo); });
