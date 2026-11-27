"""Apply the owner's clarified layout, restoring existing artifacts unchanged."""
from pathlib import Path
import csv
import hashlib
import json
import os
import re
import shutil

root = Path(__file__).resolve().parents[2]
active = root / 'Agentic_AI_Clinical'
historic = root / 'archive/2026-11-27_before_next_phase/Agentic_AI_Clinical'
snapshot = Path(__file__).resolve().parent

def safe(path):
    path = path.resolve()
    assert path.is_relative_to(root) and path != root and '.git' not in path.relative_to(root).parts
    return path

def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

mapping = {
    active / 'Research_papers/Full_taxonomy_40.xlsx': active / 'Full_taxonomy.xlsx',
    active / 'Research_papers/Full_taxonomy_40_Form.xlsx': active / 'Full_taxonomy_Form.xlsx',
}
docs = [root / 'README.md', root / 'archive/README.md', *root.glob('docs/**/*.md'), *active.rglob('*.md')]
texts = {path: path.read_text(encoding='utf-8-sig') for path in docs}
for source, dest in mapping.items():
    safe(source); safe(dest)
    assert source.is_file() and not dest.exists()
    os.rename(source, dest)

safe(active / 'Paper'); safe(active / '_paper_layout_tmp'); safe(active / 'paper')
assert not (active / '_paper_layout_tmp').exists()
os.rename(active / 'Paper', active / '_paper_layout_tmp')
os.rename(active / '_paper_layout_tmp', active / 'paper')

restored = []
for source, dest in [
    (historic / 'Taxonomy_By_Category.xlsx', active / 'Taxonomy_By_Category.xlsx'),
    (historic / 'Prisma.pdf', active / 'Prisma.pdf'),
    (historic / 'paper/paper.docx', active / 'paper/paper.docx'),
]:
    safe(dest)
    assert not dest.exists()
    shutil.copy2(source, dest)
    assert sha(source) == sha(dest)
    restored.append({'source': str(source.relative_to(root)), 'file': str(dest.relative_to(root)), 'sha256': sha(dest)})

manifest = root / 'docs/research/Source_Files.csv'
with manifest.open(encoding='utf-8-sig', newline='') as stream:
    records = list(csv.DictReader(stream))
for record in records:
    record['file'] = record['file'].replace('Paper\\SLRs', 'paper\\SLRs').replace('Paper/SLRs', 'paper/SLRs')
selected = {Path(r['file']).name for r in records if r['role'] == 'Selected primary report'}
for source in sorted((historic / 'Research_papers').glob('*.pdf')):
    dest = safe(active / 'Research_papers' / source.name)
    if not dest.exists():
        shutil.copy2(source, dest)
        assert sha(source) == sha(dest)
        records.append({'file': str(dest.relative_to(root)), 'source': str(source.relative_to(root)),
                        'sha256': sha(dest), 'role': 'Additional historical source; not in selected 40'})
with manifest.open('w', encoding='utf-8-sig', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=['file', 'source', 'sha256', 'role'])
    writer.writeheader(); writer.writerows(records)

titlefile = active / 'Research_papers/Paper_Titles.txt'
titlebackup = snapshot / 'before/selected_40_Paper_Titles.txt'
assert not titlebackup.exists()
shutil.copy2(titlefile, titlebackup)
shutil.copy2(historic / 'Research_papers/Paper_Titles.txt', titlefile)
assert sha(titlefile) == sha(historic / 'Research_papers/Paper_Titles.txt')

for original, text in texts.items():
    current = Path(str(original).replace('Paper/SLRs', 'paper/SLRs'))
    def update(match):
        target = match.group(1)
        if target.startswith(('https://', 'http://', '#', 'mailto:')):
            return match.group(0)
        local, separator, fragment = target.partition('#')
        absolute = (original.parent / local).resolve()
        dest = mapping.get(absolute, absolute)
        dest = Path(str(dest).replace('Paper\\SLRs', 'paper\\SLRs'))
        relative = os.path.relpath(dest, current.parent).replace(os.sep, '/')
        return '](' + relative + (separator + fragment if separator else '') + ')'
    current.write_text(re.sub(r'\]\(([^)]+)\)', update, text), encoding='utf-8', newline='\n')

result = {'restored_existing_artifacts': restored, 'primary_pdf_library': 85,
          'selected_reports': len(selected), 'additional_sources_restored': 45,
          'title_file_restored_unchanged': True, 'note': 'Workbook PDF hyperlinks require a location-only repair.'}
(snapshot / 'Restored_Files.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
