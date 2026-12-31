"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R531-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R531-When-answers-become-a-record.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('When do answers become a record?')
c.setAuthor('Daniel John Murray')
c.setSubject('Three readers, a quantum counterexample and an exact comparison schedule')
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
def para(y,s,x=l,width=w,size=11.4,lead=15.8,col=ink,font='G'):
    q=Paragraph(s,ParagraphStyle('s',fontName=font,fontSize=size,leading=lead,textColor=HexColor(col)))
    _,h=q.wrap(width,H)
    q.drawOn(c,x,H-y-h)
    return y+h
def head(page,name):
    txt(l,39,'BOUNDED OBSERVER     /     R531','B',10.4,green)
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
head(1,'Research note   /   The question')
title('When do answers become a record?')
txt(l,119,'Daniel John Murray    ·    Bounded Observer programme    ·    AI-assisted mathematical research','S',11,muted)
y=para(147,'Three readers always answer correctly. Only one of them is asked about a particular bit at a time. Could they each have written down the whole answer sheet before learning which question would count?',size=14.2,lead=19.6)
y=para(y+17,'We construct two preparations with the same complete record of questions and replies. One contains a shared random word. In the other, even two of the three readers cannot independently read out one perfectly matching bit that varies. The checking device itself has exactly the same quantum state in both preparations.')
sub(y+34,'One extra comparison separates them')
y+=48
box(l,y,w,164,pale)
txt(l+18,y+23,'THREE BITS     /     PREDICTED PASS RATE','B',10,green)
txt(l+219,y+49,'Ordinary questions','B',11.4,ink)
txt(l+367,y+49,'Same bit to a pair','B',11.4,ink)
for row,name,val,col in [(0,'Shared random word',1,green),(1,'Quantum counterexample',2/3,rust)]:
    yy=y+74+row*42
    txt(l+18,yy,name,'S',11.6,ink)
    for xx,v in [(l+219,1),(l+367,val)]:
        txt(xx,yy,'100%' if v==1 else '66.7%','B',13.5,col)
        box(xx,yy+6,105,6,'#D1E1DF',2)
        box(xx,yy+6,105*v,6,col,2)
txt(l+18,y+151,'The pair comparison bypasses the checker. Both readers answer the same bit independently.','S',10.2,muted)
y=para(y+181,'The original test lets incompatible quantum measurements imitate a common record. On the extra trial, two readers are asked the same question on the same preparation. The third gives its usual reference sign. Now the two explanations make different predictions.')
sub(y+33,'How many questions would settle the general case?')
y=para(y+47,'For an unknown but exactly calibrated checker of minimum size, we derive the sharp number of additional question patterns in a fixed class of tests. For an n-bit word it is <b>n minus two</b>, or zero if n is smaller than two. For 16 bits it is 14. This counts different settings. It says nothing about how often each must be repeated.')
y=para(y+13,'The conclusion at perfect performance is precise. A local measurement is available to each reader that would recover the same word. This leaves open how the word arrived, whether it varies and whether it describes a real event.')
y=para(y+14,'<b>Status</b>    Mathematical results for a finite quantum model. The complete arguments are on paper. Selected steps have machine-checked proofs. All percentages here are predictions. No experimental data were collected.',font='S',size=10.7,lead=14,col=muted)
finish(y)
head(2,'Assumptions   /   What the test sees')
title('What a small checker can know')
y=para(122,'The checker has one fixed operation. It produces a bit position and a sign together. A 16-bit word has 65,536 possible values, yet the checker can do this job using a quantum system with just 17 dimensions. It cannot promise to return any particular bit chosen afterwards by somebody else.')
sub(y+32,'First count the alternatives that can be ruled out')
y=para(y+45,'For each word, suppose a preparation is possible that never gives a wrong sign and gives every position a chance to appear. An outcome rules out a family of preparations if it would be impossible for them. Intersect these restrictions one at a time.')
y+=18
box(l,y,w,101,pale)
for i,(lab,word) in enumerate([('8 words','***'),('4 words','0**'),('2 words','01*'),('1 word','010')]):
    x=l+63+124*i
    if i<3:stroke(x+24,y+30,x+99,y+30,'#79AFA3',1.5)
    txt(x,y+36,word,'B',18,green,'center')
    txt(x,y+56,lab,'S',11.5,ink,'center')
txt(l+18,y+84,'Three bits. Each restriction removes an alternative while retaining the target. Stars mark free choices.','S',10.3,muted)
y=para(y+117,'Starting from all words, each independent restriction takes one step. The surviving target state takes at least one more step above the empty set. In a quantum register this count can be no larger than its dimension. At the minimum, every perfect word leaves exactly one possible checker state. The general proof uses ordered sets of possible states before introducing quantum amplitudes.')
sub(y+32,'Now run the comparison without a supplied word')
y=para(y+46,'The three readers are separated. Each has a reference setting called zero and one setting per bit. They may have prepared their systems jointly with the checker. They may share quantum entanglement. They receive only the prescribed settings.')
for num,s in [('1','On reference trials, ask all three for their reference signs. Their product must be positive.'),('2','Otherwise the checker gives a position and a sign. Send the position to one randomly selected reader and zero to the other two.'),('3','Multiply the three replies. The result must equal the checker’s sign. Keep every trial.')]:
    y+=12
    dot(l+11,y+8,8.5,green)
    txt(l+11,y+11.5,num,'B',10.5,'#FFFFFF','center')
    y=para(y,s,x=l+32,width=w-32,size=11.2,lead=15.6)
y=para(y+13,'The checker can be calibrated for every word. Its actual preparation in this experiment is unrestricted. That distinction is what makes a counterexample possible.',size=11.1,lead=15.6,col=rust)
finish(y)
head(3,'The distinction   /   Two ways to pass')
title('Where the difference hides')
y=para(120,'A particularly useful checker compares each bit against the same internal reference. Call this the star design. With perfect scores, the action for a given bit at any reader can be reproduced at either of the other readers. To compare two bits from one site, move one operation to the second site and one to the third. At separate sites their order cannot matter.')
y=para(y+12,'Moving the operations back shows that the corresponding local signs can all be read together on the occupied state space. This is a deduction. The proof began with readers allowed to use mutually incompatible measurements.')
sub(y+34,'Why the third reader matters')
y=para(y+47,'For two readers, a quantum strategy can reproduce a perfect uniform record on every ordinary trial. Ask one reader instead to fill in the entire sheet before learning which bit counts. In the worst perfect strategy, its best probability of getting that bit right is')
y+=29
eq(y,'(1 + 1/√n) / 2     =     62.5%  for 16 bits.',14.8)
y=para(y+17,'Three readers with the star can each reach 100%. The argument extends to all minimum checkers whose effects can be written in a common real basis. Their measurement structure takes the form of a tree. The tree relates measurement outcomes and says nothing about physical space.')
sub(y+33,'Why the third reader can still be fooled')
y=para(y+46,'Move to a different allowed checker using complex amplitudes. For three bits, it needs four quantum dimensions. Each of three readers needs only a single qubit. The construction uses three possible tests of that qubit, usually called X, Y and Z. Each can give the right sign when asked. No two readers can recover the same variable label with certainty.')
y+=17
box(l,y,w,96,cream)
txt(l+17,y+23,'GIVE TWO READERS THE SAME QUESTION','B',10.7,rust)
para(y+34,'In the example their two-qubit state is uniform on the three-dimensional symmetric subspace. Two of its three dimensions give equal signs in the chosen basis. The third gives opposite signs. A shared answer sheet predicts equality every time.',l+17,w-34,10.9,14.7)
y=para(y+111,'Against this particular rival, 12 consecutive pair matches have probability (2/3) raised to the twelfth power, about 0.77%, if its conditional chance of matching stays at two thirds. This rules out neither all alternatives nor equipment faults. It is a small test of a specific difference.',size=11.2)
finish(y)
head(4,'The result   /   The limit')
title('Fourteen questions for sixteen bits')
y=para(121,'Fix the schedule before learning the checker design. On each extra setting, send the same index to two designated readers, and zero to the third. Their signs must multiply to plus. A reader sees only its own setting. The same preparation law and response rules apply across trial types.')
y+=18
box(l,y,w,105,pale)
for i in range(16):
    x=l+18+i*29.2
    box(x,y+17,24,27,green if i<14 else '#C4D6D3',4)
    txt(x+12,y+35,str(i+1),'B',10.7,'#FFFFFF' if i<14 else ink,'center')
txt(l+18,y+65,'14 indices checked together','B',11.6,green)
txt(r-18,y+65,'2 left over','B',11.6,ink,'right')
txt(l+18,y+87,'All 16 still appear in the original comparison. There are 49 original patterns and 14 extra ones.','S',10.6,muted)
y=para(y+122,'<b>Why fewer can fail.</b> Leave any three positions unchecked. The complex example can occupy precisely those positions while every other bit always says plus. All scheduled tests pass.')
y=para(y+12,'<b>Why fourteen suffice.</b> The pair comparisons let us separate the possible values of the checked signs without spoiling the remaining equations. Once those signs are fixed, the last two pairs of amplitudes lie in a three-dimensional space. Calibration forces their pair sums to agree after phase choices. The three-reader argument then applies, and the two remaining answers determine a unique lift back to the original checker.')
sub(y+33,'A shared record still has no date of birth')
y=para(y+46,'Imagine an event that chooses a uniformly random word. Readers might store it accurately, repeat a random word installed at the factory, or always invert the first bit. All three histories can leave exactly the same final state. Their chances of recording the event correctly are 100%, one in 65,536 and zero.')
y=para(y+12,'To tell those histories apart, change the event after preparation and preserve an independent reference. Even one privately sampled bit can test a proposed link to that event. The independence and storage of that reference must themselves be justified.')
y=para(y+15,'<b>Review path</b>    Start with Complex, Repair and Origin in Draft-R531. The argument assumes finite quantum systems, isolation, minimum capacity, uniform active calibration on all words and exact population success. Robust treats response errors with conservative constants. Prior work includes Riedel on redundant records and Kempe and colleagues on consistency tests. References, 29 Lean components and 15 synthetic checks are indexed in the guide.',font='S',size=10.4,lead=13.8,col=muted)
finish(y)
c.save()
