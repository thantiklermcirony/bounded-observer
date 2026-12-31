"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R528-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R528-When-two-memories-must-agree.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('When two memories must agree')
c.setAuthor('Daniel John Murray')
c.setSubject('Limits on preparation information in a six-edge Bell experiment')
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
    txt(l,39,'BOUNDED OBSERVER     /     R528','B',10.4,green)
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
head(1,'Quantum memories and shared records')
txt(l,100,'When two memories must agree','G',31)
txt(l,127,'Daniel John Murray     /     Bounded Observer research programme','S',12.3,muted)
y=para(155,'A source makes one choice and two readers answer separate questions. Can their joint performance prove that each reader could recover the choice, even if neither was given an ordinary written record?',size=14.8,lead=20)
assert y<235
sub(250,'A test with three questions on each side')
y=para(261,'A fair bit F selects a product signal |00⟩ or a Bell signal (|00⟩ + |11⟩)/√2. Give each reader one qubit and a finite quantum memory. Choose one of six pairs of questions at random. Each reader sees only their own question and returns a sign without communication. A win requires the prescribed parity. Keep every attempt. Write Y = 12 Pr(win) − 6.')
assert y<335
box(l,342,w,149,pale)
for x,label,align in [(l+15,'ONE READER’S MEMORY','left'),(r-108,'BEST SCORE','right'),(r-15,'WIN RATE','right')]:
    txt(x,366,label,'B',10,green,align)
for j,(name,score,win) in enumerate([('No information, independent memories at fixed F','4.488739','87.4062%'),('No information, extra Bell resource allowed at F = 1','4.529492','87.7458%'),('Both memories give the choice perfectly','4.598076','88.3173%')]):
    y=399+j*34
    stroke(l+14,y-21,r-14,y-21,'#CBDDD7')
    for pos,val,align in [(l+15,name,'left'),(r-108,score,'right'),(r-15,win,'right')]:
        txt(pos,y,val,'B' if j==2 else 'S',11.6,ink,align)
y=para(502,'Table 1. The partner can know F. In every row, at F = 0 the memories are separable, meaning a mixture of pairs of local states. In the last two rows the memories at F = 1 can share arbitrary entanglement. The entries are theoretical optima with separate strategies.',size=10.6,lead=13.9,col=muted,font='S')
assert y<555
sub(584,'The conclusion at the maximum')
y=para(596,'Both readers must possess perfectly distinguishable records in their memories alone. Each could read the choice without disturbing either conditional state. At lower scores the reliability depends sharply on what correlations the two memories are allowed to share.')
assert y<665
box(l,669,w,94,cream)
txt(l+14,691,'THE CONDITION THAT CANNOT BE DROPPED','B',10,rust)
y=para(702,'A probability table can look completely classical even when the device producing it violates the physical source condition. Page 3 constructs a case where all the scores look right but neither laboratory carries any evidence of the choice.',x=l+14,width=w-28,size=11.3,lead=15)
assert y<762
finish(y)
head(2,'Derivation')
title('A measurement that need never be made')
y=para(117,'Sign the observables so the score is the sum of correlations of Alice’s three signs with Bob’s differences D = Mᵢ − Mⱼ on the three cyclic pairs. Each difference abbreviates two separate trials. Include all control information in the prepared states. Binary measurements can be represented as reflections on a common enlarged local space by adding a fixed ancilla. All operators on opposite sides commute.')
sub(y+30,'1   Two different requirements on the same instruments')
y=para(y+40,'On any pure component v of the product branch, Alice can contribute at most twice the range of Bob’s three means. To reach four, Bob must have a pair of opposite certain signs. For this pair, |D| has value 2 on the local vector v, including its zero signal.')
y=para(y+10,'On the Bell branch, put S = M₁ + M₂ + M₃. Let A denote the opposite sign paired with D in each summand. The reflection identity Σ D² = 9I − S² gives')
eq(y+27,'Σ (D − √3 A)² + S² = 2√3 (3√3 I − Σ AD).',14)
y=para(y+47,'At the maximal Bell score 3√3, every square vanishes on the state. Consequently each |D| equals √3 on the support of the local Bell-branch state. This also holds if we append a fresh zero signal to its memory, because the actual local signal is maximally mixed and independent of the memory.')
sub(y+29,'2   The records are orthogonal')
y=para(y+39,'Every product component has a pair with eigenvalue 2. The Bell support has eigenvalue √3 for that same pair. Distinct eigenspaces of a Hermitian operator are orthogonal. The selected pair can vary between components. Taking their span still leaves two orthogonal memory supports. Exchanging roles proves the statement for the other reader.')
sub(y+29,'3   Below the maximum')
y=para(y+39,'Let Δ = (4 + 3√3)/2 − Y be the population shortfall, and let e be the minimum error of guessing F from one memory. The finite result gives')
eq(y+26,'e ≤ min(1/2, 7.012969 √Δ).',14)
y=para(y+43,'The proof in Record.md clips |D| above √3 and controls the overlap of the two mixtures. Small overlaps between individual vectors alone would be insufficient. The coefficient is conservative. This calculation assumes quantum mechanics and an audited source.',size=11,lead=15,col=muted)
finish(y)
head(3,'Two ways to be misled')
title('What an excellent score can hide')
sub(132,'One correlation changes the error law')
y=para(144,'When the two memories are independent at fixed F, each error obeys e ≤ Δ / 0.21867358. With hidden correlations, even memories that have no entanglement can violate every linear error bound. The example below is a calculation from explicit joint measurements.')
y=para(y+9,'At F = 0 send Bob one of two slightly different memory states. Alice knows which one and thus which of Bob’s two possible pairs will answer with certainty. At F = 1 an ambiguous component occurs rarely and costs little each time. Its frequency and its cost both shrink together. The score pays their product. The memory error pays only the frequency.')
assert y<291
box(l,298,w,153,pale)
txt(l+15,321,'AT THE SAME SCORE SHORTFALL OF 0.000086603','B',10,green)
for j,(name,label,value,color) in enumerate([('Independent memories, maximum allowed','0.03961%',.03961,muted),('Correlated example, actual minimum error','0.50000%',.5,green)]):
    y=347+j*49
    txt(l+15,y,name,'S',11.5,ink)
    txt(r-15,y,label,'B',12,color,'right')
    box(l+15,y+8,w-30,9,'#D0E0DE',3)
    box(l+15,y+8,(w-30)*value/.5,9,color,3)
y=para(464,'Figure 1. Bars start at zero. Values rounded. In the simple example Δ = 2√3 e². A different construction attains the sharp leading ratio e/√Δ of 0.759836 for one reader under separable memories on both branches. This limiting value is not a finite error certificate.',font='S',size=10.5,lead=13.8,col=muted)
sub(543,'A stronger failure if the physical assumption is dropped')
y=para(556,'Keep the same three ideal spin directions 120 degrees apart. Use the Bell state on branch one. On branch zero mix it with white noise, retaining a fraction 4/(3√3) of the Bell state. The sums are exactly four and 3√3. Both local states are identical on both branches. Even the entire local laboratory gives no information about F.')
y=para(y+10,'Every probability on branch zero nevertheless has a classical explanation. Choose a random edge to fail and a fair starting sign. Propagate the remaining signs around the cycle. The resulting twelve assignments reproduce all nine correlations and both sets of local means.')
y=para(y+10,'The alternative source is outside the model on page 1. This is why verifying the physical preparation matters even if the recorded answers look exactly right.',col=rust)
finish(y)
head(4,'Consequences and a proposed test')
title('How much room does a shared past take?')
y=para(117,'Store sixteen independent fair choices in three separate memories. Only after the writing is finished, randomly select a choice and a pair of readers. Give them the corresponding signal and test their answers. If every tested choice and pair attains the maximum under the same source conditions, the memories must meet two exact minima.')
assert y<207
box(l,211,w,102,pale)
for j,(val,label) in enumerate([('65,536','dimensions per memory'),('32 bits','total correlation across the three')]):
    x=l+19+j*w/2
    txt(x,258,val,'G',28,green)
    txt(x,287,label,'S',11.4,ink)
stroke(W/2,227,W/2,297,'#B6CFC7')
y=para(328,'Any two different histories differ on at least one question, so the supports of each reader’s two histories are orthogonal. Each store can decode the full word. The copies share information. Three uniform copies achieve both minima. Archive.md derives the noisy bounds and a conditional free-energy comparison. A display that only has to answer about the latest bit can be much smaller.')
sub(y+29,'A prospective single-choice experiment')
y=para(y+41,'Test whether at least one reader’s two memory states are identical. With a fair source under the second row of Table 1, precommit to 55,000 independent preparations and reject that hypothesis from 48,440 wins. The false rejection probability is at most 0.9662%. Ideal full-record performance gives 96.32% power. This experiment has not been run.')
y=para(y+10,'The win-rate gap is only 0.572 percentage points. Calibrate the complete incoming state, include hidden apparatus and timing cues, guarantee independent settings, and count missing answers by a rule fixed in advance. Rejecting the null alone cannot establish perfect recall.')
sub(y+29,'Scope and review')
y=para(y+40,'This work gives conditions for agreement inside a quantum experiment. It assumes the source alternatives, the law of quantum measurement and the comparison procedure. It does not derive their physical origin. The full argument is on paper. Thirty component statements were checked in Lean. Independent scientific review remains outstanding.',size=11.2,lead=15.6)
print('page 4 scope',y)
stroke(l,695,r,695)
txt(l,715,'COMPANION PROOFS AND BACKGROUND','B',9.8,green)
y=para(723,'R528 / Record, Pure, Sharp, Examples, Archive, Trial and Kernels. AI-assisted research draft. See also Wiseman, Jones and Doherty on steering (quant-ph/0612147), Šupić et al. on chained self-testing (arXiv 1511.09220), and Nayak on random access codes (quant-ph/9904093).',font='S',size=10.1,lead=13,col=muted)
finish(y)
c.save()
