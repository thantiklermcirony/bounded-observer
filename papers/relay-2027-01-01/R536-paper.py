"""Generate the standalone six-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R536-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R536-How-many-witnesses.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('How many witnesses make a fact?')
c.setAuthor('Daniel John Murray')
c.setSubject('Independent records, the price of ordering and exact finite imitations')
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
    txt(l,39,'BOUNDED OBSERVER     /     R536','B',10.4,green)
    txt(r,39,name.upper(),'B',10,muted,'right')
    stroke(l,51,r,51)
    stroke(l,793,r,793)
    txt(l,812,'RESEARCH DRAFT     /     1 JANUARY 2027','B',9,muted)
    txt(r,812,f'{page}    /    6','B',10,ink,'right')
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
head(1,'Research note   /   The observer')
title('How many witnesses make a fact?')
txt(l,118,'Daniel John Murray    ·    Bounded Observer programme    ·    AI-assisted mathematical research','S',11,muted)
y=para(142,'Three people read the same instrument. Three other people each carry a separate instrument. All six agree that a signal has already arrived. How much did the agreement add?')
y=para(y+10,'In the first group, every report could inherit the same mistake. In the second, three records can together answer a question that any two struggle with, even given the best possible joint measurement. The difference is how the evidence was made.')
box(l,275,w,183,pale)
txt(l+20,300,'ONE SOURCE','B',11,muted)
txt(l+269,300,'INDEPENDENT GIVEN THE AGE','B',11,muted)
stroke(l+249,294,l+249,439,line)
for x,common in [(l+122,True),(l+374,False)]:
    for dx in [-66,0,66]:
        stroke(x,320,x if common else x+dx,355,green,1.3)
        stroke(x if common else x+dx,355,x+dx,391,green,1.3)
    dot(x,320,5,ink)
    for dx in ([0] if common else [-66,0,66]):
        box(x+dx-10,345,20,20,green,3)
    for dx in [-66,0,66]:
        dot(x+dx,391,6,rust)
    txt(x,425,'One reading, repeated' if common else 'Three separate readings','B',12,ink,'center')
txt(l,477,'Dot at top = event age      /      Square = prepared record      /      Dot below = report','S',10.5,muted)
sub(512,'A question we can actually solve')
y=para(526,'Choose an event as zero. At each possible age prepare the records afresh. Ask one fixed reader to report whether the event has happened. Count one error probability at each age, however distant, and add them. Can the total stay finite as we extend the test in both directions?')
y=para(y+10,'This is a demanding definition. A reader making rarer mistakes can still fail it. It gives a precise way to ask whether adding witnesses changes what is possible, once we say which records those witnesses are allowed to carry.')
y=para(y+12,'<b>The main result.</b> If resemblance depends only on the gap between ages, some finite number of independent records suffices exactly when resemblance eventually falls at least as fast as an inverse power of the gap.')
y=para(y+12,'Detailed proof and assumptions in Sharing.md. This is a mathematical criterion. No physical trial is reported.',size=10.9,lead=14.7,font='S',col=muted)
finish(y)

head(2,'Independent records   /   The threshold')
title('What the third witness changes')
y=para(119,'For a gap of ten steps there are ten pairs of ages ten steps apart that straddle the event. If their records look alike, a reader pays for that ambiguity ten times. A gap of a million steps puts a million pairs at stake.')
y=para(y+10,'We measure resemblance by root fidelity. It is zero for fully distinguishable states and one for identical states. Conditional independence turns a resemblance of 0.4 into 0.16 for two records and 0.064 for three. Simply forwarding the first reading cannot do this.')
sub(269,'One example with exceptionally late echoes')
y=para(284,'The example has echoes at gaps 2, 4, 8, 16 and so on. The contribution of each successive echo to a sum that determines whether total error is finite changes by a fixed factor. All three curves start at one for comparison.',size=11.7,lead=16)
box(l,353,w,205,pale)
for j,label in [(-4,'1/16'),(0,'1'),(4,'16')]:
    yy=444-j*14
    stroke(l+63,yy,r-122,yy,line,1)
    txt(l+50,yy+4,label,'S',10.5,muted,'right')
for j in [0,2,4,6,8]:
    xx=l+63+j*38
    txt(xx,522,str(2**(j+1)),'S',10.4,muted,'center')
for a,col,s in [(.5,rust,'One  x 1.414'),(0,ink,'Two  x 1'),(-.5,green,'Three  x 0.707')]:
    stroke(l+63,444,l+367,444-112*a,col,1.6)
    for j in range(9):dot(l+63+j*38,444-j*14*a,2.75,col)
    txt(l+379,448-112*a,s,'B',11.9,col)
txt(l+63,374,'CONTRIBUTION RELATIVE TO FIRST ECHO    /    LOG SCALE','B',9.8,muted)
txt(l+215,544,'Gap in steps','B',10.5,muted,'center')
y=para(580,'<b>Only the third series has a finite sum.</b> The first grows and the second adds the same amount forever. The falling series has a finite geometric sum. In the second series even the first 64 contributions add up to only 0.000641 before rescaling, yet the full sum is infinite.')
y=para(y+10,'The result holds for this chosen spectrum. Adjust the echoes and the first successful count can be any integer above one. Other examples lose resemblance so slowly that every finite count fails.')
y=para(y+11,'The plotted quantity is the weighted Fourier energy of the density, normalized separately for each series. It tests finiteness in this family. The ordinate is not a probability. See Sharing.md, section 3, and many.txt.',size=10.8,lead=14.3,font='S',col=muted)
finish(y)

head(3,'Preparation   /   A hidden difference')
title('Can one source supply the witnesses?')
y=para(118,'Take a clock with three possible ages. Two different sources can encode those ages. For every pair of ages, the records from one source are just as easy to distinguish as the corresponding pair from the other.')
y=para(y+10,'Give a device one record without telling it the age. Ask it to produce several weaker, independent records of a specified kind. How often can it do that perfectly? The three states together carry a phase relationship that no pair test reveals.')
sub(270,'Largest share of attempts that can succeed exactly')
for x,s,col in [(l,'Source A',rust),(l+250,'Source B',green)]:
    box(x,290,242,154,cream if col==rust else pale)
    txt(x+16,314,s,'B',12,col)
    for j,t in enumerate(([1,.9,27/38] if col==rust else [1,1,1])):
        yy=344+35*j
        txt(x+15,yy,str(j+1),'B',11,ink)
        box(x+36,yy-11,t*129,12,col,1)
        txt(x+225,yy,'100%' if t==1 else f'{100*t:.2f}%','B',11.4,col,'right')
txt(l,464,'Each row asks for one, two or three independent records, in that order.','S',10.7,muted)
y=para(486,'Source A has to reject at least one attempt in ten to supply two perfect records. Source B can supply even three on every attempt. The difference comes from the complete set of overlaps, including the sign of their product around the three ages.')
sub(y+33,'What if the output can be almost right?')
y=para(y+47,'Keep every attempt. Grade the entire output against the requested joint state. Source A can now score 99.9408% for two records. With three the best score drops to 99.2783%. This makes three a more revealing comparison if preparations and measurements are accurate enough.')
y=para(y+11,'These limits require a single input and an age hidden from the device. An additional copy of the source or a leak of the age could invalidate the comparison. A violation would first call for checking those controls.')
y=para(y+10,'Source.md gives the exact criterion. R536-tolerance.md derives the noise curve. All 404 constructed devices reproduce the predicted scores numerically. These are calculations for a proposed test.',size=10.8,lead=14.2,font='S',col=muted)
finish(y)

head(4,'The test   /   How to disprove an arrow')
title('A rising reading can hide a reversal')
y=para(119,'Run a clock for zero, one or two steps. Read the same indicator each time on fresh preparations. Its chance of saying “after” rises steadily. Does the indicator advance on every state we can prepare?')
box(l,196,w,226,pale)
txt(l+19,220,'ORDINARY PREPARATIONS','B',10.8,green)
txt(l+270,220,'TWO DELAYS COMBINED','B',10.8,rust)
stroke(l+249,214,l+249,399,line)
for xl,vals,labs,col in [(l+19,[25,50,75],['0','1','2'],green),(l+275,[57.5,42.5],['0 and 1','1 and 2'],rust)]:
    base=364
    stroke(xl,base,xl+202,base,muted)
    for j,v in enumerate(vals):
        x=xl+(j+.5)*202/len(vals)
        box(x-17,base-v*1.4,34,v*1.4,col,1)
        txt(x,base-v*1.4-8,f'{v:g}%','B',12,col,'center')
        txt(x,base+17,labs[j],'S',10.7,muted,'center')
    txt(xl+101,401,'Delay in steps' if len(vals)==3 else 'Delays, opposite phases','S',10.5,ink,'center')
y=para(445,'Prepare two delays in a coherent combination with opposite phases. Compare this state with the one obtained after a single extra step. In the example the reading falls from 57.5% to 42.5%. Both bar charts use exactly the same indicator.')
y=para(y+10,'A decrease rules out a proposed law saying the marked weight can never fall on <i>any</i> state. Even errors just below 7.5 percentage points on each reading leave a strict contradiction. We can still have increasing readings on every ordinary launch in the tested interval.')
sub(y+32,'What an actual test would need')
y=para(y+46,'Build a stable phase reference. Establish that the delays are orthogonal and the extra operation really is the same step. Include losses and rejected trials. Record the uncertainty in preparation as well as readout. A system that keeps a permanent label of the path can prevent the interference needed here.')
y=para(y+10,'Constructed example with exact probabilities. Window.md gives the matrices and a prospective decision rule. No instrument has supplied these numbers.',size=10.9,lead=14.6,col=muted,font='S')
finish(y)

head(5,'A limit on inference   /   Exact agreement')
title('Every tested branch can agree')
y=para(120,'Start with a record moving along an endless sequence. Its chance of saying “after” starts at 90% and rises towards certainty. A second model repeats every 31 steps. What can an observer discover in six operations?')
sub(205,'Four choices at each stage')
for j,s in enumerate(['Step forward','Step back','Keep “after”','Keep “before”']):
    x=l+j*127
    box(x,220,117,39,pale)
    txt(x+58.5,244,s,'B',11.6,green,'center')
y=para(280,'Test every sequence, from no operation through six. Count the branches even if their probability is zero. One finite model reproduces every resulting vector under the same map into its state space. The agreement includes interference between branches.')
box(l,365,w,121,cream)
for j,(s,t) in enumerate([('5,461','histories matched'),('31','levels in the cycle'),('90%','at step 31 in the cycle')]):
    x=l+(j+.5)*w/3
    txt(x,422,s,'G',26,rust,'center')
    txt(x,452,t,'B',11.3,ink,'center')
y=para(507,'After 31 plain steps the other model is within one part in a thousand of certainty. An observer could separate this particular pair by waiting. But for any longer finite test we can construct another cycle that agrees throughout that test.')
y=para(y+10,'There is a useful bound. If all visited vectors span <i>n</i> dimensions, at most <i>2n - 1</i> dimensions suffice to preserve the tested steps and inner products in a periodic model. Some histories require that many. The period can be arbitrarily long.')
sub(y+32,'What would break the ambiguity?')
y=para(y+46,'An independently established limit on available states, controls or interactions could exclude a proposed simulation. Counting how many times a test passed cannot establish that physical limit by itself.')
y=para(y+12,'Period.md gives the construction. Size.md proves the sharp bound. The replay in trees.txt checks the explicit 31-level example numerically. The construction does not assert that our universe repeats.',size=10.8,lead=14.3,font='S',col=muted)
finish(y)

head(6,'The wider programme   /   What remains')
title('The price of insisting on order')
y=para(119,'For a pure state moving under a reversible step, the sequence of overlaps with its past fixes a spectrum. From that spectrum we can calculate two different minima for total error in the before-or-after test.')
rows=[('Every state must advance or hold',1/3,'0.333333',rust),('Reader may reverse on some states',.2867169679559538,'0.286717',green)]
box(l,193,w,140,pale)
for j,(s,v,t,col) in enumerate(rows):
    y=221+j*56
    txt(l+18,y,s,'B',11.9,ink)
    box(l+18,y+10,v*1030,12,col,2)
    txt(r-21,y+19,t,'B',13,col,'right')
y=para(355,'These are sums of error probabilities across all ages for a particular launch with amplitudes proportional to 1, 2, 1 on three neighbouring positions. The unrestricted reader saves about 14% of the total error. Two different numerical integrations agree with its closed form within one part in 100 billion in this example.')
y=para(y+10,'Across all launches with a positive finite cost, the saving is strictly between zero and 30.69%. The upper limit is one minus the natural logarithm of two. The same spectral condition determines whether either cost is finite.')
sub(y+31,'The foundational gap')
y=para(y+45,'A single finite system obeying the programme’s One Law, under one fixed echo-reversible step, returns arbitrarily close to its start. A continuous record that never falls then cannot rise, even with a repeatable selection rule that sometimes hides the record.')
y=para(y+10,'The law can also hold on every finite part of a larger web. That leaves room to add a shift through fresh sites. We still have to account for which sites exist, how records travel and how witnesses acquire independent evidence using the same physical resources.')
y=para(y+10,'<b>The next target</b> is to put the event, witnesses, clock, memory and energy supply into one dynamics and derive how long their joint evidence remains trustworthy.')
y=para(y+12,'Spectra.md, Optimal.md and Examples.md contain the analytic proofs. The 24 Lean statements cover recurrence and selected supporting steps. The full spectral and simulation results await independent review.',size=10.6,lead=14.1,font='S',col=muted)
finish(y)
c.save()
