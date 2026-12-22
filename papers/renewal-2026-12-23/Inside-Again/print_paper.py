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
    label(c,left,32,'Can an observer leave the clock intact?     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   19',9,green,'Helvetica-Bold','right')
    c.save()
def graph(path):
    from renew import frontier
    from levels import labels,counts,regular,sparse,compact
    c=canvas.Canvas(str(path),pagesize=(460,156),invariant=True)
    X=lambda x:43+970*x
    Y=lambda y:29+510*(y-.125)
    for y in [.125,.20,.25,.3125]:
        line(c,X(0),Y(y),X(.4),Y(y))
        label(c,39,Y(y)-3,('%g'%(100*y))+'%',8,mid,a='right')
    for t in range(5):label(c,X(t/10),15,'%g'%(t/10),9,mid,a='center')
    for p,col,name,x in [(regular,orange,'Equal gaps',43),(sparse,ink,'Sparse',131),(compact,green,'Rates 7, 6, 4',209)]:
        pts=frontier(counts(labels(p))[0])
        path=c.beginPath()
        path.moveTo(X(0),Y(.125))
        for t,r in pts[1:]:path.lineTo(X(float(t)),Y(float(r)))
        path.lineTo(X(.4),Y(float(pts[-1][1])))
        c.setStrokeColor(col);c.setLineWidth(1.35);c.drawPath(path)
        c.setFillColor(col)
        for t,r in pts[1:]:c.circle(X(float(t)),Y(float(r)),2,fill=1,stroke=0)
        label(c,x,141,name,9,col,'Helvetica-Bold')
    label(c,430,141,'Best whole-offset score',9,mid,'Helvetica-Bold','right')
    label(c,238,2,'Residual correlation budget',8,mid,a='center')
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
    out.add_metadata({'/Title':'Can an observer leave the clock intact?', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Inside-again-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)

