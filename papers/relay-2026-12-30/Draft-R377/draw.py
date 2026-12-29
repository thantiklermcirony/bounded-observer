"""Static vector illustrations for the R377 research paper. ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C

sea,dark,rust,grey,bg="#006D67","#152D3B","#A64D21","#4C626B","#EFF5F2"


def txt(x,y,msg,s=10,c=dark,b=False,align=0):
    p.setFillColor(C(c))
    p.setFont("Helvetica-Bold" if b else "Helvetica",s)
    [p.drawString,p.drawCentredString,p.drawRightString][align](x,y,msg)


def line(x,y,X,Y,col="#A9BDB6",width=1):
    p.setStrokeColor(C(col))
    p.setLineWidth(width)
    p.line(x,y,X,Y)


def dot(x,y,r,col):
    p.setFillColor(C(col))
    p.circle(x,y,r,fill=1,stroke=0)


def canvas(name,h):
    q=Canvas(name+".pdf",pagesize=(450,h),invariant=1)
    q.setFillColor(C(bg))
    q.roundRect(0,0,450,h,7,fill=1,stroke=0)
    return q


p=canvas('lag',158)
txt(16,135,"How much can we predict about the next sign?",12,dark,True)
for x,y in [(54,"Two back"),(155,"Most recent"),(257,"Next")]:
    txt(x,106,y,10,grey,False,1)
line(54,82,257,82)
for x,s,c in [(54,"+",sea),(155,"-",rust),(257,"?",dark)]:
    dot(x,82,13,c)
    txt(x,77.5,s,14,"#FFFFFF",True,1)
line(54,65,54,51,sea,1.3)
line(54,51,257,51,sea,1.3)
line(257,51,257,65,sea,1.3)
line(155,66,155,59,rust,1.3)
line(155,59,242,59,rust,1.3)
line(242,59,242,67,rust,1.3)
txt(155,26,"Probability that the next sign is minus",10,dark,True,1)
line(303,16,303,118)
txt(323,103,"Last sign alone",10,rust,True)
txt(323,81,"50.00%",17,rust,True)
txt(323,49,"Two back alone",10,sea,True)
txt(323,27,"70.48%",17,sea,True)
p.save()

p=canvas("mid",132)
txt(14,111,"One interval in the reversible comparison process",11,dark,True)
line(45,61,405,61)
for x,s,c in [(45,'Post',rust),(224,'Latent',sea),(405,'Pre',rust)]:
    dot(x,61,6,c)
    txt(x,79,s,10.5,c,True,1)
txt(132,71,'G',11,sea,True,1)
txt(313,71,'G',11,sea,True,1)
txt(45,37,'Current mark',9,grey,False,1)
txt(405,37,'Next mark',9,grey,False,1)
txt(225,16,'The split preserves the waiting kernel. It gives the forecaster no new observation.',9,dark,False,1)
p.save()
