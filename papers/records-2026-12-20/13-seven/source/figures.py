"""Regenerate the three vector figures for the paper."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
import csv
import math
from itertools import product
ink,teal,copper,muted,line,leaf,light=map(C,['#132F3D','#00685F','#A6471F','#425C69','#B4C8C9','#DEEFEB','#EFF4F4'])
def new(name,h):return Canvas(name+'.pdf',pagesize=(462,h),invariant=1)
def text(x,y,s,size=10,color=ink,bold=False,align=0):
    f.setFillColor(color);f.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    [f.drawString,f.drawCentredString,f.drawRightString][align](x,y,s)
def edge(x,y,a,b,color=line,width=1):
    f.setLineWidth(width);f.setStrokeColor(color);f.line(x,y,a,b)
def circle(x,y,r,color,fill=True):
    f.setLineWidth(1.3);f.setFillColor(color);f.setStrokeColor(color);f.circle(x,y,r,stroke=1,fill=int(fill))
def end():f.showPage();f.save()
f=new('seven',169)
def pos(x,y,z):return 25+101*x+58*y,23+28*y+102*z
points=list(product(range(2),repeat=3))
for p in points:
    for q in points:
        if sum(q)==sum(p)+1 and sum(abs(a-b) for a,b in zip(p,q))==1:
            edge(*pos(*p),*pos(*q),line,1.25)
for p in points:
    x,y=pos(*p)
    last=sum(p)==3
    circle(x,y,4.7,copper if last else teal,not last)
    text(x,y+(-16 if p[2]==0 else 8),''.join(map(str,p)),8.6,copper if last else teal,True,1)
text(224,139,'Which momenta to test',13,ink,True)
for i,(a,b) in enumerate([('1','Start at rest.'),('3','Take one step on each axis.'),('3','Combine the axes in pairs.')]):
    y=113-23*i
    circle(232,y+2,7,teal)
    text(232,y-1,a,9,C('#ffffff'),True,1)
    text(249,y-1,b,10.3)
edge(224,49,453,49)
text(224,32,'Reserve the far corner',10.2,copper,True)
text(224,16,'Use it to check the prediction.',10.2)
end()
f=new('miss',137)
rows=list(csv.DictReader(open('six.csv')))[:7]
def column(i):return 135+46*i
labels=['000','100','010','001','110','101','011']
for i,r in enumerate(rows):
    text(column(i),120,labels[i],9.3,teal,True,1)
    text(0,104-i*15.8,'Omit '+labels[i],9.5,ink)
    for k in range(7):
        x=column(k); y=107-i*15.8
        if i==k:
            f.setFillColor(C('#F8EAE1'));f.roundRect(x-21,y-7,42,14,3,fill=1,stroke=0)
            text(x,y-3,('%.4f'%float(r['best_seventh_variance'])),8.2,copper,True,1)
        else: circle(x,y,1.65,teal)
text(0,120,'Six fitted points',9.6,teal,True)
end()
f=new('swap',136)
text(0,117,'Before the exchange',11,ink,True)
text(246,117,'After the exchange',11,ink,True)
for j in [0,1]:
    x=101+j*246
    edge(x,5,x,106,muted,1.3)
    for k,sgn in enumerate([-1,1]):
        c=[teal,copper][k^j]
        y=52+sgn*7
        edge(x-61,y-20*sgn,x+61,y+20*sgn,c,1.7)
        edge(x+61,y+20*sgn,x+51,y+20*sgn,c,1.7)
        edge(x+61,y+20*sgn,x+53,y+13*sgn,c,1.7)
        text(x+71,y+20*sgn-3,'AB'[k^j],11,c,True)
    text(x-5,94,'cut',8,muted,False,2)
end()
