"""Build the R405 short paper. Python 3.12, ReportLab, Cambria and Calibri."""
from pathlib import Path
from math import pi, sin, cos, sqrt, log, cosh
import sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

folder = Path(sys.argv[1]) if len(sys.argv)>1 else Path('C:/Windows/Fonts')
for face, file in [('Body','cambria.ttc'),('Bold','cambriab.ttf'),('Sans','calibri.ttf'),
                   ('Heavy','calibrib.ttf'),('Italic','cambriai.ttf')]:
    pdfmetrics.registerFont(TTFont(face, str(folder/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Italic',boldItalic='Bold')
W,H = A4
left=50
width=W-2*left
right=W-left
ink='#132B3C'
teal='#006C6A'
rust='#AA3F21'
grey='#445F6C'
paper='#EBF5F3'
c=Canvas('Return.pdf',pagesize=A4,invariant=1)
c.setCreator('Bounded Observer research programme')
c.setAuthor('Daniel John Murray')
c.setTitle('Where do the inputs go?')
c.setSubject('Bounded Observer R405. A conditional prediction for two successive qubit outputs and its converse at minimum memory.')
def line(x,y,r,s,color=ink,weight=.8):
    c.setStrokeColor(HexColor(color));c.setLineWidth(weight);c.line(x,y,r,s)
def txt(x,y,s,face='Sans',size=11,color=ink,align='left'):
    c.setFillColor(HexColor(color));c.setFont(face,size)
    assert not [g for g in s if ord(g) not in pdfmetrics.getFont(face).face.charWidths],s
    {'left':c.drawString,'right':c.drawRightString,'mid':c.drawCentredString}[align](x,y,s)
def fill(x,y,w,h,color=paper):
    c.setFillColor(HexColor(color));c.rect(x,y,w,h,stroke=0,fill=1)
def start(n,title,subtitle=''):
    global y
    c.bookmarkPage(str(n));c.addOutlineEntry(title,str(n))
    txt(left,H-36,'BOUNDED OBSERVER    /    RESEARCH PAPER                                          R405', 'Heavy',10,teal)
    txt(right,H-36,'30 DECEMBER 2026','Heavy',10,grey,'right')
    line(left,H-46,right,H-46,teal,1.6)
    line(left,44,right,44,teal)
    txt(left,27,'Daniel John Murray     /     AI-assisted research draft     /     Written results for review','Sans',9.5,grey)
    txt(right,27,f'{n}    /    5','Heavy',10,teal,'right')
    txt(left,H-89,title,'Bold',24 if n==1 else 23)
    y=H-105
    if subtitle:
        txt(left,y-4,subtitle,'Heavy',12,teal)
        y-=22
def para(s,size=12.6,space=9,col=ink,leading=1.32):
    global y
    p=Paragraph(s,ParagraphStyle('body',fontName='Body',fontSize=size,leading=size*leading,
                textColor=HexColor(col),splitLongWords=False))
    _,h=p.wrap(width,800)
    p.drawOn(c,left,y-h)
    y-=h+space
def head(s):
    global y
    txt(left,y-17,s,'Heavy',15,teal)
    y-=25
def eq(s,size=14):
    global y
    assert pdfmetrics.stringWidth(s,'Body',size) < width-15
    fill(left,y-31,width,31)
    txt(W/2,y-20,s,'Body',size,ink,'mid')
    y-=41
def finish():
    print(c.getPageNumber(),round(y,1))
    assert y>=-190
    c.showPage()

def dot(x,Y,r,col=teal):
    c.setFillColor(HexColor(col));c.circle(x,Y,r,fill=1,stroke=0)
def note(s):
    para(s,10.8,8,grey,1.25)
def table(rows,offsets):
    global y
    for i,row in enumerate(rows):
        fill(left,y-24,width,24,teal if not i else ('#EFF6F5' if i%2 else '#F5F7F8'))
        for j,(s,x) in enumerate(zip(row,offsets)):
            face='Sans' if i else 'Heavy'
            assert pdfmetrics.stringWidth(s,face,11.4)<(offsets+[width])[j+1]-x-5,s
            txt(left+x,y-16,s,face,11.4,ink if i else '#FFFFFF')
        y-=24
    y-=10


start(1,'Where do the inputs go?','A prediction for two successive qubits and a converse at minimum memory')
para('Two devices agree on <b>every uninterrupted qubit experiment</b>, even when an observer retains an entangled reference. At the chosen duration, each device returns a qubit with no visible trace of its input. Give each device a second, independent qubit without resetting it. The two models now give sharply different answers.')
table([['Two successive mixed inputs','First output','Second output','Singlet fraction'],
       ['Fixed random rotation','Mixed','Mixed','1 in 4'],
       ['Equal quantum coupling','Mixed','Mixed','4 in 4']],[9,198,291,404])
para('A singlet is a pure entangled pair. In the second device the incoming states are still present, stored in two hidden slots. The model releases the singlet that initially occupied those slots. We show how this prediction follows from an equality for short records, and what can be inferred from the outputs without assuming the interaction.')
head('Two outputs expose a difference that one cannot')
top=y-13
bottom=top-130
x0=left+32
x1=right-16
for val,label in [(0,'0'),(.25,'¼'),(.5,'½'),(1,'1')]:
    yy=bottom+val*130
    line(x0,yy,x1,yy,'#CBDCD9',.6)
    txt(x0-9,yy-3,label,'Sans',11,grey,'right')
for k,label in [(0,'0'),(1/3,'π/3'),(2/3,'2π/3'),(1,'π')]:
    x=x0+k*(x1-x0)
    line(x,bottom,x,bottom-4,grey)
    txt(x,bottom-16,label,'Sans',11,ink,'mid')
line(x0,bottom+32.5,x1,bottom+32.5,rust,2)
last=None
for k in range(501):
    t=pi*k/500
    prob=.25+4/9*sin(t)**2*(1-cos(t))**2
    now=(x0+(x1-x0)*k/500,bottom+130*prob)
    if last:line(*last,*now,teal,2.2)
    last=now
dot(x0+(x1-x0)*2/3,top,3)
txt(x0+5,top-13,'Singlet probability','Heavy',11,grey)
txt(x0+147,top-31,'Equal coupling','Heavy',11.5,teal)
txt(x0+158,bottom+17,'Fixed random rotation','Heavy',11,rust)
txt(x0+5,bottom+69,'Separable limit','Heavy',10,grey)
y=bottom-26
note('Figure 1. Exact model probabilities for one mode. The horizontal axis is the pulse angle in radians. Both qubits are independently maximally mixed at entry. The device is reset only between trials.')
para('<b>Testable consequence.</b> Under the equal-coupling law, four readings predict the two-output comparison even when the model contains many frequencies. In a separate inverse result, any reversible two-use device producing a perfect singlet from these inputs needs at least four hidden states. With exactly four it must return the inputs two uses later, up to a common rotation.')
note('Daniel John Murray   /   Bounded Observer programme   /   Conditional results within finite quantum mechanics. All examples and error rates are calculated. No laboratory observation or independent review is claimed.')
finish()

start(2,'An interaction selected by a record','What is measured, what is assumed and what is forced')
para('Keep one half of a maximally entangled pair isolated. The other qubit interacts with an independent hidden state under a fixed, finite Hamiltonian. Compare the pair with its initial state. Let a(t) be the chance of agreement after one pulse and f(t) = a(2t) after two uninterrupted pulses. In a third trial replace the pair after one pulse, retain the hidden memory and test the fresh pair after the next pulse. Call its agreement probability b(t).')
eq('μ = lim (1 − a)/t²,      γ = lim (a + b − 1 − √f )/t⁴,      γ ≤ 2μ²/3')
para('Both limits are taken as t tends to zero. The inequality follows in Root.md by writing the difference as a sum of squared norms. In units with the reduced Planck constant equal to one, write the Hamiltonian as a common hidden term K plus the three Pauli matrices coupled to Hermitian hidden matrices Vᵢ.')
head('What equality buys')
para('For positive μ, equality requires that on every starting vector x the product VⱼVᵢx vanishes for distinct labels and equals μx/3 for matching labels. Each Vᵢ commutes with K on these inputs. The three images are orthogonal to each other and to the starting space. Hermiticity fixes the reverse interaction. If K preserves the starting space it acts as a common spectator there and on the images.')
para('For one starting direction, remove this spectator and use the basis of a root 0 and three image labels. Write θ = t√μ, c = cos θ and s = sin θ. The visible blocks of the pulse are then')
eq('U₀₀ = cI,     Uᵢ₀ = U₀ᵢ = −is σᵢ / √3,     Uⱼᵢ = δⱼᵢ I + (c − 1) σⱼ σᵢ / 3',13.1)
para('Here σ denotes a Pauli matrix. The map on any uninterrupted qubit state ρ is')
eq('ρ  ↦  c²ρ + (s²/3)(XρX + YρY + ZρZ).')
para('A rival samples a signed Pauli axis uniformly from six choices once per launch, then rotates the qubit about it. Averaging the sign cancels the interference terms, giving the same channel for every duration. At c = −1/2 the channel sends every input to the maximally mixed state. The rival preserves two independent mixed inputs as a product, even though its axis is shared.')
note('A maximum is a hypothesis about the apparatus. A moving starting space can invalidate its extrapolation. Root.md gives a counterexample. Pool.md and Clocks.md give alternative tests with extra resources.')
finish()

start(3,'From one pulse to two outputs','A prediction that does not require fitting a hidden spectrum')
para('Use two independent maximally mixed inputs with the same memory. If its final label is j, the two-input operator is the sum over intermediate labels i of U<sub>i0</sub> on the first input times U<sub>ji</sub> on the second. Resolve the two outputs into states even and odd under exchange. For qubits the odd subspace is the singlet line.')
head('The qubit calculation')
para('The root contribution preserves exchange symmetry. Each of the three remaining operators transfers a triplet component into the singlet with amplitude of magnitude 4|s(1 − c)|/(3√3) in a corresponding orthogonal triplet basis. No singlet component transfers back. With a quarter of the initial weight on each of the four directions this gives')
eq('p = 1/4 + (4/9)(1 − c²)(1 − c)².')
para('The second term reaches 3/4 exactly at c = −1/2. At that angle the two-input channel always outputs the singlet. To see why this holds for arbitrary inputs, the maximally mixed input gives a positive sum over all basis inputs. Zero probability outside the singlet forces every output amplitude outside it to vanish.')
head('Several starting points')
para('When the same visible device has several launch states, the upper bound on γ must pay for transfer between them. At unit initial scale the cost is four thirds of the sum of squared off-diagonal entries in the corresponding column of the positive wave matrix M. Under the stationarity and equality conditions in Ports.md, the probability a(t) is an average of cos²(tω) over the launch frequencies ω. The two-output rate is the same average of p.')
para('Define four readings A, B, C and D at t/2, t, 3t/2 and 2t respectively. Expanding the trigonometric polynomial above gives one test with no unknown frequency weights.')
eq('p = 1/4 + (4/9) [5/4 − A − B + C − D/4].')
para('For a single mode at θ = 2π/3 those readings are 1/4, 1/4, 1 and 1/4. The prediction is one. On the random-axis device the same readings instead accompany a singlet probability of 1/4. Uninterrupted data alone cannot decide which prediction to use.')
note('Release.md proves the formula in arbitrary visible dimension and gives the comparison using both retained references. For dimension above two the antisymmetric subspace has rank greater than one. The specified family cannot replace every input by a fixed pure pair in that case.')
finish()

start(4,'The cost of a perfect pair','A converse without a Hamiltonian assumption')
para('Assume a fixed unitary processes a qubit and the same finite memory twice. No other environment enters. If the memory has initial rank r, the total input including the two mixed qubits has rank 4r. A pure singlet output factors from the final memory. Rank is conserved, so the memory needs at least 4r dimensions.')
head('Exactly four dimensions')
para('At this minimum the memory starts pure. With two basis inputs a and b the final memory vectors w<sub>ab</sub> are orthonormal because the visible output is fixed. Use these four vectors as a two-slot basis. After the first use on a, expand the joint state in the two possible output labels s. The memory coefficients are e<sub>sa</sub>/√2. They form an orthonormal basis, since the first marginal is maximally mixed on every pure input and polarization fixes the cross terms.')
para('Compare the first-output coefficients after the second use. Its action on b and e<sub>sa</sub> must produce the singlet partner of s, with its sign, and the memory w<sub>ab</sub>. Expand the initial memory in the e basis and apply this same rule to the first use. It follows that e<sub>sa</sub> is a product of some orthonormal slot vector u<sub>s</sub> and a. Let R send u<sub>s</sub> to the signed partner of s. The entire device must act as')
eq('input b, slots (u, v)     →     output Ru, slots (v, b).')
head('A return that the observer can check')
table([['Call','Fresh input','Output','Slots after call'],
       ['1','a','First partner','Second slot, a'],
       ['2','b','Second partner','a, b'],
       ['3','c','Ra','b, c'],
       ['4','d','Rb','c, d']],[10,74,184,328])
para('In the equality model at θ = 2π/3, R is identity in suitable coordinates. The hidden root is already a singlet between two slots. The pulse is a cyclic permutation of three qubits. Its dimensionless generator is i times the difference between the forward cycle and its inverse, divided by √3. This explains both the pair and the later return.')
note('The dimension premise matters. A three-slot shift with a stored singlet in the first two positions passes the same first test but returns a on call four. Imperfect singlet probability alone does not certify an exact shift.')
finish()

start(5,'How the prediction could fail','A decision rule and a separate test of the proposed interaction')
head('Count every launch')
para('Prepare the two inputs independently and isolate the first output while the device processes the second. Measure the singlet projection on the two outputs. Reset fully between launches. Record any loss as failure. The exchange expectation on a product of states ρ and σ equals tr(ρσ), which is nonnegative. By convexity, any separable pair has singlet probability at most 1/2 [1]. With these controls, entanglement of the outputs requires quantum memory across the boundary [2].')
para('For a closed reversible device with D memory states, singlet success is at most D/4. The final projection has rank D and every eigenvalue of the full initial state is at most one quarter. This dimension statement counts every hidden degree of freedom involved. A device with an uncounted reservoir falls outside that comparison.')
eq('Illustrative design    /    128 independent launches    /    at least 111 singlets',12.7)
para('Fix one duration in advance. Suppose independent calibration bounds the total absolute probability error by 0.02. If D is at most three the recorded probability is at most 0.77. The binomial chance of reaching the threshold is at most 0.004194. At a recorded probability of 0.93 the chance exceeds 0.996. These are design calculations, with no claimed data or achieved calibration.')
head('Test the model separately')
para('Estimate the four ordinary rates on separate groups. Predict the singlet rate on a withheld group using page 3. Propagate simultaneous error intervals through the linear formula. A disagreement rejects the combined model and preparation claims. Passing the count threshold alone does not verify that formula. A device assembled from two swaps would check the protocol, leaving the selection of the interaction by nature open.')
note('Proofs and replay. Release.md contains the full operator calculation and the minimum-memory converse. Run release.py and exchange.py for synthetic checks. The accompanying Lean files verify specified algebraic steps. The operator proofs remain written arguments. No priority claim is made.')
head('Context')
note('[1] K. L. Pregnell, Measuring non-linear functionals of quantum harmonic oscillator states, arXiv:quant-ph/0507076, p. 2.   [2] C. Giarmatzi and F. Costa, Witnessing quantum memory in non-Markovian processes, arXiv:1811.03722.   [3] W. Liu et al., Synthesizing three-body interaction of spin chirality with superconducting qubits, arXiv:2002.01951. The third paper gives related experimental context for cyclic dynamics.')
finish()
c.save()
