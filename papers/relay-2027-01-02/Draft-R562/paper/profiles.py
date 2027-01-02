"""Vector figure for the proof. Requires ReportLab. Run from the source directory."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
p=Path(__file__).resolve().parent
c=Canvas(str(p/'profiles.pdf'),pagesize=(472,154),invariant=1)
c.setTitle("Maximum perfect code sizes in dimension eight")
ink='#172C3C'
teal='#006D66'
red='#B44424'
def label(x,y,s,color=ink,size=9,b=False,align='left'):
    c.setFont('Helvetica-Bold' if b else 'Helvetica',size)
    c.setFillColor(HexColor(color))
    {'left':c.drawString,'middle':c.drawCentredString,'right':c.drawRightString}[align](x,y,s)
def line(x,y,u,v,color,width=0.6):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(width)
    c.line(x,y,u,v)
label(0,141,'Largest code size',size=10,b=True)
for x,s,color in [(186,'Classical letters',teal),(339,'Quantum dimension',red)]:
    line(x,144,x+15,144,color,2)
    label(x+20,141,s,color,10,True)
X=lambda n:22+31.1*n
Y=lambda a:25+13.8*(a-1)
for a in range(1,9):
    label(11,Y(a)-3,str(a),align='right')
    line(17,Y(a),465,Y(a),'#D8E1E5')
for n in range(15):
    label(X(n),10,str(n),align='middle')
for n in [7,8]:
    c.setDash(1,2)
    line(X(n),25,X(n),126,'#72859B')
    c.setDash()
for y,color,symbol in [(lambda n:min(8,max(1,15-n)),teal,'s'),(lambda n:max(1,8-n),red,'o')]:
    for n in range(14):
        line(X(n),Y(y(n)),X(n+1),Y(y(n+1)),color,1.6)
    for n in range(15):
        x,v=X(n),Y(y(n))
        c.setFillColor(HexColor(color))
        if symbol=='s':c.rect(x-3.3,v-3.3,6.6,6.6,stroke=0,fill=1)
        else:
            c.setStrokeColor(HexColor('#FFFFFF'))
            c.setLineWidth(.65)
            c.circle(x,v,2.55,stroke=1,fill=1)
label(239,0.8,'Number of applications of the channel',size=8.3,align='middle')
c.showPage()
c.save()
