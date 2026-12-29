"""Static vector illustrations for the R380 research paper. ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C

sea,dark,rust,grey,bg="#006D67","#152D3B","#A64D21","#4C626B","#EFF5F2"


def txt(x,y,msg,s=10,c=dark,b=False,align=0):
    p.setFillColor(C(c))
    p.setFont("Helvetica-Bold" if b else "Helvetica",s)
    [p.drawString,p.drawCentredString,p.drawRightString][align](x,y,msg)


def line(x,y,X,Y,col="#A9BDB6",width=1):
    p.setStrokeColor(C(col))
    p.setLineWidth(width)
    p.line(x,y,X,Y)


def dot(x,y,r,col):
    p.setFillColor(C(col))
    p.circle(x,y,r,fill=1,stroke=0)


def canvas(name,h):
    q=Canvas(name+".pdf",pagesize=(450,h),invariant=1)
    q.setFillColor(C(bg))
    q.roundRect(0,0,450,h,7,fill=1,stroke=0)
    return q



p=canvas('positions',134)
txt(14,113,"One intervention, four possible starting times",12,dark,True)
for i in range(4):
    y=87-18*i
    txt(15,y,"Start "+str(i+1),10,grey)
    for h in range(6):
        pulse=i<=h<i+3
        p.setFillColor(C(sea if pulse else '#D8E6E2'))
        p.roundRect(75+48*h,y-3,44,15,3,fill=1,stroke=0)
        txt(97+48*h,y,"V" if pulse else "U",10,"#FFFFFF" if pulse else dark,True,1)
    txt(432,y,'6 calls',10,grey,False,2)
txt(15,10,"Time runs left to right. Each V adds a flip just after the same operation U.",9.8,dark)
p.save()

from math import comb
p=canvas('errors',175)
txt(15,153,"How many hits in 63 rounds?",12,dark,True)
for x,c,label in [(16,sea,"Independent service"),(210,rust,"Finite device at the bound")]:
    dot(x+3,137,3.1,c)
    txt(x+12,133,label,10,c,True)
prob=lambda n,r:comb(63,n)*r**n*(1-r)**(63-n)
for q in [0,.1,.2]:
    y=25+425*q
    line(40,y,435,y)
    txt(34,y-3,'%d%%'%round(q*100),9,grey,False,2)
for n in range(25):
    x=49+15.65*n
    for c,r,dx in [(sea,1/16,-3.3),(rust,1/5,3.3)]:
        a=prob(n,r)
        p.setFillColor(C(c))
        p.rect(x+dx-2.8,25,5.6,425*a,fill=1,stroke=0)
    if n%2==0:txt(x,10,str(n),9,dark,False,1)
x=49+15.65*7.5
p.setDash(3,2)
line(x,23,x,120,dark,1.1)
p.setDash()
txt(x+6,111,"8 or more",10,dark,True)
txt(434,113,"Counts above 24 omitted",8.8,grey,False,2)
p.save()

p=canvas("limits",133)
txt(15,112,"One fixed binary test, hidden dimension at most four",12,dark,True)
for y,l,h in [(76,"Dephasing",14),(46,"Replacement",30)]:
    txt(14,y,l,10,dark,True)
    for a,b,c in [(1,4,rust),(5,h-1,'#BDCEC9'),(h,30,sea)]:
        p.setFillColor(C(c))
        p.roundRect(100+11*(a-1),y-5,(b-a+1)*11-1+(10 if a==30 else 0),18,2,fill=1,stroke=0)
    txt(122,y,"1 - 4",9,'#FFFFFF',True,1)
    txt(100+11*(h-1)+(10 if h==30 else 14),y,str(h),8,'#FFFFFF',True,1)
    txt((144+100+11*(h-1))/2,y,"5 - "+str(h-1),9,dark,True,1)
for x,c,label in [(14,rust,"Can always be fooled"),(171,'#95ACA5',"Undetermined"),(300,sea,"Test guaranteed")]:
    dot(x+4,17,4,c)
    txt(x+14,14,label,10,dark)
p.save()
