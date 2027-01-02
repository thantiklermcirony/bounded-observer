"""Rebuild the two-panel diagnostic with ReportLab 4."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from math import log10
base=Path(__file__).resolve().parent
rows=lambda f:[s.split() for s in (base.parent/f).read_text(encoding='utf8').splitlines()]
wall=[list(map(float,x)) for x in rows('wall.txt') if x[0] in ['0.50','0.75'] and int(x[1])<=8]
pole=[list(map(float,x)) for x in rows('pole.txt') if x[0].startswith('0.')]
c=canvas.Canvas(str(base/'checks.pdf'),pagesize=(460,148),invariant=1)
c.setTitle('Finite checks of reflection and propagation')
ink='#172C3C'
teal='#006D66'
red='#B44621'
dim='#42586D'
def label(x,y,t,size=8,col=dim,mode=0,bold=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    c.setFillColor(HexColor(col))
    [c.drawString,c.drawCentredString,c.drawRightString][mode](x,y,str(t))
def line(x,y,u,v,col='#D8E3E8',width=.6):
    c.setStrokeColor(HexColor(col));c.setLineWidth(width);c.line(x,y,u,v)
def path(pts,col):
    for a,b in zip(pts,pts[1:]):line(*a,*b,col,1.25)
    for x,y in pts:
        c.setFillColor(HexColor(col));c.circle(x,y,1.85,fill=1,stroke=0)
label(0,135,'A   Reflection test',10,ink,bold=True)
label(235,135,'B   Error at long wavelengths',10,ink,bold=True)
label(0,121,'b = 1/2',8,red,bold=True);label(44,121,'b = 3/4',8,teal,bold=True)
label(235,121,'Scalar',8,red,bold=True);label(277,121,'Spinor',8,teal,bold=True)
Y=lambda y:30+80*(y+.8)
for v in [-.8,-.6,-.4,-.2,0,.2]:
    line(28,Y(v),213,Y(v),ink if v==0 else '#DAE3E7')
    label(23,Y(v)-2.5,f'{v:.1f}',7,dim,2)
X=lambda x:28+185*(x-1)/7
for v in [1,2,3,4,5,8]:label(X(v),18,str(v),8,dim,1)
label(120,4,'Open stack height',8,ink,1)
for b,col in [(.5,red),(.75,teal)]:path([(X(r[1]),Y(r[3])) for r in wall if r[0]==b],col)
Z=lambda y:110+10*y
for v in range(-8,1,2):
    line(266,Z(v),452,Z(v))
    label(261,Z(v)-2.5,'1' if v==0 else '1e'+str(v),7,dim,2)
for i,x in enumerate([4,16,64,256,1024]):
    label(266+46.5*i,18,str(x),8,dim,1)
for j,col in [(2,red),(3,teal)]:path([(266+i*46.5,Z(log10(row[j]))) for i,row in enumerate(pole)],col)
label(360,4,'Inverse momentum scale 1/a',8,ink,1)
c.save()
