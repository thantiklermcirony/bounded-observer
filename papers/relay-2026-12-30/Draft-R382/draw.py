"""Static vector illustrations for the R382 research paper. ReportLab."""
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



from math import cos, sin, pi, exp

p=canvas("sample",194)
txt(16,172,"What a clock records",13,dark,True)
txt(434,173,"Weak step  /  one mode",10,grey,False,2)
x0,y0=45,40
X=lambda t:x0+t*123
Y=lambda y:y0+y*54
for i in range(3):
    line(X(0),Y(i),X(3),Y(i))
    txt(32,Y(i)-3,str(i),10,grey,False,2)
for i,lab in enumerate(["0","T","2T","3T"]):
    line(X(i),Y(0),X(i),Y(2),width=.6)
    txt(X(i),24,lab,10,grey,False,1)
for k,col in enumerate((sea,rust)):
    p.setDash([] if not k else [4,2])
    path=p.beginPath()
    for i in range(1201):
        t=i/400
        y=1-sum(cos((3+2*j)*pi*t/2)*[1,5,10,10,5,1][j] for j in range(k,6,2))/16
        (path.lineTo if i else path.moveTo)(X(t),Y(y))
    p.setStrokeColor(C(col))
    p.setLineWidth(1.35)
    p.drawPath(path)
p.setDash([])
for i,j in enumerate((0,1,2,1)): dot(X(i),Y(j),3.3,dark)
txt(15,7,"Even bank",9,sea,True)
txt(78,7,"Odd bank (dashed)",9,rust,True)
txt(434,7,"Dots show the identical samples. Unit = time average.",9,grey,False,2)
p.save()

p=canvas("floor",149)
txt(14,128,"The shortest allowed wait for half the average",12,dark,True)
txt(14,110,"Normalized to the first wavelength. The lower bound grows quadratically.",10,grey)
for i in range(4):
    y=86-i*21
    txt(14,y,str(2**i)+" x length",10,dark)
    line(91,y+2,91+4.7*4**i,y+2,sea,7)
    txt(101+4.7*4**i,y-1,str(4**i)+" x",10,sea,True)
txt(14,7,"Silent uniform drive, gain at least c / p and variation at most C p. Here p scales as length to -2.",9,grey)
p.save()

p=canvas("vote",164)
txt(15,142,"A different question at the same tick",12,dark,True)
txt(435,142,"Predicted sign",10,grey,False,2)
for k,col in enumerate((sea,rust)):
    y=102-48*k
    txt(15,y,["Even","Odd"][k],11,col,True)
    x=65
    for index,cnt in enumerate([[6,140,110],[50,180,26]][k]):
        w=cnt*1.13
        p.setFillColor(C(col))
        p.rect(x,y-5,w-1.3,19,stroke=0,fill=1)
        if w>25:txt(x+w/2,y+1,str(cnt),10,"#FFFFFF",True,1)
        else:txt(x+w/2,y+18,str(cnt),9,col,True,1)
        x+=w
    txt(435,y,["Negative","Positive"][k],11,col,True,2)
    txt(65,y-18,["Layer rates     3/8,  7/8,  11/8","Layer rates     5/8,  9/8,  13/8"][k],10,grey)
txt(15,10,"Bar segments count preparations, ordered by rate. Each bank contains 256 layers.",10,grey)
p.save()

p=canvas("bound",165)
txt(16,143,"Conservative upper limit on each decision error",12,dark,True)
for i in range(5):
    y=115-i*20
    n=64*(i+1)
    txt(16,y,str(n)+" layers",10,dark)
    val=exp(-n*.16**2/2)
    col=sea if i>=3 else grey
    line(90,y+3,90+625*val,y+3,col,8)
    txt(101+625*val,y,"%.2f%%"%(100*val),10,col,True)
txt(16,9,"Conditional correct-vote probability at least 0.58. Tied decisions count as errors.",9,grey)
p.save()
