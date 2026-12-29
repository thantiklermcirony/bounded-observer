"""Cover figure, drawn as vector paths with ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
from math import cos,sin,pi
p = Canvas("figure.pdf",pagesize=(450,182),invariant=1)
dark,sea,rust,muted = "#152D3B","#006D67","#A64D21","#4C626B"
def text(x,y,s,size,color,bold=False):
    p.setFillColor(C(color))
    p.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    p.drawCentredString(x,y,s)
p.setFillColor(C("#EFF5F2"))
p.roundRect(1,1,448,180,7,fill=1,stroke=0)
text(225,159,"Each line marks a pair known to have NO direct density interaction.",11,dark,True)
xy=[(42*sin(2*pi*i/5),42*cos(2*pi*i/5)) for i in range(5)]
for j,(edges,head,foot) in enumerate([
        ([(0,1),(1,2),(2,3),(3,4),(4,0)],"One particle count","Use two particles"),
        ([(0,1),(1,2),(2,3),(3,4)],"Three counts","Use one, two and three"),
        ([(0,1),(1,4),(4,0)],"No number suffices","Compare across counts")]):
    x = 77+148*j
    color = [sea,dark,rust][j]
    p.setLineWidth(1.8)
    p.setStrokeColor(C(color))
    for a,b in edges:
        p.line(x+xy[a][0],98+xy[a][1],x+xy[b][0],98+xy[b][1])
    for i,(u,v) in enumerate(xy):
        p.setFillColor(C(color))
        p.circle(x+u,98+v,6.5,fill=1,stroke=0)
        text(x+u,95+v,str(1+i),8.5,"#FFFFFF",True)
    text(x,34,head,11,color,True)
    text(x,17,foot,9.4,muted)
p.save()
