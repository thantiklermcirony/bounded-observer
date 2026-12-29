"""Cover plot of model agreement probabilities. Draw with ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
p=Canvas("figure.pdf",pagesize=(450,189),invariant=1)
dark,sea,rust,grey="#152D3B","#006D67","#A64D21","#4C626B"
def txt(x,y,msg,s=10,c=dark,b=False,align=0):
    p.setFillColor(C(c))
    p.setFont("Helvetica-Bold" if b else "Helvetica",s)
    [p.drawString,p.drawCentredString,p.drawRightString][align](x,y,msg)
p.setFillColor(C("#EFF5F2"))
p.roundRect(1,1,448,187,7,fill=1,stroke=0)
txt(14,167,"How often do the two readings agree?",12,dark,True)
txt(14,150,"Calculated for the rotating qubit. Each gap ends at a bell.",10,grey)
for j,(a,b) in enumerate([("One gap",sea),("Two gaps",rust)]):
    x=255+92*j
    p.setFillColor(C(b))
    p.circle(x,132,3.4,fill=1,stroke=0)
    txt(x+7,128,a,9,b,True)
for x in (40,50,60,70,80,90,100):
    X=124+4.92*(x-40)
    p.setStrokeColor(C("#B7CFC8"))
    p.setLineWidth(.45)
    p.line(X,33,X,116)
    txt(X,18,str(x)+"%",9,grey,False,1)
for i,(label,vals) in enumerate([("Original rate",(75,50)),("Twice as fast",(90,74))]):
    y=96-44*i
    txt(14,y-3,label,10,dark,True)
    p.setStrokeColor(C("#839E9B"))
    p.setLineWidth(1.5)
    p.line(124+4.92*(vals[0]-40),y,124+4.92*(vals[1]-40),y)
    for j,v in enumerate(vals):
        x=124+4.92*(v-40)
        color=[sea,rust][j]
        p.setFillColor(C(color))
        p.circle(x,y,4,fill=1,stroke=0)
        txt(x+(8 if j==0 else -8),y-3,str(v)+"%",10,color,True,0 if j==0 else 2)
p.save()
