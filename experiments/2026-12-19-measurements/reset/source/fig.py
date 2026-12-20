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

from score import records
from statistics import mean
start('rare',137)
text(0,12,'When the first readout was one',13,ink,True)
text(509,12,'Second readout also one',10.5,grey,False,'right')
rows0=[r for r in records('kingston_cells.csv') if r['train']=='0' and r['cut']=='0.5']
for i,(g,label) in enumerate([('01','Prepared zero'),('11','Prepared one')]):
    rows=[r for r in rows0 if r['hm']==g]
    y=sum(int(r['test_y']) for r in rows)
    n=sum(int(r['test_n']) for r in rows)
    pct=100*y/n; col=(rust,teal)[i];row=26+46*i
    text(0,row+14,label,12,ink,True)
    text(0,row+29,f'{y:,} of {n:,}',10.7,grey)
    box(129,row,310,26,'#E9F0EF')
    box(129,row,310*pct/30,26,col)
    text(509,row+19,f'{pct:.2f}%',15,col,True,'right')
for k in (0,10,20,30):
    xx=129+k*310/30
    segment(xx,106,xx,110,line)
    text(xx,124,f'{k}%',10,grey,False,'mid')
finish()
start('jobs',171)
r=[a for a in records('kingston_jobs.csv') if a['train']=='0' and a['cut']=='0.5']
text(0,12,'Gain over keeping the first readout, by evaluation job',12,ink,True)
text(510,12,'40 jobs',11,grey,True,'right')
def yy(s):return 99-.208*s
for v in [-200,-100,0,100,200,300]:
    segment(39,yy(v),508,yy(v),ink if v==0 else line,.8 if v==0 else .6)
    text(33,yy(v)+3,str(v),9.5,grey,False,'right')
for i,a in enumerate(r):
    x=46+11.65*i
    t=float(a['full_vs_single'])
    dot(x-2.7,yy(t),teal,2.3)
    s=float(a['code_vs_single'])
    box(x+.55,yy(s)-2.1,4.2,4.2,rust)
dot(55,160,teal,3)
text(65,164,'Keep both inputs',11,teal,True)
box(237,157,5,5,rust)
text(249,164,'Selected one-bit rule',11,rust,True)
finish()

