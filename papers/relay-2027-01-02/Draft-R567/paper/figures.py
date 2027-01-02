"""Generate the two vector diagrams from the supplied computed moments."""
from pathlib import Path
from math import log2
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
here=Path(__file__).resolve().parent
ink='#142E42';teal='#00766C';gold='#B95526';gray='#50697A';line='#CCDEDE'
def init(name,height):
    c=canvas.Canvas(str(here/name),pagesize=(456,height),invariant=1)
    c.setTitle('Order-sensitive measurements');c.setAuthor('Daniel John Murray')
    return c
def label(x,y,text,color=ink,size=9,bold=False,align=0):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    c.setFillColor(HexColor(color))
    (c.drawString,c.drawCentredString,c.drawRightString)[align](x,y,text)
def rule(x,y,X,Y,color=line,lw=.7):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.line(x,y,X,Y)
rows=[[float(z) for z in r.split()] for r in (here.parent/'crossing.txt').read_text().splitlines() if len(r.split())==5 and r.split()[0].isdigit()]
assert len(rows)==11
c=init('probability.pdf',181)
label(0,168,'Probability of a minus result',ink,11,True)
for x,col,word in [(257,teal,'Ordinary'),(352,gold,'Paired')]:
    rule(x,171,x+15,171,col,2.2)
    label(x+20,168,word,col,9,True)
for j in range(6):
    y=35+22*j
    rule(32,y,445,y)
    label(26,y-3,str(10*j)+'%',gray,8,False,2)
for n in [1,2,4,8,16,32,64,128,256,512,1024]:
    x=35+40*log2(n)
    label(x,21,str(n),gray,8,False,1)
label(235,4,'Number of equally weighted carriers  /  logarithmic scale',ink,8.8,False,1)
for col,idx in [(gold,4),(teal,3)]:
    pts=[(35+40*log2(row[0]),35+220*row[idx]) for row in rows]
    for p,t in zip(pts,pts[1:]):rule(*p,*t,col,1.8)
    for x,y in pts:
        c.setFillColor(HexColor(col));c.circle(x,y,2.4,stroke=0,fill=1)
label(115,117,'45.3%',teal,8,True,1)
label(255,45,'10.6%',teal,8,True,1)
rule(262,51,272,57,teal,.65)
c.showPage();c.save()
c=init('pairings.pdf',112)
for j,(pairs,cap) in enumerate([([(0,1),(2,3)],'Adjacent'),([(0,3),(1,2)],'Nested'),([(0,2),(1,3)],'Crossing')]):
    x=18+151*j
    label(x+54,97,cap,ink,10,True,1)
    rule(x,48,x+108,48)
    for (i,k),col in zip(pairs,[teal,gold]):
        h=12+8*(k-i);c.setStrokeColor(HexColor(col));c.setLineWidth(1.9)
        c.arc(x+i*36,48-h,x+k*36,48+h,0,180)
        for v in (i,k):
            c.setFillColor(HexColor(col));c.circle(x+v*36,48,3.4,fill=1,stroke=0)
    for v in range(4):label(x+v*36,32,str(v+1),gray,8,False,1)
    label(x+54,11,'Weight 1' if j<2 else 'Weight 1 - 1/n',teal if j<2 else gold,10,True,1)
c.showPage();c.save()
