"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R534-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R534-What-a-shared-past-costs.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('What does a shared past cost?')
c.setAuthor('Daniel John Murray')
c.setSubject('One rate for prior knowledge, memory and reversible comparison')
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
    txt(l,39,'BOUNDED OBSERVER     /     R534','B',10.4,green)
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
title('What does a shared past cost?')
txt(l,118,'Daniel John Murray    ·    Bounded Observer programme    ·    AI-assisted mathematical research','S',11,muted)
y=para(143,'Imagine a pupil who has seen a hint about tomorrow’s exam. You check whether the hint tells the pupil which subject will come up. It says nothing. You check whether it reveals the question number. Again, nothing.')
y=para(y+9,'The hint could still say whether the subject and question number have the same first digit. On seeing one, the pupil learns something about the other.')
sub(271,'A tiny example')
box(l,288,w,139,pale)
for x,s in [(121,'First digit'),(245,'Second digit'),(425,'Hint shared in advance')]:
    txt(x,310,s,'B',11,muted,'center')
for i,(a,b) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
    t=336+i*24
    txt(121,t,str(a),'S',13,ink,'center')
    txt(245,t,str(b),'S',13,ink,'center')
    txt(425,t,'Same' if a==b else 'Different','B',12,green if a==b else rust,'center')
y=para(442,'With all four rows equally likely, the hint is independent of each digit taken alone. It is completely determined by the pair. A scientific observer can encounter the same problem when checking a measuring instrument.')
sub(539,'Why this matters to an observer inside a world')
y=para(553,'A measurement and its checking procedure both have a history. They may share more of it than their individual records reveal. A test must either limit that shared history or work in spite of it.')
y=para(y+10,'For one precise family of experiments, we can give three versions of that problem the same numerical answer. It measures the information needed to imitate observations, the growth of the memory needed to coordinate them, and the strength of a reversible comparison.')
y=para(y+10,'The result is conditional. The following pages identify the assumptions and a way the test can fail.',size=11.6,col=muted)
finish(y)
head(2,'The theorem   /   Three meanings')
title('One number, three questions')
y=para(113,'A writer receives one of four inputs and sends one ordinary bit. A reader then receives one of four probes and returns a yes or no. The target is the table of response probabilities for four quantum directions used in R533. Every trial counts.')
box(l,201,w,89,pale)
txt(l+18,244,'0.011940128','G',30,green)
txt(l+18,271,'bits per round, rounded','S',11,muted)
para(217,'Minimum average information shared in advance about the joint input and probe, in addition to the transmitted bit.',x=258,width=270,size=11.8,lead=16)
for i,(s,t) in enumerate([
('Prior knowledge','To match all sixteen probabilities once, this much correlation with the pair is necessary and sufficient. Correlation with the input alone would cost 0.073679 bits.'),
('Shared memory','To reproduce the long-run frequencies, the minimum number of possible initial labels grows exponentially at this rate. The model allows a fixed public rulebook and use of the past.'),
('Strength of a test','For an ideal reversible comparison that the target passes with probability tending to one, the best possible exponential decay of a false pass is governed by this same rate.')]):
    y0=330+i*100
    txt(l,y0,'0'+str(i+1),'B',14.5,rust)
    txt(l+37,y0,s,'B',15.8,green)
    h=para(y0+8,t,x=l+37,width=w-37,size=11.9,lead=16)
    assert h<y0+89
    stroke(l,y0+76,r,y0+76)
sub(639,'Why the same number appears')
y=para(652,'Find the closest table that needs no advance information, measuring distance by average relative entropy. Its likelihood ratios tell us which remembered details help an imitation. They also tell us which patterns of answers make a good test.')
y=para(y+7,'The equivalence concerns frequencies and limiting rates. It does not guarantee a complete copy of every ordered record.',size=11.5,col=muted)
finish(y)
head(3,'The operation   /   A test run backwards')
title('What if the questions are already known?')
y=para(114,'The proposed comparison can tolerate arbitrary incoming correlations. It changes what the observer measures. Each possible question is a path in one coherent operation. The observer reads a single return signal at the end.')
sub(208,'A small version with eight paths')
box(l,226,w,160,pale)
for j,(label,pos) in enumerate([('Ask',87),('Compute',196),('Filter',297),('Undo',398),('Compare',509)]):
    txt(pos,250,label,'B',11.7,ink,'center')
for i in range(8):
    ty=268+12*i
    col=rust if i in [1,5] else green
    stroke(88,ty,195,ty,muted,.7)
    stroke(195,ty,297,ty,col,1.25)
    stroke(297,ty,398,ty,col,.6 if col==rust else 1.25)
    stroke(398,ty,506,310,col,.6 if col==rust else 1.25)
    for x in [88,195,297,398]:dot(x,ty,2.15,col if x>88 else muted)
dot(506,310,5,ink)
txt(W/2,373,'The example dims two failed paths. No path is silently discarded.','S',10.6,muted,'center')
y=para(403,'The writer encodes two digits. The reader is asked for either digit. A fixed one-bit rule gets at most six of the eight cases right. Give a correct path full amplitude and a wrong one three quarters. Run the computation backwards, then compare the paths equally.')
for j,(label,value,col) in enumerate([('One-bit ceiling','89.0625%',rust),('Ideal quantum design','90.5141%',green)]):
    t=503+j*32
    txt(l,t,label,'B',11.5,ink)
    stroke(184,t-4,461,t-4,line,2)
    dot(184+277*([.890625,.905141][j]-.88)/.04,t-4,5,col)
    txt(r,t,value,'B',12,col,'right')
for i in range(5):
    txt(184+277*i/4,555,str(88+i)+'%','S',9.5,muted,'center')
sub(600,'The difference between an inverse and a reset')
y=para(614,'Give the writer a hidden copy of the future probe. The writer can now send the correct digit every time. The exact inverse restores the copy. That record distinguishes the paths, cutting the equal return to one half in the example.')
y=para(y+9,'A different operation can clear that copy using the probe itself. The device then passes with certainty. Even a reversible operation can give a false result if it is the wrong reverse.')
finish(y)
head(4,'Evidence   /   What is still assumed')
title('Where did equal weighting come from?')
y=para(114,'There are twelve distinct pairs of misses among the best fixed one-bit rules. Block each pair of paths in turn and measure the absolute return. The average cannot fall below 9/16 of the unblocked return under coherent addition.')
cx=151;cy=317;rad=86
# Each vertex is one possible trial. The order follows a cycle of the graph.
order=[0,2,5,1,7,3,4,6]
pts={i:(cx+rad*cos(2*pi*j/8-pi/2),cy+rad*sin(2*pi*j/8-pi/2)) for j,i in enumerate(order)}
edges=[[0,2],[0,6],[0,7],[1,5],[1,6],[1,7],[2,4],[2,5],[3,4],[3,5],[3,7],[4,6]]
for a,b in edges:stroke(*pts[a],*pts[b],green,1.3)
for j,(x,y) in pts.items():
    dot(x,y,10,ink)
    txt(x,y+3.8,str(j),'B',10.8,'#FFFFFF','center')
txt(cx,439,'Eight questions, twelve pairs','B',10.7,muted,'center')
sub3=282
txt(sub3,231,'When the bound is met','B',15,green)
y=para(245,'The returned histories are identical in all eight arms. A sign difference would have to reverse across every edge. Going around an odd cycle would then reverse it again at the starting point.',x=sub3,width=r-sub3,size=11.7,lead=16)
y=para(y+11,'With a perfect reference return this forces equal weights on the tested span. An unseen memory outside that span can still escape the calibration.',x=sub3,width=r-sub3,size=11.7,lead=16)
assert y<460
sub(484,'What a finite design would require')
y=para(498,'For filters depending only on the hit count, 998 coherent rounds are necessary and sufficient in the stated two-probe design for at least 95% ideal return and at most 1% classical return. This is one large coherent computation. It cannot be replaced by reading 998 old results.')
y=para(y+8,'Lean checks 26 statements, including the path argument from the One Law and the one-round bound. The general information theorem is a paper proof. The designs have not been run in a laboratory. They assume stable controls and an accessible inverse.')
stroke(l,687,r,687)
txt(l,707,'READING AND PROVENANCE','B',9.5,green)
y=para(715,'R534 includes Rate.md, Arms.md, Return.md and the exact table checks in Joint.md. Related work includes Cuff, Permuter and Cover on coordination (arXiv 0909.2408), Zhang, Glancy and Knill on evidence ratios (1108.2468), and Hall and Branciard on dependence (2007.11903). This draft awaits external review.',size=10.1,lead=12.4,font='S',col=muted)
finish(y)
c.save()
