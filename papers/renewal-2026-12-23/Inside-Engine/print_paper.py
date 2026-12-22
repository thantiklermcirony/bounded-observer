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
    label(c,w-left,h-36,'RECORDS    /     23 DEC 2026',9,mid,'Helvetica-Bold','right')
    line(c,left,h-46,w-left,h-46)
    line(c,left,48,w-left,48)
    label(c,left,32,'Can two clocks discover their own law?     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   18',9,green,'Helvetica-Bold','right')
    c.save()
def graph(path):
    import numpy as np
    from motion import curve
    from compare import labels,regular,sparse
    c=canvas.Canvas(str(path),pagesize=(460,141),invariant=True)
    X=lambda x:42+20*x
    Y=lambda y:26+122*y
    c.setFillColor(pale)
    c.rect(X(16),Y(0),X(20)-X(16),Y(.75)-Y(0),stroke=0,fill=1)
    for y in [0.,.25,.5,.75]:
        line(c,X(0),Y(y),X(20),Y(y))
        label(c,35,Y(y)-3,'%d%%'%int(y*100),9,mid,a='right')
    for t in range(0,21,4):
        label(c,X(t),12,str(t),9,mid,a='center')
    for pos,col,title in [(regular,green,'Regular'),(sparse,orange,'Sparse')]:
        t=np.linspace(0,20,321)
        vals=curve(labels(pos),128,1/8192,t)[0]
        g=c.beginPath()
        g.moveTo(X(0),Y(0))
        for x,y in zip(t,vals):g.lineTo(X(x),Y(y))
        c.setLineWidth(1.6)
        c.setStrokeColor(col)
        c.drawPath(g)
        label(c,X(9),Y(vals[-1])+4,title,9,col,'Helvetica-Bold')
    label(c,42,130,'Chance of correct answer',9,ink,'Helvetica-Bold')
    label(c,442,130,'Certified window begins at 16',9,green,'Helvetica-Bold','right')
    label(c,242,0,'Dwell in units of 8,192 ticks',8,mid,a='center')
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
    out.add_metadata({'/Title':'Can two clocks discover their own law?', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Inside-engine-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)

