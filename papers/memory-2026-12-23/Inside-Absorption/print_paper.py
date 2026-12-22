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
    label(c,left,32,'A record without an outside clock     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   12',9,green,'Helvetica-Bold','right')
    c.save()
def graph(path):
    c=canvas.Canvas(str(path),pagesize=(460,158),invariant=True)
    c.setFillColor(pale)
    c.roundRect(0,0,460,158,6,fill=1,stroke=0)
    label(c,15,138,'A SPECTATOR BIT   /   PROBABILITY OF READING 1',9,mid,'Helvetica-Bold')
    label(c,444,138,'Calculated',9,mid,a='right')
    for j,(heading,link,p,q) in enumerate([('Symmetric hand','Links 1 and 1',.5,.5),('Asymmetric hand','Links 1 and 1/3',.1,.9)]):
        y=101-58*j
        label(c,15,y+2,heading,11,ink,'Helvetica-Bold')
        label(c,15,y-13,link,9,mid)
        for k,(z,col,word) in enumerate([(p,green,'Entrance'),(q,orange,'Exit')]):
            yy=y-21*k
            label(c,133,yy,word,10,ink)
            line(c,187,yy+4,396,yy+4,grid,10)
            line(c,187,yy+4,187+209*z,yy+4,col,10)
            label(c,444,yy,f'{100*z:.0f}%',11,col,'Helvetica-Bold','right')
    line(c,15,62,445,62,grid)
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
    out.add_metadata({'/Title':'A record without an outside clock', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Internal-record-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)

