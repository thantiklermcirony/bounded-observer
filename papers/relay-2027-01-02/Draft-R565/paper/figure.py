"""Rebuild the vector figure from certified intervals. ReportLab 4."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from math import pi
base=Path(__file__).resolve().parent
data=(base.parent/'fixed_slice.txt').read_text(encoding='utf8')
rows=[list(map(float,row.split())) for row in data.splitlines()[:17]]
c=canvas.Canvas(str(base/'slice.pdf'),pagesize=(450,133),invariant=1)
c.setTitle('One Fourier mode before averaging')
ink='#192F42'
grey='#5B6C80'
teal='#00746C'
rust='#A63E1D'
def text(x,y,s,size=8,col=ink,align=0,bold=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    c.setFillColor(HexColor(col))
    (c.drawString,c.drawCentredString,c.drawRightString)[align](x,y,s)
def line(x,y,z,w,col=grey,lw=.5):
    c.setStrokeColor(HexColor(col));c.setLineWidth(lw);c.line(x,y,z,w)
x=lambda j:36+j*18.2
y=lambda v:88+v*18
text(4,122,'Fourier coefficient of log F',9,ink,0,True)
text(128,122,'in thousandths',8,grey)
for i in (-3,-2,-1,0,1):
    line(27,y(i),335,y(i),'#D3DFE3' if i else ink,.5 if i else .75)
    text(20,y(i)-3,str(i),8,grey,2)
for j,row in enumerate(rows):
    v=-1000*row[3];e=1000*row[-1]
    col=teal if v<0 else rust
    line(x(j),y(v-e),x(j),y(v+e),col,1.1)
    for u in (v-e,v+e):line(x(j)-2.7,y(u),x(j)+2.7,y(u),col,.75)
    c.setFillColor(HexColor(col));c.circle(x(j),y(v),1.55,stroke=0,fill=1)
for j in range(0,17,4):text(x(j),16,str(j),8,grey,1)
text(179,3,'Layer angle index j',8,ink,1)
line(349,17,349,114,'#D3DFE3')
text(360,100,'At j = 0',8,rust,0,True)
text(360,85,'positive',10,rust)
text(360,59,'Full kernel',8,teal,0,True)
text(360,44,'negative',10,teal)
text(360,28,'after averaging',8,grey)
c.showPage();c.save()
