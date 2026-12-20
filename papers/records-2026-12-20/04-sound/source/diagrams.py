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


def trace(xx,yy,col,w=1.7,dash=False):
    c.setLineWidth(w)
    c.setStrokeColor(HexColor(col))
    if dash:c.setDash(3,2)
    p=c.beginPath()
    p.moveTo(xx[0],yy[0])
    for x,y in zip(xx[1:],yy[1:]):p.lineTo(x,y)
    c.drawPath(p)
    c.setDash()


def pulses():
    with open("traces.csv") as f:
        data=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(f)]
    begin('outward',500,200)
    def X(x):return 250+38*x
    for x in (-6,-4,-2,0,2,4,6):
        line(X(x),29,X(x),172,dim if not x else grid,.8,True)
        text(X(x),15,str(x),9,dim,False,'center')
    text(250,1,'Distance along the fluid, in local units',10,dim,True,'center')
    for eta,y0,col,title in [(0,112,green,'Equal speeds'),(8,29,rust,'Different speeds')]:
        seq=[r for r in data if r['eta']==eta and r['proper_time']==8 and abs(r['cell_x'])<6]
        xx=[X(r['cell_x']) for r in seq]
        yy=[y0+94*r['delta_log_n'] for r in seq]
        line(22,y0,478,y0)
        trace(xx,yy,col,2)
        text(22,y0+66,title,11,col,True)
        for sign in (-1,1):
            k=max((j for j,x in enumerate(xx) if (x-250)*sign>0),key=lambda j:yy[j])
            disk(xx[k],yy[k],2.5,col)
            text(xx[k]-sign*16,yy[k]-6,f"{seq[k]['cell_x']:+.2f}",10,ink,True,'right' if sign>0 else 'left')
    text(250,184,'Pulse starts here',9,dim,True,'center')
    end()


def paths():
    with open("loss.csv") as f:
        data=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(f)]
    begin('speeds',500,184)
    for x0,series,lo,hi,ticks,title in [(37,[('right',green,1),('left',rust,-1)],.38,.70,[.4,.5,.6,.7],'Speed in each direction'),
        (292,[('trace',ink,1)],0,.3,[0,.1,.2,.3],'Difference of speeds')]:
        def Y(v):return 35+(v-lo)*110/(hi-lo)
        def X(v):return x0+186*v
        text(x0,164,title,11,ink,True)
        for y in ticks:
            text(x0-7,Y(y)-3,f'{y:.1f}',9,dim,False,'right')
            line(x0,Y(y),x0+186,Y(y))
        for t in (0,.25,.5,.75,1):
            text(X(t),21,f"{t:g}",9,dim,False,'center')
            line(X(t),35,X(t),145,grid,.4)
        for key,col,m in series:
            trace([X(r['t']) for r in data],[Y(r[key]*m) for r in data],col,1.8)
        if x0==37:
            text(46,112,'Outward',10,green,True)
            text(46,59,'Inward',10,rust,True)
        else:
            with open("path.csv") as f:
                nodes=[r for r in csv.DictReader(f) if r['J']=='4096' and r['eta']=='8.0']
            assert len(nodes)==4
            for r in nodes:
                disk(X(float(r['t'])),Y(float(r['right'])+float(r['left'])),3.9,ink,'#ffffff',1)
        text(x0+93,4,'Fraction of final velocity',9,dim,True,'center')
    end()


def bands():
    begin('channels',500,160)
    for x0,vals,title in [(10,[.534522,-.534522],'Two visible channels'),(265,[.655285,-.407313,-.247972],'One extra channel')]:
        text(x0,143,title,11,ink,True)
        x=x0+104
        line(x,26,x,130,dim,.6,True)
        for k,v in enumerate(vals):
            y=114-34*k
            col=[green,rust,dim][k]
            w=v*125
            line(x,y,x+w,y,col,4.5)
            disk(x+w,y,4,col)
            text(x+w+math.copysign(8,v),y-3,f"{v:+.3f}",10,col,True,'left' if v>0 else 'right')
        text(x0,6,'Total drift   0' if len(vals)==2 else 'Visible drift   +0.248     /     Total   0',10,ink,True)
        if len(vals)==3:text(x+9,43,"Unobserved",9,dim,True)
    line(243,14,243,151)
    end()


if __name__=='__main__':
    pulses()
    paths()
    bands()
    print("Pulse profiles, state path and channel velocities drawn.")
