"""Generate the standalone five-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R535-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R535-What-must-survive.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('What must survive a comparison?')
c.setAuthor('Daniel John Murray')
c.setSubject('Protected records and comparisons with untrusted returns')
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
    txt(l,39,'BOUNDED OBSERVER     /     R535','B',10.4,green)
    txt(r,39,name.upper(),'B',10,muted,'right')
    stroke(l,51,r,51)
    stroke(l,793,r,793)
    txt(l,812,'RESEARCH DRAFT     /     1 JANUARY 2027','B',9,muted)
    txt(r,812,f'{page}    /    5','B',10,ink,'right')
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
head(1,'Foundations   /   Research note')
title('What must survive a comparison?')
txt(l,119,'Daniel John Murray     /     Bounded Observer programme','S',12.5,muted)
y=para(145,'A device gets the right answer. Was it able to solve the problem, or did it already know which question was coming? Even a perfect log of the answers can leave both explanations open.',size=14.7,lead=20.3)
sub(y+34,'The experiment in one minute')
y=para(y+46,'A writer sees two binary digits and sends one ordinary bit. A reader then learns which digit to report. There are eight combinations of input and question. A fixed strategy can be correct on at most six. A copy of the question hidden in the shared past can make all eight easy.')
y=para(y+11,'An earlier test ran the device backwards to see whether that hidden information had really disappeared. A false reversal could pass every time. Here the observer makes the comparison before handing the device back.')
top=y+22
box(l,top,w,154,pale)
txt(l+16,top+23,'TWO PATHS OF ONE EXPERIMENT','B',10.4,green)
def stage(x,y,d,s,col=ink):
    box(x,y,d,32,'#FFFFFF',5)
    txt(x+d/2,y+20,s,'B',10.9,col,'center')
for j in [top+58,top+110]:
    stroke(144,top+84,173,j,green,1.4)
    stroke(331,j,359,top+84,green,1.4)
stroke(396,top+84,433,top+84,green,1.4)
stage(61,top+68,86,'One launch')
stage(171,top+42,161,'Run and score the answer')
stage(171,top+94,161,'Align labels, run unscored')
stage(350,top+68,59,'Join',green)
stage(428,top+68,106,'Untrusted return',rust)
sub(top+190,'A small difference with a precise meaning')
y=para(top+202,'A later operation can lose some of the combined signal. If it cannot increase probability, no operation after the join can raise the one-bit ceiling. A specified two-level quantum design crosses that ceiling under ideal control.')
bar=y+17
for j,(s,number,col) in enumerate([('One-bit ceiling','94.8503%',rust),('Ideal two-level design','95.1980%',green)]):
    x=l+j*(w/2+5)
    box(x,bar,w/2-5,62,cream if j==0 else pale)
    txt(x+13,bar+20,s,'B',11,col)
    txt(x+13,bar+48,number,'D',20,col)
y=para(bar+78,'These percentages are calculated probabilities of the final signal. The comparison needs coherent control and calibrated scoring. No laboratory measurement is reported.',size=11.3,lead=15,col=muted)
finish(y)

head(2,'The theorem   /   Three histories')
title('A bound the observer can read backwards')
y=para(122,'Call the original history x, the aligned history t and the part that gives a correct answer p. The One Law represents overlaps of these histories as inner products. We use real parts throughout. The calculation needs three measured relations and a limit on the overlap of t and p.')
box(l, y+19, w,104)
eq(y+45,'‖x‖ = 1            ⟨x, t⟩ = ‖t‖²            ⟨x, p⟩ = ‖p‖²')
eq(y+74,'⟨t, p⟩² ≤ a ‖t‖² ‖p‖²')
txt(W/2,y+104,'The eight-question one-bit interface gives a = 3/4.','B',11.5,green,'center')
sub(y+149,'What the observer combines')
y=para(y+161,'The first path keeps a hit at full amplitude and a miss at three quarters. The other aligns the labels before running the same forward operation. Balanced splitting and joining give the accepted amplitude before the untrusted operation.')
eq(y+30,'y = (3x + 4t + p) / 8',15.5)
y=para(y+52,'Put z = t + p/4. Expanding its squared length and using the overlap limit gives the first inequality below. Unit length of x gives the second.')
eq(y+29,'‖z‖² ≤ L ⟨x, z⟩ ≤ L ‖z‖       with       L = (5 + √(9 + 16a)) / 8',13.4)
y=para(y+46,'The triangle inequality now limits the probability P of any accepted return through a common contraction. The geometric bound is sharp.')
box(l,y+16,w,50)
eq(y+47,'P ≤ ‖y‖² ≤ ((11 + √(9 + 16a)) / 16)²',15.5)
sub(y+96,'What a high signal would imply')
y=para(y+108,'A return of (281/288)² forces the squared normalized real overlap of t and p to be at least 3973/5184, about 0.7664. The one-bit interface permits at most 0.75. An unmodelled channel or an inaccurate label control could also cause a violation.')
y=para(y+15,'Join.lean checks the bound at a = 3/4 from the One Law and the stated conditions. Three.md and Rotations.md explain the physical assumptions and a false shortcut.',size=11.3,lead=15.2,col=muted)
finish(y)

head(3,'Memory   /   A different intervention')
title('The cost of an exact record')
y=para(120,'Instead of joining the paths early, suppose the observer can preserve a record that no later operation can rewrite. The record describes the rule used to answer the question. It must leave each best fixed strategy capable of its original return.')
top=y+22
box(l,top,w,211,pale)
cycle=[0,2,5,1,6,4,3,7]
positions=[(l+112+77*cos(pi*j/4-pi/2),top+105+77*sin(pi*j/4-pi/2)) for j in range(8)]
for i,(x,Y) in enumerate(positions):
    stroke(x,Y,*positions[(i+1)%8],green,1.9)
    if i<4:stroke(x,Y,*positions[i+4],rust,1.1)
for i,(x,Y) in enumerate(positions):
    dot(x,Y,11,ink)
    txt(x,Y+4,str(cycle[i]),'B',12,'#FFFFFF','center')
txt(l+227,top+32,'THE TWELVE PAIRS','B',11,green)
a=para(top+46,'Each dot is an input and probe pair. An edge joins two questions that a best rule gets wrong. The same twelve pairs appear in the earlier proof of equal comparison weights.',l+227,w-249,11.8,16)
a=para(a+10,'The picture shows relations between questions. It says nothing about the shape of physical space.',l+227,w-249,11.8,16)
assert a<top+205
sub(top+244,'Why eleven levels fail')
y=para(top+256,'Every one of the 256 rules misses both endpoints of at least one edge. Store the index of a pair it misses. If two optimal rules leave overlapping pure records, a small rotation of the remaining memory can increase the return above its exact limit. Twelve mutually distinguishable records are therefore necessary and sufficient under this rule.')
sub(y+35,'When the record is written matters')
y=para(y+46,'Suppose two rounds must both succeed. A record of which rule was used in each round needs 144 levels. Recording every possible adaptive rule in advance requires 35,831,808 distinguishable levels to preserve all optimal response patterns.')
y=para(y+12,'Both protect the ceiling against adaptive strategies. The smaller record can lower the return of a particular adaptive strategy by retaining evidence of its route. This difference is essential to the comparison. The record requires genuine access to the rule being executed.',size=11.3,lead=15.1,col=muted)
box(l,y+18,w,45,cream)
txt(l+14,y+45,'If preserving a smaller advantage would suffice, can we do better?','B',12.7,rust)
finish(y+63)

head(4,'Resolution   /   Preserving a gap')
title('How three levels can be enough')
y=para(120,'There is a weaker and experimentally useful question. Can the record keep the best one-bit signal below the ideal two-level signal, even if it no longer enforces the original numerical ceiling? For fixed pure records this changes the minimum.')
top=y+18
for j,(a,b,col,bg) in enumerate([('12','Ordinary labels',ink,pale),('2','Quantum levels fail',rust,cream),('3','Quantum levels suffice',green,pale)]):
    x=l+j*(w+9)/3
    box(x,top,(w-18)/3,72,bg)
    txt(x+13,top+32,a,'D',21,col)
    txt(x+13,top+56,b,'B',11.4,col)
sub(top+109,'What can the protected evidence hide?')
y=para(top+121,'Imagine choosing different mixtures of programmes for each question. Require that every possible examination of the protected record gives the same statistics on each mixture. How few wrong answers could remain?')
y=para(y+12,'Call that minimum error L. For any fixed code there is a score strength giving strict separation exactly when L exceeds the clean error of 7/36. The proof uses the slope of the best return as the penalty for a miss is switched on.')
sub(y+33,'Why the threshold lies between two and three')
y=para(y+45,'With two quantum levels, every four questions share a winning rule. A convexity argument then supplies a common record state built from winners on every question. The device can align these histories perfectly. With three levels, a particular set of twelve partially overlapping records forces L up to 1/4.')
y=para(y+11,'An exact calculation with miss amplitude 124/125 gives the following conservative bounds. The message is still one bit. The three-level system stores the protected record.')
top=y+16
box(l,top,w,76,pale)
txt(l+13,top+24,'One-bit upper bound','B',11,green)
txt(l+185,top+24,'Clean design','B',11,green)
txt(l+334,top+24,'Certified difference','B',11,green)
for x,s in [(13,'99.64604%'),(185,'99.68913%'),(334,'0.04309 pp')]:
    txt(l+x,top+54,s,'D',17,ink)
y=para(top+89,'The difference is in percentage points. The controls must append a faithful record to each known programme and isolate it. Witness.lean checks the integer certificate. Qutrit.md gives the full mathematical argument, including the assumptions behind the comparison.',size=11,lead=14.7,col=muted)
finish(y)

head(5,'Test design   /   What could fail')
title('A reversal can be tested on the same trial')
y=para(121,'If the equipment can behave differently during calibration, the observer can reserve part of the signal, let the rest pass through the suspect operation and then split the returned signal. One part supplies the normal reading. The other makes a forward pass and meets the part held in reserve.')
sub(y+35,'One outcome should stay dark')
y=para(y+47,'When the two returning histories coincide, destructive interference gives zero at a particular detector. In the proposed design, a one-bit mechanism matching the ideal total filter and return weights must send some signal there if its later forward pass obeys the game condition.')
top=y+18
box(l,top,w,118,cream)
txt(l+16,top+25,'MINIMUM DARK-OUTPUT PROBABILITY AT THE IDEAL WEIGHTS','B',10.7,rust)
txt(l+16,top+61,'0.0204865%','D',22,rust)
a=para(top+77,'About one event in 4,881 launches at the lower bound. A genuine clean reversal predicts zero in the idealized model.',l+16,w-32,11.3,14.4)
assert a<top+118
y=para(top+137,'An explicit decision rule uses 76,005 separate launches, retaining all four outcomes. If the one-bit constraints hold after every earlier result, the false-pass probability is at most 1%. With the ideal conditional rates, the pass probability is at least 95%. The count is sufficient. It has not been established as minimal.')
sub(y+35,'The failure that matters')
y=para(y+47,'A later forward operation with illicit access to the question can match all four ideal frequencies and keep the detector dark. The experiment therefore identifies exactly which restriction on access matters. It cannot establish the absence of every hidden channel.')
sub(y+34,'What has been established')
y=para(y+46,'The One Law represents an abstract echo by an adjoint. A physical device still has to implement the chosen operation. An observer can sometimes test a weaker condition, preserve a particular record, or change when the comparison is made. Each option has an explicit cost.')
y=para(y+13,'The companion archive includes the technical arguments, counterexamples, 21 formal components and seven numerical replays. These conditional results await external review and physical testing. They do not determine a universal dynamics.',size=11.2,lead=15.1,col=muted)
finish(y)
c.save()
