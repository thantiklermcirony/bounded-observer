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

begin('sides',460,157)
for i,(w,t,col,bg,result) in enumerate([('A','The extra record repeats',green,sea,'0.00%'),('B','The extra record changes',rust,pale,'7.47%')]):
    x=230*i+3
    c.setFillColor(HexColor(bg)); c.roundRect(x,3,223,151,9,stroke=0,fill=1)
    text(x+12,133,w+'    '+t,11,col,True)
    a=x+30; b=44
    line(a,b,a+57,b,ink,1.4);line(a,b,a,b+57,ink,1.4)
    line(a,b+57,a+57,b,col,1.8,True)
    for dx,dy,l in [(0,0,'O'),(57,0,'X'),(0,57,'Y')]:
        disk(a+dx,b+dy,4,ink if not dx+dy else col)
        text(a+dx+(-9 if not dx else 9),b+dy-4,l,10,ink,True,'right' if not dx else 'left')
    text(x+121,93,'X to Y',10,dim)
    text(x+120,69,result,19,col,True)
    text(x+121,54,'mismatch',10,dim)
    text(x+12,15,'O to X and O to Y agree in A and B',10,ink)
end()

begin('precision',460,178)
data=list(csv.DictReader(open('twins.csv')))
for z,(tag,title) in enumerate([('plus','A    Positive curvature'),('minus','B    Negative curvature')]):
    x=34+231*z
    text(x-26,163,title,11,ink,True)
    for i in range(6):
        y=143-20*i
        line(x,y,x+178,y,grid,.6)
        text(x-6,y-3,['1','0.1','.01','.001','1e-4','1e-5'][i],9,dim,False,'right')
    rr=[r for r in data if r['world']==tag]
    for i,r in enumerate(rr):
        text(x+i*35.6,29,("%g"%float(r['step'])).lstrip('0'),8.5,dim,False,'center')
    for j,(nm,col) in enumerate([('gram',green),('design',rust),('area',ink)]):
        last=None
        for i,r in enumerate(rr):
            p=(x+i*35.6,143+20*math.log10(abs(float(r[nm])-float(r['truth']))))
            if last:line(*last,*p,col,1.45,j==1)
            disk(*p,2.15,col)
            last=p
text(9,7,'Absolute error in J  /  step size',9.5,dim,True)
for x,col,nm in [(175,green,'19 points'),(265,rust,'14 directions'),(367,ink,'Fixed volume')]:
    line(x,10,x+13,10,col,1.7,col==rust);text(x+18,7,nm,9.5,col,True)
end()

begin('links',460,126)
for i,(name,t,col,bg) in enumerate([("Chain","Two updates to the far end",green,sea),("Shortcut","One update to the far end",rust,pale)]):
    x=230*i+3
    c.setFillColor(HexColor(bg)); c.roundRect(x,3,223,120,9,stroke=0,fill=1)
    text(x+12,103,name,11,col,True)
    text(x+12,14,t,10,ink)
    if i:
        c.setStrokeColor(HexColor(col)); c.setLineWidth(1.7)
        c.bezier(x+37,59,x+45,105,x+177,105,x+186,59)
    line(x+37,59,x+186,59,ink,1.8)
    for k in range(3):
        xx=x+37+74.5*k
        disk(xx,59,11,col if k==1 else ink)
        text(xx,55,str(k),11,'#ffffff',True,'center')
    text(x+111.5,35,'read here',9.5,col,True,'center')
end()

begin('sampling',460,182)
rows=list(csv.DictReader(open('shots.csv')))
def y(v):return 29+139*v
text(8,169,'Estimated influence from site 0 to site 2',10.5,ink,True)
for x,col,nm in [(286,green,'Chain'),(366,rust,'Shortcut')]:
    disk(x,172,3,col);text(x+9,169,nm,10,col,True)
for v in [0,.2,.4,.6,.8]:
    line(34,y(v),449,y(v))
    text(26,y(v)-3,'%g'%v,9,dim,False,'right')
for j,(tag,col) in enumerate([('chain',green),('shortcut',rust)]):
    last=None
    for i,N in enumerate([128,512,2048,8192,32768]):
        values=[float(r['fit']) for r in rows if r['world']==tag and int(r['repetitions_per_cell'])==N]
        a,m,b=np.quantile(values,[.05,.5,.95])
        xx=60+89*i
        if not j:text(xx,15,f'{N:,}',9,dim,False,'center')
        xx+=(-4 if not j else 4)
        line(xx,y(a),xx,y(b),col,1.2)
        for v in [a,b]:line(xx-4,y(v),xx+4,y(v),col,1.2)
        if last:line(*last,xx,y(m),col,1.5)
        disk(xx,y(m),3,col)
        last=xx,y(m)
text(234,2,'Repetitions per input and duration',9,dim,False,'center')
end()
