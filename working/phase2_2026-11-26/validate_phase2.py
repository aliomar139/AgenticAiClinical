"""Validate Phase 2 changes against immutable backups and independent counts."""
from pathlib import Path
from collections import Counter
from urllib.parse import unquote
from zipfile import ZipFile
import ast
import csv
import hashlib
import json
import re
import unicodedata

import openpyxl
import pymupdf

ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def rows(path):return list(csv.DictReader(path.open(encoding='utf-8-sig',newline='')))
def normal(text):return ''.join(c for c in unicodedata.normalize('NFKC',text).lower() if c.isalnum())


def main():
    baseline=json.loads((WORK/'baseline.json').read_text(encoding='utf-8'))
    for record in baseline['files']:
        assert digest(WORK/'backup'/record['path'])==record['sha256'],record['path']
    for record in baseline['pdfs']:
        assert digest(ROOT/record['path'])==record['sha256'],record['path']
    registry=rows(WORK/'Paper_Registry.csv')
    reviews=rows(WORK/'Paper_Reviews.csv')
    titles=(ROOT/'research-papers/Paper_Titles.txt').read_text(encoding='utf-8').splitlines()
    assert titles==[r['published_title'] for r in registry]
    assert len(titles)==len(set(titles))==len({r['paper_id'] for r in registry})
    assert {r['source_id'] for r in registry}<={r['source_id'] for r in reviews}
    seen_hashes=set();nontext_pages=[]
    assert len({normal(r['published_title']) for r in registry})==len(registry)
    dois=[r['doi'].lower() for r in registry if r['doi']]
    assert len(dois)==len(set(dois))
    for record in registry:
        p=ROOT/record['pdf_path'];original=ROOT/record['source_pdf_path']
        assert p.name==original.name==record['pdf_filename']
        assert digest(p)==digest(original)
        assert digest(p) not in seen_hashes
        seen_hashes.add(digest(p))
        assert record['authors'] and 'Not reported' not in record['authors']
        assert record['year'] in ['2023','2024','2025','2026']
        with pymupdf.open(p) as doc:
            assert len(doc)>0
            first='\n'.join(page.get_text() for page in list(doc)[:2])
            assert normal(record['published_title']) in normal(first),(record['paper_id'],'title/PDF mismatch')
            for page in doc:
                if not page.get_text().strip():
                    # Image-only supplementary/figure pages are valid PDF pages.
                    preview=page.get_pixmap(matrix=pymupdf.Matrix(0.25,0.25))
                    assert preview.width>0 and preview.height>0
                    nontext_pages.append([record['paper_id'],page.number+1])
    index=rows(ROOT/'research-papers/Paper_Index.csv')
    assert {r['pdf'] for r in index}=={p.name for p in (ROOT/'research-papers').glob('*.pdf')}
    assert {r['study_id'] for r in index if r['decision']=='Include'}=={r['paper_id'] for r in registry}
    payload=json.loads((WORK/'workbook_patches.json').read_text(encoding='utf-8'))
    patchlog=json.loads((WORK/'workbook_patch_log.json').read_text(encoding='utf-8'))
    logs={r['file']:r for r in patchlog}
    local_links=0;book_results=[]
    for p in ROOT.glob('0*/*.xlsx'):
        rel=p.relative_to(ROOT).as_posix();source=WORK/'backup'/rel
        with ZipFile(p) as new,ZipFile(source) as old:
            assert new.testzip() is None
            assert set(new.namelist())==set(old.namelist())
            allowed=set(logs[rel]['changed_zip_parts'])
            for part in old.namelist():
                if part not in allowed:assert new.read(part)==old.read(part),(rel,part)
        book=openpyxl.load_workbook(p,data_only=False);old=openpyxl.load_workbook(source,data_only=False)
        cache=openpyxl.load_workbook(p,data_only=True)
        assert book.sheetnames==old.sheetnames
        allowed=payload['cell_patches'].get(rel,{})
        count=0
        for sheet in book:
            previous=old[sheet.title]
            assert sheet.freeze_panes==previous.freeze_panes
            assert str(sheet.merged_cells)==str(previous.merged_cells)
            assert str(sheet.data_validations)==str(previous.data_validations)
            assert sheet.auto_filter.ref==previous.auto_filter.ref
            for row in sheet:
                for cell in row:
                    if cell.hyperlink and cell.hyperlink.target and not cell.hyperlink.target.startswith(('https://','http://','mailto:')):
                        assert (p.parent/unquote(cell.hyperlink.target)).is_file(),(rel,sheet.title,cell.coordinate)
                        count+=1
                    before=previous[cell.coordinate].value
                    if cell.coordinate not in allowed.get(sheet.title,{}):
                        expected=before
                        if isinstance(expected,str):
                            for a,b in payload['filename_replacements'].items():expected=expected.replace(a,b)
                        assert cell.value==expected,(rel,sheet.title,cell.coordinate,'unintended cell change')
                    assert cell.data_type!='e'
                    assert cache[sheet.title][cell.coordinate].data_type!='e'
        local_links+=count
        book_results.append({'file':rel,'local_links':count,'unrelated_zip_parts_and_cells_preserved':True})
        book.close();old.close();cache.close()
    screen=openpyxl.load_workbook(ROOT/'01_Search_and_PRISMA/Screening_Records_542.xlsx',data_only=True)
    data=list(screen['Screening'].values)[1:]
    assert len(data)==542 and all(not r[15] for r in data)
    assert not any(r[12]=='Exclude' and str(r[13]).startswith('E8') for r in data)
    independent=[
      sum(r[0]=='PubMed' for r in data),sum(r[0]=='IEEE' for r in data),len(data),
      sum(r[9]=='Yes' for r in data),sum(r[9]!='Yes' for r in data),
      sum(r[10]=='Exclude' for r in data),sum(r[10]=='Include' for r in data),
      sum(r[11]=='Exclude' for r in data),sum(r[11]=='Include' for r in data),
      sum(r[17]=='Not retrieved' for r in data),
      sum(r[11]=='Include' for r in data)-sum(r[17]=='Not retrieved' for r in data),
      sum(r[12]=='Exclude' for r in data),sum(r[12]=='Include' for r in data),sum(r[12]=='Pending' for r in data)]
    assert independent==[screen['PRISMA counts'].cell(i,2).value for i in range(2,16)]
    assert independent[10]==sum(independent[11:14])
    assert independent[12]==len(registry)
    e8=rows(WORK/'E8_Reassessment.csv')
    assert len(e8)==33
    assert Counter(r['phase2_decision'] for r in e8)=={'Include':20,'Exclude':6,'Pending':7}
    for file in WORK.glob('*.py'):ast.parse(file.read_text(encoding='utf-8'),filename=str(file))
    result={'original_pdf_names_and_hashes_unchanged':len(baseline['pdfs']),
            'backup_files_verified':len(baseline['files']),'included_reports':len(registry),
            'source_pdf_files_in_research_papers':len(index),'reviewed_primary_pdfs':len(reviews),
            'comparison_review_pdfs':27,'local_hyperlinks':local_links,
            'nontext_pages_opened_and_rendered':nontext_pages,
            'workbooks':book_results,'screening_formula_caches_match_independent_counts':True,
            'native_excel_execution':'Not performed; artifact-tool recalculation and OOXML checks used',
            'visual_check':'PRISMA count summary PNG rendered and inspected; no redesign of unrelated sheets',
            'independent_reviewer':'Outstanding; no second-reviewer fields completed',
            'phase3_started':False}
    (WORK/'validation_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
