"""Vector figure used by Inside.tex. Run in this folder before pdflatex."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
c=Canvas(str(Path(__file__).resolve().with_name('Routes.pdf')),pagesize=(465,101),invariant=1)
ink,sea,brick,pale,grey=map(HexColor,('#172C3C','#006D66','#96421D','#E5F4F0','#EEF3F6'))
def label(x,y,s,sz=10.5,color=ink,font='Helvetica'):
    c.setFont(font,sz)
    c.setFillColor(color)
    c.drawString(x,y,s)
def box(x,y,w,h,color):
    c.setFillColor(color);c.roundRect(x,y,w,h,5,fill=1,stroke=0)
def arrow(x,y,a,b,color):
    c.setStrokeColor(color);c.setLineWidth(1.3)
    c.line(x,y,x+12,y);c.line(x+12,y,x+12,b);c.line(x+12,b,a,b)
    c.line(a-5,b-3,a,b);c.line(a-5,b+3,a,b)
box(0,22,145,57,grey)
label(10,60,'ONE SET OF ROUTES',10,ink,'Helvetica-Bold')
label(10,44,'Same words and weights',10.2)
label(10,31,'on the same register',10.2)
for y,title,txt,col,bg in [(55,'Forget which route was taken','The pair loses its original correlations.',brick,HexColor('#FCF0E9')),(0,'Keep the route coherent','The controls can take the old state.',sea,pale)]:
    box(180,y,285,46,bg)
    label(192,y+27,title,11.8,col,'Helvetica-Bold')
    label(192,y+10,txt,10.6)
    arrow(146,51,174,y+23,col)
c.showPage()
c.save()
