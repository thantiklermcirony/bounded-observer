"""Front-page diagram. Run in a writable directory with ReportLab installed."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from math import sqrt,sin
p=Canvas("figure.pdf",pagesize=(450,178),invariant=1)
ink="#152D3B"
teal="#006D67"
rust="#A64D21"
mut="#4C626B"
def txt(x,y,s,size=10,c=ink,b=False):
    p.setFillColor(HexColor(c))
    p.setFont("Helvetica-Bold" if b else "Helvetica",size)
    p.drawString(x,y,s)
def bar(x,y,w,h,c):
    p.setFillColor(HexColor(c))
    p.rect(x,y,w,h,stroke=0,fill=1)
p.setFillColor(HexColor("#EFF5F2"))
p.roundRect(1,1,448,176,6,fill=1,stroke=0)
txt(14,154,"Probability of a changed sign in the same comparison",12,ink,True)
for x,label,color in [(90,"Single rate",teal),(216,"Two directions",rust)]:
    bar(x,132,10,8,color)
    txt(x+15,132,label,10,color,True)
for i in [1,2,3]:
    y=142-37*i
    txt(14,y-3,str(i)+" particle"+("" if i==1 else "s"),10,ink,True)
    for k,(v,color) in enumerate([(1,teal),(5 if i==3 else 1,rust)]):
        q=sin(.43*sqrt(v)/2)**2
        w=1210*q
        bar(90,y+2-12*k,w,9,color)
        txt(96+w,y+2-12*k,f"{100*q:.2f}%",10,color,True)
txt(14,9,"Exact model predictions at time 0.43. Both models use the same hidden initial state.",9,mut)
p.showPage()
p.save()
