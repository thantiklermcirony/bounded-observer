"""Vector illustrations for R368. Build in a temporary directory."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
ink="#142D40";teal="#006D67";pale="#E6F3F1";rust="#A24421";gray="#456578"
def paint(c,x,y,t,s=12,col=ink,font="Helvetica-Bold"):
    c.setFillColor(HexColor(col));c.setFont(font,s);c.drawCentredString(x,y,t)
def line(c,x,y,u,v,color=gray,w=2):
    c.setStrokeColor(HexColor(color));c.setLineWidth(w);c.line(x,y,u,v)
def dot(c,x,y,t,h=teal):
    c.setFillColor(HexColor(h));c.circle(x,y,13,fill=1,stroke=0)
    paint(c,x,y-4,t,12,"#FFFFFF")
def label(c,x,y,w,t,col=pale):
    c.setFillColor(HexColor(col));c.roundRect(x,y,w,32,5,stroke=0,fill=1)
    paint(c,x+w/2,y+11,t,12)
def hardware():
    c=Canvas("figure.pdf",pagesize=(560,147),invariant=1)
    paint(c,88,132,"ONE EXPOSED QUBIT",11,teal)
    for a,b in [(0,1),(1,2),(1,3),(2,3),(3,4)]:
        q=[(26,76),(73,76),(118,103),(118,52),(167,68)]
        line(c,*q[a],*q[b],gray)
    for i,(x,y) in enumerate(q):dot(c,x,y,"?" if i else "Z",gray if i else teal)
    paint(c,88,12,"Hidden wiring",12)
    line(c,205,6,205,139,"#CCCCCC",.65)
    paint(c,389,132,"TWO READS FOR THE NETWORK",11,teal)
    for y in [100,45]:
        label(c,221,y-16,60,"Read")
        line(c,282,y,490,y)
        label(c,492,y-16,60,"Read")
    label(c,307,84,156,"Switches and waits","#EAF0F4")
    label(c,303,29,44,"W","#EAF0F4")
    label(c,356,29,62,"Read","#FAEADD")
    label(c,427,29,44,"V","#EAF0F4")
    paint(c,387,6,"THIRD READ FOR THE DETECTOR",11,rust)
    c.save()
def twin():
    c=Canvas("twins.pdf",pagesize=(560,146),invariant=1)
    paint(c,138,128,"TWO DIFFERENT NETWORKS",11,teal)
    for x in (60,202):
        line(c,x-25,82,x+20,82);dot(c,x-25,82,"0");dot(c,x+20,82,"1",gray)
    line(c,177,69,177,50,rust);dot(c,177,37,"2",rust)
    paint(c,64,7,"Source",11);paint(c,191,7,"Rival",11)
    line(c,269,7,269,138,"#CCCCCC",.75)
    paint(c,417,128,"CORRELATION AT ONE WAIT",11,teal)
    for i,(a,b) in enumerate([(.94506686,.94506686),(.23056077,.04298844)]):
        y=101-53*i
        paint(c,297,y-11,"ZX"[i],14,ink)
        for j,p in enumerate([a,b]):
            colour=teal if j==0 else rust
            line(c,325,y-j*16,325+172*p,y-j*16,colour,8)
            paint(c,522,y-j*16-4,"%.3f"%p,11,colour)
    paint(c,381,3,"Source",11,teal);paint(c,458,3,"Rival",11,rust)
    c.save()
if __name__=="__main__":hardware();twin()
