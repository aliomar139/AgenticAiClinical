"""One-time layout change requested by the project owner; preserve file bytes."""
from pathlib import Path
import csv
import hashlib
import json
import os
import re
import shutil

root = Path(__file__).resolve().parents[2]
active = root / 'Agentic_AI_Clinical'
snapshot = Path(__file__).resolve().parent
assert (root / '.git').is_dir()

def safe(path):
    path = path.resolve()
    assert path.is_relative_to(root) and path != root
    assert '.git' not in path.relative_to(root).parts
    return path

def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

moves = [
    (active / 'research', root / 'docs/research'),
    (active / 'manuscript', root / 'docs/manuscript'),
    (active / 'tools/reorganize_repository.py', snapshot / 'previous_reorganization.py'),
    (active / 'tools', root / 'tools'),
    (active / 'Review_papers', active / 'Paper/SLRs'),
    (active / 'submission/README.md', root / 'docs/Submission_Baseline.md'),
    (active / 'submission/Full_taxonomy_40.xlsx', active / 'Research_papers/Full_taxonomy_40.xlsx'),
    (active / 'submission/Full_taxonomy_40_Form.xlsx', active / 'Research_papers/Full_taxonomy_40_Form.xlsx'),
]
prefixes = sorted(moves + [(active / 'submission', active / 'Research_papers')],
                  key=lambda pair: len(pair[0].parts), reverse=True)

def relocated(path):
    path = path.resolve()
    for source, dest in prefixes:
        if path == source or path.is_relative_to(source):
            return dest / path.relative_to(source)
    return path

docs = [root / 'README.md', root / 'archive/README.md', *active.rglob('*.md')]
old_docs = {path: path.read_text(encoding='utf-8-sig') for path in docs}
backup_files = [root / '.gitignore', root / 'README.md', *active.rglob('*.md'), *active.glob('tools/*.py'),
                *active.glob('research/*.csv'), *active.glob('research/*.json')]
for source in backup_files:
    dest = snapshot / 'before' / source.relative_to(root)
    safe(dest).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)

manifest = []
for source, dest in moves:
    safe(source); safe(dest)
    assert source.exists() and not dest.exists(), (source, dest)
    files = list(source.rglob('*')) if source.is_dir() else [source]
    files = [path for path in files if path.is_file()]
    before = [(path.relative_to(source) if source.is_dir() else Path('.'), sha(path)) for path in files]
    dest.parent.mkdir(parents=True, exist_ok=True)
    os.rename(source, dest)
    for relative, digest in before:
        current = dest / relative if dest.is_dir() else dest
        assert sha(current) == digest, current
    manifest.append({'old': str(source.relative_to(root)), 'new': str(dest.relative_to(root)),
                     'files_verified_unchanged_at_move': len(before)})

safe(active / 'submission').rmdir()

for old_path, text in old_docs.items():
    new_path = relocated(old_path)
    def replace_link(match):
        target = match.group(1)
        if target.startswith(('https://', 'http://', '#', 'mailto:')):
            return match.group(0)
        local, separator, fragment = target.partition('#')
        new_target = relocated(old_path.parent / local)
        relative = os.path.relpath(new_target, new_path.parent).replace(os.sep, '/')
        return '](' + relative + (separator + fragment if separator else '') + ')'
    text = re.sub(r'\]\(([^)]+)\)', replace_link, text)
    text = text.replace('python Agentic_AI_Clinical/tools/', 'python tools/')
    new_path.write_text(text, encoding='utf-8', newline='\n')

source_file = root / 'docs/research/Source_Files.csv'
with source_file.open(encoding='utf-8-sig', newline='') as stream:
    reader = csv.DictReader(stream)
    fields, records = reader.fieldnames, list(reader)
for record in records:
    record['file'] = str(relocated(root / record['file']).relative_to(root))
with source_file.open('w', encoding='utf-8-sig', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader(); writer.writerows(records)

registry = root / 'docs/research/Selected_Reports_40.csv'
with registry.open(encoding='utf-8-sig', newline='') as stream:
    reader = csv.DictReader(stream)
    fields, records = reader.fieldnames, list(reader)
for record in records:
    record['PDF path'] = '../../Agentic_AI_Clinical/Research_papers/' + record['PDF filename']
with registry.open('w', encoding='utf-8-sig', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader(); writer.writerows(records)

(snapshot / 'Moves.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
print(json.dumps(manifest, indent=2))
