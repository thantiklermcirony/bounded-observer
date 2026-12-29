"""Static vector illustrations for the R383 research paper. ReportLab."""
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




from reader import np,series
p=canvas('layout',169)
txt(15,148,'One occupied site supplies the energy',12,dark,True)
txt(15,124,'Source',10,grey)
line(37,100,142,100,dark,2)
dot(37,100,8,rust)
line(142,100,193,126,sea,2)
line(142,100,193,74,sea,2)
line(193,126,193,74,sea,2)
line(142,100,142,40,grey,1.5)
line(142,40,205,40,grey,1.5)
line(205,40,193,74,grey,1.5)
line(42,40,142,40,grey,2)
for x in range(42,143,25):dot(x,40,5,rust if x==42 else dark)
for x,y in [(142,100),(193,74),(193,126)]:dot(x,y,6,sea)
txt(157,96,'D',11,sea,True)
txt(15,13,'Hidden chain',10,dark,True)
txt(89,13,'The last bond and site can change.',9,grey)
for y,lab,col in [(126,'Arm 1',sea),(74,'Arm 2',rust)]:
    line(193,y,387,y,col,2)
    for x in range(274,389,22):dot(x,y,4.8,col)
    txt(399,y-4,lab,11,col,True)
p.setStrokeColor(C(dark))
p.setFillColor(C('#FFFFFF'))
p.roundRect(216,85,49,29,4,fill=1,stroke=1)
txt(240,96,'0, 1, 2',11,dark,True,1)
line(240,114,240,126,dark)
line(240,85,240,74,dark)
txt(270,95,'Local memory',10,dark,True)
txt(433,37,'The first outward hop',10,grey,False,2)
txt(433,23,'writes the arm number.',10,grey,False,2)
p.save()

p=canvas('trace',198)
txt(15,176,'Reading the memory at one chosen time',12,dark,True)
txt(434,176,'Four hidden sites',10,grey,False,2)
x=lambda t:43+t*1.24
y=lambda v:43+111*v
p.setFillColor(C('#D0E8E2'))
p.rect(x(66),43,x(144)-x(66),111,fill=1,stroke=0)
for j in (0,.5,1):
    line(43,y(j),x(310),y(j))
    txt(34,y(j)-3,str(j),10,grey,False,2)
ts=np.linspace(0,310,621)
for case,col in [(0,sea),(1,rust)]:
    d,r,ok=series(4,case,170,.18,ts)
    path=p.beginPath()
    for j,t in enumerate(ts):
        (path.lineTo if j else path.moveTo)(x(t),y(d[r,j]))
    p.setStrokeColor(C(col))
    p.setDash([3,2] if case else [])
    p.setLineWidth(1.6)
    p.drawPath(path)
    p.setDash([])
for j in (0,66,144,220,310):
    txt(x(j),29,str(j),9,grey,False,1)
txt(15,9,'Off resonance',9,sea,True)
txt(93,9,'Pole (dashed)',9,rust,True)
txt(435,9,'Shading marks times 66 to 144. Model units.',9,grey,False,2)
p.save()

p=canvas('times',143)
txt(15,122,'How the waiting time grows',12,dark,True)
txt(436,122,'Long wavelengths',10,grey,False,2)
for j in range(4):
    y=98-21*j
    txt(17,y-3,str(2**j)+' x length',10,dark)
    for k,v in enumerate((2**j,4**j)):
        line(89,y+3-7*k,89+4.95*v,y+3-7*k,[sea,rust][k],5)
        txt(95+4.95*v,y-7*k,str(v),8,[sea,rust][k],True)
txt(15,9,'Wave time',10,sea,True)
txt(90,9,'Exchange time',10,rust,True)
txt(436,9,'Relative scaling, each starting at one.',9,grey,False,2)
p.save()

p=canvas('parity',142)
txt(15,119,'How often does the negative sign appear?',12,dark,True)
txt(435,119,'Per 100,000 trials',9,grey,False,2)
for k,(name,val,col,lab) in enumerate((('Fast field',225,sea,'more than 225'),('Slow field',3.1,rust,'fewer than 3.1'))):
    yt=87-k*29
    txt(16,yt-3,name,11,dark,True)
    line(94,yt,94+val,yt,col,10)
    txt(104+val,yt-3,lab,10,col,True)
txt(15,29,'These bounds on expected counts come from the two models.',10,grey)
txt(15,13,'The same weak control acts on one calibrated mode in both cases.',10,grey)
p.save()
