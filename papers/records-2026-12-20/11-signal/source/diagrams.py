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

begin('race',460,166)
v=.3
T=1/(.8-v)+1/(1+v)
for j in [0,1]:
    x=233*j+1
    a,b=[(.8,1.),(1.,.8)][j]
    out=1/(a-v)
    back=out+1/(b+v)
    rect(x,2,224,162,'#F0F5F6',6)
    text(x+10,146,['Record out, pulse back','Pulse out, record back'][j],11.2,ink,True)
    start=x+16;finish=x+204
    tx=lambda t:start+(finish-start)*t/T
    def yy(y):return 44+45*y
    for y,tag in [(0,'A'),(1,'B')]:
        line(start,yy(y),finish,yy(y+v*T),dim,.85,True)
        text(start-10,yy(y)-3,tag,9,dim,True)
    color,other=[(rust,green),(green,rust)][j]
    line(start,yy(0),tx(out),yy(1+out*v),color,2.5)
    line(tx(out),yy(1+out*v),tx(back),yy(back*v),other,2.5)
    for t,pos in [(0,0),(out,1+out*v),(back,back*v)]:
        disk(tx(t),yy(pos),3.2,ink)
    line(tx(back),yy(back*v)-4,tx(back),33,ink,.6,True)
    text(x+11,14,'Elapsed time',10,dim)
    text(x+211,13,'%.4f'%back,12.5,ink,True,'right')
end()

begin('chain',460,147)
text(4,131,'Speed after each doubling',11,ink,True)
def xs(n):return 35+77*n
def ys(v):return 21+94*v
for i in [0,.4,.8,1]:
    line(35,ys(i),448,ys(i),rust if i==.8 else grid,1 if i==.8 else .6,i==.8)
    text(28,ys(i)-3,'%g'%i,9.5,dim,False,'right')
text(40,ys(.8)+4,'Protected limit   0.8',9.2,rust,True)
for n in range(6):
    v=(2**n-1)/(2**n+1)
    col=green if n<=3 else rust
    p=xs(n),ys(v)
    if n:line(*prior,*p,col,1.7,n>3)
    disk(*p,3,col)
    text(xs(n),6,'Start' if n==0 else str(n),9.4,dim,False,'center')
    if n: text(xs(n),min(ys(v)-14,ys(.8)-16),'%.3f'%v,9.5,col,True,'center')
    prior=p
end()

begin('hybrid',460,158)
from hybrid import bands
text(3,143,'Packet speed',11,ink,True)
for j,(lab,col) in enumerate([('Upper branch',rust),('Lower branch',green)]):
    x=220+117*j
    line(x,147,x+12,147,col,1.8)
    text(x+17,143,lab,9.6,col,True)
def xp(p):return 33+409*p/16
def yv(v):return 26+100*v
for v in [0,.4,.8,1]:
    line(33,yv(v),442,yv(v),dim if v==.8 else grid,.7,v==.8)
    text(24,yv(v)-3,'%g'%v,9.5,dim,False,'right')
for x in range(0,17,2):
    text(xp(x),14,str(x),9,dim,False,'center')
for j,col in enumerate([green,rust]):
    prev=None
    for p in np.linspace(0,16,401):
        point=xp(p),yv(bands(p)[1][j])
        if prev:line(*prev,*point,col,1.65)
        prev=point
    for z in read('hybrid'):
        if float(z['p'])<=16:
            disk(xp(float(z['p'])),yv(float(z[['v_low','v_high'][j]])),2.3,col)
text(229,2,'Momentum',10,dim,True,'center')
end()

begin('walk',460,167)
text(2,152,'Independent launches for 90% accuracy',11,ink,True)
rows=read('walk')
def xt(n):return 40+390*math.log(n/10,2)/10
def yt(y):return 29+100*math.log10(y)/3
for y in [1,10,100,1000]:
    line(40,yt(y),431,yt(y),grid,.6)
    text(33,yt(y)-3,'%d'%y,9.2,dim,False,'right')
for j in range(0,11,2):
    n=10*2**j
    text(xt(n),15,format(n,','),9.5,dim,False,'center')
for key,col in [('site_trials_90',green),('wide_trials_90',rust)]:
    prior=None
    for m in rows:
        point=xt(float(m['ticks'])),yt(float(m[key]))
        if prior:line(*prior,*point,col,1.7)
        disk(*point,2.75,col)
        prior=point
text(65,119,'One site at 0.6 times the tick count',10,green,True)
text(409,yt(3)+5,'All sites from 0.4 times the tick count',9.7,rust,True,'right')
text(430,132,'611',10,green,True,'right')
text(233,2,'Ticks',10,dim,True,'center')
end()
