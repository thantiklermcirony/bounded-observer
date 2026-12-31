"""Generate the standalone five-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R537-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R537-The-clock-inside.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('The clock inside the experiment')
c.setAuthor('Daniel John Murray')
c.setSubject('A reversible internal comparison, the cost of keeping a copy and a race without synchronized clocks')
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
    txt(l,39,'BOUNDED OBSERVER     /     R537','B',10.4,green)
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
head(1,'Research note   /   One closed experiment')
title('The clock inside the experiment')
txt(l,118,'Daniel John Murray    ·    Bounded Observer programme    ·    AI-assisted mathematical research','S',11,muted)
y=para(143,'Two clocks agree at every tick you can see. Would they catch the same mistake? To find out, put the clock, the signal, the device writing the evidence and the reader checking it inside one small world.')
y=para(y+10,'The device gets a signal. The reader gets a clock linked to that signal. Neither receives a number telling it the time. The reader compares the output against the clock and writes down whether the test passes.')
box(l,272,w,198,pale)
txt(l+19,298,'FOUR STEPS TO THE VERDICT    /    FOUR TO THE RETURN','B',11,green)
names=['Start','Prepare','Write','Test','Copy']
for j,s in enumerate(names):
    x=l+45+j*102
    if j<4:
        stroke(x,351,x+102,351,green,1.5)
        stroke(x+52,347,x+58,351,green,1.5);stroke(x+52,355,x+58,351,green,1.5)
    if j==4:stroke(x,351,x,416,rust,1.4)
    if j==0:stroke(x,351,x,416,rust,1.4)
    if j<4:
        stroke(x,416,x+102,416,rust,1.4)
        stroke(x+53,412,x+47,416,rust,1.4);stroke(x+53,420,x+47,416,rust,1.4)
    dot(x,351,12,green if j<4 else rust)
    txt(x,355,str(j),'B',11,'#FFFFFF','center')
    txt(x,329,s,'B',12,ink,'center')
for j,s in enumerate(['Undo launch','Undo writing','Undo test','Undo copy']):
    txt(l+96+j*102,444,s,'S',11.5,rust,'center')
txt(W/2,388,'One fixed operation advances the whole system.','G',11.3,ink,'center')
sub(509,'The interesting part is the return')
y=para(524,'We constructed a reversible model with 480 active dimensions. At stage four the reader and indicator agree. After eight steps every register is back at the beginning, including the blank notebook. The same sequence then repeats.')
y=para(y+10,'Now allow a second reader to keep a separate copy. Even though the original gates still run backwards, the first system can fail to return. A surviving record changes which parts of the past can be put back together.')
y=para(y+10,'The source, interactions and two clocks are specified. One provides a phase for the comparison. The other orders the gates. Whether nature selects those ingredients remains open.')
y=para(y+12,'Whole.md gives the dynamics. The 480 dimensions count the occupied energy sector with the two bits and the controller. This is a mathematical model and numerical replay.',size=10.8,lead=14.4,font='S',col=muted)
finish(y)

head(2,'The signature   /   Motion between ticks')
title('Identical ticks, different answers')
y=para(118,'Imagine a hand making one third of a turn between photographs. Another makes a whole extra turn each time. The photographs are identical. A physical comparison between the two hands can depend on what happened between the photographs.')
y=para(y+10,'In the quantum model, a reader gets three witnesses and a reference with two energy levels. The reference is one tick out. The test must accept every correctly aligned set. How often can the best allowed test spot the mistake?')
box(l,265,w,220,pale)
txt(l+18,291,'CHANCE OF DETECTING THE WRONG TICK    /    THREE WITNESSES','B',10.8,green)
for j,(s,value) in enumerate([('Only the three sampled phases matter',1-125/372),('Conserve ordinary energy, levels 0, 1, 2',1-213448949/412234920),('Conserve ordinary energy, levels 0, 4, 8',0)]):
    y=319+j*54
    txt(l+18,y,s,'S',12.5,ink)
    box(l+18,y+9,363,11,'#D3E4DE',2)
    if value:box(l+18,y+9,363*value,11,green,2)
    txt(r-17,y+16,f'{100*value:.2f}%','B',13.5,rust if not value else green,'right')
sub(520,'Why one choice makes a mistake invisible')
y=para(535,'The reference has an energy gap of one unit. To compare the phases without a third clock, there must be two ways of reaching the same total energy. The records need a pair of energies one unit apart to compensate for the reference.')
y=para(y+9,'With levels 0, 4 and 8, every sum stays a multiple of four. No number of those records can supply the missing gap. With levels 0, 10 and 23 the first such pair occurs at seven witnesses. Three lots of 23 give 69 and seven lots of 10 give 70.')
y=para(y+9,'That seven-witness test catches only about three mistakes in ten million. Whether detection is possible and whether a useful experiment can see it are separate questions.')
y=para(y+12,'Clock.md derives the probabilities and the first detection count. The extra turn is an analogy for different generators with identical sampled transformations.',size=10.8,lead=14.4,font='S',col=muted)
finish(y)

head(3,'The comparison   /   Two sources')
title('A test with no hidden answer key')
y=para(116,'In the previous study, two possible sources had identical pairwise distinguishability. The difference was a sign in the product of three overlaps. A reader who already knew the correct age could tell their capabilities apart. Can a reader inside the system do it?')
sub(207,'Use only the relation that survives preparation')
y=para(221,'A launch produces a signal and a reference with a common phase. Each viewed alone has no preferred phase. A shield keeps the reference away from the writer. Every submission is graded, and the test conserves ordinary energy.')
box(l,302,w,169,pale)
for j,(s,v,t) in enumerate([('Source A',.9328467748,.7010734593),('Source B',.9737664967,.6870260664)]):
    x=l+21+j*242
    txt(x,329,s,'B',13,ink)
    for i,(name,q,col) in enumerate([('Linked',v,green),('Dephased',t,rust)]):
        y=355+i*51
        txt(x,y,name,'S',11.6,col)
        txt(x+197,y,f'{100*q:.2f}%','B',12.4,col,'right')
        box(x,y+7,197,10,'#D3E4DE',2)
        box(x,y+7,197*q,10,col,2)
stroke(W/2,320,W/2,450,line)
txt(l,491,'Linked values are optimal. Dephased values use those same circuits with the clock relation removed.','S',10.6,muted)
y=para(516,'Source A can pass on at most 93.2847% of submissions. Source B can reach 97.3766%. A measured score reliably above the first ceiling would challenge the Source A model, given calibrated energy levels, isolation and the specified test.')
y=para(y+10,'The comparison has a control. Remove coherence between the two clock levels without changing either energy histogram. The original circuits now score about 70% and 69%. Even a redesigned converter cannot exceed 85% in that control.')
y=para(y+10,'Passing is easier than making three perfect witnesses. With the specified energies and no extra source of energy coherence, making three exact product records has zero probability. An added coherent supply changes that result.')
y=para(y+11,'Joint.md and Energy.md give distinct bounds for checking and preparation. Cap.lean verifies the 93.2847% ceiling from nine quadratic inequalities and the input budgets. No trial data were used.',size=10.6,lead=14.3,font='S',col=muted)
finish(y)

head(4,'The cost   /   A surviving notebook')
title('What can be put back?')
y=para(118,'In the Source A experiment the indicator says yes about 93 times in 100. At the moment the answer is copied, give another reader a private note. Then seal the note away from all further operations on the original system.')
box(l,194,w,200,cream)
txt(l+18,222,'CHANCE OF RESTORING THE ORIGINAL SYSTEM','B',10.6,rust)
for i,(s,t) in enumerate([('No surviving copy, reverse all gates','100%'),('Perfect copy kept, redesign the return','93.28%'),('Perfect copy kept, reverse the original gates','87.47%')]):
    y=259+i*50
    txt(l+18,y,s,'G',12.4,ink)
    txt(r-20,y,t,'B',15.2,green if i==0 else rust,'right')
    if i<2:stroke(l+18,y+17,r-20,y+17,line)
sub(432,'What limits an improved recovery?')
y=para(447,'The note makes the two outcomes distinguishable elsewhere. A reader unable to touch it can map one outcome back to the starting state. Mapping both there would erase their difference inside a reversible operation. The best choice restores the more likely outcome.')
y=para(y+10,'Partial notes give a continuous trade-off. The more precisely the extra reader can identify the outcome beyond its prior odds, the less completely the first system can be restored. The calculation includes the extra information carried by rare failures.')
sub(y+32,'Returning only the clock is a different problem')
y=para(y+47,'Insist that the phase reference must come back perfectly whenever a test passes. Also insist that genuine records always pass. For a connected family of overlapping clock states, the test then accepts every age in the family against every other. The reusable clock has lost its ability to expose a mismatch under these rules.')
y=para(y+12,'Whole.md derives the notebook limit. Reuse.md and Reuse.lean explain the exact-return obstruction. Renew.md studies a separate case where only the source must be restored and a coarse mark can survive.',size=10.7,lead=14.4,font='S',col=muted)
finish(y)

head(5,'The wider question   /   Relative motion')
title('When the longer route wins')
y=para(118,'A station launches two packets at once. Each repeats a sequence of return journeys called A and B. The first does A twice and B once. The second does B first and then A three times. Assume immediate relaunch and fixed route identities.')
box(l,202,w,169,pale)
txt(l+19,228,'ONE STATION    /    ORDER OF ARRIVAL IN A REVERSIBLE MODEL','B',10.6,green)
for i,(word,score) in enumerate([('AAB',14),('BAAA',12)]):
    y=257+i*53
    for j,z in enumerate(word):
        x=l+37+j*41
        box(x-15,y-10,30,28,green if z=='A' else rust,5)
        txt(x,y+9,z,'B',12.4,'#FFFFFF','center')
    stroke(l+204,y+4,l+204+score*12,y+4,ink,1.8)
    dot(l+204+score*12,y+4,4,ink)
    txt(r-20,y+8,f'Tick {score}','B',12.7,ink,'right')
txt(l+19,352,'The station needs only the winner. The ticks are shown here for the calculation.','S',10.7,muted)
y=para(397,'If A and B each take a fixed positive time on any common clock, the extra A makes the second packet later. Changing the speed of the station clock cannot put the events in the opposite order.')
y=para(y+9,'In a model where each route has its own changing rate of progress, this result forces the ratio of their delay scales to increase by more than 50% during some B passage. A common change in scale remains invisible. Identifying which route changed needs another physical standard.')
sub(y+31,'What the two experiments tell us')
y=para(y+45,'For the clock, two ways of reaching the same energy let us detect a phase difference. For the race, two ways of travelling from the same start let us detect a change in relative rates. Each conclusion survives a change in the labels used to describe it.')
y=para(y+9,'The remaining question is why a world supplies these alternatives, their interactions and stable ways to compare them. The construction gives a consistent example. It leaves the choice of physical law open.')
y=para(y+11,'Metric.md gives the flow assumptions and the reversible example. Cycle.lean checks the inference given the derivative law. Across R537, 23 statements are formalized. The broader proofs are research drafts.',size=10.6,lead=14.3,font='S',col=muted)
finish(y)
c.save()
