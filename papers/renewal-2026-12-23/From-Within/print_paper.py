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
    label(c,left,32,'What one interruption reveals     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   13',9,green,'Helvetica-Bold','right')
    c.save()
def graph(path):
    c=canvas.Canvas(str(path),pagesize=(460,166),invariant=True)
    c.setFillColor(pale)
    c.roundRect(0,0,460,166,7,fill=1,stroke=0)
    label(c,16,145,'CHANCE OF EXACTLY TWO MIDDLE LABELS',9,mid,'Helvetica-Bold')
    label(c,444,145,'Calculated',9,mid,a='right')
    for j,(txt,probs) in enumerate([('Fixed waits',[.5,5/6]),('Random waits',[.75,5/6])]):
        base=18+j*228
        label(c,base,117,txt,12,ink,'Helvetica-Bold')
        for i,(v,col) in enumerate(zip(probs,[green,orange])):
            y=88-i*30
            c.setFillColor(grid)
            c.roundRect(base,y,149,15,2,stroke=0,fill=1)
            c.setFillColor(col)
            c.roundRect(base,y,149*v,15,2,stroke=0,fill=1)
            label(c,base+198,y+4,f'{v*100:.1f}%',11,col,'Helvetica-Bold','right')
    line(c,230,47,230,133,grid,1)
    for x,col,txt in [(18,green,'Pair alone'),(246,orange,'Third site reverses motion')]:
        c.setFillColor(col)
        c.circle(x+4,24,4,stroke=0,fill=1)
        label(c,x+14,21,txt,10,ink)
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
    out.add_metadata({'/Title':'What one interruption reveals', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'From-within-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)

