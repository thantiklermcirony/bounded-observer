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

with open("sky.csv") as f:
    sky=list(csv.DictReader(f))
begin("eclipse",469,167)
def x(a):return 140+136*a
for t in [0,.5,1,1.5,2]:
    line(x(t),18,x(t),146,grid,.65,True)
    text(x(t),6,str(t),9,dim,False,"center")
text(0,154,"1905 input calculation",10,ink,True)
text(469,154,"Bending at the Sun's edge (arcseconds)",9,dim,False,"right")
for y,t,label,col in [(132,float(sky[0]['leading_arcsec']),"Two observer tilts",green),(111,float(sky[5]['leading_arcsec']),"Clock effect alone",rust)]:
    text(0,y-3,label,10,col,True)
    line(x(0),y,x(t),y,col,4)
    disk(x(t),y,4,col)
    text(x(t)+9,y-3,f"{t:.3f}",10,col,True)
line(0,96,469,96)
text(0,82,"1919 eclipse estimates",10,ink,True)
for y,t,lo,label in [(61,1.61,.31,"Principe"),(39,1.98,.12,"Sobral, 4-inch")]:
    text(0,y-3,label,10,dim)
    line(x(t-lo),y,x(t+lo),y,dim,1.3)
    for q in [t-lo,t+lo]:line(x(q),y-3,x(q),y+3,dim)
    disk(x(t),y,3.3,ink)
    text(x(t+lo)+6,y-3,f"{t:.2f}",9,ink,True)
text(0,17,"Sobral, blurred plates",10,dim)
for t in [.93,1.52]:
    disk(x(t),20,3.1,"#FFFFFF",dim,1)
    text(x(t)+6,17,f"{t:.2f}",9,dim)
end()

with open("gas.csv") as f:gas=list(csv.DictReader(f))[:21]
begin("finite",469,183)
def y(z):return 155+11.1*math.log10(z)
for b in (0,-2,-4,-6,-8,-10):
    line(52,y(10**b),449,y(10**b))
    text(40,y(10**b)-3,["1","0.01","0.0001","10^-6","10^-8","10^-10"][-b//2],8,dim,False,"right")
text(1,172,"Maximum absolute relative error",10,ink,True)
for j,(name,key,col) in enumerate([("Boost identity","boost_error",rust),("Cost ratio","ratio_error",green)]):
    p=None
    for i in range(7):
        z=max(float(r[key]) for r in gas[3*i:3*i+3])
        X=55+i*64
        if p:line(*p,X,y(z),col,1.7)
        disk(X,y(z),3.4,col)
        if j==0:text(X,27,gas[3*i]["k"],9,dim,False,"center")
        p=X,y(z)
    line(265+110*j,175,282+110*j,175,col,2)
    text(288+110*j,172,name,9,col,True)
text(253,6,"Number of energy shells, with finer spacing and higher cutoff",9,dim,False,"center")
end()

with open("edge.csv") as f:edges=list(csv.DictReader(f))
begin("correlation",469,130)
for i in range(8):
    x=45+52*i
    text(x,10,"1/"+str(2**(i+1)),9,dim,False,"center")
    line(x,24,x,106,grid,.45,True)
for j,(key,col,label) in enumerate([("mixed_J_actual",rust,"Shared bias proportional to radius squared"),("weaker_coupling",green,"Shared bias proportional to radius cubed")]):
    prev=None
    for i,r in enumerate(edges):
        t=abs(float(r[key]))
        p=(45+52*i,26+1780*t)
        if prev:line(*prev,*p,col,1.6)
        disk(*p,3,col)
        prev=p
    text(0 if not j else 469,117,label,9,col,True,"left" if not j else "right")
for t in (0,.01,.02,.03,.04):
    yy=26+1780*t
    text(29,yy-3,f"{t:.2f}",8,dim,False,"right")
end()
