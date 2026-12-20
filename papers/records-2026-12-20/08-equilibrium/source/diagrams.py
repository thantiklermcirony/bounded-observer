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

def table(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def rect(x,y,w,h,fill,r=0):
    c.setFillColor(HexColor(fill))
    c.roundRect(x,y,w,h,r,stroke=0,fill=1)

begin("balance",460,150)
rows=table("collisions")
text(8,136,"Model",10,dim,True)
text(203,136,"Balance",10,dim,True,'center')
text(276,136,"Energy current change",10,dim,True)
for i,(tag,label) in enumerate([('common','Shared rule'),('weak_change','Small deviation'),('same_rest','Same slow motion'),('other_cone','Different speed limits')]):
    ds=[r for r in rows if r['case']==tag]
    rms=math.sqrt(sum(float(r['weight'])*float(r['current_gap'])**2 for r in ds))
    y=108-i*28
    if i%2==0:rect(0,y-8,460,26,'#F0F5F5',3)
    text(8,y,label,11,ink,True)
    disk(185,y+3.4,3.1,green)
    text(194,y,'Pass',10.5,green,True)
    text(302,y,'< 0.00001' if i==0 else f'{rms:.5f}',10.5,green if i==0 else rust,True,'right')
    line(318,y+4,449,y+4,grid,1)
    if i: rect(318,y,131*math.sqrt(rms/.72),8,rust,3)
    else: disk(318,y+4,3,green)
text(8,4,'Weighted RMS change in energy current. Bar lengths show the square root of that change.',9.2,dim)
end()

begin('binary',460,148)
q=table('six')[0]
text(7,133,'One flow, six detector settings',11,ink,True)
text(266,133,'Recovered spatial metric',11,ink,True)
for j,l in enumerate(['X','Y','Z','X + Y','X + Z','Y + Z']):
    y=109-j*18
    text(8,y,l,10,dim,True)
    p=float(q[f'p{j+1}'])
    rect(53,y-1,118,9,grid,2)
    rect(53,y-1,118*p,9,green,2)
    text(181,y,f'{100*p:.2f}%',10,green,True)
for i in range(3):
    for j in range(3):
        x=264+64*j
        y=89-31*i
        val=float(q[f'g{min(i,j)+1}{max(i,j)+1}'])
        rect(x,y,60,27,sea if i==j else pale if val<0 else '#F0F5F5',3)
        text(x+30,y+9,f'{val:.2f}',12,rust if val<0 else green if i==j else ink,True,'center')
text(8,2,'Proportion answering yes',9,dim)
text(266,2,'First location, clear model',9,dim)
end()

begin('sampling',460,178)
text(8,165,'Median error of valid fits',10.5,ink,True)
x0=63
for i in [0,1,2]:
    y=28+55*i
    line(x0,y,440,y)
    text(x0-9,y-3,['0.3%','3%','30%'][i],9,dim,False,'right')
for j,(data,lab,col) in enumerate([(table("match")[:3],'Fixed plane',rust),([r for r in table("hemisphere") if r['index']=='0'][:1],'Slope test',dim),(table('six')[:3],'Six planes',green)]):
    last=None
    for i,n in enumerate([10000,100000,1000000]):
        v=float(data[0]['median_'+str(n)] if j==1 else data[i]['median_valid' if not j else 'median'])
        x=x0+i*155
        y=28+55*math.log10(v/.003)
        if last:line(*last,x,y,col,1.5, j==1)
        disk(x,y,3.1,col)
        if i==2:text(x+11,y-3,lab,10,col,True)
        if not j:text(x,12,['240,000','2.4 million','24 million'][i],9,dim,False,'center')
        last=x,y
text(452,12,'Trials in fit',9,dim,False,'right')
end()
