"""Render two vector figures for the paper. Requires ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
sea,dark,rust,grey,bg="#006D67","#152D3B","#A64D21","#4C626B","#EFF5F2"
def txt(x,y,msg,s=10,c=dark,b=False,align=0):
    p.setFillColor(C(c))
    p.setFont("Helvetica-Bold" if b else "Helvetica",s)
    [p.drawString,p.drawCentredString,p.drawRightString][align](x,y,msg)
def ln(x,y,X,Y,col,width=1):
    p.setStrokeColor(C(col))
    p.setLineWidth(width)
    p.line(x,y,X,Y)
def dot(x,y,r,col):
    p.setFillColor(C(col))
    p.circle(x,y,r,fill=1,stroke=0)
p=Canvas("figure.pdf",pagesize=(450,190),invariant=1)
p.setFillColor(C(bg))
p.roundRect(0,0,450,190,7,fill=1,stroke=0)
txt(15,169,'01   Read one sign at two events',11,sea,True)
txt(435,169,'THREE RINGS LATER',8,grey,True,2)
for i,x in enumerate([48,155,255,395]):
    if i:ln(prev,134,x,134,'#ADBFBA',1)
    prev=x
for i,x in enumerate([48,155,255,395]):
    if i in [0,3]:
        dot(x,134,12,sea)
        txt(x,130,'+' if i==0 else '?',13,'#FFFFFF',True,1)
    else: dot(x,134,4,grey)
    txt(x,109,['First read','Count 1','Count 2','Read at 3'][i],9.5,dark,False,1)
ln(14,94,436,94,'#C8D9D4')
txt(15,74,'02   Keep the source labels from two devices',11,rust,True)
for i,ch in enumerate("AABABBAABBA"):
    x=29+39*i
    if i in [0,4,6,8]:
        ln(x,45,x+39,45,'#ACBDB9',3)
    dot(x,45,10,sea if ch=='A' else rust)
    txt(x,41.7,ch,9.5,'#FFFFFF',True,1)
txt(15,13,'Lines join repeated labels. The example shows event order only.',9,grey)
p.save()
p=Canvas("rates.pdf",pagesize=(450,157),invariant=1)
txt(0,142,'Three devices give identical sign records',12,dark,True)
txt(0,124,'When two copies run independently, repeat probabilities separate them.',10,grey)
for i,b in enumerate([.50,.558873720,.737960340]):
    y=99-32*i
    txt(0,y-3,['Rates 2 and 2','Rates 1 and 3','Rates 0 and 4'][i],10,dark,True)
    ln(98,y,395,y,'#E4ECEA',9)
    ln(98,y,98+297*b,y,rust if i else sea,9)
    txt(443,y-3,format(b,'.2%'),10,dark,True,2)
for b in [0,.25,.5,.75,1]:
    x=98+297*b
    if b==.5:
        p.setDash(1,2)
        ln(x,22,x,111,dark,.7)
        p.setDash()
    txt(x,7,format(b,'.0%'),9,grey,False,1)
p.save()
