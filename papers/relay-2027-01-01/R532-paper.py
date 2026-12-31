"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R532-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R532-Who-chooses-the-question.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('Who gets to choose the question?')
c.setAuthor('Daniel John Murray')
c.setSubject('A sharp finite-memory limit and an independent check of a shared record')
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
    txt(l,39,'BOUNDED OBSERVER     /     R532','B',10.4,green)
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
head(1,'Research note   /   The result')
title('Who gets to choose the question?')
txt(l,118,'Daniel John Murray    ·    Bounded Observer programme    ·    AI-assisted mathematical research','S',11,muted)
y=para(143,'Three readers give the same account of an event. They pass every comparison. A fourth device checks a uniformly chosen detail and confirms it every time. How far can their story be from what happened?',size=14,lead=19)
sub(y+34,'One extra memory level changes the answer')
y+=49
box(l,y,w,148,pale)
txt(l+17,y+24,'16 RANDOM BITS    /    WORST AVERAGE CHANCE OF RECOVERING THE ORIGINAL','B',10,green)
for i,(cap,p,col,label) in enumerate([(17,1,green,'100%'),(18,1/511,rust,'1 in 511')]):
    yy=y+49+i*36
    txt(l+18,yy+10,str(cap)+' levels','B',12,ink)
    box(l+108,yy,278,13,'#D3E2DF',0)
    box(l+108,yy,278*p,13,col,0)
    txt(r-18,yy+11,label,'D',13,col,'right')
txt(l+18,y+128,'Levels count the verifier’s Hilbert-space dimension. Even pooling all three readers can leave this uncertainty.','S',10.1,muted)
y=para(y+166,'The verifier chooses which detail it can check. Every detail is equally likely, even for a fixed original word. Yet the choice can be correlated with what the readers have forgotten. The second line is the exact worst case over all allowed preparations, averaged over the source.')
sub(y+34,'One question the verifier cannot choose')
y=para(y+45,'Keep a private reference to a single bit selected independently of the devices. Question the readers about that bit after they commit. For the construction on page 2 the mismatch rate jumps from zero to <b>128 in 511</b>. Faithful copies keep passing.')
y=para(y+16,'This is the difference between checking whether several accounts agree and checking whether they track their source. Both questions have mathematical answers once we specify who can choose the test and what each party can retain.')
stroke(l,y+20,r,y+20)
y=para(y+31,'<b>Scope.</b> Exact predictions for specified finite quantum devices. No physical experiment has been run. The main theorems are written proofs for review. The accompanying Lean files check selected mathematical steps and numerical constants.',size=10.6,lead=14,col=muted,font='S')
finish(y)

head(2,'The mechanism   /   A finite construction')
title('An honest check can miss half the page')
y=para(117,'Write a fresh, uniformly random string of sixteen bits. The writer privately picks a half with equal chances and prepares the verifier to check it. The verifier samples uniformly inside that half. All three readers get the same copy, altered only in the other half.')
y+=18
box(l,y,w,161,pale)
for j,(label,bits) in enumerate([('Original','1100100101011100'),('Readers','1100100111100101')]):
    txt(l+16,y+57+35*j,label,'B',11,ink)
    for i,b in enumerate(bits):
        xx=l+91+23*i+(10 if i>=8 else 0)
        changed=j and b!='1100100101011100'[i]
        box(xx,y+40+35*j,20,24,rust if changed else '#FFFFFF',3)
        txt(xx+10,y+57+35*j,b,'B',12,'#FFFFFF' if changed else ink,'center')
txt(l+91,y+25,'PROTECTED THIS ROUND','B',10,green)
txt(l+285,y+25,'CHANGES ALLOWED','B',10,rust)
txt(l+16,y+130,'Every reported index falls in the protected half. In other rounds the halves exchange roles.','S',10.5,muted)
txt(l+16,y+146,'The highlighted bits show one permissible change. Readers never receive the branch label.','S',10.5,muted)
y=para(y+186,'For either choice of half, use 511 equally likely tickets. One keeps the string unchanged. Give two tickets to each of the 255 nonempty ways of changing bits in the unprotected half. After averaging over halves, the unchanged case and all 510 changes have identical probability.')
sub(y+32,'Count backwards from a displayed copy')
y=para(y+44,'There is one original with no changes, 255 possible changes confined to the left and 255 confined to the right. Every original was equally likely before the test. Every possible original consistent with this copy therefore has probability 1/511. Even pooled readers hold only the same copy.')
y=para(y+14,'The challenge bit differs in 128 of those 511 possibilities. The private check therefore catches this mechanism about once in four trials. Across sixteen independent trials its chance of escaping every time is about 0.992%. Other mechanisms may be harder to detect.')
stroke(l,y+20,r,y+20)
y=para(y+31,'<b>What is held fixed?</b> The original coordinate tests include a baseline, every pair asked the same coordinate with the third at baseline, and an active comparison to the verifier’s sign. Each reader gets one local setting and returns one sign. The source is hidden during guessing. The verifier’s own memory and the later test transcript are excluded.',size=10.6,lead=14,col=muted,font='S')
finish(y)

head(3,'Proof outline   /   The memory limit')
title('Why 511 is the exact average limit')
y=para(118,'The construction explains how so much can be hidden. The harder question is whether a quantum writer could hide still more. Here is the structure of the lower bound for sixteen bits. The complete argument for every length is in Hidden.md.')
for number,label,body in [
('1','Extract a common word from the answers.','Perfect baseline and pair correlations let a reader’s operation be transferred to either partner on the prepared state. Two such transfers exchange the order of any two bit queries on the occupied support. The resulting commuting sign ratios give a simultaneous word at each reader. All three words coincide.'),
('2','Count the directions available to the verifier.','For a displayed word, collect the verifier vectors that cannot give a wrong sign for that word. Each of the sixteen single-bit neighbours needs a separate independent direction outside this subspace. At dimension 17 there is just one direction left, with nonzero weight at every index. An altered word cannot use it.'),
('3','At dimension 18 the remaining space is at most a plane.','In a plane, avoiding a particular bit confines the remaining vectors to at most one line. Bits avoided on the same line form a group. For a fixed displayed word, changes must lie wholly inside one such group. If every group has size at most eight, the largest total comes from two groups of eight.'),
('4','Allow for the possibility of a larger group.','A group with nine or more bits can leave more possibilities on a particular output. However, calibration forces enough probability onto outputs that preserve the whole group. Counting disjoint classes over the possible group values gives a better average guess than one in 511. The average is the relevant limit.')]:
    y+=27
    dot(l+11,y-4,10.4,green)
    txt(l+11,y,number,'B',11,'#FFFFFF','center')
    txt(l+32,y,label,'B',13,ink)
    y=para(y+9,body,l+32,w-32,11.9,16.8)
y+=19
box(l,y,w,79,cream)
txt(l+15,y+21,'WHY THE EXAMPLE FITS IN EIGHTEEN LEVELS','B',10.4,rust)
y=para(y+29,'Give each of the two eight-bit blocks a nine-dimensional memory. A coherent state in the selected block yields a uniform coordinate there and its true sign. The two blocks occupy orthogonal sectors, so the retained dimension is 9 + 9.',l+15,w-30,10.6,13.6,ink,'S')
finish(y+5)

head(4,'A prospective test   /   What must be trusted')
title('Ask after the record is made')
y=para(117,'A single private bit can expose the example. For a guarantee against arbitrary finite quantum preparations under the stated isolation assumptions, give the devices a stronger task. A parity is the answer to “Did an odd number of the selected bits equal one?”')
y+=15
box(l,y,w,155,pale)
for i,(n,t) in enumerate([('Write','Generate a fresh word. Keep one private parity and its mask label, chosen independently from 64 possibilities. The pair takes 128 classical states.'),('Ask','Give the verifier the label. Give the first two readers independent random masks. Choose the third mask so the three combine to the selected one by bitwise addition modulo two.'),('Score','Count a loss if either the verifier or the combined reader parity disagrees with the private answer. Keep every round.')]):
    yy=y+12+i*47
    txt(l+14,yy+11,n,'B',12,green)
    end=para(yy,t,l+73,w-87,10.6,13.6,ink,'S')
    assert end<=yy+45
y=para(y+171,'Under this protocol, a joint loss rate of 0.4% or less guarantees at least <b>97.67% probability that all four devices could each recover the entire source word</b> with suitable local readouts. This bound concerns underlying probabilities. Sampling uncertainty needs its own calculation.')
sub(y+30,'A test plan fixed in advance')
y=para(y+41,'Allow up to five failures in 1,758 trials. Under the model, the probability of meeting that threshold while the average conditional chance of failed recovery is at least 5% is below 1%. The masks, exact bounds and alternative zero-loss plan are in Trial.md.')
sub(y+30,'The unresolved foundation')
y=para(y+41,'How could an observer inside a system establish that its challenge was independent of the devices? A prearranged choice can reproduce every answer frequency of the four-device test without an external reference. Even testing each memory separately for advance knowledge can miss the joint dependence.')
y=para(y+13,'Protected.md gives a partial answer. Compare two complete preparations of the same input. This can limit the advantage of advance knowledge if the preparations are independent and a separate choice of test is protected. Give both copies the same hidden instruction and the guarantee fails.')
stroke(l,y+16,r,y+16)
y=para(y+24,'<b>Technical reading.</b> Late.md and Trial.md give the proof, based on Fourier measurements and the square-root decoder used by Lin and de Wolf (arXiv 2506.01903). Histories.md examines what can be established without assuming distinct physical sites. See the technical guide for all 30 formal components and eight numerical checks.',font='S',size=10.3,lead=13.3,col=muted)
finish(y)
c.save()
