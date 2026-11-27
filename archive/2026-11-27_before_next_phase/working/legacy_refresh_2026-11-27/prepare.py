"""Back up four legacy views and prepare current, source-addressed data."""
import hashlib
import json
from pathlib import Path
import re
import shutil

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
FILES = ['Included_Studies_and_Taxonomy.xlsx', 'Study_Feature_Extraction_38.xlsx',
         'Study_Taxonomy_Matrix_38.xlsx', 'Included_Paper_PDF_Links_38.xlsx']


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == '__main__':
    manifest = []
    for name in FILES:
        relative = '04_Included_Papers/' + name
        source, backup = ROOT / relative, WORK / 'backup' / relative
        backup.parent.mkdir(parents=True, exist_ok=True)
        if not backup.exists():
            shutil.copy2(source, backup)
        manifest.append({'path': relative, 'backup': backup.relative_to(ROOT).as_posix(),
                         'original_sha256': digest(backup)})
    wb = openpyxl.load_workbook(WORK/'backup/04_Included_Papers/Study_Feature_Extraction_38.xlsx', data_only=True)
    sheet = wb['Extraction']
    normalize = lambda value: str(value).replace('\u2013', '-').replace('\u2014', '-')
    fields = []
    section = 'Paper and review details'
    for i in range(1, 40):
        section = sheet.cell(i, 1).value or section
        fields.append({'label': normalize(sheet.cell(i, 2).value),
                       'guidance': sheet.cell(i, 5).value, 'section': section})
    old = {}
    for column in range(6, 44):
        pid = re.match(r'P\d+', str(sheet.cell(1, column).value))[0]
        old[pid] = {normalize(sheet.cell(i, 2).value): sheet.cell(i, column).value for i in range(1, 40)}
    data = json.loads((ROOT/'working/phase3_2026-11-26/analysis.json').read_text(encoding='utf-8'))
    data.update({'extraction_fields': fields, 'original_metadata': old,
                 'how_to_fill': list(wb['How to fill'].values)})
    wb.close()
    (WORK/'inputs.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')
    (WORK/'refresh_manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8', newline='\n')
    protected = {p.relative_to(ROOT).as_posix(): digest(p)
                 for folder in ['Agentic_AI_Clinical', 'research-papers', 'review-papers']
                 for p in (ROOT/folder).rglob('*') if p.is_file()}
    (WORK/'protected_files.json').write_text(json.dumps(protected, indent=2), encoding='utf-8', newline='\n')
    print('Backed up four legacy workbooks; prepared 85 current reports and preserved original metadata.')
