"""Publication-style taxonomy trees and within-paper comparison figures."""
import json,textwrap
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from inspect_evidence import ROOT,WORK
D=json.loads((WORK/'analysis.json').read_text(encoding='utf-8'))
R=D['records']; N=len(R)
font=Path('C:/Windows/Fonts/arial.ttf')
if font.exists(): pdfmetrics.registerFont(TTFont('Arial',str(font)))
else: raise RuntimeError('Arial font unavailable')
trees=ROOT/'03_Taxonomy/Phase3_Taxonomy_Trees.pdf'
charts=ROOT/'05_Charts/Phase3_85_Reports';charts.mkdir(parents=True,exist_ok=True)
W,H=landscape(A4)
BLUE='#294E70';INK='#243247';MUTED='#607286';LIGHT='#EAF0F6'
def para(c,s,x,y,width,size=10,leading=14,color=INK):
    c.setFillColor(color);c.setFont('Arial',size)
    lines=[]
    for p in str(s).split('\n'):
        line=''
        for word in p.split():
            if pdfmetrics.stringWidth((line+' '+word).strip(),'Arial',size)>width and line:
                lines.append(line);line=word
            else:line=(line+' '+word).strip()
        lines.append(line)
    for line in lines:c.drawString(x,y,line);y-=leading
    return y
def footer(c,p):
    para(c,f'Phase 3 | 85 provisional reports | 26 November 2026 | {p}',30,20,W-60,8,10,MUTED)
def box(c,x,y,w,h,fill=LIGHT):
    c.setFillColor(fill);c.setStrokeColorRGB(.75,.80,.85);c.roundRect(x,y,w,h,5,fill=1,stroke=1)
c=canvas.Canvas(str(trees),pagesize=(W,H))
c.setTitle('Clinical agentic AI taxonomy: Phase 3 provisional 85-report corpus')
para(c,'Agentic AI in clinical applications',30,H-36,W-60,19,23)
para(c,'General taxonomy tree',30,H-65,W-60,12,15)
box(c,30,260,175,72,BLUE);para(c,'Clinical agentic AI\n85 provisional reports',43,305,150,12,17,'#FFFFFF')
branches=[('Clinical context',[0,1,2],450),('System and clinical use',[3,4,5],350),('Evaluation and safety',[6,7,8],250),('Evaluation robustness',[9,10,11,12,13],130)]
for label,idx,y in branches:
    c.setStrokeColorRGB(.45,.55,.65);c.line(205,296,225,296);c.line(225,296,225,y);c.line(225,y,245,y)
    box(c,245,y-22,180,44);para(c,label,257,y+4,156,11,14)
    ys=[y+(len(idx)-1)*10-j*20 for j in range(len(idx))]
    for j,yy in zip(idx,ys):
        c.line(425,y,450,yy)
        para(c,D['definitions'][j][0]+'  '+D['definitions'][j][1],460,yy-3,W-490,10,12)
para(c,'Counts refer to reports. Linked publications may share patients. Individual dimension trees give primary categories and paper mappings. Unestablished reporting is not evidence that a feature is absent.',30,62,W-60,9,12)
footer(c,1);c.showPage()
for i,d in enumerate(D['definitions']):
    para(c,d[0]+'  '+d[1],30,H-36,W-60,17,21)
    para(c,d[2],30,H-62,W-60,10,13)
    para(c,'Primary categories: frequency / 85 reports. '+d[5]+'.',30,H-94,W-60,9,12,MUTED)
    counts=D['counts'][d[0]]; keys=list(counts);top=H-115;bottom=85;step=(top-bottom)/max(1,len(keys))
    box(c,30,H/2-35,165,70,BLUE);para(c,d[0]+'\n85 reports',43,H/2+8,140,12,17,'#FFFFFF')
    for j,k in enumerate(keys):
        yy=top-(j+.5)*step; bh=min(step-3,80)
        c.setStrokeColorRGB(.55,.64,.72);c.line(195,H/2,218,H/2);c.line(218,H/2,218,yy);c.line(218,yy,240,yy)
        box(c,240,yy-bh/2,235,bh)
        para(c,k,250,yy+bh/2-10,215,9,11)
        para(c,f"n = {counts[k]} ({100*counts[k]/85:.1f}%)",250,yy-bh/2+6,215,9,11,MUTED)
        ids=', '.join(r['paper_id'] for r in R if r['categories'][i]==k)
        para(c,ids,490,yy+min(bh/2-7,26),W-520,8,10)
    para(c,'Scientific importance: '+d[4],30,68,W-60,9,12)
    footer(c,i+2);c.showPage()
c.save()

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','svg.fonttype':'none'})
panels=[
 ('P6','Expert concordance',['Simple RAG','Iterative RAG','Full context','Skill RAG','Skill-guided agent'],[71.5,75.7,75.8,79.0,80.1],
  'Concordance (%)', '469 adjudicated question pairs; same primary backbone. Overall agent versus skill-RAG difference was not significant. PDF pp. 1-2.'),
 ('P13','Clinical report accuracy',['One stage','Two stages','Three stages'],[.7154,.7123,.7038],
  'CheXpert-F1', '321 IU X-Ray test samples. Table 2 reports lower F1 with three stages; adjacent prose gives an inconsistent superiority claim. PDF p. 7.'),
 ('P11','Internal validation discrimination',['Random forest','GPT-5 MDT + context'],[.7857,.8419],
  'AUC', '230 internal-validation patients. Difference versus random forest was not significant (p=.18). MDT-only additions were not significant. PDF p. 1.')
]
with PdfPages(charts/'Within_Paper_Comparisons.pdf') as pdf:
    for pid,name,labels,vals,ylabel,note in panels:
        fig,ax=plt.subplots(figsize=(10,6.2));fig.subplots_adjust(left=.11,right=.97,bottom=.25,top=.86)
        ax.bar(range(len(vals)),vals,color=[BLUE]*(len(vals)-1)+['#AA715C'],width=.6)
        ax.set_xticks(range(len(vals)),['\n'.join(textwrap.wrap(v,17)) for v in labels]);ax.set_ylabel(ylabel)
        ax.set_ylim(0,100 if '%' in ylabel else 1);ax.set_title(pid+'  '+name,loc='left',pad=18)
        for j,v in enumerate(vals):ax.text(j,v+(.015 if max(vals)<1 else 1.5),f'{v:.4f}' if max(vals)<1 else f'{v:.1f}',ha='center',fontsize=10)
        ax.yaxis.grid(True,color='#DCE2E8',linewidth=.6);ax.set_axisbelow(True)
        fig.text(.11,.07,'\n'.join(textwrap.wrap(note,115)),fontsize=9,color=MUTED)
        fig.savefig(charts/f'{pid}_matched_comparison.png',dpi=160);fig.savefig(charts/f'{pid}_matched_comparison.svg');pdf.savefig(fig);plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,6.2));fig.subplots_adjust(left=.11,right=.97,bottom=.25,top=.86)
    ax.bar([-.18,.82],[88,64],width=.36,label='Base',color=BLUE)
    ax.bar([.18,1.18],[16,4.8],width=.36,label='Task-specific tools',color='#AA715C')
    ax.set_xticks([0,1],['Llama','GPT']);ax.set_ylim(0,100);ax.set_ylabel('Incorrect responses (%)');ax.set_title('P99  Clinical calculation errors',loc='left',pad=18);ax.legend(frameon=False)
    for x,v in zip([-.18,.82,.18,1.18],[88,64,16,4.8]):ax.text(x,v+2,str(v),ha='center',fontsize=10)
    ax.yaxis.grid(True,color='#DCE2E8',linewidth=.6);ax.set_axisbelow(True)
    fig.text(.11,.07,'Fictional clinical-calculation vignettes. Lower is better. Tool augmentation is compared within the reported protocol.\nPDF pp. 1,4-6. No experiments were run within this review.',fontsize=9,color=MUTED)
    fig.savefig(charts/'P99_matched_comparison.png',dpi=160);fig.savefig(charts/'P99_matched_comparison.svg');pdf.savefig(fig);plt.close(fig)
print('Created taxonomy trees (15 pages) and matched comparison charts (4 pages).')
