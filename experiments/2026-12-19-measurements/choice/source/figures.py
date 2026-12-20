"""Regenerate the paper's vector figures with ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import csv
ink='#132F3D';teal='#00685F';rust='#A6471F';light='#EAF3F1';line='#CFDBD9';grey='#425C69'
def start(filename,h):
    global c,height
    height=h;c=Canvas(filename+'.pdf',pagesize=(510,h));c.setTitle(filename.replace('-',' ').title())
def text(x,y,title,size=12,col=ink,bold=False,anchor='left'):
    face='Helvetica-Bold' if bold else 'Helvetica'
    c.setFont(face,size);c.setFillColor(HexColor(col))
    length=c.stringWidth(title,face,size)
    if anchor=='right':x-=length
    if anchor=='mid':x-=length/2
    assert x>=-0.01 and x+length<510.1,(x,length,title)
    c.drawString(x,height-y,title)
def box(x,y,w,h,col):
    c.setFillColor(HexColor(col));c.rect(x,height-y-h,w,h,stroke=0,fill=1)
def segment(x,y,z,t,col,width=1):
    c.setStrokeColor(HexColor(col));c.setLineWidth(width);c.line(x,height-y,z,height-t)
def dot(x,y,col,s=3.5):
    c.setFillColor(HexColor(col));c.circle(x,height-y,s,stroke=0,fill=1)
def finish():c.showPage();c.save()

start('paired',182)
for x in [0,261]:
    box(x,0,249,182,light)
for offset,name,av,bv,p,who in [(0,'World 1',[40,20,20,20],[20,20,20,40],'60%','Use the reference'),(261,'World 2',[60,0,0,40],[0,40,40,20],'90%','Use the pair')]:
    text(offset+14,22,name,13,ink,True)
    text(offset+14,41,'Outcomes',10,grey)
    for k,title in enumerate(('11','10','01','00')):
        x=offset+83+k*41
        text(x,41,title,11,grey,True,'mid')
        for row,q in enumerate((av[k],bv[k])):
            y=47+row*32
            box(x-18,y,36,28,'#FFFFFF' if q==0 else ['#D9E8E6','#B4D5D0','#00685F'][q//20-1])
            text(x,y+18,str(q)+'%',10.8,'#FFFFFF' if q==60 else ink,True,'mid')
    text(offset+14,65,'A',12,ink,True);text(offset+14,97,'B',12,ink,True)
    text(offset+14,130,'Best paired accuracy',11,grey)
    text(offset+231,136,p,21,teal,True,'right')
    text(offset+14,162,who,14,ink,True)
finish()
start('sensor-curve',170)
for y,value in [(17,'90%'),(54,'80%'),(91,'70%'),(128,'60%')]:
    segment(45,y,489,y,line,.7);text(35,y+3,value,10,grey,False,'right')
c.setDash(4,3);segment(45,91,489,91,rust,1.5);c.setDash()
xs=[45,156,267,378,489];ys=[17,91,128,91,17]
for i,k in enumerate(['-0.2','0','0.2','0.4','0.6']):
    if i:segment(xs[i-1],ys[i-1],xs[i],ys[i],teal,2.4)
    dot(xs[i],ys[i],teal,3.7);text(xs[i],147,k,10.5,grey,False,'mid')
text(267,166,'Difference in joint firing rates, A minus B',10,grey,True,'mid')
text(267,82,'Reference test',11,rust,True,'mid')
text(267,32,'Optimal accuracy from both sensors',11.5,teal,True,'mid')
finish()
start('gain',165)
for y,capt in [(19,'Change in test accuracy (percentage points)')]:text(1,y,capt,12,ink,True)
for j,n in enumerate([-3,-2,-1,0,1,2,3]):
    x=299+53*n;segment(x,43,x,157,grey if n==0 else line,1 if n==0 else .6)
    text(x,37,('+' if n>0 else '')+str(n),10,grey,False,'mid')
for i,row in enumerate(csv.DictReader(open('area_audit.csv',encoding='utf-8'))):
    y=55+29*i;text(1,y+5,row['held'],11.5,ink,True)
    for j,k in enumerate(['adaptive_minus_fixed_pp','adaptive_minus_elevation_pp']):
        v=float(row[k]);x=299+53*v;col=[teal,rust][j];yy=y-5+11*j
        segment(299,yy,x,yy,col,2);dot(x,yy,col,3.4)
        text(x+(7 if v>0 else -7),yy+3,format(v,'+.2f'),9.8,col,True,'left' if v>0 else 'right')
finish()
start('policy',117)
text(0,13,'First reading',11,ink,True)
text(0,54,'Add band',11,ink,True)
text(0,91,'Net correct',11,ink,True)
for i,(name,act,net) in enumerate(zip(['<52','52-59','60-63','64-67','68-71','72-78','79-87','88+'],'42444232',[5,0,11,6,4,0,18,0])):
    x=101+53*i
    text(x,13,name,10,grey,True,'mid')
    box(x-24,25,48,44,{'2':'#DCE7E6','3':'#245B73','4':'#00685F'}[act])
    text(x,54,act,20,ink if act=='2' else '#FFFFFF',True,'mid')
    text(x,91,('+' if net else '')+str(net),12,teal if net else grey,True,'mid')
segment(0,103,497,103,line)
finish()
