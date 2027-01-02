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
C=Canvas('One-Missing-Spin.pdf',pagesize=A4,invariant=1)
C.setAuthor("Daniel John Murray")
C.setTitle("One missing spin | Bounded Observer R583")
C.setSubject("Hidden work in a finite spin chain")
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
    label(pad+29,36,'BOUNDED OBSERVER     /     R583',10,'SB',sea)
    label(W-pad,36,section,10,'SB',muted,'right')
    box(pad,48,w,.6,rule)
    box(pad,786,w,.6,rule)
    label(pad,804,'Daniel John Murray    /    Research draft for independent review    /    2 January 2027',10,'S',muted)
    label(W-pad,804,f'{n}    /    5',10,'SB',sea,'right')
    label(pad,91,title,28,'MB')
    global pos
    pos=108
def para(txt,sz=12.0,lead=16.2,gap=9,face='M',c=ink):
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
    assert pos<780
    C.showPage()

def row(vals,head=False):
    global pos
    if head:box(pad,pos,w,23,ink)
    else:box(pad,pos+23,w,.6,rule)
    for j,(x,t) in enumerate(zip([9,224,305,394],vals)):
        label(pad+x,pos+16,t,11,'SB' if head or not j else 'S','#FFFFFF' if head else ink)
    pos+=24
page(1,"One missing spin","01    /    THE RESULT")
para("<b>Work hidden from every laboratory that leaves out one site</b>",16,21,12,"S",sea)
para("Daniel John Murray     /     Bounded Observer programme     /     2 January 2027",11.7,16,15,"S",muted)
para("<b>Abstract.</b> Consider a chain in which every laboratory can perform any sequence of operations on every spin except one. A fresh specimen lets the team choose a different omission. We construct two stationary preparations that give exactly the same probabilities for all such histories. One is thermal. The other supplies work when three copies are brought together, although no unitary on one or two copies can lower their mean energy.")
para("For a general finite collection of interacting qubits we characterize the ambiguity. A local conserved axis at every site is necessary. In these axes only coherence between complementary strings survives all the comparisons. For the chain, we calculate the first active copy count, the optimal work at that count, and a finite test based on jointly recorded signs.")
sub("A cycle that changes sign")
para("We use one fixed unitary in both preparations. The bars show the exact mean energy delivered to the outside in units of one wall gap. A negative value is an energy cost.",11.9,16.3)
mid=pad+364
for j,(title,value) in enumerate([("Thermal chain",-1/12),("Correlated chain",1/54)]):
    yy=pos+34*j
    label(pad,yy+16,title,11.9,'SB')
    box(min(mid,mid+value*2210),yy+2,abs(value)*2210,18,red if value<0 else sea)
    label(W-pad,yy+16,'-1/12' if j==0 else '+1/54',12.2,'SB',ink,'right')
box(mid-.5,pos-3,1,61,ink)
pos+=77
para("<b>Same</b> energy distribution, local readings and all proper histories. <b>Different</b> joint parity. A measurement across the last cut identifies a usable difference.",12.1,16.4,13,"S",sea)
sub("The missing measurement")
para("Give each site one detector and have everyone report a sign from the same run. Multiply the signs. The average is zero in the thermal example and one third in the correlated example. Omit a single site and the complete histories of the remaining detectors carry no such distinction.")
sub("What the number measures")
para("Work is the decrease in the mean energy of the specified closed system under a unitary cycle with the original Hamiltonian restored. Preparation, gate implementation, readout, and resetting the controller are outside this definition. No system produces free energy. The correlated state contains a resource that the restricted laboratories cannot see.")
para("Status   /   Written derivations with exact enumeration, selected Lean checks and local ideal circuit simulation. No hardware, experimental confirmation or independent peer review.",11.3,15,4,"S",muted)
finish()

page(2,"What can stay invisible?","02    /    IDENTIFICATION")
para("Fix one Hamiltonian H on n qubits, with n at least two. Every site participates in a coupling. Compare two possible initial states by operating on a fresh specimen on each run. A single omitted site j remains outside the entire run. The team has joint control of the rest, an initially independent memory and the ability to compare a path with insertions to one without them.")
sub("From histories to a matrix algebra")
para("Let L denote all matrices on the observed spins tensored with identity at j. In units with the reduced Planck constant equal to one, form the algebra A generated by the translates")
formula("X(t) = exp(itH) X exp(-itH),    X in L.")
para("Every branch of a controlled experiment in the interaction picture has coefficients in A. Conversely, coherent comparison yields complex expectations of time-ordered products of translated unitaries. They span the required products by linearity and analyticity. For each length the expectation is analytic in its times, so equality on the open set of strictly ordered times gives equality at every time tuple. This requires exact data. The continuation can be poorly conditioned.")
sub("The missing site has only three possibilities")
para("Multiplying by observed matrix units on both sides isolates each two-by-two coefficient on the omitted site. Thus A is a tensor product of the observed matrices with a unital algebra D on that site, closed under adjoints.")
para("<b>Scalars.</b> If D were scalar, all commutators of H with observed matrices would be observed matrices. Expand H in identity and the three Pauli matrices on j. The coefficients of all three Pauli matrices would have to commute with every observed matrix. They would be scalar, so j would be uncoupled.")
para("<b>One axis.</b> A nonscalar Hermitian element supplies two spectral projections. In its eigenbasis, any nonzero off-diagonal entry of any element gives a matrix unit by compression and rescaling. Its adjoint gives the other. Hence a proper nonscalar D is diagonal. Continuous time preserves A and cannot permute its two central projections. The local axis is conserved.")
para("<b>Full matrices.</b> If no local axis is conserved at j, this split already identifies the state. The team needs no comparison with other splits.")
sub("Intersect the omissions")
para("If every site has a conserved axis, H is diagonal in their product basis. Leaving out site j reveals every matrix entry between strings that agree at j. Only a string and its full complement differ everywhere. A stationary invisible entry also needs equal energies at its two ends. These conditions are sufficient as well as necessary.",12,16.4,3)
finish()

page(3,"The first active copy","03    /    PASSIVITY")
para("For an open chain let a wall cost energy Δ whenever two adjacent Z readings differ. Write P for the product of all X operators. The following expressions define the wall count, the Hamiltonian and the ordinary Gibbs state at inverse temperature β.")
formula("d<sub>j</sub> = (1 - Z<sub>j</sub>Z<sub>j+1</sub>)/2,     H = Δ Σ d<sub>j</sub>,     τ = exp(-βH) / [2(1+q)<super>n-1</super>],     q = exp(-βΔ).")
para("Take 0 &lt; c &lt; 1 and prepare ρ = τ(I + cP). The global flip P preserves every wall and commutes with H. It exchanges each string with its complement. Thus ρ and τ are stationary, have identical energy distributions, and agree on every comparison on page 2.")
para("Each wall pattern specifies two complementary strings. Their even and odd superpositions have P eigenvalues +1 and -1. The probability of a wall pattern with j walls and a particular sign is")
formula("p(w, ±) = q<super>j</super> (1 ± c) / [2(1+q)<super>n-1</super>].")
sub("Ordering all energy levels")
para("Let r = (1+c)/(1-c). On k independent copies a population with j walls and exactly b positive signs is proportional to q<super>j</super> r<super>b</super>. The largest ratio of a higher-energy population to a lower one occurs one gap apart with every sign reversed, from all negative at the lower energy to all positive at the higher.")
formula("No cycle can deliver work on k copies    ⇔    q r<super>k</super> ≤ 1.")
para("If the ratio exceeds one, exchange the two entries. Otherwise every higher energy has at most the population of every lower one. The squared absolute entries of a unitary form a doubly stochastic matrix, so rearrangement prohibits a reduction of mean energy.")
sub("An example with a strict threshold")
para("Set q = 1/5 and c = 1/3. The probability ratio doubles with each extra copy. Two copies remain passive. A third permits work even though every proper laboratory still sees the thermal history.")
row(["Independent copies","1","2","3"],True)
row(["Largest inversion ratio","2/5","4/5","8/5"])
row(["Energy reduction possible","No","No","Yes"])
pos+=13
para("The familiar complete-passivity criterion concerns arbitrarily many copies. Here the first active count is one plus the integer part of βΔ / log r. At exact equality the two populations tie.",11.8,16.2,3,"S",muted)
finish()

page(4,"How much work is available?","04    /    OPTIMIZATION")
para("Let k be the first active count and assume k ≥ 2. There are N = k(n-1) bonds across all copies. Define the positive quantity")
formula("D<sub>k</sub> = [q(1+c)<super>k</super> - (1-c)<super>k</super>] / 2<super>k</super>.")
sub("Optimal work at first activation")
para("No change of fewer than k signs can overcome a gap, because q r<super>k-1</super> ≤ 1. No change over two or more gaps can help either, since q² r<super>k</super> = (q r<super>k-1</super>)(qr) ≤ 1. All inverted pairs are therefore between the all-negative sector with j walls and the all-positive sector with j+1 walls.")
para("Write B(j) for the binomial coefficient choosing j of N positions. Each exchange delivers Δ times D<sub>k</sub> q<super>j</super>/(1+q)<super>N</super>. Match the smaller of the two groups. Different adjacent pairs use disjoint sign sectors. Sorting these pairs leaves the entire population list ordered by energy. Summing from j = 0 through N-1 gives")
formula("W<sub>max</sub> / Δ = D<sub>k</sub> Σ q<super>j</super> min{B(j), B(j+1)} / (1+q)<super>N</super>.")
sub("A simpler unitary")
para("Select just the first bond on the first copy. Exchange every all-positive string with that wall present against the all-negative string with that wall absent and every other wall unchanged. All other labels stay fixed. The mean gain is Δ D<sub>k</sub> / (1+q). At the example settings this equals Δ/54 for every length.")
para("One implementation decodes the walls by controlled flips from each site to its right neighbor, beginning at the rightmost bond and moving left. A Hadamard on the first spin decodes the parity sign. A conditional permutation uses the signs and the chosen wall, then the decoder is undone.")
sub("Why a short local circuit cannot do this")
para("Suppose each layer uses disjoint single-site or nearest-neighbor gates, with all copies at the same position available together. After D layers an energy term depends on at most 2+2D initial positions. When this is less than n, its final expectation must agree with applying the same circuit to the Gibbs state. Summing the terms excludes any gain. At fixed k the decoder above reaches positive gain in depth proportional to n.",12.2,16.9,9)
para("This depth bound counts all propagation. An external channel that can instantly coordinate distant interventions changes the premise.",11.8,15.5,3,"S",muted)
finish()

page(5,"A decision from recorded signs","05    /    PROPOSED TEST")
para("The simple unitary on page 4 lowers the energy of one event by Δ and raises the other by Δ. The corresponding operator identity holds on arbitrary inputs, including states with coherences. We can therefore test the sign of its mean work without first fitting a density matrix.")
sub("One independent group of three copies")
para("Read the first pair of the first copy in the Bell basis to obtain both ZZ and XX. Read X on the remaining sites and multiply the X outcomes on each copy. This gives three parity signs and one wall value. Measuring every Z separately first would destroy the needed coherence.")
row(["Recorded event","First wall","Signs","Probability"],True)
row(["Pay one gap","Present","+ + +","4/81"])
row(["Cost one gap","Absent","- - -","5/162"])
row(["Remaining joint outcomes","","","149/162"])
pos+=10
para("The probabilities above are predictions at q = 1/5 and c = 1/3. The chance of pay given an informative outcome is 8/13. Under any fixed preparation with nonpositive gain it is at most 1/2 when informative outcomes occur.",11.8,15.8,9)
sub("Decision before taking data")
para("Use at most 6,400 independent, identically prepared triples. Reject nonpositive mean gain only with at least 420 informative outcomes and at least 235 pays among the first 420. The cap uses only the informative indicator. Exact binomial sums give a false rejection probability at most 0.008352 and power 0.99151 under the example. These figures assume calibrated measurements and no other selection.")
para("<b>Ideal circuit control.</b> With two sites per copy, 32,768 simulated shots per preparation gave a cost of 0.08841 gaps on the thermal state and a gain of 0.01614 gaps on the correlated state. The exact predictions are a cost of 1/12 and a gain of 1/54. This simulation uses reference labels and tests the compiled operation. The separate experiment above needs no such labels.",11.8,16.2,11)
sub("Sources and evidence")
para("Pusz and Woronowicz, doi 10.1007/BF01614224. Salvia and Giovannetti, arXiv 1912.02099.<br/>Perarnau-Llobet et al., arXiv 1407.7765. Walck and Lyons, arXiv 0808.0859.<br/>Kato, Owari and Maruyama, arXiv 1803.11128.",11.1,14.4,7,"S",muted)
para("Review files    Omission.md and Walls.md contain detailed arguments. Activation.lean, Cycle.lean and Omission.lean check selected identities. The code includes 600 exact energy sorts and the local Aer replay. OpenAI Codex assisted with derivations, simulations and drafting. Independent review is pending.",11.1,14.4,2,"S",muted)
finish()
C.save()
