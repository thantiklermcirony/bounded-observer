"""Rebuild the print edition from the supplied manuscript.
Run with Python, NumPy, ReportLab, pypdf and a local installation of pdfLaTeX.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from math import pi, log, sinh
import subprocess, re, os, shutil
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter

root=Path(__file__).resolve().parent
text=(root/'Proof.md').read_text(encoding='utf8')
tex=r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,graphicx,xcolor}
\usepackage[left=24mm,right=24mm,top=25mm,bottom=25mm]{geometry}
\definecolor{ink}{HTML}{143D36}
\definecolor{link}{HTML}{006451}
\definecolor{ember}{HTML}{A8411B}
\usepackage[colorlinks,urlcolor=link]{hyperref}
\hypersetup{pdftitle={What does it take for a clock to write a record?},pdfauthor={Daniel John Murray}}
\pagestyle{empty}
\setlength\parindent{0pt}\setlength\parskip{6.2pt}
\newcommand{\topic}[2]{\par\vspace{2pt}{\sffamily\bfseries\color{ember}#1\hspace{8pt}}{\Large\bfseries\color{ink}#2}\par}
\newcommand{\smallhead}[1]{{\sffamily\bfseries\color{link}#1}}
\begin{document}
\fontsize{11.45}{14.85}\selectfont
\setlength{\abovedisplayskip}{6pt}\setlength{\belowdisplayskip}{6pt}
\setlength{\abovedisplayshortskip}{3pt}\setlength{\belowdisplayshortskip}{4pt}
\emergencystretch=2em
"""
parts=text.split('## ')
def process(s):
    def link(m):
        title,url=m.groups()
        return (r'\href{'+url+'}{'+title+'}') if url.startswith('https://') else title
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,s)
    s=re.sub(r'\*\*([^*]+)\*\*',lambda m:r'\textbf{'+m[1]+'}',s)
    s=s.replace('*joint*',r'\emph{joint}').replace('–','--').replace('’',"'")
    s=re.sub(r'\$\$(.*?)\$\$',lambda m:r'\['+m[1]+r'\]',s,flags=re.S)
    return s.replace(' · ',r' \textperiodcentered{} ')
def section(i,num):
    heading,body=parts[i].strip().split('\n',1)
    paras=[p for p in body.strip().split('\n\n') if not p.startswith('[')]
    return (r'\topic{0'+str(num)+'}{'+heading.split('. ',1)[1]+'}\n'+process('\n\n'.join(paras))+'\n\n')
abstract=parts[0].split('**Abstract.** ')[1].strip()
tex+=r"""{\fontsize{23}{25.5}\selectfont\color{ink}\bfseries What does it take for a clock\\ to write a record?\par}
{\sffamily\color{ember}Daniel John Murray\quad / \quad 22 December 2026\quad / \quad Working paper\par}
"""
tex+=r'{\small\textbf{Abstract.} '+process(abstract)+'\\par}\n'
tex+=r'\newpage'.join(section(i,i) for i in range(1,9)) + r'\end{document}'

ink=HexColor('#153D36')
green=HexColor('#066955')
ember=HexColor('#B04C22')
light=HexColor('#D0DCD5')
def label(c,x,y,s,sz=9,color=ink,font="Helvetica",right=False):
    c.setFont(font,sz)
    c.setFillColor(color)
    (c.drawRightString if right else c.drawString)(x,y,s)

def layer(path,page,W,H):
    c=canvas.Canvas(str(path),pagesize=(W,H),invariant=1)
    label(c,68,H-41,'THE BOUNDED OBSERVER',9,ink,'Helvetica-Bold')
    label(c,W-68,H-41,'TIME   /   RECORDS',9,ember,'Helvetica-Bold',True)
    c.setStrokeColor(light)
    c.line(68,H-50,W-68,H-50)
    c.line(68,49,W-68,49)
    label(c,68,33,'Research in progress    /    Mathematical result in a finite model',8.4,green)
    label(c,W-68,33,str(page).zfill(2),9,ink,'Helvetica-Bold',True)
    if page==1:
        import numpy as np
        label(c,68,261,'TWO INPUTS    /    ONE OBSERVABLE DIFFERENCE',9,green,'Helvetica-Bold')
        l,r=94,W-89
        h=128
        bot=103
        c.setStrokeColor(light)
        c.setLineWidth(.7)
        for q in (0,.25,.50,.75,1.):
            y=bot+h*q
            c.line(l,y,r,y)
            label(c,l-8,y-3,str(int(100*q))+'%',8,ink,right=True)
        for q in (0,.25,.5,.75,1):
            x=l+q*(r-l)
            c.line(x,bot,x,bot+h)
            label(c,x-6,bot-15,str(int(100*q))+'%',8)
        for j,col in enumerate([green,ember]):
            c.setStrokeColor(col)
            c.setLineWidth(2)
            path=c.beginPath()
            for i,q in enumerate(np.linspace(0,1,251)):
                y=bot+h*np.sin(pi*q/2)**(2*j+2)
                x=l+q*(r-l)
                (path.lineTo if i else path.moveTo)(x,y)
            c.drawPath(path)
            x=l+(r-l)/2
            y=bot+h*(.5**(j+1))
            c.setFillColor(col)
            c.circle(x,y,3.4,fill=1,stroke=0)
            label(c,x+10,y-9,['50%','25%'][j],9,col,'Helvetica-Bold')
            label(c,115,224-15*j,['Minimum preparation cost','Pair interactions at threshold'][j],9,col,'Helvetica-Bold')
        label(c,94,68,'Fraction of the first tick',8.4,ink)
        label(c,r,68,'Exact finite model   /   no fitted parameters',8.4,green,right=True)
    c.save()

with TemporaryDirectory() as tmp:
    work=Path(tmp)
    (work/'body.tex').write_text(tex,encoding='utf8')
    exe=shutil.which('pdflatex')
    if not exe: raise RuntimeError('Install pdfLaTeX to typeset the equations.')
    flags=['--disable-installer'] if 'miktex' in exe.lower() else []
    args=[exe,*flags,'-halt-on-error','-no-shell-escape','-interaction=nonstopmode','body.tex']
    r=subprocess.run(args,cwd=work,capture_output=True,timeout=60)
    if r.returncode: raise ValueError(r.stdout[-1500:])
    for line in r.stdout.decode('utf8',errors='ignore').splitlines():
        if 'Overfull' in line or 'Missing character' in line: print(line)
    body=PdfReader(work/'body.pdf')
    out=PdfWriter()
    for page,pg in enumerate(body.pages,1):
        layer(work/'sheet.pdf',page,float(pg.mediabox.width),float(pg.mediabox.height))
        from io import BytesIO
        pg.merge_page(PdfReader(BytesIO((work/'sheet.pdf').read_bytes())).pages[0])
        out.add_page(pg)
    out.add_metadata({'/Title':'What does it take for a clock to write a record?',
                      '/Author':'Daniel John Murray'})
    out.write(root/'Clock-writes.pdf')
    print('Pages',len(body.pages))
