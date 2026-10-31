"""Check current navigation, output indexes and protected research artifacts."""
from pathlib import Path
from urllib.parse import unquote
import ast,collections,hashlib,json,re

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs/current_visuals_and_prisma'
broken=[];links=0
paths={ROOT/'README.md',ROOT/'papers/README.md'}
for base in ['outputs','docs','research','scripts']:
    paths.update((ROOT/base).rglob('README.md'))
paths.update((OUT/'notes').glob('*.md'))
for p in sorted(paths):
    text=p.read_text(encoding='utf-8-sig')
    text=re.sub(r'```.*?```','',text,flags=re.S)
    for match in re.finditer(r'\]\((<[^>]+>|[^\n)]*)\)',text):
        href=match[1].strip().strip('<>')
        if not href or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:|^#',href):continue
        target=unquote(href.split('#',1)[0]);links+=1
        if not (p.parent/target).exists():broken.append((p.relative_to(ROOT).as_posix(),href))
assert not broken,json.dumps(broken,indent=2)
index=json.loads((OUT/'grouped/manifest.json').read_text(encoding='utf8'))
assert index['mode']=='navigation-only'
for entry in index['entries']:
    p=OUT/entry['source'];assert p.exists()
    assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256'],entry['source']
assert all(p.name in ['README.md','manifest.json'] for p in (OUT/'grouped').rglob('*') if p.is_file())
cohort=json.loads((ROOT/'outputs/feature_extraction/Current_Extraction_Cohort.json').read_text(encoding='utf8'))
assert len(cohort['active'])==130
assert collections.Counter(p['type'] for p in cohort['active'])=={'Primary':100,'Secondary':30}
cleanup=json.loads((ROOT/'research/maintenance/Repository_Cleanup_2026-10-31.json').read_text(encoding='utf8'))
for name,expected in cleanup['protected_sha256'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected,name
second_pass=ROOT/'research/maintenance/Obsolete_File_Cleanup_2026-10-31.json'
if second_pass.exists():
    for name,expected in json.loads(second_pass.read_text(encoding='utf8'))['protected_sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected,name
for base in ['scripts','research/tools']:
    for p in (ROOT/base).rglob('*.py'):ast.parse(p.read_text(encoding='utf-8-sig'),filename=str(p))
print(f'PASS: {links} local navigation links; {len(index["entries"])} indexed files; 130-report cohort; {len(cleanup["protected_sha256"])} protected files; Python syntax.')
