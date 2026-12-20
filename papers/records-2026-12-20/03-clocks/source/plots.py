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

def star():
    with open('shells.csv') as f:
        rows=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(f) if r['J']=='128']
    low=min(rows,key=lambda r:r['R'])
    print('Sampled minimum and clocks',low['R'],low['t'],[r['inner_clock'] for r in [rows[0],low,rows[-1]]])
    begin("motion",500,214)
    def X(t):return 50+54*t
    for v in range(9):
        text(X(v),19,str(v),9,dim,False,"center")
        line(X(v),31,X(v),94)
        line(X(v),128,X(v),191)
    text(266,3,"Elapsed time on the surface clock",10,ink,True,'center')
    for key,col,top,lo,hi,tick,name in [
        ('R',green,191,.82,.89,[.82,.84,.86,.88],'Radius of the surface'),
        ('inner_clock',rust,94,.68,.74,[.68,.70,.72,.74],'Inner clock rate relative to the surface')]:
        def Y(z):return top-63+63*(z-lo)/(hi-lo)
        text(50,top+9,name,11,col,True)
        for v in tick:
            text(41,Y(v)-3,f'{v:.2f}',9,dim,False,"right")
            line(50,Y(v),482,Y(v))
        line(X(low['t']),top-63,X(low['t']),top,dim,.8,True)
        for a,b in zip(rows,rows[1:]):
            line(X(a['t']),Y(a[key]),X(b['t']),Y(b[key]),col,2.15)
        for point in (rows[0],rows[-1],low):
            disk(X(point['t']),Y(point[key]),3.1,col,"#ffffff",.75)
    text(X(3.8)+7,178,"Smallest sampled radius",9,ink,True)
    text(X(3.8)+7,166,"0.8275 at time 3.8",9,dim)
    end()


def arrow(x,y,X,Y,col=green):
    line(x,y,X,Y,col,1.6)
    a=math.atan2(Y-y,X-x)
    for d in (a-.52,a+.52):
        line(X,Y,X-5*math.cos(d),Y-5*math.sin(d),col,1.6)


def faces():
    begin('faces',500,127)
    text(10,112,"Alternating clock advances",11,ink,True)
    for j in range(6):
        x=48+j*80
        for y in (76,32):
            if j<5:line(x,y,x+80,y,grid,1.4)
            disk(x,y,5,green if j%2==0 else rust)
        text(x,89,'A' if j%2==0 else 'B',10,green if j%2==0 else rust,True,'center')
        if j==5:continue
        line(x+40,67,x+40,85,ink,2)
        v=18*(-1)**j
        line(x+40,23,x+40,41,dim,.8,True)
        line(x+40+v,23,x+40+v,41,ink,2)
        arrow(x+40,32,x+40+v,32,ink)
    text(10,52,'Difference between the two orders',10,dim,True)
    text(10,4,'Dots mark cell centres. Bars mark shared boundaries. Dashes show the old positions.',10,dim)
    end()


def echo():
    begin("echo",500,172)
    for x,label in ((37,'Inside'),(140,'Your clock'),(243,'Outside')):
        line(x,15,x,160,grid,1.3)
        text(x,3,label,10,ink,True,'center')
    for a,b in [((140,16),(37,52)),((37,52),(140,88)),((140,88),(243,124)),((243,124),(140,160))]:
        arrow(*a,*b,green)
    for x,y in [(140,16),(140,88),(140,160)]:disk(x,y,3.6,green)
    for x,y in [(37,52),(243,124)]:disk(x,y,4.5,rust)
    for y,t in [(13,'Start'),(85,'Now'),(157,'Finish')]:text(150,y,t,10,ink,True)
    text(45,70,"Area 1",9,rust,True)
    text(204,103,"Area 2",9,rust,True)
    line(274,8,274,165)
    for y,main,body in [(147,'1    Send inward','The inner shell reports its area.'),
                        (95,'2    Receive and send outward','The outer shell reports its area.'),
                        (43,'3    Receive the second reply','Read elapsed time on one clock.')]:
        text(291,y,main,11,green,True)
        text(291,y-17,body,10,dim)
    end()


if __name__=='__main__':
    star()
    faces()
    echo()
