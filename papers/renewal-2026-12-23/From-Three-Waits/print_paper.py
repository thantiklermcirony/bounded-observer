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
    label(c,left,32,'What three waits can tell an observer     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   13',9,green,'Helvetica-Bold','right')
    c.save()
def graph(path):
    c=canvas.Canvas(str(path),pagesize=(460,166),invariant=True)
    c.setFillColor(pale)
    c.roundRect(0,0,460,166,7,fill=1,stroke=0)
    label(c,16,146,'FOUR SITES    /    AT THE PEAK OF THE RESPONSE',9,mid,'Helvetica-Bold')
    label(c,444,146,'Calculated',9,mid,a='right')
    for j,(name,bars,col) in enumerate([('One contact',[0,1,0],green),('Two at once or none',[.5,0,.5],orange)]):
        x=18+j*229
        label(c,x,121,name,11,ink,'Helvetica-Bold')
        label(c,x+193,121,'Mean 2',10,col,'Helvetica-Bold','right')
        line(c,x,43,x+189,43,mid,.6)
        for k,b in enumerate(bars):
            q=x+31+63*k
            if b>0:
                c.setFillColor(col)
                c.rect(q-16,43,32,52*b,stroke=0,fill=1)
            label(c,q,48+52*b,f'{100*b:.0f}%',9,col,'Helvetica-Bold','center')
            label(c,q,29,str(2*k),10,ink,a='center')
    line(c,229,22,229,134,grid,.8)
    label(c,230,8,'Number of sites in the middle level',9,mid,a='center')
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
    out.add_metadata({'/Title':'What three waits can tell an observer', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Three-waits-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)

