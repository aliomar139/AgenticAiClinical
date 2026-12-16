"""Render the manuscript's LaTeX content as the single working Word copy."""

import argparse
from pathlib import Path
import re

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.shared import Mm, Pt, RGBColor


HERE = Path(__file__).resolve().parent
FULL = 181.6
GUTTER = 6.1
COLUMN = (FULL-GUTTER)/2
TABLE_WIDTHS = {
    'tab:prior': (34,70,77.6), 'tab:setting': (53,11,15,17,15,15,20,20,15.6),
    'tab:bench1': (28,37,77.6,39), 'tab:bench2': (28,37,77.6,39),
    'tab:factorial': (51.4,21.7,21.7,21.7,21.7,21.7,21.7), 'tab:gaps': (37,71,73.6),
}
BENCH_HEAD = ['Report / problem','Evaluation and unit','Reported result or direct comparison (best in bold)','Interpretation']


def roman(n):
    symbols = [(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]
    result = ''
    for value,symbol in symbols:
        count,n = divmod(n,value)
        result += symbol*count
    return result


def element(tag, **attrs):
    node = OxmlElement('w:'+tag)
    for key,val in attrs.items():
        node.set(qn('w:'+key),str(val))
    return node


def column_layout(section, count):
    node = section._sectPr.find(qn('w:cols'))
    if node is None:
        node = element('cols')
        section._sectPr.append(node)
    node.set(qn('w:num'),str(count))
    node.set(qn('w:space'),str(round(Mm(GUTTER).twips)))


def geometry(section):
    section.page_width,section.page_height = Mm(210),Mm(297)
    section.top_margin,section.bottom_margin = Mm(19),Mm(30)
    section.left_margin,section.right_margin = Mm((210-FULL)/2),Mm((210-FULL)/2)
    section.header_distance,section.footer_distance = Mm(8),Mm(12)


def style(doc, name, size, line, after=0, before=0):
    st = doc.styles[name] if name in doc.styles else doc.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
    st.font.name,st.font.size = 'Times New Roman',Pt(size)
    st.font.color.rgb=RGBColor(0,0,0)
    fonts=st._element.get_or_add_rPr().find(qn('w:rFonts'))
    for attr in ('asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme'):
        fonts.attrib.pop(qn('w:'+attr),None)
    pf = st.paragraph_format
    pf.line_spacing,pf.space_before,pf.space_after = Pt(line),Pt(before),Pt(after)
    return st


INLINE = re.compile(r'\\(textbf|textit|emph|winner|cite|ref|href)\{([^{}]*)\}(?:\{([^{}]*)\})?')


def plain(value):
    return (value.replace('~','\u00a0').replace(r'\%','%').replace(r'\&','&').replace(r'\_', '_')
            .replace(r'\textless{}','<').replace(r'\textgreater{}','>').replace(r'\ ', ' ')
            .replace('---','—').replace('--','–').replace('``','“').replace("''",'”')
            .replace(r'\le ', '≤ ').replace(r'\max', 'max').replace(r'\min', 'min').replace(r'\times', '×')
            .replace('_{A}', 'A').replace('_{B}', 'B').replace('_A', 'A').replace('_B', 'B').replace('$',''))


def link(par,text,anchor=None,url=None):
    node = element('hyperlink',**({'anchor':anchor} if anchor else {}))
    if url:
        node.set(qn('r:id'),par.part.relate_to(url,RELATIONSHIP_TYPE.HYPERLINK,is_external=True))
    run = element('r')
    run.append(element('rPr'))
    run[0].append(element('color',val='000000'))
    child = element('t')
    child.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    child.text = text
    run.append(child)
    node.append(run)
    par._p.append(node)


def runs(par, value, cite_map, label_map):
    value = ' '.join(value.split())
    value = value.replace(r'\textminus{}', '−')
    value = re.sub(r'\\tablekey\{([^{}]+)\}', r'\\textbf{\1}', value)
    value = re.sub(r'\\textbf\{([^{}]*)\\textit\{([^{}]+)\}\}', r'\\textbf{\1\2}', value)
    offset = 0
    for m in INLINE.finditer(value):
        par.add_run(plain(value[offset:m.start()]))
        name,arg,target = m.groups()
        if name=='cite':
            for i,key in enumerate(arg.split(',')):
                if i:
                    par.add_run(', ')
                link(par,f'[{cite_map[key]}]',anchor='bib_'+key)
        elif name=='ref':
            link(par,label_map[arg],anchor=arg.replace(':','_'))
        elif name=='href':
            link(par,plain(target),url=arg)
        else:
            run = par.add_run(plain(arg))
            if name in ('textbf','winner'):
                run.bold=True
                if name=='winner':
                    run.font.color.rgb=RGBColor.from_string('006B62')
            else:
                run.italic=True
        offset = m.end()
    tail = plain(value[offset:])
    par.add_run(tail)


def bookmark(par,name,n):
    i = str(n)
    par._p.append(element('bookmarkStart',id=i,name=name))
    par._p.append(element('bookmarkEnd',id=i))


def table_rows(body):
    rows = []
    body = re.sub(r'\\shortstack\{([^{}]+)\}',
                  lambda m: m[1].replace(r'\\', ' '), body)
    pending = []
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith((r'\toprule', r'\midrule', r'\bottomrule', r'\cmidrule')):
            continue
        if line.endswith(r'\benchmarkhead'):
            rows.append((BENCH_HEAD,[1]*4,'header'))
        elif line.startswith(r'\benchgroup{'):
            rows.append(([line[len(r'\benchgroup{'):-1]],[4],'group'))
        else:
            pending.append(line)
            if not line.endswith(r'\\'):
                continue
            line = ' '.join(pending)
            pending.clear()
            clean = re.sub(r'\\rowcolor\{[^}]*\}', '',line.split(r'\\',1)[0])
            fields = re.split(r'(?<!\\)&',clean)
            vals, spans = [], []
            for field in fields:
                m = re.fullmatch(r'\s*\\multicolumn\{(\d+)\}\{[^}]+\}\{((?:[^{}]|\{[^{}]*\})+)\}\s*',field)
                vals.append(m[2] if m else field.strip())
                spans.append(int(m[1]) if m else 1)
            rows.append((vals,spans,'header' if r'\rowcolor' in line or any(s>1 for s in spans) else 'body'))
    assert not pending, pending
    return rows


def word_table(doc, rows, widths, cite, labels, numeric=False):
    table = doc.add_table(rows=0,cols=len(widths))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for col,width in zip(table.columns,widths):
        col.width = Mm(width)
    pr = table._tbl.tblPr
    grid = element('tblBorders')
    for edge in ('top','bottom','insideH'):
        grid.append(element(edge,val='single',sz=4,color='CBD5D9'))
    pr.append(grid)
    margins = element('tblCellMar')
    for edge,val in [('top',25),('bottom',25),('left',55),('right',55)]:
        margins.append(element(edge,w=val,type='dxa'))
    pr.append(margins)
    for values,spans,role in rows:
        assert sum(spans)==len(widths),(values,spans,widths)
        row = table.add_row()
        trpr = row._tr.get_or_add_trPr()
        trpr.append(element('cantSplit'))
        if role=='header':
            trpr.append(element('tblHeader'))
        offset=0
        for value,span in zip(values,spans):
            cell = row.cells[offset]
            if span>1:
                cell = cell.merge(row.cells[offset+span-1])
            cell.width = Mm(sum(widths[offset:offset+span]))
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            par=cell.paragraphs[0]
            par.style='IEEE Cell'
            if numeric and offset:
                par.alignment=WD_ALIGN_PARAGRAPH.CENTER
            if role=='header':
                cell._tc.get_or_add_tcPr().append(element('shd',fill='EBF2F3'))
            if role=='group':
                par.paragraph_format.keep_with_next=True
            runs(par, f'\\textbf{{{value}}}' if role in ('header','group') and '\\' not in value else value,cite,labels)
            offset+=span
    return table


BLOCK = re.compile(r'(\\section\{[^}]+\}(?:\\label\{sec:[^}]+\})?|\\subsection\{[^}]+\}|\\figure(?:wide|panel)(?:\[[^\]]*\])?\{[^}]+\}\{[^\n]+\}\{fig:[^}]+\}|\\begin\{table\*\}.*?\\end\{table\*\}|\\begin\{tabularx\}[^\n]*\n.*?\\end\{tabularx\}|\\begin\{itemize\}.*?\\end\{itemize\})',re.S)


def build(output, images):
    tex = (HERE/'paper.tex').read_text(encoding='utf-8')
    bibliography = (HERE/'references.tex').read_text(encoding='utf-8')
    entries = list(re.findall(r'(?m)^\\bibitem\{([^}]+)\}\s*(.+)$',bibliography))
    cite={key:i for i,(key,_) in enumerate(entries,1)}
    title = re.search(r'\\title\{(.+?)\}',tex)[1]
    authors = re.search(r'\\IEEEauthorblockN\{(.+?)\}',tex)[1]
    affiliations = re.search(r'\\IEEEauthorblockA\{(.+?)\}',tex)[1].split(r'\\')
    abstract = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}',tex,re.S)[1]
    keywords = re.search(r'\\begin\{IEEEkeywords\}(.*?)\\end\{IEEEkeywords\}',tex,re.S)[1]
    body = tex.split(r'\end{IEEEkeywords}',1)[1].split(r'\input{references.tex}',1)[0]
    body = re.sub(r'\\input\{([^}]+)\}',lambda m:(HERE/m[1]).read_text(encoding='utf-8-sig'),body)
    body = body.replace(r'\noindent','').replace(r'\FloatBarrier','')
    labels={}
    for i,key in enumerate(re.findall(r'\\figure(?:wide|panel)(?:\[[^\]]*\])?\{[^}]+\}\{[^\n]+\}\{(fig:[^}]+)\}',body),1):
        labels[key]=str(i)
    for i,key in enumerate(re.findall(r'\\label\{(tab:[^}]+)\}',body),1):
        labels[key]=roman(i)
    for i, section in enumerate(re.finditer(r'\\section\{[^}]+\}(?:\\label\{(sec:[^}]+)\})?', body), 1):
        if section[1]:
            labels[section[1]] = roman(i)
    requested_labels = set(re.findall(r'\\ref\{([^}]+)\}',body))
    requested_citations = {key for keys in re.findall(r'\\cite\{([^}]+)\}',body) for key in keys.split(',')}
    assert requested_labels <= labels.keys(), requested_labels-labels.keys()
    assert requested_citations <= cite.keys(), requested_citations-cite.keys()
    doc=Document()
    doc.core_properties.title=title
    doc.core_properties.author=authors
    geometry(doc.sections[0]); column_layout(doc.sections[0],1)
    active_columns=1

    def cols(count):
        nonlocal active_columns
        if count!=active_columns:
            sec=doc.add_section(WD_SECTION_START.CONTINUOUS)
            geometry(sec)
            column_layout(sec,count)
            active_columns=count

    normal=style(doc,'Normal',10,12)
    normal.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.first_line_indent=Mm(3.4)
    normal.paragraph_format.widow_control=True
    for name,size,line,after,before in [
        ('Title',23,26,10,0),('IEEE Author',11,13,1,0),('IEEE Abstract',9,11,5,0),
        ('Heading 1',10,12,4,7),('Heading 2',10,12,3,5),('IEEE Figure',8,9.5,5,3),
        ('IEEE Table Caption',8,9.5,4,3),('IEEE Cell',8,9.2,0,0),('IEEE Note',8,9.3,4,2),
        ('IEEE Image',8,9,0,3),('IEEE Reference',8,9.2,2,0),
    ]:
        st=style(doc,name,size,line,after,before)
        st.paragraph_format.first_line_indent=Mm(0)
        if name in ('Title','IEEE Author','Heading 1','IEEE Table Caption','IEEE Image'):
            st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
        if name in ('Title','IEEE Author','Heading 1','Heading 2','IEEE Table Caption','IEEE Image'):
            st.paragraph_format.keep_with_next=True
        if name in ('Title','Heading 1','Heading 2'):
            st.font.bold=False
            st.font.italic=name=='Heading 2'
            st.font.small_caps=name=='Heading 1'
    doc.styles['IEEE Abstract'].font.bold=True
    title_style=doc.styles['Title']._element
    border=title_style.get_or_add_pPr().find(qn('w:pBdr'))
    if border is not None:
        border.getparent().remove(border)
    for name in ('IEEE Cell','IEEE Figure','IEEE Note','IEEE Reference'):
        doc.styles[name].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
    ref=doc.styles['IEEE Reference'].paragraph_format
    ref.left_indent=Mm(6); ref.first_line_indent=Mm(-6); ref.tab_stops.add_tab_stop(Mm(6))
    doc.styles['IEEE Image'].paragraph_format.line_spacing=1
    doc.add_paragraph(title,'Title')
    doc.add_paragraph(authors,'IEEE Author')
    for line in affiliations:
        doc.add_paragraph(plain(line),'IEEE Author')
    cols(2)
    for prefix,content in [('Abstract',abstract),('Index Terms',keywords)]:
        p=doc.add_paragraph(style='IEEE Abstract')
        lab=p.add_run(prefix+'—'); lab.bold=True; lab.italic=True
        runs(p,content,cite,labels)
    section_n=sub_n=0
    for chunk in BLOCK.split(body):
        value=chunk.strip()
        if not value:
            continue
        if value.startswith(r'\section{'):
            cols(2)
            section_n+=1; sub_n=0
            heading = re.fullmatch(r'\\section\{([^}]+)\}(?:\\label\{(sec:[^}]+)\})?', value)
            par = doc.add_paragraph(roman(section_n)+'. '+plain(heading[1]),'Heading 1')
            if heading[2]:
                bookmark(par, heading[2].replace(':', '_'), 100+section_n)
        elif value.startswith(r'\subsection{'):
            cols(2)
            sub_n+=1
            doc.add_paragraph(f'{chr(64+sub_n)}. '+plain(value[12:-1]),'Heading 2')
        elif value.startswith(r'\figure'):
            m=re.fullmatch(r'\\figure(wide|panel)(?:\[([^\]]*)\])?\{([^}]+)\}\{(.*)\}\{(fig:[^}]+)\}',value)
            # Same scale as the LaTeX macro: optional width factor, default 0.9.
            wide,scale=m[1]=='wide',float(m[2] or 0.9)
            m=(m[0],m[1],m[3],m[4],m[5])
            cols(1 if wide else 2)
            par=doc.add_paragraph(style='IEEE Image')
            img=images/(m[2]+'.png')
            picture=par.add_run().add_picture(str(img),width=Mm(scale*(FULL if wide else COLUMN)))
            picture._inline.docPr.set('descr',plain(INLINE.sub(lambda tag: tag[2] if tag[1]!='cite' else '',m[3])))
            par=doc.add_paragraph(style='IEEE Figure')
            bookmark(par,m[4].replace(':','_'),200+int(labels[m[4]]))
            par.add_run(f'Fig. {labels[m[4]]}. ')
            runs(par,m[3],cite,labels)
        elif value.startswith(r'\begin{table*}'):
            cols(1)
            tree=re.search(r'\\includegraphics\[width=([\d.]*)\\textwidth\]\{figures/([^}]+)\.pdf\}.*?\{\\footnotesize\\itshape (.*?)\}\\par',value,re.S)
            if tree:
                # Overview tree drawn above the table, as in the LaTeX float.
                par=doc.add_paragraph(style='IEEE Image')
                par.add_run().add_picture(str(images/(tree[2]+'.png')),width=Mm(float(tree[1] or 1)*FULL))
                runs(doc.add_paragraph(style='IEEE Note'),tree[3],cite,labels)
            cap=re.search(r'\\caption\{(.*?)\}\\label\{(tab:[^}]+)\}',value,re.S)
            key=cap[2]
            p=doc.add_paragraph(style='IEEE Table Caption')
            bookmark(p,key.replace(':','_'),300+list(labels).index(key))
            p.add_run(f'TABLE {labels[key]}\n')
            runs(p,cap[1],cite,labels)
            content=re.search(r'\\begin\{tabularx\}[^\n]*\n(.*?)\\end\{tabularx\}(.*)',value,re.S)
            data=table_rows(content[1])
            if key in ('tab:setting','tab:factorial'):
                # The grouped headers contain deliberate blank cells and column spans.
                assert data[0][2]=='header'
            column_count=sum(data[0][1])
            widths=TABLE_WIDTHS.get(key,(FULL/column_count,)*column_count)
            word_table(doc,data,widths,cite,labels,key in ('tab:setting','tab:factorial'))
            note=content[2].split(r'\end{table*}',1)[0].strip().rstrip('}').strip()
            if note:
                runs(doc.add_paragraph(style='IEEE Note'),note,cite,labels)
        elif value.startswith(r'\begin{itemize}'):
            cols(2)
            items = value.split(r'\item')[1:]
            for item in items:
                par = doc.add_paragraph()
                par.paragraph_format.first_line_indent = Mm(-3.4)
                par.paragraph_format.left_indent = Mm(3.4)
                par.add_run('•\t')
                runs(par, item.replace(r'\end{itemize}', ''), cite, labels)
        elif value.startswith(r'\begin{tabularx}'):
            cols(2)
            contents = value.split('\n', 1)[1].rsplit(r'\end{tabularx}', 1)[0]
            word_table(doc, table_rows(contents), (10, COLUMN-10), cite, labels)
        else:
            cols(2)
            for paragraph in re.split(r'\n\s*\n',value):
                if paragraph.strip():
                    runs(doc.add_paragraph(),paragraph,cite,labels)
    cols(2)
    doc.add_paragraph('References','Heading 1')
    for i,(key,entry) in enumerate(entries,1):
        p=doc.add_paragraph(style='IEEE Reference')
        bookmark(p,'bib_'+key,i)
        p.add_run(f'[{i}]\t')
        runs(p,entry,cite,labels)
    output.parent.mkdir(parents=True,exist_ok=True)
    doc.save(output)
    print(f'{len(entries)} references, {len(labels)} captions and {len(doc.sections)} Word sections')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--images',type=Path,required=True,help='Directory with PNG renderings of the LaTeX figures')
    parser.add_argument('--output',type=Path,default=HERE.parent/'paper.docx')
    args=parser.parse_args()
    build(args.output,args.images)
