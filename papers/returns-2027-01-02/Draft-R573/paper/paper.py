"""Rebuild in an empty directory with ReportLab 4.4.9, Cambria and Calibri."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import re
for name,fn in [('M','cambria.ttc'),('MB','cambriab.ttf'),('S','calibri.ttf'),('SB','calibrib.ttf')]:
    fm.registerFont(TTFont(name,fn))
fm.registerFontFamily('M',normal='M',bold='MB')
fm.registerFontFamily('S',normal='S',bold='SB')
W,H=A4
pad=48
w=W-2*pad
ink='#172F42'
sea='#006B64'
light='#E7F4EF'
red='#A44825'
muted='#435C6B'
rule='#B6CECF'
C=Canvas('Four-Bits-and-a-Ruler.pdf',pagesize=A4,invariant=1)
C.setAuthor("Daniel John Murray")
C.setTitle("Four bits and a ruler | Bounded Observer R573")
C.setSubject("An exact test for a fluctuation law using paired comparisons")
def f(c): C.setFillColor(HexColor(c))
def box(x,y,dx,dy,c):
    f(c);C.rect(x,H-y-dy,dx,dy,fill=1,stroke=0)
def label(x,y,txt,sz=11,face='S',color=ink,align='left'):
    assert all(fm.getFont(face).face.charToGlyph.get(ord(ch)) for ch in txt),txt
    f(color);C.setFont(face,sz)
    fun={'left':C.drawString,'center':C.drawCentredString,'right':C.drawRightString}[align]
    fun(x,H-y,txt)
    assert fm.stringWidth(txt,face,sz)<(W-x if align=='left' else W),txt
def page(n,title,section):
    box(pad,30,20,4,sea)
    label(pad+29,36,'BOUNDED OBSERVER     /     R573',10,'SB',sea)
    label(W-pad,36,section,10,'SB',muted,'right')
    box(pad,48,w,.6,rule)
    box(pad,786,w,.6,rule)
    label(pad,804,'Daniel John Murray    /    Research draft for independent review    /    2 January 2027',10,'S',muted)
    label(W-pad,804,f'{n}    /    7',10,'SB',sea,'right')
    label(pad,91,title,28,'MB')
    global pos
    pos=108
def para(txt,sz=12.4,lead=17.3,gap=11,face='M',c=ink):
    global pos
    assert all(fm.getFont(face).face.charToGlyph.get(ord(ch)) for ch in re.sub('<[^>]*>','',txt)),txt
    p=Paragraph(txt,ParagraphStyle('t',fontName=face,fontSize=sz,leading=lead,textColor=HexColor(c)))
    _,h=p.wrap(w,900)
    p.drawOn(C,pad,H-pos-h)
    pos+=h+gap
def sub(t):
    global pos
    label(pad,pos+15,t,15,'SB',sea)
    pos+=27
def math(t,sz=13):
    global pos
    box(pad,pos,w,33,light)
    box(pad,pos,2,33,sea)
    assert fm.stringWidth(t,'M',sz)<w-16,t
    label(W/2,pos+21,t,sz,'M',ink,'center')
    pos+=44
def formula(txt):
    global pos
    box(pad,pos,w,38,light)
    box(pad,pos,2,38,sea)
    p=Paragraph(txt,ParagraphStyle('formula',fontName='M',fontSize=14.3,leading=19,alignment=1,textColor=HexColor(ink)))
    _,h=p.wrap(w-8,90)
    assert h<=22
    p.drawOn(C,pad+4,H-pos-27)
    pos+=49
def finish():
    print(C.getPageNumber(),round(pos,2))
    assert pos<791
    C.showPage()

def row(vals,head=False):
    global pos
    if head:box(pad,pos,w,23,ink)
    else:box(pad,pos+23,w,.6,rule)
    for j,(x,t) in enumerate(zip([9,224,305,394],vals)):
        label(pad+x,pos+16,t,11,'SB' if head or not j else 'S','#FFFFFF' if head else ink)
    pos+=24
page(1,'Four bits and a ruler','MEASUREMENT    /    R573')
para('Can someone inside a changing world test how its fluctuations depend on size without first measuring every distance?',15,20,13,'M',sea)
para('Compare two copies of the same web at different sizes. One device reports which copy wins a volume sampling race. Another reports which has the larger fluctuation energy. Keep two independent winners from each device. A particular law of scale makes the two possible signs of a disagreement exactly as likely as each other.')
math('At balance, the fluctuation odds squared equal the volume odds.')
sub('A prediction for individual pairs')
para('We derive the balance from the four-dimensional version of a flat periodic model. It survives mixing pairs of unknown size, shape and order. The corresponding three-dimensional model predicts a negative imbalance. The observer needs no list of sizes to check either claim.')
para('In the four-dimensional simulation, 109,847 comparisons ended positive and 109,934 negative. The three-dimensional simulation gave 120,920 positive and 140,929 negative. Each run also included the zero outcomes, for 1.2 million trials in all. These are synthetic measurements from the equations.')
sub('Why the fourth bit matters')
para('With three bits we can detect disagreement. Its direction still depends on which copy was larger. A fresh volume comparison orients the answer. We prove that four binary outcomes are the minimum for a directed average across both orders with these instruments. The count concerns comparisons. Making them requires more raw readings.')
sub('What is at stake')
para('The test connects a fluctuation calculation to a measurable restriction on a small record. We also show how to recover a candidate ruler from a much richer table of differences, how to reject a false ruler and how a detector can mimic four dimensions.')
para('<b>Scope.</b> The geometric model uses Euclidean simplices and a particular Gaussian interpretation of a rotated scale coordinate. A physical sensor for this coordinate remains unidentified. The result gives a test of the chosen scaling law. There is no measurement here of the dimension of our universe.',11.8,15,10,'M',muted)
finish()

page(2,'Two comparisons, one prediction','DERIVATION    /    FIXED PAIR')
sub('From a web to a fluctuation')
para('Take a flat periodic Delaunay mesh with no degenerate cells or vanishing dual facets. At two distinct sites in a connected period read the difference Z in the real scale coefficients of R572. Use its centered Gaussian model. The variance R is the effective resistance between the sites divided by a calibrated coupling. Each edge conductance is the area of its dual facet divided by edge length, where area means measure in dimension d minus one.')
para('Call the copies x and y. Dilate all lengths by s from x to y, leaving the sites, boundary conditions and gain matched. Conductances scale by s to the power d minus two. The inverse network therefore gives the following ratios, with W denoting total volume.')
formula('r = W<sub>y</sub> / W<sub>x</sub> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; t = R<sub>x</sub> / R<sub>y</sub> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; t = r<super>α</super> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; α = (d − 2) / d')
sub('What to record')
para('<b>Volume.</b> Let B be one if y wins the first event in a race at rates proportional to volume. Its success probability is p = r / (1 + r). Repeat with fresh draws to obtain B′.')
para('<b>Fluctuation.</b> In each copy add the squares of two independent readings of Z. The radial integral of the two-dimensional normal law gives an exponential variable with mean 2R. The chance that the sum in x exceeds that in y is q = t / (1 + t). Record one for this event. Repeat from scratch. All four comparisons are independent given the pair.')
sub('What to count')
para('Give the trial a provisional +1 if both fluctuation comparisons return one and B is zero. Give it −1 for the opposite pattern and zero otherwise. Multiply by 2B′ − 1 to get T. Direct multiplication gives the conditional average.')
math('E[T] = (2p − 1) [q²(1 − p) − (1 − q)² p] = (r − 1)(t² − r) / [(1 + r)² (1 + t)²]',12)
para('At unequal sizes the sign is the sign of 2α − 1, whichever copy was larger. A common exponent therefore survives arbitrary mixing if unequal sizes occur. Exactly at α = 1/2, the retained signs are fair even for a single fixed pair. For independent trials, conditional on how many are nonzero, the positive count then has the fair binomial law.')
finish()

page(3,'The cost of forgetting the order','PROOF    /    MINIMALITY')
sub('Why three bits cannot do the full job')
para('Assume that only independent binary comparisons with probabilities p and q are available. Consider any procedure using up to three bits. It can choose the next device after seeing previous results and can use independent random choices. The expected score is a polynomial in p and q of total degree at most three. Each path down the decision tree multiplies at most three probabilities or complements.')
para('At balance the polynomial must vanish at every point on the following curve.')
math('p = q² / [q² + (1 − q)²]           for every 0 < q < 1')
para('Treat p as the variable and divide by the polynomial below over rational functions of q. Substitution shows that the remainder vanishes. The two coefficients are coprime, so clearing denominators gives divisibility over the real polynomials as well.')
math('P(p, q) = [q² + (1 − q)²] p − q²')
para('This divisor has total degree three. Only a constant multiple fits the budget. Its sign reverses on exchanging the rooms at any off-balance exponent. Thus a procedure that must give a common direction for both orders needs at least four comparisons. Page 2 attains the bound. The result concerns the mean of one score, under this access model.')
sub('How two wrong answers can cancel')
para('Keep the volume odds at 4. Give the fluctuation odds the value 1 in a fraction 16/41 of pairs, and 4 in the others. No pair satisfies the balance. Yet the pooled mean score vanishes exactly.')
para('Take two independent three-bit provisional scores on the same pair and multiply them. Their conditional mean is the square of the provisional mean. It can vanish on average only when the balance holds on almost every pair. In the example it equals 9/625. This six-bit diagnostic sacrifices direction and can require more trials.')
para('<b>Boundary of the claim.</b> If the two instruments consistently produce the balanced probabilities for the wrong reason, every such repeat test passes. Calibration must come from an independent operation.',11.8,15,10,'M',muted)
finish()

page(4,'How the test can be fooled','SIMULATION    /    FAILURE CASES')
para('We rebuilt the angular Hessian for four dilations of each irregular periodic mesh. We then sampled independent Gaussian differences from its inverse on the nonconstant scale sector and generated the volume races separately. The estimated mean includes every trial, including zeros.')
sub('Mean signed score per 100 trials')
pos+=6
chart=[('3D',-1.66742),('4D',-.00725),('4D with common noise',-5.79250),('3D with altered volume odds',-.03992),('3D with gain drift',-.00450),('4D with gain drift',2.23542)]
x0=pad+337
def line(x,y,u,v,cl,thick=.7):
    C.setStrokeColor(HexColor(cl));C.setLineWidth(thick);C.line(x,H-y,u,H-v)
for i in [-6,-4,-2,0,2]:
    x=x0+27*i
    line(x,pos+2,x,pos+170,rule if i else muted,1 if i==0 else .4)
    label(x,pos+183,str(i),9.8,'S',muted,'center')
for j,(name,t) in enumerate(chart):
    y=pos+15+j*28
    label(pad,y+4,name,11.5,'SB' if j<2 else 'S')
    col=sea if j<2 else red
    x=x0+27*t
    line(x-9.288,y,x+9.288,y,col,1.4)
    for endpoint in [x-9.288,x+9.288]:line(endpoint,y-3,endpoint,y+3,col,1)
    f(col);C.circle(x,H-y,3.35,fill=1,stroke=0)
    label(W-pad,y+4,f'{t:+.3f}',11.5,'SB',col,'right')
pos+=195
para('Each mark shows an estimate from 1,200,000 simulated trials. Lines give simultaneous 99% bounds for the six means under independent sampling. The half-width is 0.344 per 100 trials. Display values are rounded.',10.9,13.5,13,'S',muted)
sub('Two ways to counterfeit balance')
para('A volume detector that raises the true ratio to the power 2/3 makes the three-dimensional law pass exactly. Pooling two equal volumes exposes this bias. A variance gain that changes with size can produce the same counterfeit. This requires a separate check of gain.')
sub('A repair for common noise')
para('Add the same independent Gaussian noise variance to both rooms. The variance ratio moves toward one. Now use three rooms with equal successive volume ratios. Taking differences of adjacent variances cancels the common offset. A six-bit score implements this correction. Unequal noise or spacing can break it, and large common noise can leave too little signal to distinguish exponents.')
para('In a separate test with noise variance equal to a quarter of the middle signal variance, the corrected means separated the three- and five-dimensional models. At ten times the middle variance, six million trials left the five-dimensional case unresolved.',11.8,15,10,'M',muted)
finish()

page(5,'What the observer can reconstruct','GEOMETRY    /    LIMITS')
sub('A second, independent demand on the model')
para('Supply a table of all pairwise difference variances on a labeled finite cover. Center both indices and multiply by −1/2. This gives the covariance on mean-zero vectors. Its inverse on that subspace yields the calibrated graph Laplacian. A large enough cover separates edges that would coincide in a small period.')
para('With integer winding labels on the edges, solve for a periodic placement in fractional coordinates that balances conductance-weighted displacements at each vertex. Denote the sum of their weighted outer products, counting each edge once, by H. The Voronoi identity gives H as period volume times the inverse of the period Gram matrix G.')
formula('G = det(H)<super>1 / (d − 2)</super> H<super>−1</super> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; for d greater than two')
para('This determines a candidate ruler. Rebuild every Voronoi face and compare its conductance with the recovered graph. In both simulated meshes, the relative errors in the period matrix, edge lengths and a held-out response were below one part in 100 million using population variances. Raising one weight by 25% left a valid network yet gave a geometric mismatch between 19% and 20%.')
sub('What still needs an experiment')
para('The four-bit test needs no winding labels. It asks much less of the model. A network can pass it and fail the ruler test. An apparatus that checks both should have its volume response and gain calibrated first, then used on a new mesh without refitting. The same contrast and boundary conditions must be maintained across sizes.')
para('For gravity the key missing step is an operational derivation of the proposed scale reading. The dimension here belongs to the mesh. Neither a Lorentzian time direction nor the physical origin of this Gaussian ensemble has been derived.')
sub('Guide to the accompanying research archive')
para('Four.md and Floor.md give the proofs and controls. Metric.md derives the inverse and links the results for hidden sites. Record.md, Sweep.md and Clock.md study other preparations. Odds.lean checks 43 supporting statements. The geometric and statistical proofs are written arguments. Run verify.py to replay the checks.',11,14,8,'S',muted)
para('Background    D. J. Murray, One scale per vertex, R572 (2027). M. Kotani and T. Sunada, Standard realizations of crystal lattices via harmonic maps, Trans. AMS 353 (2001).',10.5,13,6,'S',muted)
finish()
page(6,'Can the source be derived?','NETWORK ANALOGUE    /    FINITE LIMIT')
para('There is a route to the Gaussian reading in a linear network. Imagine a person allowed to measure the two ends of a single noisy link. They swap the link for two parallel paths, each containing two copies in series. The deterministic conductance is unchanged. Suppose the entire distribution measured at the terminals is unchanged too.')
sub('What the replacement forces')
para('Write link current as conductance times voltage drop minus a random source J. Current conservation averages the two sources in each path. The parallel connection adds the two averages. If the four copies are independent, replacement requires')
math('J has the same distribution as (J₁ + J₂ + J₃ + J₄) / 2.')
para('Iteration gives a normalized sum of independent copies. The identity itself implies a finite second moment, as shown in Terminals.md. The central limit theorem then forces a centered Gaussian. If unequal parallel links also combine without changing the terminal law, source variance must be proportional to conductance. Solving for the node potentials gives the covariance used on page 2 up to one overall factor.')
sub('What a finite source changes')
para('A nonzero Gaussian has unbounded support. Try independent fair signs instead. After each replacement, the variance stays exactly right. Here are the actual comparison probabilities for variance odds 2 and volume odds 4. A fresh fair bit breaks ties.')
row(['Source signs per reading','Win chance','Tie chance','Mean score'],True)
for r in [('1','1.000000','0.000000','0.120000'),('4','0.686890','0.138428','0.009560'),('16','0.667021','0.057390','0.000170'),('64','0.667355','0.020244','0.000330'),('256','0.666782','0.006531','0.000055')]:
    row(r)
pos+=11
para('The exact counts approach the Gaussian prediction of two thirds, with a reversal between 16 and 64 signs. A finite budget of fair bits produces only fractions with a power of two in the denominator. It can never give exactly two thirds.',11.7,15)
para('The network is an analogue. Shared fluctuations can violate independence. The assumptions do not derive a gravitational sensor. See Terminals.md for the proof and references.',10.8,14,8,'S',muted)
finish()
page(7,'A different question for the device','FINITE REPAIR    /    SECOND MOMENTS')
para('The previous page isolates the failure. The energy race depends on the whole distribution. If the target is a relation between variances, we can ask the instrument a question that depends on those variances alone.')
sub('A random threshold')
para('Suppose the readings are centered and their squares have a known common ceiling H. Ask whether the squared reading exceeds an independent threshold drawn uniformly from zero to H. Given the reading, the chance of a hit is its square divided by H. Averaging gives a hit probability equal to the variance divided by H. On a finite grid, a uniform draw from the grid levels suffices.')
para('Draw the same two volume bits B and B′ as on page 2. When B is zero, take two fresh threshold hits in x. When B is one, use y instead. Return zero unless both succeed. If both succeed return (2B′ − 1)(1 − 2B). Write u and v for the hit probabilities at x and y.')
math('E[T] = (2p − 1) [(1 − p)u² − pv²] = v² (r − 1)(t² − r) / (1 + r)²',12.7)
para('The sign is exactly the one obtained on page 2, now for any bounded centered source with the prescribed variances. The first volume outcome chooses which room gets measured. The second independently sets the direction. Reusing that first bit would bias the result.')
sub('Exact balance can be expensive')
para('In the five finite examples the new score has mean exactly zero. With 256 signs in a reading, a worst-case ceiling makes both hits rare. The expected wait for a single nonzero score rises from 2.5 trials in the smallest case to 163,840 trials in the largest.')
para('These examples use a separate five-outcome sampler for the volume race. A second version uses eight recorded bits and tests membership in each volume separately. All its underlying draws can use a fixed finite number of fair bits in these examples. It also balances exactly.')
para('<b>What remains.</b> The comparison rule can now be tested without ideal Gaussian noise. The volume sampler, matching of the two configurations, ceiling and gain still require independent checks. None of these controls turns a network analogue into a measurement of spacetime.',11.8,15,8,'M',muted)
para('Gate.md gives the proof and the minimum comparison count. The companion code gate.py enumerates the source and detector probabilities in exact fractions.',10.8,13.5,7,'S',muted)
finish()
C.save()
