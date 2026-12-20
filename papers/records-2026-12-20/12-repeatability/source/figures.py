"""Vector diagrams for the paper. Expects the study CSV files."""
import csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C

ink,teal,rust,muted,pale,foam = map(C,('#132F3D','#00685F','#A6471F','#425C69','#DCE7E9','#E3F3EF'))
def label(x,y,s,n=10,c=ink,b=False,align=0):
    f.setFillColor(c)
    f.setFont('Helvetica-Bold' if b else 'Helvetica',n)
    [f.drawString,f.drawCentredString,f.drawRightString][align](x,y,str(s))
def line(x,y,X,Y,c=pale,w=.9):
    f.setStrokeColor(c)
    f.setLineWidth(w)
    f.line(x,y,X,Y)
def dot(x,y,r,c):
    f.setFillColor(c)
    f.circle(x,y,r,stroke=0,fill=1)
def save():
    f.showPage()
    f.save()
def sheet(name,h):
    return Canvas(name+'.pdf',pagesize=(467,h),invariant=1)
f=sheet('countdown',157)
label(1,139,'Successful links so far',10,muted,True)
for i in range(4):
    x=189+i*78
    label(x,139,i,11,ink,True,1)
    for j in range(4):
        y=113-j*26
        f.setFillColor(foam if i+j<=3 else C('#F4F5F5'))
        f.roundRect(x-36,y-10,72,21,3,fill=1,stroke=0)
        if i+j<=3:
            dot(x,y,5.2,teal)
        else:
            line(x-4,y-4,x+4,y+4,rust,1.9)
            line(x-4,y+4,x+4,y-4,rust,1.9)
for j in range(4):label(1,109-j*26,'Can it do '+str(j)+' more?',10.6,ink)
dot(156,9,4,teal)
label(168,5,'Possible',10,teal,True)
line(265,6,271,12,rust,1.8)
line(265,12,271,6,rust,1.8)
label(279,5,'Impossible',10,rust,True)
save()
f=sheet('window',161)
data=list(csv.DictReader(open('windows.csv')))
for i,s in enumerate(['0.0','3.0']):
    x0=30+i*234
    label(x0,147,['Open channel','Closed channel'][i],11,ink,True)
    for y in [0,.25,.5,.75,1]:
        line(x0,25+108*y,x0+192,25+108*y,rust if y==.25 else pale)
        label(x0-6,22+108*y,('%g'%y).lstrip('0') or '0',8,rust if y==.25 else muted,False,2)
    for t in [0,8,16,24,32]:
        label(x0+6*t,11,t,8.6,muted,False,1)
    for g,col in [('0.1',ink),('0.5',teal),('1.0',C('#AA612B'))]:
        X,Y=x0,133
        for row in data:
            if row['offset']!=s or row['coupling']!=g:continue
            x,y=x0+6*int(row['time']),25+108*float(row['triangular_return'])
            line(X,Y,x,y,col,1.5)
            dot(x,y,1.65,col)
            X,Y=x,y
        if not i: label(X+5,Y-3,g,8.5,col,True)
save()
f=sheet('seam',133)
f.setFillColor(foam)
f.rect(0,4,219,125,stroke=0,fill=1)
f.setFillColor(C('#F0F4F5'))
f.rect(219,4,248,125,stroke=0,fill=1)
label(13,110,'One side',10.4,teal,True)
label(235,110,'Other side',10.4,ink,True)
label(13,13,'Shared material',10,teal)
label(235,13,'Shared material + extra stream',10,ink)
for x in [28,74,120,166,267,313,359,405]:
    line(x,34,x,94,teal,1.3)
    dot(x,50,3.2,teal)
    dot(x,84,3.2,teal)
for x in [244,290,336,382,428]:
    line(x,34,x,94,rust,1.3)
    for y in (40,62,85):dot(x,y,3.2,rust)
line(219,4,219,129,ink,1.4)
line(187,67,250,67,ink,1.6)
line(241,72,250,67,ink,1.6)
line(241,62,250,67,ink,1.6)
label(202,77,'X',11,ink,True)
save()
