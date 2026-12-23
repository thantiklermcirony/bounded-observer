"""Build a fresh typeset copy outside the checked edition by default."""
from pathlib import Path
from tempfile import TemporaryDirectory
from math import pi,sin,cos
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
    label(c,w-left,h-36,'R43    /     23 DEC 2026',9,mid,'Helvetica-Bold','right')
    line(c,left,h-46,w-left,h-46)
    line(c,left,48,w-left,48)
    label(c,left,32,'When two bits remember the hidden order     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   {len(body.pages)}',9,green,'Helvetica-Bold','right')
    if k==1:
        x=left+38;y=335;size=w-x-left-18
        label(c,left,y+163,'SHARED DEVICE    /    PROBABILITY BY WAIT TIME',9,green,'Helvetica-Bold')
        for j in range(5):
            yy=y+27*j
            line(c,x,yy,x+size,yy)
            label(c,x-8,yy-3,str(25*j)+'%',9,mid,a='right')
            label(c,x+size*j/4,y-15,['0','0.5','1 (read)','1.5','2 (return)'][j],9,mid,a='center')
        for col,fn,desc,loc in [(orange,lambda t:sin(2*pi*t)**6,'Both reverse',x),(mid,lambda t:3*(sin(2*pi*t)*cos(2*pi*t))**2,'Exactly one reverses',x+134),(green,lambda t:cos(2*pi*t)**6,'Both stay',x+302)]:
            yy=y+136
            line(c,loc,yy,loc+16,yy,col,2)
            label(c,loc+21,yy-3,desc,10,col,'Helvetica-Bold')
            curve=lambda u:y+108*fn(u/2)
            for j in range(240):
                line(c,x+size*j/240,curve(j/240),x+size*(j+1)/240,curve((j+1)/240),col,2)
            c.setFillColor(col)
            c.circle(x+size,curve(1),3.1,stroke=0,fill=1)
    c.save()
with TemporaryDirectory() as tmp:
    work=Path(tmp)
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
    out.add_metadata({'/Title':'When two bits remember the hidden order', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Constant-probe-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)
