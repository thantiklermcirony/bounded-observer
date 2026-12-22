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
    label(c,left,32,'Can a record determine motion?     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   {len(body.pages)}',9,green,'Helvetica-Bold','right')
    if k==1:
        from math import cos,asin,sqrt
        t0=2*asin(1/sqrt(6))/pi
        x=left+28;right=w-left-5;y=320
        label(c,left,y+138,'THE FORBIDDEN OUTCOME    /    MINIMUM FOR THE PAIR CLASS',9,green,'Helvetica-Bold')
        def point(t):
            return x+(right-x)*t*2,y+1650*.75*sin(pi*t/2)**2*cos(pi*t)**2
        for j in range(0,7,2):
            yy=y+16.5*j
            line(c,x,yy,right,yy)
            label(c,x-6,yy-3,str(j)+'%',8,mid,a='right')
        for i in range(6):
            xx=point(i/10)[0]
            label(c,xx,y-14,str(i*10)+'%',8,mid,a='center')
        label(c,right,y-28,'Elapsed fraction of the run',8,mid,a='right')
        path=c.beginPath()
        path.moveTo(x,y)
        for j in range(1,301):path.lineTo(*point(j/600))
        path.lineTo(right,y)
        path.close()
        c.setFillColor(pale)
        c.drawPath(path,fill=1,stroke=0)
        for j in range(1,301):line(c,*point((j-1)/600),*point(j/600),green,2.1)
        xx,yy=point(t0)
        c.setDash(2,2)
        line(c,xx,y,xx,yy,green,1.1)
        c.setDash()
        c.setFillColor(green);c.circle(xx,yy,3.6,fill=1,stroke=0)
        label(c,xx,yy+11,'1 in 18 at 26.77%',9,green,'Helvetica-Bold','center')
        line(c,x,y,right,y,orange,1.6)
        label(c,xx+16,y+7,'Proposed motion   0%',9,orange,'Helvetica-Bold')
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
    out.add_metadata({'/Title':'Can a record determine motion?', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Inside-ports-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)
