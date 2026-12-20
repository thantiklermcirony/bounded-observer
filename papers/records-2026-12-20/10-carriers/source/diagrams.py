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

import numpy as np

def rect(x,y,w,h,fill,r=0):
    c.setFillColor(HexColor(fill))
    c.roundRect(x,y,w,h,r,stroke=0,fill=1)
def arrow(x,y,X,Y,col,th=1.8):
    line(x,y,X,Y,col,th)
    a=math.atan2(Y-y,X-x)
    for d in [.54,-.54]:
        line(X,Y,X-7*math.cos(a+d),Y-7*math.sin(a+d),col,th)
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))

begin("carriers",460,157)
for j,(cnt,base,col,bg,tag) in enumerate([(33,1,ink,'#E6EDF0','Pair forbidden'),(34,234,green,sea,'Pair allowed')]):
    rect(base,3,224,150,bg,7)
    text(base+13,131,str(cnt)+' carriers',14,col,True)
    text(base+212,132,tag,10,col,True,'right')
    for k in range(cnt):
        x=base+15+(k%11)*10
        y=102-(k//11)*14
        if k==33:
            x=base+65
        disk(x,y,3.75, rust if k==33 else col)
    if not j:
        for y in [74,88,102]:arrow(base+136,y,base+202,y,col,1.3)
    else:
        for sign in [-1,1]:
            arrow(base+132,88,base+200,88+sign*24,col,1.25)
            disk(base+174,88+sign*5,4.15,rust)
        text(base+185,84,'pair',9.2,rust,True)
    text(base+13,33,'Best energy balance',9.4,dim)
    r=read('bench')[1+j]
    text(base+13,14,'%+.6f units'%float(r['surplus_or_speed_difference']),12,col,True)
end()

begin('memory',460,128)
for j,(label,desc) in enumerate([('Mix','A or B'),('Write','B to bit'),('Show','Copy bit'),('Clear','Undo copy'),('Reset','Undo bit'),('Reverse','Undo mix')]):
    x=3+76*j
    rect(x,62,69,61,sea if j in [1,2] else '#E6EDF0',5)
    text(x+8,107,str(j+1).zfill(2),9,dim,True)
    text(x+8,89,label,11,green if j in [1,2] else ink,True)
    text(x+8,73,desc,9.6,dim)
    if j<5:line(x+69,93,x+76,93,dim,1)
line(419,62,419,41,green,1.2)
line(419,41,37,41,green,1.2)
arrow(37,41,37,61,green,1.2)
text(230,23,'Closed cycle returns both the source and the device',10.3,green,True,'center')
text(230,7,'Keeping a separate copy of the display can change the return.',10,dim,False,'center')
end()

begin('thresholds',460,166)
text(2,152,'Energy remaining after emission',10.5,ink,True)
for i,(lab,col) in enumerate([('One daughter',green),('Charged pair',rust)]):
    x=237+105*i
    line(x,156,x+14,156,col,2)
    text(x+19,152,lab,9.3,col,True)
from threshold import optimum
def xt(p):return 42+397*(p-4)/5
def yt(v):return 29+(v+.9)*74
for v in [-.8,-.4,0,.4,.6]:
    line(42,yt(v),439,yt(v),ink if not v else grid,1 if not v else .55)
    text(34,yt(v)-3,'%g'%v,9.4,dim,False,'right')
for p in range(4,10):
    text(xt(p),16,str(p),9.5,dim,False,'center')
text(239,2,'Initial momentum',10,dim,True,'center')
for n,col in [(1,green),(2,rust)]:
    prev=None
    for p in np.linspace(4,9,251):
        nxt=xt(p),yt(optimum(p,n)[1])
        if prev:line(*prev,*nxt,col,1.7)
        prev=nxt
    q=float(next(z for z in read('threshold') if int(z['daughters'])==n)['P_threshold'])
    disk(xt(q),yt(0),3.3,col)
    line(xt(q),yt(0)-4,xt(q),25,col,.65,True)
    text(xt(q)+5,yt(0)-14,'%.4f'%q,10,col,True)
end()

begin('many',460,166)
text(3,151,'Momentum needed per carrier',11,ink,True)
def yy(p):return 28+(p-2.5)*22
def xx(n):return 36+97*math.log10(n)
for n in [1,10,100,1000,10000]:
    line(xx(n),25,xx(n),137,grid,.5)
    text(xx(n),16,format(n,','),9.4,dim,False,'center')
for p in [3,4,5,6,7]:
    line(36,yy(p),424,yy(p),grid,.5)
    text(29,yy(p)-3,str(p),9.3,dim,False,'right')
line(36,yy(8/3),424,yy(8/3),rust,1,True)
from copies import global_critical
prev=None
for n in np.geomspace(1.,1.e4,250):
    nxt=xx(n),yy(global_critical(n))
    if prev:line(*prev,*nxt,green,1.6)
    prev=nxt
for x in read('copies'):
    n=int(x['copies'])
    if n<=10000 and x['p']=='3.0':
        disk(xx(n),yy(float(x['threshold_per_copy'])),2.2,green)
disk(xx(34),yy(3),3,rust)
line(xx(34),yy(3)+5,xx(34),yy(4.4),rust,.8)
text(xx(34)+4,yy(4.4),'34 carriers at momentum 3',10,ink,True)
text(422,yy(3.4),'Limit  8 / 3',10,rust,True,'right')
text(224,2,'Number of carriers on a logarithmic scale',9.7,dim,True,'center')
end()
