"""Generate the standalone four-page reader paper. Python, ReportLab and the named system fonts.
Usage on Windows: python R527-paper.py [path_to_new_pdf]. No network, trials or data files.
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
file=Path(sys.argv[1]) if len(sys.argv)>1 else Path('R527-When-both-readers-need-the-past.pdf')
if file.exists():raise FileExistsError(file)
for fam,font in [('S','calibri.ttf'),('B','calibrib.ttf'),('G','cambria.ttc'),('I','cambriai.ttf'),('D','cambriab.ttf')]:
    pdfmetrics.registerFont(TTFont(fam,str(Path('C:/Windows/Fonts')/font)))
pdfmetrics.registerFontFamily('G',normal='G',italic='I',bold='D',boldItalic='D')
pdfmetrics.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=A4
c=Canvas(str(file),pagesize=A4,invariant=True,pageCompression=1)
c.setTitle('When both readers need the past')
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
    txt(l,39,'BOUNDED OBSERVER     /     R527','B',10.4,green)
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
head(1,'Classical records in a quantum task')
txt(l,101,'When both readers need the past','G',31)
txt(l,128,'Daniel John Murray     /     Bounded Observer research programme','S',12.3,muted)
y=para(154,'Two readers receive a question each. Neither knows the other’s question. Can their answers tell us whether <i>each</i> had enough information to reconstruct an earlier choice made at the source?',size=15,lead=20.5)
print('lead end',y)
sub(246,'The experiment')
y=para(257,'A fair bit F selects one of two preparations. At zero, send the product state |00⟩. At one, send the Bell state (|00⟩ + |11⟩)/√2. Each reader receives one qubit and may have a classical record of the choice. Choose a fresh random edge of a six-setting cycle and award a win for the required parity. The score Y equals twelve times the win probability minus six.')
print('setup end',y)
box(l,345,w,144,pale)
for x,label,align in [(l+15,'PREPARATION INFORMATION','left'),(r-108,'BEST SCORE','right'),(r-15,'WIN RATE','right')]:
    txt(x,369,label,'B',10,green,align)
for j,(name,score,win) in enumerate([('Neither reader, even jointly','4.265421','85.5452%'),('One reader knows, the other is blind','4.488739','87.4062%'),('Both know the source bit','4.598076','88.3173%')]):
    y=401+j*34
    stroke(l+14,y-21,r-14,y-21,'#CBDDD7')
    for pos,val,align in [(l+15,name,'left'),(r-108,score,'right'),(r-15,win,'right')]:
        txt(pos,y,val,'B' if j==2 else 'S',12,ink,align)
y=para(499,'Table 1. Exact optima rounded for display. Each row permits its own best controls. The percentages are predictions under the specified model. No new trials have been performed.',size=10.4,lead=13.4,col=muted,font='S')
sub(564,'What the score would establish')
y=para(575,'The middle row is the decisive threshold. A population score above it requires a useful preparation record at each reader. At 4.59, each could guess the source bit incorrectly on at most 3.70% of trials from their own prior information. At the full optimum each could recover it exactly. The readers may encode the bit in entirely different ways.')
y=para(y+11,'This conclusion uses the actual score. It does not require an independent certificate that the devices found the best settings. The result does require the source, access and timing conditions specified on page 2.')
box(l,708,w,61,cream)
y=para(719,'<b>Scope.</b> A spare shared Bell pair would let the readers ignore the source and beat every row. A claim about retained history is only as good as the accounting of physical resources.',x=l+14,width=w-28,size=11.5,lead=15,col=ink,font='S')
finish(y)
head(2,'Model and geometric proof')
title('One reader has to use the same settings')
y=para(117,'Let μ be the probability of F = 1. Let A and B denote the two readers. Include in each finite classical record all information available before the questions, including clocks, schedule, controller state, random seeds and earlier trials. Given F, the pure state specified on page 1 is independent of those records. Allow independent local ancillas. Exclude other shared quantum resources, preparation-dependent quantum side channels and communication during play.')
y=para(y+9,'Each reader has three binary measurements. Select one of the six adjacent pairs in the cycle below uniformly and independently of all prior variables. Each reader receives only their own input and reports a sign. The required signs agree except on the last edge. Keep all attempts.')
eq(y+24,'A₀   →   B₀   →   A₁   →   B₁   →   A₂   →   B₂   →   −A₀')
y=para(y+36,'Sum the six signed correlations to get Y. The win probability is 1/2 + Y/12. Condition on B’s record, so the posterior probability of a Bell pair is p. Give A the true preparation and B’s record as well. B must use one triple of measurements for both states.')
y=para(y+9,'The optimum can use projectors. With the other choices fixed the objective is affine in each effect, and a nonprojective eigenvalue can be perturbed either way. A constant setting forces Y ≤ 4. Start there and move the sign reversal to the closing edge by relabelling. The neighbouring mismatch probabilities must sum to at least one, since the two endpoints are opposite constants.')
print('model end',y)
sub(438,'A triangle on the sphere of spin directions')
# Fair posterior, optimal chord parallel to Z. Horizontal coordinate X, vertical coordinate Z.
u=(sqrt(73)-1)/12
h=2*u*sqrt(1-u*u); x=1-2*u*u
cx=l+82;cy=535;rad=66
c.setStrokeColor(HexColor(line));c.setLineWidth(1);c.circle(cx,H-cy,rad,fill=False,stroke=True)
stroke(cx-rad,cy,cx+rad,cy,line)
stroke(cx,cy-rad,cx,cy+rad,line)
pts=[(cx+x*rad,cy-h*rad),(cx+x*rad,cy+h*rad),(cx-rad,cy)]
for j,a in enumerate(pts):
    stroke(*a,*pts[(j+1)%3],rust if j==0 else green,2)
for a in pts: dot(*a,3.4,ink)
txt(cx+x*rad+8,cy+3,'d','I',13,rust)
txt(cx-10,cy-rad-6,'Z','B',10,muted)
txt(cx+rad+5,cy+3,'X','B',10,muted)
txt(cx,620,'Optimal case at p = 1/2','S',9.9,muted,'center')
y=para(450,'Otherwise B uses spin directions. Flip the middle one and absorb signs into A’s replies. The three directions form a triangle of unit vectors. A’s three readings now couple to its three side differences. On a Bell pair A can attain the perimeter by alignment after the Bell-state reflection. On |00⟩ the best sum is twice the range of their Z coordinates, at most twice the longest side d.',x=l+181,width=w-181,size=11,lead=14.6)
y=para(y+6,'The other two sides have sum at most 2√(2 + 2√(1 − d²/4)). Their squared lengths sum to four minus four times the third vertex dotted with the chord midpoint. Apply Cauchy–Schwarz twice.',x=l+181,width=w-181,size=11,lead=14.6)
print('triangle end',y)
y=para(637,'Choose the longest chord parallel to Z and place the remaining direction opposite its midpoint. This attains both bounds. For d = 2 sin θ with 0 ≤ θ ≤ π/2, the best weighted sum is')
eq(y+22,'G(p) = max [ 2(2 − p) sin θ + 4p cos(θ/2) ].')
y=para(y+35,'The derivative vanishes at (2 − p)(1 − 2u²) = pu, where u = sin(θ/2). Its positive root lies between 1/2 and 1/√2, so the chosen side really is a longest side. The derivative changes from positive to negative, with the maximum at the right endpoint when p = 0. This yields G(1/2) = 4.4887394194.')
finish(y)
head(3,'Information required at each reader')
title('A bound on what each reader could forget')
y=para(116,'For reader i, let eᵢ be the minimum probability of guessing F incorrectly from that reader’s classical record alone. The preparation probability is μ. If both readers know F, each can choose the best settings conditional on F. This gives the line J below, which also upper-bounds any strategy in the model.')
eq(y+24,'J(p) = 4 + (3√3 − 4)p                    γ = 2[J(1/2) − G(1/2)] = 0.21867358…',12.4)
box(l,y+41,w,68,pale)
txt(l+15,y+62,'INDIVIDUAL RECORD BOUND','B',10,green)
eq(y+89,'eᵢ  ≤  min { μ,  1 − μ,  [J(μ) − Y] / γ }',16)
print('bound end',y+110)
y=para(y+125,'<b>Proof.</b> The maximum G is convex in p as a maximum of affine functions. Therefore J − G is concave, nonnegative and zero at the two endpoints. The two segments joining the endpoints to the midpoint give J(p) − G(p) ≥ γ min(p, 1 − p). Average over the reader’s records. The posteriors average to μ and their smaller probabilities average to eᵢ. Reverse the parties for the other reader. Ignoring all information and guessing the more likely bit also gives eᵢ ≤ min(μ, 1 − μ).')
print('proof end',y)
def G(p):
    a=2-p
    u=2*a/(p+sqrt(p*p+8*a*a))
    return 4*sqrt(1-u*u)*(a*u+p)
x0=l+26; y0=534; aw=199; ah=126
for a in (0,.05,.10):
    y1=y0-ah*a/.115
    stroke(x0,y1,x0+aw,y1)
    txt(x0-4,y1+3,f'{a:.2f}','S',9,muted,'right')
for a in (0,.5,1):
    txt(x0+a*aw,y0+14,f'{a:.1f}','S',9,muted,'center')
def point(p,j):
    d=4+(3*sqrt(3)-4)*p-G(p)
    if j:d=2*((4+3*sqrt(3))/2-G(.5))*min(p,1-p)
    return (x0+aw*p,y0-ah*d/.115)
for j in (1,0):
    for i in range(100):
        stroke(*point(i/100,j),*point((i+1)/100,j),rust if j else green,1.7)
txt(x0+aw/2,y0+29,'Posterior Bell probability p','S',10,muted,'center')
txt(x0+aw/2,y0-137,'Loss in signed score','B',10.6,ink,'center')
txt(l+260,410,'How to read the bound','B',13.8,ink)
y=para(422,'<font color="#007260"><b>Green</b></font> shows how much one reader’s uncertainty costs even if the partner knows everything. The <font color="#9D492C"><b>orange</b></font> segments are the best universal linear bound in the smaller posterior probability.',x=l+260,width=w-260,size=11,lead=15)
y=para(y+8,'At μ = 1/2 and Y = 4.59, the error bound is 0.03694 after rounding up. Binary entropy then gives at least 0.7719 bits of mutual information about F at each reader.',x=l+260,width=w-260,size=11,lead=15)
print('plot note end',y)
sub(602,'Why the error coefficient is sharp')
y=para(614,'For any e between zero and min(μ, 1 − μ), give one reader a label which is ambiguous with probability 2e, with posterior 1/2. Give revealing labels of masses μ − e and 1 − μ − e otherwise. Give the partner both the label and F. Using the one-informed optimum on the ambiguous trials and the preparation optima elsewhere gives exactly e error and γe loss. This proves sharpness for each reader separately.')
y=para(y+10,'At the full optimum both records must determine F almost surely. They need not share an encoding. This is a bound on usable information, with no conclusion about the physical form or permanence of storage. If the prior is deterministic, no record is needed.')
finish(y)
head(4,'Prospective test and limits')
title('A test that keeps every attempt')
y=para(114,'Fix the fair source and choose edges uniformly after preparation. Keep each input private, prevent communication between readers, and commit in advance to how every missing reply becomes a binary outcome. Any broken timing or recording contract invalidates the inference. The following test assumes the ideal source and access model.')
box(l,202,w,100,pale)
txt(l+16,224,'PROPOSED PRIMARY TEST     /     INDEPENDENT FAIR PREPARATIONS','B',10,green)
txt(l+16,254,'17,849 wins in 20,295 raw rounds','G',20,ink)
txt(l+16,278,'One-sided false rejection risk ≤ 0.009990      /      Ideal power 0.95003','B',11.6,green)
print('intro test end',y)
y=para(321,'Reject the hypothesis that at least one reader lacks classical preparation information if the win count meets or exceeds the threshold. Under that hypothesis the win probability is at most 0.87406162. At the full optimum it is 0.88317302. The stated probabilities use the unrounded values in exact binomial sums. A conditional ceiling after every history suffices for the false rejection bound by coupling each success to a fresh coin. The power calculation assumes independent ideal trials.')
y=para(y+10,'<b>Precision matters.</b> The difference in win probability is just 0.00911. If every conditional preparation, including accessible systems, is within trace distance ε of its intended state, add ε to the null win ceiling and recompute the test. For the individual bound use J(μ) − Y + 12ε in the numerator. A check on the emitted qubits alone cannot exclude leakage through an unexamined register.')
print('precision end',y)
sub(504,'Separate checks')
y=para(516,'A randomized control can deliver either the matching label or an independent label with the same frequency. A performance difference tests use of that particular record under a stable response law. The stronger calculation on page 3 limits every allowed strategy, including ones the experimenter did not think to try.')
y=para(y+9,'For the pooled source, the two strongest Pauli correlations have singular values 1 and μ. The established three-setting formula [1] gives the first row of Table 1. The individual record bound uses the direct triangle argument on pages 2 and 3. It is independent of the separate R526 conjecture for all finite chain lengths.')
print('checks end',y)
stroke(l,676,r,676)
txt(l,696,'REFERENCE AND REPRODUCTION','B',9.8,green)
y=para(704,'[1] D. Zhang, X. Qiu and L. Chen. Experimental test of the three-setting CHSH inequality with nonmaximally orbital angular momentum entangled states. <i>Advanced Photonics Research</i> 7, e202500105 (2026), appendix A. <link href="https://doi.org/10.1002/adpr.202500105" color="#007260">doi.org/10.1002/adpr.202500105</link>',font='S',size=9.8,lead=12.2,col=muted)
y=para(y+6,'The companion R527 files Need.md, both.py and Both.lean contain the extended argument, synthetic checks and selected formal lemmas. AI-assisted draft. The full argument awaits independent review.',font='S',size=9.8,lead=12.2,col=muted)
finish(y)
c.save()
