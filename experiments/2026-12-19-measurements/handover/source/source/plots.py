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

# Plot a table of the same aggregates supporting three different decisions.
with open('../results/all-tables.csv',encoding='utf8') as f:
    tables={int(t['x']):t for t in csv.DictReader(f)}
import ast
start('cases',180)
for j,x in enumerate([24,40,54]):
    col=(rust,ink,teal)[j]
    y=0
    off=173*j
    box(off,0,164,180,['#FCF2EA','#EEF2F5',light][j])
    text(off+10,19,'East with both red',10,grey)
    text(off+153,20,str(x),15,col,True,'right')
    for idx,label in enumerate(('11','10','01','00')):
        xx=off+56+idx*30
        text(xx,43,label,10,grey,True,'mid')
        east,west=[ast.literal_eval(tables[x][k])[idx] for k in ('East','West')]
        for r,v in enumerate([east,west]):
            selected= v==max(east,west)
            if selected and j!=1:box(xx-13,49+25*r,26,21,col)
            text(xx,64+25*r,str(v),11,'#FFFFFF' if selected and j!=1 else ink,True,'mid')
        text(xx,113,str(east+west),10,grey,False,'mid')
    for idx,label in enumerate(('East','West','Total')):
        text(off+8,64+idx*25,label,10,grey)
    segment(off+9,122,off+155,122,line)
    text(off+9,141,('One red to East','Keep the old sorter','Equal lights to East')[j],11.2,col,True)
    text(off+9,165,str(int(tables[x]['correct_of_200'])//2)+'%',17,col,True)
    text(off+154,164,tables[x]['correct_of_200']+' of 200',10,grey,False,'right')
finish()
start('threshold',200)
def x(r): return 39+(r-128)*452/44
def y(r): return 157-5.65*r
box(x(147),22,x(172)-x(147),135,light)
for k in [0,5,10,15,20]:
    segment(39,y(k),491,y(k),line)
    text(30,y(k)+3,str(k),10,grey,False,'right')
text(2,11,'Worst shortfall in percentage points',11,ink,True)
for k in [128,136,147,158,172]:
    text(x(k),173,('%g'%(k/2))+'%',10,teal if k==147 else grey,k==147,'mid')
segment(x(147),22,x(147),157,teal,.8)
text(x(147)+8,36,'One bit stops reducing the worst loss',11,teal,True)
text(x(147)+8,51,'The two curves coincide from 73.5%.',10,grey)
with open('../results/sensitivity.csv',encoding='utf8') as f:results=list(csv.DictReader(f))
for key,col,w in [('no_message_loss_pp',rust,3.5),('one_bit_loss_pp',teal,2.2)]:
    for a,b in zip(results,results[1:]):
        overlap=key.startswith('one') and int(a['old_correct'])>=147
        if overlap: c.setDash([3,3])
        segment(x(int(a['old_correct'])),y(float(a[key])),x(int(b['old_correct'])),y(float(b[key])),col,w)
        c.setDash([])
text(78,40,'No message',11,rust,True)
text(57,136,'One bit',11,teal,True)
dot(x(147),y(12.5),teal,4)
dot(x(150),y(11),ink,3.5)
text(x(150)+15,y(11)-6,'75% sorter',10.5,ink,True)
text(265,195,'Accuracy of the existing sorter',11,ink,True,'mid')
finish()
start('bench',150)
def x(d): return 35+(d+25)*5.69
def y(a): return 119-(a-55)*2.72
for k in (60,74,90):
    segment(x(-25),y(k),x(55),y(k),line)
    text(29,y(k)+3,str(k)+'%',10,grey,False,'right')
for a,b,label,col in [(-25,-9,'C, different',rust),(-9,39,'Reference',ink),(39,55,'C, equal',teal)]:
    text(x((a+b)/2),12,label,11,col,True,'mid')
for k in [-25,-9,39,55]:
    text(x(k),129,('%.2f'%(k/100)),10,grey,False,'mid')
    if k in (-9,39):segment(x(k),19,x(k),117,line,1)
knots=[-25,-9,0,10,20,30,39,55]
def score(d):return 50+sum(max(0,z) for z in (d,20-d,10-d,d-30))/2
for a,b in zip(knots,knots[1:]):
    segment(x(a),y(score(a)),x(b),y(score(b)),rust if a< -9 else teal if a>=39 else grey,2.5 if a< -9 or a>=39 else 1.3)
segment(x(-25),y(74),x(55),y(74),ink,1)
segment(x(-9),y(74),x(39),y(74),ink,2.4)
for k,ch,col,dx in [(-20,'J',rust,9),(15,'H',ink,9),(50,'F',teal,-16)]:
    dot(x(k),y(max(score(k),74)),col,3.4)
    text(x(k)+dx,y(max(score(k),74))-4,ch,11,col,True)
text(x(15),145,'Signed difference in both-one rates',10,grey,True,'mid')
text(x(15),119,'Best C rule',10,grey,False,'mid')
finish()


