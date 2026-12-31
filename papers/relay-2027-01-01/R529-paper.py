"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R529-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R529-How-much-can-agreement-prove.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('How much can agreement prove?')
c.setAuthor('Daniel John Murray')
c.setSubject('A three-site test of accessible records and quantum response')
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
    txt(l,39,'BOUNDED OBSERVER     /     R529','B',10.4,green)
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
head(1,'Shared records')
txt(l,100,'How much can agreement prove?','G',30)
txt(l,126,'Daniel John Murray     /     Bounded Observer research programme','S',12.3,muted)
y=para(152,'Three readers answer questions about three switches. Every switch looks equally likely to be on or off. Could all three switches be wired to the same coin toss?',size=15.1,lead=20.2)
assert y<224
sub(247,'Two worlds that look the same one switch at a time')
y=para(257,'A fair coin copied into all three positions produces just 000 and 111. Three independent tosses allow eight words. Ask whether the first two positions differ. The copied coin never says yes. The independent coins say yes half the time.')
assert y<327
box(l,337,w,176)
txt(l+16,359,'POSSIBLE WORDS     /     AREA OF EACH DISC SHOWS PROBABILITY','B',9.9,green)
for i in range(8):
    x=195+44.3*i
    txt(x,386,format(i,'03b'),'B',11,ink,'center')
    dot(x,417,13 if i in [0,7] else 2,green if i in [0,7] else '#B5CDCA')
    dot(x,459,6.5,rust)
txt(l+16,421,'One coin','B',12)
txt(l+16,463,'Three coins','B',12)
txt(l+16,494,'The small grey points in the first row mark words with zero probability.','S',10.4,muted)
sub(550,'What if we cannot see the switches?')
y=para(561,'We study three separated devices. An experimenter sends each a short list of positions to combine. Each gives just one sign. A particular pattern of agreement can force a whole shared word to be readable, even though no device ever sends the word.')
y=para(y+12,'A second task asks the readers to use that information. In a finite quantum model we find the least storage needed for an ideal response, a lower bound with errors, and a statistical test that could reject a much smaller capacity.')
y=para(y+16,'<b>The boundary.</b> Those same devices could have arrived with the words already loaded. A shared record does not by itself prove a shared event, a duration or a cause.',size=11.7,col=rust)
finish(y)

head(2,'The record test')
title('Change the relation between questions')
y=para(117,'A mask lists bits. A 1 selects a position. The sum of two masks has a 1 exactly where they differ. Choose independent uniform masks s and t. Hide the change v. Each device sees only its own mask.')
box(l,193,w,104)
for i,(a,b) in enumerate([('REFERENCE','s + t + v'),('LEFT READER','s'),('RIGHT READER','t')]):
    x=l+w*(i+.5)/3
    txt(x,219,a,'B',10,green,'center')
    txt(x,249,b,'G',19,ink,'center')
    txt(x,279,'Returns one sign','S',10.8,muted,'center')
    if i>0: stroke(l+i*w/3,210,l+i*w/3,280)
sub(331,'What the sign products reveal')
y=para(344,'For each change v let F(v) be the average product of the three answers. Write β for F(0) and Q for the mean of F(v)² over all changes. For Q positive, the dimension d of each original local system satisfies')
eq(y+34,'d  ≥  β⁴ / Q',20)
y=para(y+58,'There are local measurements that recover matching words with probability at least β⁴. If β equals one, each device can recover the same word exactly. Its distribution is the inverse binary Fourier transform of F. Then Q is the chance that two independent draws give the same word.')
sub(y+36,'How the inference works')
y=para(y+45,'Average each sign observable against each possible parity pattern. Square those operator averages to get a local word measurement. Orthogonality makes its effects sum to identity. A three-factor inequality bounds agreement. Cauchy-Schwarz and the sum of the original measurement traces give the dimension bound. See Offset.md for the full argument.')
y=para(y+12,'If F vanishes at every nonzero change and β equals one, all words are equally likely. A three-bit test therefore requires at least eight distinguishable alternatives per device. With a single repeated fair bit it requires two.')
y=para(y+12,'For the copied coin, F is one for each change selecting an even number of positions and zero otherwise. Four of eight changes give one, so Q is 1/2. For independent coins only the unchanged case gives one, so Q is 1/8.')
y=para(y+12,'<b>Control.</b> All offset averages allowed here can be produced with enough shared classical memory. That is why the second task matters.',col=rust)
finish(y)

head(3,'The response test')
title('Four questions can do the work of eight')
y=para(117,'The reference gets a mask and uses the same sign measurement as before. Both readers know the mask. One also gets a random index on a three-point ring. The other gets the same index or its successor, equally often. The readers must agree unless the indices differ and the reference answers minus. The readers receive only their own index and the mask. They commit before learning the reference sign.')
sub(y+32,'What a perfect response costs')
y=para(y+43,'A plus sign permits a constant answer. For a minus sign, the six possible question pairs form a chained Bell test. A classical pair can satisfy at most five. A quantum pair can win about 93.30% of those rounds. Here perfect response means reaching the appropriate ceiling on average.')
y+=21
box(l,y,w,147)
for x,t in [(l+16,'UNIFORM THREE-BIT WORD'),(l+315,'REFERENCE'),(l+430,'EACH READER')]:
    txt(x,y+24,t,'B',9.6,green,'left' if x<200 else 'center')
for j,(label,k) in enumerate([('Record test alone',8),('One active mask with a fair sign',12),('Four spanning active masks',15)]):
    t=y+56+j*35
    stroke(l+14,t-20,r-14,t-20)
    txt(l+16,t,label,'S',11.6)
    txt(l+315,t,'8','B',13,ink,'center')
    txt(l+430,t,str(k),'B',13,rust,'center')
y=para(y+158,'Minimum local Hilbert dimensions. These count distinguishable alternatives in each device. They are neither a number of spatial dimensions nor a number of bits.',font='S',size=10.6,lead=13.7,col=muted)
sub(y+34,'Which four?')
y=para(y+46,'At perfect additive agreement each local answer table is a parity pattern up to a fixed sign. Compare 000 with 001, 010 and 100. Every nonzero word changes at least one answer, so each must support a minus response on some mask. It takes at least two dimensions at each reader for each such word. The zero word can use one. Seven times two plus one gives fifteen.')
y=para(y+13,'<b>Can the minimum be reached?</b> Share a word drawn uniformly among the devices. Use one fixed response for the zero word. For each other word supply one Bell pair to the readers. They can reuse the same choice of pair across alternative questions because only one question is asked per preparation.')
y=para(y+13,'Replace 100 by 011. Now the word 100 can hide. The same number of questions forces only fourteen dimensions per reader. For n bits the sharp worst-case count is n + 1 spanning response masks. The separate record comparison still uses the full mask distribution.',col=rust)
finish(y)

head(4,'Evidence and scope')
title('What could an experiment tell us?')
y=para(117,'The ideal result has a noisy counterpart. In the proof the reference answers first. We then ask which word it could still recover. This keeps the response score unchanged on average and lets us bound how much the first question can disturb the second.')
y=para(y+11,'In a constructed three-bit example, β is 0.9999 and all shifted means are zero. The active score misses its ceiling by 0.0001 in the units of Joint.md. With uniform active masks, each reader still needs at least fifteen dimensions. This example uses known population averages.')
sub(y+33,'A smaller claim that can be tested')
y=para(y+45,'Precommit to 5,600 fresh attempts. Keep every result. Randomize the schedule and prevent information leaking between sites. All shared memory and controllers must be counted. The same joint preparation and local measurements must be available across comparisons.')
y+=19
box(l,y,w,123)
for j,(a,b) in enumerate([('1,000','Zero change. Allow up to nine negative products.'),('4,000','2,000 pairs. Same change within a pair. At most 1,057 matches.'),('600','One active mask. Products 2 and 3 in Unknown.md must reach 100.')]):
    txt(l+18,y+28+j*36,a,'B',14,green)
    txt(l+89,y+28+j*36,b,'S',11.4)
y=para(y+137,'Passing all requirements would reject a dimension of four or less at any site, blindness of either reader to the tested reference sign, or a classical local response. Under the independent trial model the false-rejection probability is at most 1%. Ideal detection power is 96.37%. The experiment has not been run. Passing it would not establish the ideal dimensions.')
y=para(y+9,'Pairs use independent preparations. Copying the first result into the second trial makes every pair match, even when averaging the individual answers looks completely normal. That control fails the test.')
sub(y+34,'What was supplied, and what remains open')
y=para(y+44,'The model assumes separated participants, independent choices, ordering, a binary question structure and finite quantum composition. It assumes no spatial metric. The next question is whether a fresh event must leave a record that survives a specified delay. A preloaded label can already explain the present test.')
y=para(y+12,'<b>Review materials</b>   Draft-R529 includes the arguments, prior work, study design, scoring script and 41 Lean statements covering parts of the reasoning. The main physical deductions remain paper proofs. See Prior.md for the linearity tests and chained Bell results used here.',size=10.2,lead=13.6,font='S',col=muted)
finish(y)
c.save()
