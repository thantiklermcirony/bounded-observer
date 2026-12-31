"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R530-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R530-The-bounded-verifier.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('Can we check more than we keep?')
c.setAuthor('Daniel John Murray')
c.setSubject('Resource bounds for a verifier, three readers and a fresh word')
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
    txt(l,39,'BOUNDED OBSERVER     /     R530','B',10.4,green)
    txt(r,39,name.upper(),'B',10,muted,'right')
    stroke(l,51,r,51)
    stroke(l,793,r,793)
    txt(l,812,'RESEARCH DRAFT     /     31 DECEMBER 2026','B',9,muted)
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
head(1,'An internal verifier')
txt(l,96,'Can we check more than we keep?','G',29.3)
txt(l,124,'Daniel John Murray     /     Bounded Observer research programme','S',12.3,muted)
y=para(150,'Three readers claim to remember sixteen switches. To test them, does the person checking their answers need to remember all sixteen too?',size=15.3,lead=21)
sub(232,'It depends on who chooses the question')
y=para(245,'Imagine asking whether an odd number of a chosen subset of switches were on. If someone else can choose any subset after a delay, a perfect verifier must be ready for every switch. If the verifier can draw a uniformly random subset and its correct answer together, there is a smaller quantum construction.')
assert y<329
box(l,338,w,179)
txt(l+16,362,'MINIMUM STORAGE ACROSS THE DELAY     /     A 16-BIT WORD','B',10,green)
for i,(s,v,col) in enumerate([('Classical, self-selected',16,ink),('Quantum, self-selected',9,green),('Quantum, externally chosen',16,rust)]):
    x=l+178
    t=381+33*i
    txt(l+16,t+12,s,'S',10.7)
    box(x,t,13*v,15,col,3)
    txt(x+13*v+10,t+12,str(v)+(' bits' if not i else ' qubits'),'B',11,col)
txt(l+16,499,'The drawing counts register units. A bit and a qubit have different physical requirements.','S',10,muted)
sub(552,'The surprise is what the smaller verifier can establish')
y=para(567,'In the proposed test the nine-qubit verifier can score a question exactly while being unable to guess the full word with even 1% accuracy. Yet a perfect population score forces the whole word to be recoverable by each reader, subject to the stated assumptions.')
y=para(y+11,'The verifier knows one answer per preparation. Changing the question after seeing that answer would destroy the guarantee. To make the question genuinely informative, it must be hidden from the readers during writing.')
y=para(y+13,'<b>Scope.</b> This is a mathematical result about memory retained across a delay in a finite quantum model. No device was built or tested. We count all storage paths, including hidden random seeds.',col=rust)
finish(y)

head(2,'The reader test')
title('Put a new event between two checks')
y=para(116,'Three devices can agree about an event that never happened if they were given the same script. Choose a fresh uniform word U only after the devices have been prepared. Allow a writer to act. Cut off the writer. The devices must now rely on what remains available locally.')
box(l,198,w,106)
for x,label,lower in [(l+16,'01    Write','Fresh word U'),(l+181,'02    Wait','Local memory only'),(l+348,'03    Ask','One mask per site')]:
    txt(x,232,label,'B',14.5,green)
    txt(x,262,lower,'G',12)
for x in (l+155,l+323):
    stroke(x,219,x,280)
sub(340,'A check that fits in three signs')
y=para(354,'A mask is a list selecting switches. The verifier produces a uniform mask V and the sign of its parity on U. Choose two fresh uniform masks s and t. Give the readers s, t and V + s + t, respectively, where addition cancels repeated bits. These three questions are independent and uniform if the verifier and reader states are independent conditional on U. The readers win when their signs multiply to the verified sign.')
y=para(y+12,'Let w equal twice the win rate minus one. There are local measurements whose chance of getting the entire fresh word right at all three sites together is at least w². A 99% population win rate therefore implies joint recoverability of at least 96.04%.')
y=para(y+12,'The proof averages each reader’s sign observable against each binary parity pattern. The squares of those averages give a word measurement, with any unused probability assigned to a fixed label. Independence and nonnegative variance give the bound. It survives at each earlier stage that contains the complete input to subsequent local evolution.')
sub(y+34,'A sharp failure case')
y=para(y+46,'If one reader has no information about a fresh 16-bit word, even two perfectly informed partners cannot push the team above 50.1953125% wins. A fixed response using paired mask positions attains that ceiling. If two readers have no information, the ceiling drops to about 50.00076%. See Delay.md for the strategies and proof.')
y=para(y+15,'<b>Storage always means the complete route.</b> A lookup from another device can imitate a record in the device on the bench. Include that resource or the conclusion about a particular device no longer follows.',col=rust)
finish(y)

head(3,'The exact verifier cost')
title('Why nine qubits suffice and eight fail')
y=para(115,'Split the sixteen switches into two groups of eight. Each group has 256 possible subsets. Write a sign for every subset, plus for even parity and minus for odd. Use these two lists as amplitudes of one quantum state, divided by the square root of 512.')
sub(y+33,'One pair of amplitudes, one question')
y=para(y+45,'For each left subset a and right subset b use the sum and difference of their basis vectors, each divided by the square root of 512. The outer products of these vectors form a measurement. Summing the two signs cancels the cross terms. Each basis direction occurs in 256 pairs, so all the effects add to identity.')
y=para(y+13,'Identical signs allow only the sum outcome. Opposite signs allow only the difference. Each pair appears with probability 1 in 65,536. The measurement supplies a uniformly distributed subset of the original switches together with the correct parity.')
y=para(y+13,'The two empty subsets always have identical amplitudes. Removing their difference leaves a space of dimension 511. Nine qubits provide 512 dimensions, so the state fits.')
sub(y+35,'Why eight cannot do it')
y=para(y+47,'The table of signed outcome probabilities has 65,536 mutually orthogonal rows, one per word. Its rank is therefore 65,536. A classical memory with D alternatives permits rank at most D. A quantum memory of dimension D permits rank at most D², since Hermitian matrices have D² real coordinates.')
y=para(y+13,'Eight qubits would just meet the rank requirement. At equality the stored states would span the entire matrix space of Hermitian operators. Uniformity would then force the two effects for each subset to sum to a fixed multiple of identity. Rescaling them would let us choose any subset after the delay and learn its answer perfectly.')
y=para(y+13,'That includes checking any individual switch. Every two distinct words would have to occupy orthogonal supports, requiring 65,536 dimensions. Eight qubits supply only 256. This rules out equality and settles the whole-qubit count.')
box(l,y+18,w,75)
last=para(y+31,'<b>General result.</b> For n switches with n at least two, round n/2 up and add one qubit when the verifier samples the subset. For an externally chosen subset it takes n qubits. One switch always needs one qubit. See Verifier.md and Noise.md.',x=l+15,width=w-30,size=11.4,lead=15.3)
assert last<y+90
last=para(y+105,'<b>When accuracy falls short.</b> With exactly uniform subsets for every 16-bit word, the eight-qubit verifier must get more than 14.713% of its own answers wrong. That penalty concerns the verifier alone. It is separate from the reader trial on the next page.',size=11.1,lead=15.4,col=rust)
finish(last)

head(4,'Testing the assumptions')
title('A test that can be fooled')
y=para(116,'Suppose the writer knows which subset will be used. It can give one reader the correct sign and tell the other two to answer plus. Every trial passes. Even a perfect histogram of uniformly distributed questions would leave the leak invisible.')
y=para(y+12,'The experiment therefore needs independent control over the fresh choice, verifier, write interval, communication routes and question generation. The relevant isolation is physical. A formula cannot establish it from the score.')
sub(y+33,'What a finite result would mean')
y=para(y+46,'For a preselected word length and delay, retain every attempt. Use a fixed local replacement for missing responses. The study can use a separate, trusted question generator before any attempt to build a compressed verifier.')
y+=17
box(l,y,w,112)
for i,(v,desc) in enumerate([('1,200','Attempts'),('5','Maximum losses'),('0.93%','False-rejection bound')]):
    x=l+w*(i+.5)/3
    txt(x,y+49,v,'G',25,green,'center')
    txt(x,y+81,desc,'B',10.6,ink,'center')
y=para(y+129,'Five or fewer losses would count against the hypothesis that average simultaneous recovery of the full word is at most 95%. The bound permits strategies that adapt to earlier trials. Under independent losses at a rate of 0.2%, the calculated chance of passing is 96.45%. These are prospective numbers. No laboratory data were used.')
sub(y+34,'What remains open')
y=para(y+46,'A record can move from one component to another. The test speaks about the complete available system at a stage. It cannot locate the memory inside that system, explain why nature provides the quantum rules, or establish subjective experience.')
y=para(y+11,'There is a useful distinction here. The question generator may be smaller than the memories it checks. We still have to justify why the readers could not know its choice in advance. A shared seed is a physical resource too.')
y=para(y+12,'<b>Technical material</b>   Draft-R530 contains the derivations, 23 Lean components, numerical checks and a fixed study design. The full physical arguments are on paper. Sources include Cleve et al. on inner products, Gao on sequential measurements and Jain et al. on matrix factorization. References and scope are in Delay.md, Verifier.md and Noise.md.',font='S',size=10.3,lead=13.5,col=muted)
finish(y)
c.save()
