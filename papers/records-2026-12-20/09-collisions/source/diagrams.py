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
begin('parcel',460,154)
for i,lab in enumerate(['Before the collision','After the collision']):
    x=235*i
    col=green if not i else rust
    rect(x,2,225,150,sea if not i else pale,8)
    text(x+13,132,lab,12.5,col,True)
    for n in [0,1]:
        y=105-32*n
        disk(x+30,y,12,col)
        text(x+30,y-4,str([3,1][n] if not i else 2),11,'#ffffff',True,'center')
        if not i:
            if not n:arrow(x+49,y,x+134,y,col)
            else:text(x+49,y-3,'at rest',10,dim)
        else:
            arrow(x+49,y,x+91.5,y+(1-2*n)*22,col)
        text(x+207,y-4,(['3 x 2 = 6','1 x 0 = 0'] if not i else ['2 x 1 = 2','2 x 1 = 2'])[n],10.5,col,True,'right')
    line(x+12,50,x+211,50,col,.55)
    text(x+13,33,'Energy   4      Momentum   2',10.5,ink)
    text(x+13,13,'Energy current      '+str(6-2*i),13,col,True)
end()

begin('echo',460,159)
text(9,143,'What the three tests see',11,ink,True)
for j,(label,col) in enumerate([('Round trip',ink),('Final label',rust),('Hidden tick',green)]):
    x=178+j*94
    line(x,146,x+11,146,col,2)
    text(x+16,143,label,9.4,col,True)
def yt(y):return 26+96*y
def xt(x):return 38+395*x/90
for y in [0,.25,.5,.75,1]:
    line(38,yt(y),433,yt(y),grid,.55)
    text(30,yt(y)-3,"%g"%y,9,dim,False,'right')
for deg in [0,15,30,45,60,75,90]:
    text(xt(deg),13,str(deg),9,dim,False,'center')
text(233,2,'Mixing angle in degrees',9,dim,False,'center')
for j,(key,col) in enumerate([('F_echo',ink),('F_label',rust),('QFI_tick_hidden',green)]):
    prev=None
    for x in np.linspace(0,90,181):
        y=[1,math.cos(math.radians(2*x))**2,math.cos(math.radians(x))**2][j]
        p=xt(x),yt(y)
        if prev:line(*prev,*p,col,1.6)
        prev=p
    for r in read('shell'):
        if r['test']=='doublet' and float(r['tilt'])==0:
            disk(xt(float(r['degrees'])),yt(float(r[key])),2.7,col)
end()

begin('four',460,165)
for j in (0,1):
    x=103+236*j
    rect(x-100,2,214,161,sea if j==0 else pale,7)
    text(x-88,144,['Quadratic speed law','Square of allowed velocities'][j],11,ink,True)
    if not j:disk(x,83,42,'#ffffff',green,1.25)
    else:
        rect(x-42,41,84,84,'#ffffff')
        for v in [-42,42]:
            line(x-42,83+v,x+42,83+v,rust,1.3)
            line(x+v,41,x+v,125,rust,1.3)
    for k in range(4):
        co,si=math.cos(k*math.pi/4),math.sin(k*math.pi/4)
        scale=42/(max(abs(co),abs(si)) if j else 1)
        line(x-co*scale,83-si*scale,x+co*scale,83+si*scale,dim,.7,True)
        for d in [-1,1]:disk(x+d*co*scale,83+d*si*scale,2.65,rust if j and k%2 else green)
    text(x+7,17,['Axes   1 + 1     Diagonals   1 + 1','Axes   1 + 1     Diagonals   2 + 2'][j],10.5,ink,True,'center')
end()

begin('onset',460,190)
e=math.hypot(1.,1.6)
onset=1+e/2*math.sqrt(1+16/(4-e**2))
def sx(q):return 43+(q-4)*28
def sy(y):return 31+(y+.60)*175
text(2,177,'Energy left after emission',11,ink,True)
line(218,181,230,181,rust,2)
text(235,177,'Slower daughter',9.6,rust,True)
line(335,181,347,181,green,2)
text(352,177,'Common speed',9.6,green,True)
rect(sx(4),sy(0),392,sy(.14)-sy(0),pale)
for y in [-.6,-.4,-.2,0,.1]:
    line(43,sy(y),435,sy(y),grid if y else ink,.52 if y else 1)
    text(36,sy(y)-3,'%g'%y,9.3,dim,False,'right')
for q in range(4,19,2):
    text(sx(q),17,str(q),9.5,dim,False,'center')
text(237,3,'Initial momentum Q',9.8,dim,True,'center')
for label,m,col in [('shared',math.sqrt(5),green),('slower',e,rust)]:
    prev=None
    for q in np.linspace(4.,18.,251):
        nxt=sx(q),sy(math.hypot(2,q)-math.hypot(2,q-2)-m)
        if prev:line(*prev,*nxt,col,1.7)
        prev=nxt
    for row in read('recoil'):
        if row['model']==label and float(row['r'])==2 and float(row['nx'])==1 and 4<=float(row['Q'])<=18:
            disk(sx(float(row['Q'])),sy(float(row['surplus'])),2.8,col)
line(sx(onset),sy(0),sx(onset),sy(-.6),rust,.8,True)
disk(sx(onset),sy(0),3.1,rust)
text(sx(onset)+6,sy(-.1),'First surplus just above Q = 6.7666',10,rust,True)
end()
