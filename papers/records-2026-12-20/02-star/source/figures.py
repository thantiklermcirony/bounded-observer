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
def geometry():
    begin("rings",500,150)
    data=list(csv.DictReader(open("move.csv")))[-3:]
    for j,(t,a,b) in enumerate([("Inner band",.125,.375),("Outer band",.625,.875),("Beyond the cut",1.125,1.375)]):
        x=83+167*j
        y=86
        disk(x,y,39,sea)
        c.setStrokeColor(HexColor(rust));c.setLineWidth(39*(b-a))
        c.circle(x,y,39*(b+a)/2)
        c.setStrokeColor(HexColor(green));c.setLineWidth(1.8)
        c.circle(x,y,39)
        disk(x,y,1.8,ink)
        text(x,20,t,11,ink,True,'center')
        text(x,5,"Area lost   %.7f" % abs(float(data[j]['measured'])),10,green,True,'center')
    end()
def profiles():
    begin("profile",500,159)
    rows=list(csv.DictReader(open("example-shells.csv")))
    for z,(key,title,lo,hi,color) in enumerate([('N','Clock rate',.5,.85,green),('proper_density','Particle density',0,.22,rust)]):
        x=36+z*250
        text(x,144,title,11,ink,True)
        def yy(v):return 32+96*(v-lo)/(hi-lo)
        for v in ((.55,.65,.75,.85) if z==0 else (0,.05,.1,.15,.20)):
            y=yy(v);line(x,y,x+201,y);text(x-6,y-3,f"{v:.2f}",8,dim,align="right")
        XY=[(x+201*int(r["j"])/len(rows),yy(float(r[key]))) for r in rows]
        for (a,b),(f,g) in zip(XY,XY[1:]):line(a,b,f,g,color,1.9)
        for a,b in (XY[0],XY[-1]): disk(a,b,2.4,color)
        text(x,13,'Centre',9,dim)
        text(x+201,13,'Surface',9,dim,align="right")
    end()
def pressure():
    begin("press",500,146)
    rows=[r for r in csv.DictReader(open('comparison.csv')) if r['quantity']=='M' and float(r['step'])==.0002]
    text(0,132,"Central density",10,dim,True)
    text(116,132,"Shortfall in mass when the clock equation omits pressure",10,dim,True)
    for i,r in enumerate(rows):
        y=108-i*24
        text(4,y-3,r['nc'],10,ink,True)
        val=-100*float(r['control_mass_mismatch'])
        c.setFillColor(HexColor(rust))
        c.rect(116,y-5,5.25*val,10,fill=1,stroke=0)
        text(123+5.25*val,y-3,f"{val:.2f}%",10,ink)
    end()

if __name__=='__main__':
    geometry()
    profiles()
    pressure()
