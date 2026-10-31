"""Render every final page and check text bounds and line intersections."""
from pathlib import Path
import hashlib,json,os
import pymupdf as fitz
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'outputs/current_visuals_and_prisma'
PDF=OUT/'Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf'
TEMP=Path(os.environ.get('TEMP','tmp'))/'slr_pdf_clean_qa'
TEMP.mkdir(parents=True,exist_ok=True)
d=fitz.open(PDF);bad=[];overlaps=[]
for i,page in enumerate(d):
    lines=[]
    for block in page.get_text('dict')['blocks']:
        if block['type']!=0:continue
        for line in block['lines']:
            text=''.join(s['text'] for s in line['spans']);x0,y0,x1,y1=line['bbox']
            if x0<42 or y0<25 or x1>page.rect.width-42 or y1>page.rect.height-15:bad.append((i+1,text))
            lines.append((x0,y0,x1,y1,text))
    for j,a in enumerate(lines):
        for b in lines[j+1:]:
            dx=min(a[2],b[2])-max(a[0],b[0]);dy=min(a[3],b[3])-max(a[1],b[1])
            if dx>1 and dy>1:overlaps.append((i+1,a[4],b[4]))
    page.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(str(TEMP/f'final_page_{i+1:02}.png'))
assert not bad,bad
assert not overlaps,overlaps
for start in range(0,len(d),4):
    canvas=Image.new('RGB',(1700,1250),'#E6E9EC');draw=ImageDraw.Draw(canvas)
    for j,i in enumerate(range(start,min(start+4,len(d)))):
        im=Image.open(TEMP/f'final_page_{i+1:02}.png');im.thumbnail((830,590));x=(j%2)*850;y=(j//2)*625;canvas.paste(im,(x,y+25));draw.text((x+8,y+5),f'Page {i+1}',fill='black')
    canvas.save(TEMP/f'final_contact_{start//4+1:02}.png')
p=OUT/'checks/PDF_Rebuild_Validation.json';record=json.loads(p.read_text(encoding='utf8'))
assert record['pdf_sha256']==hashlib.sha256(PDF.read_bytes()).hexdigest()
record['render_validation']={'pages_rendered':len(d),'engine':'PyMuPDF','dpi':108,'out_of_bounds_text':len(bad),'overlapping_text_lines':len(overlaps),'embedded_raster_images':sum(len(p.get_images()) for p in d)}
p.write_text(json.dumps(record,indent=2),encoding='utf8')
print(json.dumps(record['render_validation'],indent=2))
