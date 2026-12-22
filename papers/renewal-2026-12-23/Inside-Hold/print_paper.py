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
    label(c,left,32,'How long can one bit remember?     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   15',9,green,'Helvetica-Bold','right')
    c.save()
def graph(path):
    import numpy as np
    from clock import spectrum
    c=canvas.Canvas(str(path),pagesize=(460,180),invariant=True)
    c.setFillColor(pale)
    c.roundRect(0,0,460,180,7,fill=1,stroke=0)
    label(c,16,159,'ONE READ    /    PROBABILITY CORRECT',9,mid,'Helvetica-Bold')
    label(c,441,159,'7 pairs  +  1 bit',9,mid,a='right')
    X=lambda t:48+t*389/200
    Y=lambda f:37+100*(f-.4)/.6
    c.setFillColor(HexColor('#cee9df'))
    c.rect(X(60),Y(.4),X(140)-X(60),Y(1)-Y(.4),stroke=0,fill=1)
    for y in [.5,.75,1]:
        line(c,X(0),Y(y),X(200),Y(y),grid)
        label(c,42,Y(y)-3,'%d%%'%round(100*y),9,mid,a='right')
    for t in [0,30,60,100,140,175,200]:
        label(c,X(t),24,str(t),9,mid,a='center')
    for g,col in [(1.,green),(1.3,orange)]:
        p,U,V,E=spectrum(8,g,.1)
        T=np.linspace(0,200,1001)
        a=U[0];b=V[0]
        cs=np.cos(np.outer(T,np.sqrt(E)))
        sn=np.sin(np.outer(T,np.sqrt(E)))
        y=((cs*a)@U[1:].T*( (cs*b)@V[1:].T) + (sn*a)@V[1:].T*((sn*b)@U[1:].T)).sum(axis=1)
        path=c.beginPath()
        path.moveTo(X(0),Y(.5))
        for t,f in zip(T,(1+y)/2):path.lineTo(X(t),Y(f))
        c.setLineWidth(1.35)
        c.setStrokeColor(col)
        c.drawPath(path)
    label(c,X(100),115,'Certified interval',9,green,'Helvetica-Bold','center')
    label(c,48,8,'Matched',9,green,'Helvetica-Bold')
    label(c,112,8,'Detuned',9,orange,'Helvetica-Bold')
    label(c,438,8,'Time in model units',9,mid,a='right')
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
    out.add_metadata({'/Title':'How long can one bit remember?', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Inside-hold-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)

