"""Generate the vector figure for Port.tex in the current build directory."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path

def draw(name):
    c=Canvas(name,pagesize=(440,110),invariant=1)
    ink,teal,rust,gray,light=map(HexColor,('#142D38','#006D67','#A64D21','#536970','#ECF5F2'))
    def label(x,y,s,size=9,color=ink,bold=False):
        c.setFillColor(color)
        c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
        c.drawCentredString(x,y,s)
    def line(x,y,a,b,col=gray):
        c.setStrokeColor(col)
        c.setLineWidth(1.25)
        c.line(x,y,a,b)
    def node(x,y,t,known):
        c.setLineWidth(1.2)
        c.setFillColor(teal if known else light)
        c.setStrokeColor(teal)
        c.circle(x,y,9,stroke=1,fill=1)
        label(x,y-3,t,8,HexColor('#FFFFFF') if known else teal,True)
    for i,text in enumerate(['1   SWITCHES','2   TIME','3   CONNECTIONS']):
        label(67+151*i,97,text,9,rust,True)
    for x in [140,292]:line(x,9,x,102,HexColor('#C1D1CB'))
    for i in range(3):
        label(16,73-18*i,['X','Y','Z'][i],9,teal,True)
        for j in range(5):
            c.setFillColor(teal if (j+1)**2%(i+2)==0 else light)
            c.rect(28+11*j,72-18*i,8,8,stroke=0,fill=1)
        line(83,76-18*i,105,58)
    node(105,58,'0',1)
    label(66,10,'One accessible qubit',9)
    for i,k in enumerate([5,3]):
        y=69-24*i
        line(168,y,264,y)
        for j in range(k+1):
            x=168+j*96/k
            line(x,y-5,x,y+5,teal if i==0 else rust)
    label(216,10,'Two unnamed waits',9)
    q=[(318,58),(363,80),(363,36),(408,58)]
    for i,j in [(0,1),(0,2),(1,3),(2,3)]:line(*q[i],*q[j],teal)
    for j,pt in enumerate(q):node(*pt,str(j),j==0)
    label(363,10,'Recovered four-site cycle',9)
    c.showPage()
    c.save()
if __name__=='__main__':
    if Path("figure.pdf").exists():raise FileExistsError("Use an empty build directory.")
    draw("figure.pdf")
