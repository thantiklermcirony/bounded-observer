"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R533-paper.py [path_to_new_pdf]. No network, trials or data files.
"""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from math import pi, sqrt, cos, sin
from pathlib import Path
import sys
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R533-Which-records-survived.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('Which records survived?')
c.setAuthor('Daniel John Murray')
c.setSubject('An exact selection limit and a retrospective single-ion test')
ink='#102F38'; muted='#435B65'; green='#007260'; rust='#9D492C'; line='#C8D6D4'; pale='#EBF5F1'; cream='#FCF3E9'
l=48; r=W-l; w=r-l
def txt(x,y,s,font='G',size=11,col=ink,align='left'):
    assert all(ord(g) in pdfmetrics.getFont(font).face.charToGlyph for g in s),(font,s)
    c.setFillColor(HexColor(col));c.setFont(font,size)
    wid=pdfmetrics.stringWidth(s,font,size)
    x-= (wid/2 if align=='center' else wid if align=='right' else 0)
    assert 24<x and x+wid<W-23,(s,x,wid)
    c.drawString(x,H-y,s)
def stroke(x,y,X,Y,col=line,size=.75):
    c.setStrokeColor(HexColor(col));c.setLineWidth(size);c.line(x,H-y,X,H-Y)
def box(x,y,W,h,color=pale,radius=7):
    c.setFillColor(HexColor(color));c.roundRect(x,H-y-h,W,h,radius,fill=True,stroke=False)
def dot(x,y,s,col):
    c.setFillColor(HexColor(col));c.circle(x,H-y,s,stroke=False,fill=True)
def para(y,s,x=l,width=w,size=12,lead=16.9,col=ink,font='G'):
    q=Paragraph(s,ParagraphStyle('s',fontName=font,fontSize=size,leading=lead,textColor=HexColor(col)))
    _,h=q.wrap(width,H)
    q.drawOn(c,x,H-y-h)
    return y+h
def head(page,name):
    txt(l,39,'BOUNDED OBSERVER     /     R533','B',10.4,green)
    txt(r,39,name.upper(),'B',10,muted,'right')
    stroke(l,51,r,51)
    stroke(l,793,r,793)
    txt(l,812,'RESEARCH DRAFT     /     1 JANUARY 2027','B',9,muted)
    txt(r,812,f'{page}    /    4','B',10,ink,'right')
def title(s):
    txt(l,94,s,'G',26)
def sub(y,s):
    txt(l,y,s,'B',15.7,green)
def eq(y,s,size=13.1):
    txt(W/2,y,s,'G',size,ink,'center')
def finish(y):
    print('last text',round(y,2))
    assert y<785
    c.showPage()
head(1,'The question   /   Research note')
title('Which records survived?')
txt(l,118,'Daniel John Murray    ·    Bounded Observer programme    ·    AI-assisted mathematical research','S',11,muted)
y=para(143,'A reader answers correctly on 79.91% of 16,141 trials. With one ordinary bit, the usual limit is 75%. Has the reader used a stronger kind of memory?')
y=para(y+9,'We found these numbers in a public single-ion archive. We also built a one-bit model that reproduces every one of the eight measured response frequencies. The clue is what happened on the trials that never reached the reader.')
sub(261,'How one bit can look like two')
para(273,'The writer receives two digits. The reader will be asked for one of them, chosen later. Both know a shared random digit. Suppose today it is 1.')
box(l,326,w,166,pale)
for x,h in [(96,'Input'),(201,'First digit'),(328,'Bit sent'),(468,'Reader knows')]:
    txt(x,350,h,'B',11,muted,'center')
for i,(data,keep) in enumerate([('11',True),('10',True),('01',False),('00',False)]):
    t=379+i*29;col=green if keep else muted
    for x,ss in [(96,data),(201,'Matches' if keep else 'Differs'),(328,data[1] if keep else '—'),(468,data if keep else 'Declined')]:
        txt(x,t,ss,'B' if keep else 'S',12.5,col,'center')
    stroke(127,t-4,149,t-4);stroke(252,t-4,291,t-4);stroke(364,t-4,403,t-4)
y=para(507,'If the shared digit is 0 instead, the other two rows survive. Every input passes exactly half the time. On every retained trial the reader knows both digits. Discarding more trials at random and deliberately adding errors can match the measured table.')
sub(600,'An exact limit for a particular instrument')
y=para(612,'For the four directions considered here, even keeping <b>nine trials out of eleven</b> on each input lets a more efficient classical strategy reproduce all 16 ideal probabilities. Keeping more makes that impossible under the stated channel rules. The threshold depends on the questions and on when the writer may decline.')
y=para(y+10,'The broader lesson for an observer inside the experiment is practical. A comparison has to account for the process that decided what became a record.')
finish(y)
head(2,'Inside the test   /   Mathematical model')
title('Where can a fresh question come from?')
y=para(116,'A comparison can fail if the memory under test already knows which detail will be checked. Can a bounded observer generate a question using that same system?')
sub(186,'Ask A, then B, then A again')
y=para(198,'Use two repeatable yes-or-no measurements represented by complementary orthogonal projections. When the first and last answers differ, privately retain the middle sign. The diagram shows one orientation of the change.')
box(l,264,w,146,pale)
for a,b in [(85,295),(85,368)]:
    stroke(146,331,248,b,green,1.4);stroke(346,b,450,331,green,1.4)
for x,y,ss in [(120,331,'A yes'),(297,295,'B yes'),(297,368,'B no'),(476,331,'A no')]:
    box(x-47,y-15,94,30,'#FFFFFF')
    txt(x,y+4,ss,'B',13.1,ink,'center')
txt(297,336,'keep privately','S',10,muted,'center')
txt(W/2,399,'The two paths return opposite amplitudes and the same observable statistics.','S',10.6,muted,'center')
y=para(429,'Let P select the first answer, F the opposite one and Q the bright middle branch. Skipping the middle leaves an impossible path, FP = 0. The two paths obey')
eq(489,'FQP  +  F(I − Q)P  =  FP  =  0',16)
y=para(505,'Thus each has the same squared magnitude after any common continuation. When a change occurs, the sign is exactly fair and the returned system cannot reveal it. This assumes the operations include every relevant memory. A leaked copy of the sign breaks the protection.')
sub(608,'What the mathematics adds')
y=para(621,'For a finite list of sharp controls an ordered scan can succeed exactly when the launch lies outside the span of states with definite answers to all of them. In an eight-state example every isolated pair fails from a fresh launch. The ordered scan succeeds with probability 7/16.')
y=para(y+9,'These deductions require an order of operations, stable maps and a protected record. The scan needs no spatial grid. It does not explain the physical origin of those operations.')
finish(y)
head(3,'Evidence   /   Retrospective analysis')
title('The first prediction missed')
y=para(115,'Leupold and colleagues measured a single trapped ion in sequence. We used their raw data to test the middle-answer prediction. The original research addressed a different question. We fixed two analyses locally before downloading the outcomes.')
sub(202,'Out of 153,120 changes, 75,964 middle answers were bright')
box(l,217,w,114,cream)
def X(f):
    return 83+(f-49.1)/1.05*430
for f1 in [49.2,49.4,49.6,49.8,50.0]:
    xx=X(f1);stroke(xx,250,xx,291,muted if f1==50 else line,1)
    txt(xx,308,f'{f1:.1f}%','B',10.5,muted,'center')
stroke(X(49.28133),270,X(49.94022),270,rust,2.6)
for v in (49.28133,49.94022):stroke(X(v),264,X(v),276,rust,1.5)
dot(X(49.61076),270,4.5,rust)
txt(X(49.61076),243,'49.61% observed','B',11,rust,'center')
txt(X(50),243,'Ideal','B',11,ink,'center')
txt(W/2,323,'Exact 99% binomial interval, conditional on the ideal sampling model','S',9.7,muted,'center')
y=para(345,'The two-sided probability under the ideal model was 0.00234, below the planned 0.005 threshold. A separate predictor using earlier and later context got 38,242 of 76,508 held-out answers correct. Its failure to beat chance cannot prove independence.')
y=para(y+10,'Even three identical questions gave 251 endpoint changes in 72,800 trials where the model predicts zero. Detector errors, imperfect updates, drift or outcome-dependent selection could explain a discrepancy. A fixed angle error alone preserves the identity on page 2.')
sub(514,'One dark answer, four different histories')
y=para(527,'In a separate exploratory count, 32,248 sequences shared the same intermediate dark result. What happened next still depended strongly on the first preparation.')
cx=136;cy=680;radius=61
stroke(cx-radius-10,cy,cx+radius+10,cy,muted);stroke(cx,cy-radius-9,cx,cy+radius+9,muted)
c.setStrokeColor(HexColor(line));c.circle(cx,H-cy,radius,stroke=True,fill=False)
for a,b,name,dx,dy in [(.99197,.00837,'11',15,-6),(-.99404,.03036,'12',-16,-6),(.00478,.98339,'6',11,-4),(.04243,-.97924,'3',11,10)]:
    x=cx+radius*a; t=cy-radius*b
    dot(x,t,4,green);txt(x+dx,t+dy,name,'B',11,green,'center')
txt(cx,771,'Signed means on Z and X','S',10,muted,'center')
y=para(599,'A model with three fixed classical response states cannot fit those eight signed means. Four suffice. A two-level quantum model fits the same summaries. The comparison counts every classical variable the reader can use.',x=248,width=r-248,size=11.6,lead=16)
y=para(y+9,'A shared random sign changes that accounting. This led to the second set of directions on pages 1 and 4.',x=248,width=r-248,size=11.6,lead=16)
finish(max(y,771))
head(4,'A sharper test   /   Selection')
title('Count the trials that were declined')
y=para(113,'Use four inputs, labelled 3, 7, 8 and 13, and the same four possible probes. The ideal probabilities of a bright answer are the counts below divided by nine. Probes 7 and 8 give the two-digit task on page 1.')
for j,x in enumerate([86,158,212,266,320,450]):
    txt(x,200,['Input','3','7','8','13','Target on 7 and 8'][j],'B',10.8,muted,'center')
box(187,211,104,112,pale)
for i,row in enumerate([['3',9,6,6,0,'11'],['7',6,9,1,3,'10'],['8',6,1,9,3,'01'],['13',0,3,3,9,'00']]):
    for j,x in enumerate([86,158,212,266,320,450]):
        txt(x,232+i*26,str(row[j]),'B' if j in [2,3,5] else 'S',12.5,green if j in [2,3] else ink,'center')
y=para(338,'Fix everything shared before the input. A single message bit lets the reader choose between two possible answer pairs. At most two inputs can match perfectly. The others score at most half on a fresh uniform probe. Even after arbitrary pre-probe filtering, each exact match adds at most half above baseline.')
eq(435,'Sum over rows of  acceptance × (accuracy − ½)  ≤  1',14)
y=para(454,'The ideal score is 29/36. At a common acceptance rate r, the inequality gives r ≤ 9/11 for a classical simulation. Seven explicit strategies attain this limit for the whole table. At full retention the smallest possible worst error is 1/18 per probability.')
sub(545,'Applying the same rule to the archive')
y=para(558,'Only about one third of opportunities qualified. The weighted sum was 0.398, inside the classical bound. The selected score of 79.91% therefore cannot exclude the simpler explanation. This follow-up reused the same archive and was exploratory.')
y=para(y+9,'For a prospective test, finish filtering before choosing a fresh input. Alternatively score every pre-probe decline as half, choose the probe independently and count every subsequent failure. Check the physical isolation of the channel.')
stroke(l,712,r,712)
txt(l,732,'SOURCES AND SCOPE','B',9.5,green)
y=para(740,'Leupold et al., Phys. Rev. Lett. 120, 180401 (2018). ETH Zürich, ExpDataYuOh.csv.zip. See R533, Seed.md for all strategies and Ion.md for exclusion rules. The archive tests neither a complete observer theory nor the full source protocol. This draft awaits external review.',size=9.6,lead=12.2,font='S',col=muted)
finish(y)
c.save()
