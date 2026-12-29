"""Regenerate the first-page diagram with ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
ink='#152D3B'
sea='#006D67'
mut='#4C626B'
rust='#A64D21'
soft='#EBF4EF'
p=Canvas('figure.pdf',pagesize=(450,171),invariant=1)
def label(x,y,s,size=10,c=ink,bold=False,centre=False):
    p.setFillColor(HexColor(c))
    p.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    (p.drawCentredString if centre else p.drawString)(x,y,s)
def line(x,y,u,v,c=mut,w=1):
    p.setStrokeColor(HexColor(c))
    p.setLineWidth(w)
    p.line(x,y,u,v)
def node(x,y,v,c):
    p.setFillColor(HexColor(c))
    p.circle(x,y,10,fill=1,stroke=0)
    label(x,y-3.8,str(v),11,'#FFFFFF',True,True)
for j in range(2):
    X=228*j
    p.setFillColor(HexColor(soft))
    p.roundRect(X,1,222,168,6,stroke=0,fill=1)
    label(X+13,148,['SIX SITES','SEVEN SITES'][j],10,rust if j==0 else sea,True)
    label(X+13,130,['Three isolated comparisons','One connected set'][j],12,ink,True)
    for a in range(3):
        for b in range(3):
            if 2-j<=a+b<=2:
                line(X+44,98-29*a,X+178,40+29*b,sea if a+b==2 else rust,1.8)
    for a in range(3):
        node(X+44,98-a*29,a,ink)
        node(X+178,40+a*29,a,sea)
    label(X+44,16,'Left count',9,mut,False,True)
    label(X+178,16,'Right count',9,mut,False,True)
p.showPage()
p.save()
