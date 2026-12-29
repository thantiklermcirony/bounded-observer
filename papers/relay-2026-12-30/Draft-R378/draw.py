"""Static vector illustrations for the R378 research paper. ReportLab."""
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


p=canvas('votes',140)
txt(16,118,"Five positive votes under a reversible model",12,dark,True)
for y,label,value,col in [(88,"One persistent hidden sign",.5,rust),(57,"Four controlled waits",.047275543213,sea),(26,"Five independent starts",1/32,sea)]:
    txt(16,y-3.5,label,10,dark,True)
    line(182,y,396,y,"#DCE6E3",10)
    line(182,y,182+428*value,y,col,10)
    txt(440,y-3.5,"%.3f%%"%(100*value),9,col,True,2)
line(182+428*.05,13,182+428*.05,102,dark,.85)
txt(210,100,"5% ceiling",8,grey)
p.save()

p=canvas('ring',143)
txt(14,120,"Four sites",11,dark,True)
for a,b,c,d in [(74,96,138,96),(138,96,138,29),(138,29,74,29),(74,29,74,96)]:
    line(a,b,c,d,sea,1.8)
    x,y=(a+c)/2,(b+d)/2
    u,v=(c-a)/64,(d-b)/67
    for sign in [-1,1]:
        line(x+3*u,y+3*v,x-2*u+3*sign*v,y-2*v+3*sign*u,sea,1.4)
for x,y,s in [(74,96,"+ -"),(138,96,"+ +"),(138,29,"- +"),(74,29,"- -")]:
    dot(x,y,15,dark)
    txt(x,y-4,s,12,"#FFFFFF",True,1)
txt(106,59,"A   B",10,grey,True,1)
line(191,18,191,125)
txt(211,117,"Which sign survives?",11,dark,True)
for y,word in [(84,'ABABABAB'),(56,'BABABABA')]:
    for j,s in enumerate(word):
        dot(221+28*j,y,10,sea if s=="A" else rust)
        txt(221+28*j,y-3.5,s,10,"#FFFFFF",True,1)
txt(211,21,"Choose one row fairly. Continue to 26.",10,grey)
p.save()

p=canvas('front',198)
txt(15,176,"Two-level memory   /   five votes",12,dark,True)
X=lambda f:44+274*f
Y=lambda y:37+123*y/.5
for y in [0,.125,.25,.375,.5]:
    line(X(0),Y(y),X(1),Y(y))
    txt(37,Y(y)-3.5,"%.1f%%"%(100*y) if y else "0",9,grey,False,2)
for f0,col in [(.25,rust),(.5,sea)]:
    last=None
    for k in range(201):
        f=k/200
        point=(X(f),Y(.5*((1+max(0,(f-f0)/(1-f0)))/2)**4))
        if last:line(*last,*point,col,2.4)
        last=point
    dot(X(f0),Y(1/32),3.1,col)
for x in [0,.25,.50,.75,1]:
    txt(X(x),23,"%g"%x,9,grey,False,1)
txt(X(.5),7,"Retained entanglement fidelity",9,dark,True,1)
txt(333,147,"Smallest possible",10,dark,True)
txt(333,134,"worst-case risk",10,dark,True)
for y,label,col in [(106,"Ordinary",sea),(84,"Spin reversal",rust)]:
    line(333,y,349,y,col,2.5)
    txt(356,y-3.5,label,10,col,True)
txt(333,51,"Shared floor",9,grey)
txt(333,35,"1 / 32",12,dark,True)
p.save()

p=canvas('cells',146)
txt(16,123,"One reservoir, two visits per cell",12,dark,True)
for j,l in enumerate(["First gap","Second gap","Third gap","Fourth gap"]):
    x=104+j*95
    txt(x,98,l,9,grey,True,1)
    for row,colour in [(0,sea),(1,rust)]:
        y=70-row*37
        if j==0:
            txt(14,y-3,"Cell "+"AB"[row],10,colour,True)
            line(63,y,422,y)
        if j%2==row:
            dot(x,y,12,colour)
            txt(x,y-3.5,str(1+j//2),10,"#FFFFFF",True,1)
txt(104,13,"Each visit ends with a Fourier transform on that cell.",9,dark)
p.save()
