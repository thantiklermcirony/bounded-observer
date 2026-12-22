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
    label(c,left,32,'When can a clock keep a secret?     /     Mathematical model',9,mid)
    label(c,w-left,32,f'{k:02}   /   {len(body.pages)}',9,green,'Helvetica-Bold','right')
    if k==1:
        c.saveState()
        c.translate(0,34)
        label(c,left,414,'OCCUPIED WIDTH    /    ORDER THREE',9,green,'Helvetica-Bold')
        label(c,w-left,414,'Number of equally spaced phases',9,mid,'Helvetica','right')
        x0=left+7
        scale=(w-2*left-12)/31
        def width(m,blind):
            return (m-1).bit_length()+1-1/m if blind else 3*(1-1/m)
        def xy(m,blind):return x0+scale*(m-1),311+15*width(m,blind)
        for j in [0,2,4,6]:
            y=311+15*j
            line(c,x0,y,w-left,y)
            label(c,x0-4,y-3,str(j),8,mid,a='right')
        for j in [1,4,8,12,16,20,24,28,32]:
            x=x0+(j-1)*scale
            label(c,x,299,str(j),8,mid,a='center')
        for b,col in ((False,orange),(True,green)):
            for m in range(1,33):
                x,y=xy(m,b)
                if m>1:
                    x1,y1=xy(m-1,b)
                    line(c,x1,y1,x,y,col,1.6)
                c.setFillColor(col)
                c.circle(x,y,1.7,fill=1,stroke=0)
        label(c,w-left-7,382,'Eigenstate test',10,green,'Helvetica-Bold','right')
        label(c,w-left-7,341,'Ordinary minimum',10,orange,'Helvetica-Bold','right')
        c.restoreState()
    if k==3:
        c.saveState()
        c.translate(0,51)
        label(c,left,224,'THE ELEVEN POSITIONS    /    ORDER FIVE',9,green,'Helvetica-Bold')
        L=left+50
        size=(w-left-L-8)/22
        for j,(phase,points,color) in enumerate([('0',[0,7,14,21],ink),('1/7',[1,8,15,22],green),('3/7',[3,10,17],orange)]):
            y=201-j*24
            label(c,left,y-3,phase,10,color,'Helvetica-Bold')
            line(c,L,y,L+22*size,y)
            c.setFillColor(color)
            for m in points:
                x=L+m*size
                c.circle(x,y,4.2,fill=1,stroke=0)
        for j in (0,7,14,21,22):
            label(c,L+j*size,134,str(j//7) if j<22 else '22/7',8,mid,a='center')
        c.restoreState()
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
    out.add_metadata({'/Title':'When can a clock keep a secret?', '/Author':'Daniel John Murray'})
    target=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Inside-return-band-rebuilt.pdf'
    out.write(target)
    print('Pages',len(body.pages),target)
