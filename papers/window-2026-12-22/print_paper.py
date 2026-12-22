"""Build a fresh typeset copy outside the checked edition by default."""
from pathlib import Path
from tempfile import TemporaryDirectory
from math import pi,sin
import subprocess,shutil,sys
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader,PdfWriter
from io import BytesIO

root=Path(__file__).resolve().parent
tex=(root/'Paper.tex').read_text(encoding='utf8')
ink,green,orange,grid,pale,mid=map(HexColor,['#132F43','#006C64','#AA431A','#CFDEDB','#EFF6F3','#466175'])
def label(c,x,y,s,size=9,col=ink,weight='Helvetica',a='left'):
    c.setFont(weight,size)
    c.setFillColor(col)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[a](x,y,s)
def line(c,x,y,u,v,color=grid,width=.65):
    c.setLineWidth(width)
    c.setStrokeColor(color)
    c.line(x,y,u,v)
def layer(path,k,w,h):
    c=canvas.Canvas(str(path),pagesize=(w,h),invariant=True)
    left=68
    label(c,left,h-36,'BOUNDED OBSERVER     /     RESEARCH NOTES',9,green,'Helvetica-Bold')
    label(c,w-left,h-36,'R15     /     22 DEC 2026',9,mid,'Helvetica-Bold','right')
    line(c,left,h-46,w-left,h-46)
    line(c,left,48,w-left,48)
    label(c,left,32,'Can a memory tell what wrote it?     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   09',9,green,'Helvetica-Bold','right')
    c.save()
def graph(path):
    c=canvas.Canvas(str(path),pagesize=(460,202),invariant=True)
    c.setFillColor(pale)
    c.roundRect(0,0,460,202,6,fill=1,stroke=0)
    X=lambda s:38+800*s
    Y=lambda p:31+502*p
    for k in (0,1,2,3,4):
        v=k/16
        y=Y(v)
        line(c,38,y,438,y)
        label(c,32,y-3,f'{100*v:g}%',8,mid,a='right')
    for s,n in [(0,'0'),(1/6,'1/6'),(1/3,'1/3'),(.5,'1/2')]:
        label(c,X(s),18,n,9,ink,'Helvetica-Bold','center')
    label(c,238,5,'Time since preparation, in ticks',8,mid,a='center')
    for i,(cl,txt) in enumerate([(green,'Direct writer'),(orange,'Ceiling without a direct step')]):
        x=40+132*i
        line(c,x,182,x+18,182,cl,2.2)
        label(c,x+23,179,txt,9.5,cl,'Helvetica-Bold')
        p=c.beginPath()
        for j in range(301):
            s=j/600
            d=sin(pi*s/2)**2
            (p.moveTo if j==0 else p.lineTo)(X(s),Y(d*d if i else d*(1-d)))
        c.setStrokeColor(cl)
        c.setLineWidth(2.2)
        c.drawPath(p)
    x=X(1/3)
    c.setDash(2,2)
    line(c,x,Y(1/16),x,Y(3/16),ink,1.1)
    c.setDash()
    for p,color,name in [(1/16,orange,'6.25%'),(3/16,green,'18.75%')]:
        c.setFillColor(color)
        c.circle(x,Y(p),3.3,fill=1,stroke=0)
        label(c,x-9,Y(p)+6,name,9,color,'Helvetica-Bold','right')
    label(c,x+8,Y(.125)-3,'12.5 pp',9,ink,'Helvetica-Bold')
    c.save()

with TemporaryDirectory() as tmp:
    work=Path(tmp)
    graph(work/'curve.pdf')
    (work/'body.tex').write_text(tex,encoding='utf8')
    exe=shutil.which('pdflatex')
    if not exe: raise RuntimeError('Install pdfLaTeX to typeset the equations.')
    flags=['--disable-installer'] if 'miktex' in exe.lower() else []
    args=[exe,*flags,'-halt-on-error','-no-shell-escape','-interaction=nonstopmode','body.tex']
    r=subprocess.run(args,cwd=work,capture_output=True,timeout=60)
    if r.returncode: raise ValueError(r.stdout[-1600:])
    for msg in r.stdout.decode('utf8',errors='ignore').splitlines():
        if 'Overfull' in msg or 'Missing character' in msg: print(msg)
    body=PdfReader(work/'body.pdf')
    out=PdfWriter()
    for page,pg in enumerate(body.pages,1):
        layer(work/'sheet.pdf',page,float(pg.mediabox.width),float(pg.mediabox.height))
        pg.merge_page(PdfReader(BytesIO((work/'sheet.pdf').read_bytes())).pages[0])
        out.add_page(pg)
    out.add_metadata({'/Title':'Can a memory tell what wrote it?', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Which-law-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)
