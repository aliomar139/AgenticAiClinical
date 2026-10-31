"""Uniform A4 report with vector charts, wrapped tables and validated inputs."""
from pathlib import Path
from collections import Counter
from html import escape
import hashlib,json,math,re
import openpyxl
from reportlab.lib import colors
from reportlab.lib.colors import HexColor,Color
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,Flowable,KeepTogether
from research.tools.prisma import generate_current_visuals_and_prisma as source

ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'outputs/current_visuals_and_prisma'
W,H=landscape(A4);WIDTH=W-88
NAVY='#244C70';AMBER='#AD6509';INK='#253745';GREY='#566676';RULE='#CFD8DF'
PALETTE={'Yes':'#3778B3','No':'#B85151','NR':'#CAD3DC','Unclear':'#E5AB48','N/A':'#EEF1F4'}
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold','C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial',boldItalic='Arial-Bold')
def clean(x):return str(x or '').translate(str.maketrans({'\u2013':'-','\u2014':'-','\u2011':'-','\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"','\ufffd':'-','\u00a0':' '}))
def para(text,size=10,bold=False,color=INK):
    return Paragraph(escape(clean(text)).replace('\n','<br/>'),ParagraphStyle('p',fontName='Arial-Bold' if bold else 'Arial',fontSize=size,leading=size*1.3,textColor=HexColor(color),spaceAfter=0))
def table(rows,widths,header=True,size=10):
    cells=[[para(v,size,bold=(i==0 and header),color='#FFFFFF' if i==0 and header else INK) for v in row] for i,row in enumerate(rows)]
    t=Table(cells,colWidths=widths,repeatRows=1 if header else 0,hAlign='LEFT')
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),.7,HexColor(RULE)),('ROWBACKGROUNDS',(0,1 if header else 0),(-1,-1),[HexColor('#F1F5F8'),colors.white])]+([('BACKGROUND',(0,0),(-1,0),HexColor(NAVY))] if header else [])))
    return t

class Plot(Flowable):
    def __init__(self,kind,data,height=365):super().__init__();self.width=WIDTH;self.height=height;self.kind=kind;self.data=data;self.regions=[]
    def tx(self,text,x,top,w,size=9,bold=False,color=INK,maxh=28):
        p=para(text,size,bold,color);_,h=p.wrap(w,1000)
        assert h<=maxh+.1,(self.kind,clean(text),h,maxh)
        assert x>=0 and x+w<=self.width+.1 and top-h>=-1 and top<=self.height+1,(self.kind,text,x,top,h)
        self.regions.append((x,top-h,x+w,top,clean(text)));p.drawOn(self.canv,x,top-h)
    def rect(self,x,y,w,h,fill):
        self.canv.setFillColor(HexColor(fill) if isinstance(fill,str) else fill);self.canv.rect(x,y,w,h,fill=1,stroke=0)
    def legend(self):
        for i,(status,color) in enumerate(PALETTE.items()):self.rect(i*112,self.height-13,12,12,color);self.tx(status,i*112+19,self.height,85,9,maxh=13)
    def draw(self):
        c=self.canv;h=self.height;d=self.data
        if self.kind=='routes':
            w=(WIDTH-30)/2
            for x,label,items,fill in [(0,'DATABASE ROUTE',d[0],'#ECF3FA'),(w+30,'OTHER-SOURCE ROUTE',d[1],'#FAF1E1')]:
                self.tx(label,x,h,w,10,True,maxh=15)
                for i,(title,body) in enumerate(items):
                    top=h-25-i*58;self.rect(x,top-47,w,47,fill);self.tx(title,x+9,top-6,w-18,9.7,True,maxh=14);self.tx(body,x+9,top-23,w-18,8.7,maxh=23)
                    if i<5:
                        xx=x+w/2;y=top-47;c.setStrokeColor(HexColor(GREY));c.line(xx,y,xx,y-10);c.line(xx,y-10,xx-3,y-5);c.line(xx,y-10,xx+3,y-5)
        elif self.kind=='topics':
            self.tx('Primary n = 100',0,h,220,10,True,NAVY,maxh=15);self.tx('Secondary n = 30',230,h,220,10,True,AMBER,maxh=15)
            bx=292;bw=WIDTH-395
            for i,(topic,p,s) in enumerate(d):
                y=h-43-i*34;self.tx(topic,0,y+7,275,9.5,maxh=26);self.rect(bx,y-10,p/30*bw,15,NAVY);self.rect(bx+p/30*bw,y-10,s/30*bw,15,AMBER);self.tx(f'{p} + {s} = {p+s}',bx+bw+12,y+5,90,9.5,True,maxh=14)
        elif self.kind=='years':
            self.tx('Primary n = 100',0,h,220,10,True,NAVY,maxh=15);self.tx('Secondary n = 30',230,h,220,10,True,AMBER,maxh=15)
            bx=55;by=44;bw=WIDTH-110;bh=h-100
            for tick in range(0,81,20):
                y=by+tick/80*bh;c.setStrokeColor(HexColor(RULE));c.line(bx,y,bx+bw,y);self.tx(str(tick),0,y+6,40,9,maxh=13)
            for i,(year,p,s) in enumerate(d):
                x=bx+(i+.5)*bw/4
                for value,dx,color in [(p,-29,NAVY),(s,7,AMBER)]:
                    bar=value/80*bh;self.rect(x+dx,by,23,bar,color);self.tx(str(value),x+dx-1,by+bar+18,34,10,True,maxh=14)
                self.tx(str(year),x-35,by-10,80,10,True,maxh=14);self.tx(f'Total {p+s}',x-35,by-26,80,9,maxh=13)
        elif self.kind=='coverage':
            self.legend();self.tx('Comparison group',0,h-29,240,9,True,maxh=14);self.tx('Status counts (n = 130)',260,h-29,340,9,True,maxh=14);self.tx('Yes / 130',635,h-29,110,9,True,maxh=14)
            for i,f in enumerate(d):
                top=h-54-i*22;self.tx(f['name'],0,top+5,245,9,maxh=24);x=260
                for status,color in PALETTE.items():
                    width=f['all_counts'][status]/130*350;self.rect(x,top-11,width,14,color);x+=width
                n=f['all_counts']['Yes'];self.tx(f'{n}/130 ({100*n/130:.1f}%)',635,top+3,110,9,maxh=14)
        elif self.kind=='heatmap':
            topics,features=d;bx=250;cw=(WIDTH-bx)/8;codes=['DX','TRI','TREAT','PRED','DOC','COMM','CALC','INFO']
            for j,(topic,code,n) in enumerate(topics):self.tx(f'{code}\nn = {n}',bx+j*cw,h,cw-3,9,True,maxh=26)
            for i,f in enumerate(features):
                top=h-36-i*22;self.tx(f['name'],0,top-1,238,8.7,maxh=24)
                for j,(topic,code,n) in enumerate(topics):
                    p=sum(v=='Yes' for col,v in f['values_by_col'].items() if RECORDS[col]['topic']==topic)/n
                    self.rect(bx+j*cw,top-21,cw-2,20,Color(.96-.73*p,.98-.54*p,1-.34*p));self.tx(f'{p:.0%}',bx+j*cw+4,top-4,cw-8,9,color='#FFFFFF' if p>.65 else INK,maxh=13)
        elif self.kind=='safety':
            self.tx('Primary n = 100',0,h,220,10,True,NAVY,maxh=15);self.tx('Secondary n = 30',230,h,220,10,True,AMBER,maxh=15)
            bx=245;bw=370
            for i,f in enumerate(d):
                y=h-39-i*25;self.tx(f['name'],0,y+5,225,9,maxh=24)
                for counter,n,dy,color in [(f['prim_counts'],100,0,NAVY),(f['sec_counts'],30,-11,AMBER)]:
                    value=counter['Yes'];self.rect(bx,y+dy-7,value/n*bw,7,color);self.tx(f'{value}/{n} ({value/n:.0%})',635,y+dy+3,110,8,maxh=11)
        # Check every measured chart-label box for collisions, not just page bounds.
        for i,a in enumerate(self.regions):
            for b in self.regions[i+1:]:
                dx=min(a[2],b[2])-max(a[0],b[0]);dy=min(a[3],b[3])-max(a[1],b[1]);assert dx<.2 or dy<.2,(self.kind,'label overlap',a[4],b[4])
        PLOT_LOG.append(dict(kind=self.kind,text_regions=len(self.regions)))

RECORDS={};PLOT_LOG=[]
def build_complete_pdf():
    global RECORDS
    dat=source.load_data();reports=dat['reports'];features=dat['features'];reg=dat['prisma_decisions']['summary'];s=dat['ws_prim']
    ledger={p['id']:p for p in dat['cohort']['active']};assert set(ledger)=={p['id'] for p in reports};assert Counter(p['group'] for p in reports)=={'Primary':100,'Secondary':30}
    for p in reports:assert p['group']==ledger[p['id']]['type'] and p['topic']==ledger[p['id']]['topic']
    assert len(features)==46 and len(dat['taxonomy']['groups'])==46
    for f,g in zip(features,dat['taxonomy']['groups']):assert clean(f['name'])==clean(g['name']);assert sum(f['all_counts'].values())==130;assert sum(f['rev_counts'].values())==23
    assert reg['combined_working_decisions']=={'Not retrieved':135,'Retain':116,'Exclude':83}
    assert (reg['final_database_route']['sought'],reg['final_other_sources_route']['new_reports'])==(264,70)
    detail=openpyxl.load_workbook(ROOT/'outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx',data_only=True)['Extraction'];dc={detail.cell(1,c).value:c for c in range(6,136)}
    for p in reports:
        c=p['col'];d=dc[p['id']];flags=[f['values_by_col'][c] for f in features];expected=[flags.count('Yes'),flags.count('No'),flags.count('NR')+flags.count('Unclear'),flags.count('N/A')]
        assert [s.cell(r,c).value for r in range(14,18)]==expected
        assert detail.cell(4,d).value is None and detail.cell(5,d).value=='Not checked'
        dy=int(re.search(r'20\d{2}',str(detail.cell(8,d).value))[0]);assert p['year']==dy or (p['id']=='R0018' and p['year']==2025 and dy==2026)
        p['source']=str(s.cell(2,c).value).replace('\\','/');assert (ROOT/p['source']).exists()
        assert Path(p['source']).name==Path(ledger[p['id']]['source_pdf']).name
        assert Path(str(detail.cell(2,d).value).replace('\\','/')).name==Path(p['source']).name
        p['source_title']=clean(detail.cell(7,d).value).split(';')[0];p['author']=Path(p['source']).name.split('_')[1]
        # Reaggregate component-level evidence independently of the coded sheet.
        for i,g in enumerate(dat['taxonomy']['groups']):
            raw=str(detail.cell(i+23,d).value);codes=[]
            for component in g['components']:
                match=re.search(r'(?m)^'+re.escape(component)+r':\s*([^\n]*)',raw);assert match,(p['id'],component)
                value=match[1]
                codes.append('Yes' if value.startswith(('Described;','Evaluated;')) else 'No' if value.startswith('Explicitly no;') else 'NR' if value.startswith('Not reported') else 'N/A' if value.startswith('Not applicable;') else 'Unclear')
            combined='Yes' if 'Yes' in codes else 'N/A' if all(x=='N/A' for x in codes) else 'No' if all(x in ('No','N/A') for x in codes) else 'Unclear' if 'Unclear' in codes else 'NR'
            assert combined==features[i]['values_by_col'][c],(p['id'],g['name'],combined)
    RECORDS={p['col']:p for p in reports};topics=list(dict.fromkeys(p['topic'] for p in reports));topicdata=[(t,sum(p['group']=='Primary' and p['topic']==t for p in reports),sum(p['group']=='Secondary' and p['topic']==t for p in reports)) for t in topics]
    story=[];sections=[]
    def page(title,subtitle):
        if story:story.append(PageBreak())
        sections.append(title);story.extend([para(title,18,True,NAVY),Spacer(1,8),para(subtitle,10,color=GREY),Spacer(1,15)])
    def note(text):story.extend([Spacer(1,10),para(text,9,color=GREY)])
    page('Current evidence and scope','Current project extraction | 31 October 2026 | Report counts, not confirmed unique studies')
    story.append(para('This dossier summarizes the saved extraction, taxonomy and selection records. Internal consistency checks do not replace independent source reading or critical appraisal.',11));story.append(Spacer(1,16))
    story.append(table([['Evidence set','Count','Interpretation'],['Primary agentic reports',100,'Active clinical-agent extraction'],['Secondary clinical LLM reports',30,'24 prior secondary reports + six transferred by the relevance audit'],['Active research reports',130,'Not a confirmed number of independent investigations'],['Systematic reviews / meta-analyses',23,'Separate taxonomy and related-work evidence'],['Methods / background reports',5,'Outside active clinical extraction'],['Eligibility holds','Five + one','Five from the relevance audit; one earlier secondary hold'],['Independent checking','Not recorded','All detailed report columns remain Not checked'],['Unique investigations','Unresolved','Report-to-study linkage remains open']],[245,105,WIDTH-350]))
    page('PRISMA: historical selection routes','Provisional flow before the relevance audit. Later audit decisions are shown separately on the following page.')
    left=[('Records identified: 2,172','PubMed 868; IEEE 1,092; SpringerLink 212.'),('Title screened: 2,075','Removed: 88 duplicates + nine other records.'),('Abstract screened: 1,064','Title exclusions: 1,011.'),('First-pass retrieval pool: 255','Abstract exclusions 342; scope exclusions 467.'),('Sought: 264; assessed: 130','Nine reopened records; 134 not retrieved.'),('Historical retained reports: 88','130 assessed minus 42 full-text exclusions.')]
    right=[('Supplementary entries: 94','46 pilot + 48 downloaded-source entries.'),('Additional reports: 70','24 entries linked to database records or repeated.'),('Reports sought: 70','Additional reports tracked through retrieval.'),('Reports not retrieved: one','Incomplete preview; not full-text assessed.'),('Reports assessed: 69','70 sought minus one not retrieved.'),('Historical retained reports: 28','69 assessed minus 41 full-text exclusions.')]
    story.append(Plot('routes',(left,right),375));note('Combined: 334 sought - 135 not retrieved = 199 assessed; 199 - 83 historical exclusions = 116 retained. Scopus was not run. The 342 abstract exclusions include four duplicates found during screening.')
    page('PRISMA: audit reconciliation','These are later decisions on the historical 116-primary cohort, not extra initial-screening exclusions.')
    story.append(table([['Historical primary cohort: 116','Audit outcome','Active destination'],[100,'Retained primary','100 primary reports'],[6,'Transferred to secondary','Added to the prior 24 secondary reports'],[5,'Methods / background only','Outside active clinical extraction'],[5,'Eligibility pending','Held outside active clinical extraction']],[180,270,WIDTH-450]))
    story.append(Spacer(1,20));story.append(table([['Separate route / result','Reports','Meaning'],['Earlier secondary assessment',26,'24 retained; one related comparator; one earlier hold'],['Active secondary extraction',30,'24 prior secondary + six transferred'],['Active research extraction',130,'100 primary + 30 secondary'],['Total holds across both routes',6,'Five audit holds + one earlier secondary hold']],[270,100,WIDTH-370]));note('The 23 systematic reviews are separate from these research-report routes. Investigation-level linkage and independent checking remain unresolved.')
    page('Clinical topics in the active cohort','Same-topic reports are grouped together in the workbooks. Bars show exact report counts, split by analysis group.')
    story.append(Plot('topics',topicdata,330));note('Counts across all eight topics sum to 100 primary and 30 secondary reports. Topic assignment is an organizing classification, not an independent patient cohort.')
    years=[(y,sum(p['year']==y and p['group']=='Primary' for p in reports),sum(p['year']==y and p['group']=='Secondary' for p in reports)) for y in sorted({p['year'] for p in reports})]
    page('Publication years in the selected cohort','The chart follows saved first-publication years; issue or volume year differences are documented below.')
    story.append(Plot('years',years,325));note('MoMA (R0018): online 9 December 2025, volume year 2026. Tanno (R0138): online 7 November 2024, issue year 2025. These counts describe the selected sample, not field-wide growth. Publisher links are listed in the audit trail.')
    for start in range(0,46,16):
        part=features[start:start+16];page(f'Reporting coverage: groups {start+1}-{start+len(part)}','All 130 active reports. Yes means at least one component was reported; it does not establish effectiveness.')
        story.append(Plot('coverage',part,400));note('No requires explicit absence of every applicable component. NR is not evidence of absence; Unclear and N/A remain separate. Percentages on this page use the full 130-report denominator.')
    topiccodes=['DX','TRI','TREAT','PRED','DOC','COMM','CALC','INFO'];heat_topics=[(t,code,sum(p['topic']==t for p in reports)) for t,code in zip(topics,topiccodes)]
    for start in range(0,46,16):
        part=features[start:start+16];page(f'Topic-by-feature coverage: groups {start+1}-{start+len(part)}','Each cell shows Yes / number of reports in that topic. Primary and secondary reports are combined within topics.')
        story.append(Plot('heatmap',(heat_topics,part),400));note('DX diagnosis; TRI triage; TREAT treatment; PRED prediction; DOC documentation; COMM communication; CALC calculations/devices; INFO evidence retrieval. Topic groups with two or four reports support descriptive comparisons only.')
    page('Safety, oversight and outcome reporting','Denominators differ: 100 primary reports and 30 secondary reports. Bars show group-specific reporting percentages.')
    focused=[f for f in features if f['dimension'] in ['Safety and governance','Outcomes']];story.append(Plot('safety',focused,340));note('Patient evaluation combines patient experience and health outcomes. Its Yes count is not the number of reports measuring patient health outcomes alone. Reporting a group does not establish complete safeguards or benefit.')
    page('Five proposed comparison additions','Research-report coverage and retained review mappings are different measures. Zero mapped coverage does not prove novelty.')
    rows=[['Comparison addition','Primary (n = 100)','Secondary (n = 30)','Review mappings']]
    for f in features[-5:]:rows.append([f['name'],f'{f["prim_counts"]["Yes"]}/100',f'{f["sec_counts"]["Yes"]}/30',f'{f["rev_counts"]["Yes"]}/23'])
    story.append(table(rows,[360,125,135,WIDTH-620],size=11));note('No retained Yes mapping is not the same as a verified absence in every review. Broader concepts may be covered; the focused questions remain candidates for synthesis. The full coverage source table retains NR, Unclear and N/A.')
    for start in range(0,len(topics),4):
        page('Representative reports by clinical topic',f'Part {start//4+1} of 2. Examples use source titles and belong to the displayed topic; selection is illustrative, not a ranking.')
        for t in topics[start:start+4]:
            subset=[p for p in reports if p['topic']==t];ct=Counter(p['group'] for p in subset);chosen=[next(p for p in subset if p['group']=='Primary')];sec=[p for p in subset if p['group']=='Secondary']
            chosen += sec[:1] if sec else subset[1:2]
            block=[para(f'{t} ({ct["Primary"]} primary, {ct["Secondary"]} secondary)',11,True,NAVY),Spacer(1,6)]
            for p in chosen:block += [para(f'{p["id"]} | {p["author"]} ({p["year"]}) | {p["source_title"]}',9.5),Spacer(1,6)]
            block.append(Spacer(1,11));story.append(KeepTogether(block))
    questions=[('AD01 - Clinical meaning preservation','Which clinical qualifiers survive transformation into documentation?','R0140: chronology discrepancies in 12/27 paired discharge reports (44%); qualitative examples in R0121 and R0122.','The 27-report denominator belongs to this example, not the full extraction cohort.'),('AD02 - Human-AI error complementarity','Which errors are human-only, AI-only or shared on matched cases?','R0138: among error-containing cases, 72.7% in MIMIC-CXR and 59.7% in IND1 had an error in only one report source.','Conditional on a clinically significant error; non-overlap does not prove that combined review improves care.'),('AD03 - Model-provider diversity','Does provider diversity change performance under matched configurations?','R0115: mixed-provider Recall@1 was 40%, versus 35% for the best single-provider teams, on 40 MME cases.','Small benchmark; model capabilities and configuration may confound provider comparisons.'),('AD04 - Scoring-method dependence','Does a comparative advantage persist under different grading protocols?','R0115: the same outputs scored 40% under the original grading protocol and 30% under BioLORD; the rank advantage remained.','Different grading is not evidence that the model deteriorated.'),('AD05 - Evaluator-context dependence','How do evaluator groups judge the same output pool?','R0138: India-based and US-based raters showed opposite comparative error patterns on IND1.','Two evaluator cohorts; context alone is not established as the cause.')]
    for part,items in enumerate([questions[:3],questions[3:]],1):
        page('Candidate synthesis questions and evidence',f'Part {part} of 2. Empirical examples are from the project evidence register; they were not independently re-extracted for this PDF.')
        for title,q,finding,limit in items:
            story.extend([para(title,12,True,NAVY),Spacer(1,6),para(q,10,True),Spacer(1,6),para('Example: '+finding,10),Spacer(1,5),para('Limit: '+limit,9.5,color=GREY),Spacer(1,20)])
        note('Source passages and page references: research/Five_Comparison_Features_Evidence.md. Zero retained review mappings does not establish complete novelty.')
    page('Remaining methods work and limitations','Internal consistency checks do not replace independent source authentication, extraction or critical appraisal.')
    tasks=[['Task','Current status / required work'],['Independent source checking','All 130 detailed columns remain Not checked. Verify values and pages with a separate reader before definitive synthesis.'],['Eligibility decisions','Resolve five relevance-audit holds and the earlier secondary hold; keep routes and decisions distinct.'],['Report-to-study linkage','Investigate potential overlap, including R0032/R0033 and R0135/R0136. Do not equate 130 reports with 130 independent investigations.'],['Critical appraisal','Choose methods suited to the included study designs; record judgments and supporting evidence.'],['Search and retrieval limitations','Scopus was not run. Historical routes include 135 unretrieved reports; author-contact requests are not documented.'],['Synthesis','Separate research-report findings from review mappings. Avoid pooling incompatible tasks, graders and denominators; missing reporting is not absence.']]
    story.append(table(tasks,[220,WIDTH-220],size=10.5))
    page('Sources, conventions and validation','All numerical charts were drawn directly from current project data. No old chart screenshots were embedded.')
    sources=[['Source','Project location'],['Active membership','outputs/feature_extraction/Current_Extraction_Cohort.json'],['Coded values','outputs/doctor_format_v2/Clinical_AI_Doctor_Format_Yes_No_v2.xlsx'],['Detailed evidence and check status','outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx'],['Taxonomy','research/evidence/Active_Compact_Taxonomy.json'],['Historical selection register','outputs/Prisma/supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json'],['Relevance decisions','research/relevance_audit/Extraction_Cleanup_Applied.md'],['Empirical examples','research/Five_Comparison_Features_Evidence.md']]
    story.append(table(sources,[210,WIDTH-210],size=9));note('Year clarifications: nature.com/articles/s41746-025-02219-4 (MoMA: published online 9 December 2025; 2026 volume) and nature.com/articles/s41591-024-03302-1 (Tanno: online 7 November 2024; 2025 issue). A full independent metadata check remains pending.')
    dest=OUT/'Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf';temp=dest.with_suffix('.rebuild.tmp.pdf')
    def footer(c,doc):
        c.saveState();c.setFont('Arial',8);c.setFillColor(HexColor(GREY));c.drawString(44,25,'Clinical AI review | 31 October 2026 | Provisional report-level extraction');c.drawRightString(W-44,25,str(doc.page));c.setStrokeColor(HexColor(RULE));c.line(44,39,W-44,39);c.restoreState()
    doc=SimpleDocTemplate(str(temp),pagesize=(W,H),leftMargin=44,rightMargin=44,topMargin=35,bottomMargin=51,title='Clinical AI review: current evidence and provisional PRISMA',author='Clinical AI review project')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    from pypdf import PdfReader
    pdf=PdfReader(temp);assert len(pdf.pages)==len(sections),(len(pdf.pages),len(sections),'unexpected overflow page')
    assert all(abs(float(p.mediabox.width)-W)<.1 and abs(float(p.mediabox.height)-H)<.1 for p in pdf.pages)
    temp.replace(dest)
    record=dict(pages=len(pdf.pages),page_size='A4 landscape',active_reports=130,primary_reports=100,secondary_reports=30,review_reports=23,comparison_groups=46,component_to_code_comparisons=5980,component_to_code_mismatches=0,sections=sections,charts=PLOT_LOG,chart_labels=sum(x['text_regions'] for x in PLOT_LOG),layout='Automatic flow layout; measured chart text regions checked for overlap and bounds',workbook_sha256=hashlib.sha256((ROOT/'outputs/doctor_format_v2/Clinical_AI_Doctor_Format_Yes_No_v2.xlsx').read_bytes()).hexdigest(),pdf_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),year_note='R0018 first online 2025; volume 2026. R0138 first online 2024; issue 2025.')
    (OUT/'checks/PDF_Rebuild_Validation.json').write_text(json.dumps(record,indent=2),encoding='utf8');print(json.dumps({k:v for k,v in record.items() if k not in ['sections','charts']},indent=2))

if __name__=='__main__':build_complete_pdf()
