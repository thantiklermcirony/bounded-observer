"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R539-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R539-What-the-reader-carries.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('What the reader has to carry')
c.setAuthor('Daniel John Murray')
c.setSubject('How the order of observations, the physical memory and the origin of records affect what a reader can learn')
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
    txt(l,39,'BOUNDED OBSERVER     /     R539','B',10.4,green)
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
head(1,'Research note   /   Which evidence survives?')
title('What the reader has to carry')
txt(l,118,'Daniel John Murray    ·    Bounded Observer programme    ·    AI-assisted mathematical research','S',11,muted)
y=para(144,'Two sources send three signals each. An observer can choose any pair, use any instrument and repeat the comparison on fresh preparations. Every pair gives exactly the same statistics for both sources. Can the observer detect a difference?')
y=para(y+10,'Yes, by preserving a relationship across all three. We built a finite mathematical model in which a detector can use that relationship to operate a switch.')
assert y<262
box(l,268,w,191,pale)
txt(l+18,294,'THE CHANCE OF A YES WHEN THE DEVICE IS READY','B',11,green)
for i,(s,x) in enumerate([('Independent timing',.50),('Shared timing, one comparison',17/32),('Shared timing, all four comparisons',5/8)]):
    t=321+36*i
    txt(l+18,t,s,'S',11)
    box(251,t-11,203,12,'#D8E6E2',3)
    box(251,t-11,x*203,12,green if i!=1 else '#46727D',3)
    txt(r-18,t,f'{x*100:g}%','B',12,ink,'right')
stroke(251+101.5,303,251+101.5,409,muted,.8)
txt(l+18,432,'Each bar shows a yes probability. The best single guess of the source is correct','S',10.7,muted)
txt(l+18,446,'56.25% of the time with equal prior odds. The independent score stays at 50%.','S',10.7,muted)
sub(490,'Why the third signal matters')
y=para(501,'Think of a timing pattern with a starting point and a steady advance. Two readings can fit many such patterns. A third can test whether the advance was consistent. Here the comparison uses interference between alternatives of equal total energy.')
y=para(y+10,'The earlier calculation inspected just one pair of alternatives. There are four disjoint pairs. Each raises the yes probability by 1/32. Adding all four is optimal in the specified three-record model.')
y=para(y+10,'A finite reversible device can prepare either case from a selected initial setting, compare the records and act on the result without drawing a random time. A sealed register carries what the reader cannot see.')
y=para(y+16,'Scope    These probabilities come from quantum calculations and simulations. No laboratory results are reported. The source, couplings and energy levels are prescribed. Device.md gives the construction and the proof of optimality.',size=10.6,lead=14.2,font='S',col=muted)
finish(y)

head(2,'Physical access   /   One visit per record')
title('Which question should come first?')
y=para(117,'Imagine carrying a memory with three allowed energy levels. It has to retain just enough of the first record to compare it with the next. The order of arrival can decide how much the reader learns.')
box(l,201,w,233,cream)
txt(l+17,228,'SAME THREE RECORDS     /     SAME MEMORY LEVELS  0, 1, 3','B',11,rust)
for j,(labels,note,value) in enumerate([('ABC','Begin with the outer record','8.84 points'),('BAC','Begin with the middle record','12.50 points')]):
    t=266+77*j
    for i,a in enumerate(labels):
        x=l+35+51*i
        if i<2:stroke(x,t,x+51,t,muted,1.1)
    for i,a in enumerate(labels):
        x=l+35+51*i
        dot(x,t,16,green if a=='B' else ink)
        txt(x,t+4.6,a,'B',14,'#FFFFFF','center')
    txt(l+17,t+36,note,'S',11.5,muted)
    box(284,t-8,183,15,'#E5DBCF',3)
    box(284,t-8,183*(1/sqrt(2) if j==0 else 1),15,rust if j==0 else green,3)
    txt(284,t+26,value,'B',14)
txt(l+17,416,'Values give the greatest difference in yes probabilities, in percentage points.','S',10.7,muted)
sub(466,'The middle level has two jobs')
y=para(478,'The first outer record has two alternatives to compare, spanning levels zero to one and one to two. The middle level participates in both. The memory can carry each difference separately. It lacks three consecutive levels to carry both together without loss.')
y=para(y+10,'Starting with B needs just one difference of two units. The memory can carry it between its levels one and three. At the next step, a difference of one unit suffices. The full distinction survives.')
y=para(y+10,'No single record predicts which source was chosen. The value of the first question lies in what it lets the reader ask later.')
y=para(y+16,'Assumptions    Each visit uses an energy-covariant operation. The reader has fresh, independent energy supplies and no access to spent signals. All coherent memory counts. Order.md derives the full table for every reading order. The replay checks 384 constructions.',size=10.6,lead=14.2,font='S',col=muted)
finish(y)

head(3,'A second experiment   /   The limits visible in answers')
title('Measuring the reader from outside')
y=para(117,'Consider a second experiment with eight two-level signals. The task is to identify a hidden plus or minus sign. Any seven signals together are uninformative. We can predict the best result in two different ways.')
y=para(y+9,'The first method limits how much energy difference the memory can carry. The second counts independent patterns in the answers when we vary earlier and later signals. That count is the rank of a table. Both methods lead to the same curve for this family.')
assert y<272
box(l,274,w,205,pale)
for x,s in [(l+18,'TABLE RANK'),(l+121,'ENERGY SPAN'),(l+229,'PATHS KEPT'),(r-118,'BEST SUCCESS')]:
    txt(x,302,s,'B',10,green)
stroke(l+18,313,r-18,313)
for i,(rank,span,paths) in enumerate([(2,0,0),(3,1,16),(4,2,54),(5,3,68),(6,4,70)]):
    y=335+24*i
    for x,s in [(l+18,rank),(l+121,span),(l+229,f'{paths} of 70'),(r-118,f'{50+100*paths/512:.2f}%')]:
        txt(x,y,str(s),'B' if i==2 else 'S',12.5,green if i==2 else ink)
txt(l+18,461,'Each row pairs two separate limits giving the same optimum. The units are different.','S',10.5,muted)
sub(511,'A counting problem')
y=para(522,'Imagine a line that moves one step up or down with each arrival. A useful path returns to the starting point. There are 70 ways to do this in eight steps. If the line may go only two steps away, 54 survive.')
y=para(y+9,'The rank proof lets the allowed positions change after each arrival. It proves that no scattered choice can beat a centered band. This conclusion needs the reader’s answer to stay unchanged under a common phase shift.')
y=para(y+10,'An outside phase reference breaks the limit. A rank-two reader using that reference can reach the unrestricted score. The failure gives us a way to check what the calculation assumes.')
y=para(y+12,'Technical route    Rank.md uses the One Law to bound the coefficients under a calibrated split. Stream.md constructs a sequential reader. Rank is measurable in principle through varied input settings. Noise and the cost of calibration are separate limits.',size=10.6,lead=14.2,font='S',col=muted)
finish(y)

head(4,'Origin of evidence   /   The control experiment')
title('Thirteen attempts, or one repeated?')
y=para(118,'Use the eight-signal experiment with a memory spanning two energy units. Now offer the reader thirteen batches. Every batch viewed alone has precisely the prescribed state in both versions below.')
box(l,190,w,235,pale)
txt(l+18,214,'BEST PROBABILITY OF A CORRECT ANSWER','B',10.8,green)
X=lambda t: l+60+(t-1)*(w-94)/12
Y=lambda a: 381-(a-.5)*285
for a in [.5,.6,.7,.8,.9,1.]:
    stroke(X(1),Y(a),X(13),Y(a))
    txt(X(1)-10,Y(a)+3,str(round(100*a))+'%','S',9.7,muted,'right')
p=54/256
for t in range(1,14):
    if t>1:
        stroke(X(t-1),Y(1-(1-p)**(t-1)/2),X(t),Y(1-(1-p)**t/2),green,2)
        stroke(X(t-1),Y(.5+p/2),X(t),Y(.5+p/2),rust,1.9)
    dot(X(t),Y(.5+p/2),2.6,rust)
    dot(X(t),Y(1-(1-p)**t/2),2.6,green)
    if t in (1,3,5,7,9,11,13):txt(X(t),397,str(t),'S',10,muted,'center')
txt(W/2,415,'Batches received','S',10,muted,'center')
txt(r-43,269,'Independent    97.70%','B',12,green,'right')
txt(r-43,342,'One shared condition    60.55%','B',12,rust,'right')
sub(456,'What changes between the two sources?')
y=para(468,'In the first, each fresh batch has a 54 in 256 chance of giving a decisive answer. Otherwise the reader gets no information. With repeated independent chances, the probability of still having no answer falls quickly.')
y=para(y+10,'In the second, one hidden condition decides whether every batch will be useful or every batch will be silent. The reader sees precisely the same single-batch evidence. Repetition gives no further advantage.')
y=para(y+10,'The next physical question is how a finite system can renew useful records, pay for their storage and make the independence of its evidence testable. A closed cycle that erases its marks cannot establish that by repeating.')
y=para(y+14,'Verification    Repeat.md gives the exact repetition theorem. Sectors.md studies how few timing histories can pass restricted tests. The R539 package includes six numerical replays and 24 Lean statements supporting the papers. The general proofs remain on paper. These results do not establish universal dynamics.',size=10.6,lead=14.2,font='S',col=muted)
finish(y)
c.save()
