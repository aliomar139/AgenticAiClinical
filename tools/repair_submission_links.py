"""Relocate PDF hyperlinks without re-saving worksheet data or formatting.

The workbook API lacks native hyperlink relationship editing. Change only the
relationship targets in the XLSX ZIP; verify every other entry byte for byte.
"""
from pathlib import Path
from zipfile import ZipFile
import hashlib
import json
import shutil
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
active = root / 'Agentic_AI_Clinical'
backup = root / 'archive/2026-11-27_before_next_phase/submission'
backup.mkdir(parents=True, exist_ok=True)
old = b'Target="../Agentic_AI_Clinical/Research_papers/'
new = b'Target="Research_papers/'
records = []
for filename, original_filename, expected_links in [('Full_taxonomy.xlsx', 'Full_taxonomy_40.xlsx', 80), ('Full_taxonomy_Form.xlsx', 'Full_taxonomy_40_Form.xlsx', 40)]:
    path = active / filename
    original = backup / original_filename
    if not original.exists():
        shutil.copy2(path, original)
    changed, replacements = [], 0
    temporary = path.with_suffix('.tmp')
    with ZipFile(original) as source, ZipFile(temporary, 'w') as dest:
        for entry in source.infolist():
            data = source.read(entry.filename)
            if entry.filename.endswith('.rels') and old in data:
                replacements += data.count(old)
                data = data.replace(old, new)
                ET.fromstring(data)
                changed.append(entry.filename)
            dest.writestr(entry, data)
        dest.comment = source.comment
    assert replacements == expected_links, (filename, replacements)
    with ZipFile(original) as before, ZipFile(temporary) as after:
        assert before.namelist() == after.namelist()
        assert after.testzip() is None
        for name in before.namelist():
            expected = before.read(name).replace(old, new) if name in changed else before.read(name)
            assert after.read(name) == expected, (filename, name)
    temporary.replace(path)
    records.append({'file': filename, 'original_file': original_filename, 'hyperlinks_relocated': replacements,
                    'changed_package_entries': changed,
                    'all_other_package_entries_identical': True,
                    'original_sha256': hashlib.sha256(original.read_bytes()).hexdigest(),
                    'relocated_sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
(root / 'docs/research/Workbook_Link_Repair.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
print(json.dumps(records, indent=2))
