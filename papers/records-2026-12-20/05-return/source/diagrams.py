"""Vector plots for the paper. These are diagrams and synthetic numerical results."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import csv, math
ink="#132f3d"; green="#00685f"; sea="#D7EDE7"; rust="#A6471F"; pale="#f6e8de"; dim="#425c69"; grid="#cbdadc"
def begin(name,w,h):
    global c
    c=Canvas(name+".pdf",pagesize=(w,h))
    c.setTitle(name)
    c.setAuthor("The Bounded Observer / research draft")
def text(x,y,t,size=10,color=ink,weight=False,align='left'):
    c.setFillColor(HexColor(color))
    c.setFont("Helvetica-Bold" if weight else "Helvetica",size)
    {"left":c.drawString,"center":c.drawCentredString,"right":c.drawRightString}[align](x,y,t)
def line(x,y,X,Y,color=grid,width=.7,dash=False):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(color))
    if dash:c.setDash(2,2)
    c.line(x,y,X,Y)
    c.setDash()
def disk(x,y,r,fill,stroke=None,width=.5):
    c.setFillColor(HexColor(fill))
    if stroke:c.setStrokeColor(HexColor(stroke)); c.setLineWidth(width)
    c.circle(x,y,r,fill=1,stroke=int(stroke is not None))
def end():c.showPage();c.save()

from fractions import Fraction as F
with open("third.csv") as f:
    A={(int(r['nu']),int(r['tick']),int(r['site'])):float(F(r['amplitude'])) for r in csv.DictReader(f)}
begin("echoes",470,184)
for t in [1,2,3]:
    x=137+(t-1)*126
    text(x,170,"Tick "+str(t),11,ink,True,"center")
    text(x,157,"match" if t<3 else "first difference",9,dim if t<3 else rust,False,"center")
    for n,color in enumerate([green,rust]):
        y=114-65*n
        if t==1:
            text(1,y+6,["Equal","Unequal"][n],11,color,True)
            text(1,y-7,"speeds",10,dim)
        line(x-49,y,x+49,y)
        for j in range(-3,4):
            xx=x+j*15
            a=A.get((n,t,j),0)
            line(xx,y-1,xx,y+1,dim)
            if a:
                line(xx,y,xx,y+52*a,color,2)
                disk(xx,y+52*a,3,color)
            if n==1:text(xx,10,str(j),9,dim,False,"center")
    if t<3:line(x+63,24,x+63,177)
text(1,10,"Offset",9,dim)
text(396,84,"-1/2",10,green,True)
text(381,36,"0",10,rust,True)
disk(389,49,3,"#ffffff",rust,1.4)
end()

with open("geometry.csv") as f:
    g=[r for r in csv.DictReader(f) if r["bits"]=="20"]
begin("scale",470,153)
def X(p):return 127+328*(p-.796)/.048
for u in [.80,.81,.82,.83,.84]:
    line(X(u),30,X(u),132,grid,.6,True)
    text(X(u),15,f"{u:.2f}",10,dim,False,"center")
text(0,141,"Area scale",10,dim,True)
text(127,141,"Recovered geometric factor",10,dim,True)
for i,r in enumerate(g):
    y=119-23*i
    col=green if r["correction"]=="0" else rust
    text(0,y-3,("Standard" if col==green else "Modified")+"    R = "+r["R"],10,col,True)
    l,h=[X(float(r["C_"+p])) for p in ["lower","upper"]]
    line(127,y,455,y,grid,.45)
    line(l,y,h,y,col,3)
    for x in (l,h):line(x,y-4,x,y+4,col,1.2)
    xx=l-7 if l>375 else h+7
    text(xx,y-3,f"{float(r['C_true']):.2f}",10,col,True,"right" if l>375 else "left")
end()
