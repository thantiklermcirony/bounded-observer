"""Build the R404 short paper. Python 3.12, ReportLab, Cambria and Calibri."""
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
c=Canvas('Memory.pdf',pagesize=A4,invariant=1)
c.setCreator('Bounded Observer research programme')
c.setAuthor('Daniel John Murray')
c.setTitle('Detecting entanglement with an unseen memory')
c.setSubject('Bounded Observer R404. A two-rate witness under loss and its realization on a finite wave network.')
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
    txt(left,H-36,'BOUNDED OBSERVER    /    RESEARCH PAPER                                          R404', 'Heavy',10,teal)
    txt(right,H-36,'30 DECEMBER 2026','Heavy',10,grey,'right')
    line(left,H-46,right,H-46,teal,1.6)
    line(left,44,right,44,teal)
    txt(left,27,'Daniel John Murray     /     AI-assisted research draft     /     Written results for review','Sans',9.5,grey)
    txt(right,27,f'{n}    /    6','Heavy',10,teal,'right')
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
    assert y>=46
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

start(1,'Detecting entanglement with unseen memory','A two-rate test with one replacement, arbitrary finite memory and recorded losses')
para('An observer keeps half of an entangled pair and lets the other half interact twice with a device. Can the observer tell whether the device has become entangled with the pair, without ever measuring its memory?',14.7)
para('<b>Result.</b> Pool two one-step tests with equal probability. Let p be their error rate and f the chance that an uninterrupted two-step test agrees with its target. Every state with positive partial transpose across pair and memory at the intervening boundary must satisfy')
eq('2p + √f  ≥  1',18)
para('This includes devices carrying arbitrary classical histories. An explicit four-level memory violates the inequality with two identical pulses. The conclusion requires calibrated comparisons and a replacement that preserves the hidden state. The bound survives losses when missing outcomes are counted as specified on page 2.')
head('Where two observed rates exclude a classical history')
xx=left+40
yy=y-150
dx=285
dy=126
def pos(p,f):
    return xx+(p-.28)/.3*dx,yy+f/.25*dy
p=c.beginPath()
p.moveTo(*pos(.28,0))
for i in range(111):
    a=.28+i*.002
    p.lineTo(*pos(a,(1-2*a)**2))
p.close()
c.setFillColor(HexColor('#F7E7DF'));c.drawPath(p,stroke=0,fill=1)
for j in [0,.10,.20]:
    u,v=pos(.28,j)
    line(u,v,xx+dx,v,'#BDD0D0',.5)
    txt(u-7,v-3,f'{j:.2f}','Sans',10,grey,'right')
for j in [.3,.4,.5]:
    u,v=pos(j,0)
    txt(u,v-14,f'{j:.2f}','Sans',10,grey,'mid')
    line(u,v,u,v-3,grey)
for i in range(110):
    a=.28+i*.002
    line(*pos(a,(1-2*a)**2),*pos(a+.002,(1-2*(a+.002))**2),teal,1.9)
line(xx,yy,xx,yy+dy,grey)
line(xx,yy,xx+dx,yy,grey)
txt(xx,yy+dy+6,'f    Two-step agreement','Heavy',10.5,ink)
txt(xx+dx,yy-15,'p    Local error','Heavy',10.5,ink,'right')
txt(xx+12,yy+16,'Violation','Heavy',11,rust)
txt(xx+158,yy+61,'Inconclusive','Heavy',11,grey)
sx,sy=pos(.5-sqrt(2)/18,0)
dot(sx,sy,4.5,rust)
line(sx,sy+4,sx,sy+36,rust)
txt(sx+5,sy+34,'Two pulses','Heavy',10,rust)
tail=left+350
txt(tail,yy+112,'Constructed example','Heavy',12,teal)
txt(tail,yy+85,'p = 0.421433','Bold',14)
txt(tail,yy+65,'f = 0','Bold',14)
txt(tail,yy+40,'The lower bound on','Sans',11,grey)
txt(tail,yy+25,'negativity is 0.07857.','Sans',11,grey)
txt(tail,yy+4,'Synthetic probabilities','Heavy',10,rust)
y-=184
note('The shaded region lies below the lower bound for p below one half. Points on or above the curve do not certify a classical explanation. Both axes show a restricted range.')
head('What the experiment establishes')
para('The bound concerns the pair and the memory jointly. It does not locate the hidden degrees of freedom. A second construction couples a stationary qubit to a finite wave network. It shows how the observer can detect entanglement while two candidate global shapes remain extremely difficult to distinguish.',12.2)
note('Daniel John Murray   /   Independent research   /   madmanmuzza15@gmail.com')
finish()

start(2,'One intervention, three comparisons','All comparisons end the launch. No early outcome is discarded.')
para('Let A be the visible system of dimension d and R an isolated reference of the same dimension. The hidden system H includes every continuing influence available to the device. Work in frames where the intended pair is the normalized maximally entangled state Φ. A known unitary for each turn can be removed in the comparison frame.')
head('Schedule')
for row,(lab,mid,last,rate) in enumerate([
    ('First turn','Compare original pair','End','a'),
    ('Fresh pair','Replace A','Compare fresh pair','c'),
    ('Two turns','Leave alone','Compare original pair','f')]):
    yt=y-18-42*row
    txt(left,yt-4,lab,'Heavy',11.6,ink)
    line(left+83,yt,right-30,yt,'#8CA9AC',1.4)
    for x,caption,col in [(left+127,'Step 1',grey),(left+225,mid,rust if row==1 else teal),(left+375,last,grey if row==0 else teal)]:
        fill(x-54,yt-11,108,22,'#F9EEE8' if col==rust else paper)
        txt(x,yt-3,caption,'Heavy',10.7,col,'mid')
    dot(right-13,yt,10,teal)
    txt(right-13,yt-4,rate,'Bold',12,'#FFFFFF','mid')
    if row:
        txt(left+300,yt+6,'Step 2','Heavy',9.2,grey,'mid')
y-=128
para('The first comparison has correct weight a. Record survival s to this boundary. On the second schedule, remove the original A and introduce the travelling half of an independent fresh pair. Keep the old systems and the new reference isolated. After one more turn the new pair has correct weight c. The third schedule measures the uninterrupted pair with correct weight f.')
eq('p = 1 − (a + c)/2')
para('Choose fairly between the first two schedules for each local trial. For a local trial any termination or disagreement counts as an error. For a two-turn trial only survival with agreement counts towards f. The two pooled rates require no conditioning on success.')
head('What must remain the same')
para('The choices must be independent. The intervention must preserve the hidden marginal. On both second turns the same completely positive, trace-nonincreasing map acts on A and H. Its environment may include inaccessible outputs. There must be no extra route announcing the schedule or returning a discarded system.')
para('An ordinary input and a fresh input may already look different to the device. The calculation allows the device to respond differently to their actual states. A hidden wire announcing replacement is a different matter. It could instruct an otherwise classical controller to pass both local comparisons and fail the final one.')
note('Audit.md describes a separate interference check on an installed intervention. It requires a trusted control pair and isolated outputs. No test here establishes the absence of every possible side channel.')
finish()
start(3,'Proof for a mixed state and a lossy step','An inequality on the actual intermediate state')
para('Let ρ on AR and H have trace s after the first turn. In an orthonormal pair basis with first vector Φ, let D project away from Φ. Write σ = DρD, suppressing the hidden identity. Let Γ transpose the pair index. Use N for the sum of absolute negative eigenvalues after this partial transpose, without dividing by the trace. We prove',12.1)
eq('a + c − s − √(sf)  ≤  2N(σ)  ≤  2N(ρ).',15)
para('Represent the next successful step by a contraction V with all its environment outputs kept. It acts trivially on R. Let Bᵢ be its block from pair index i into the agreeing output Φ. Then B₀ is the visible trace of V divided by d. Set T equal to the sum of Bᵢ†Bᵢ over i greater than zero.',12.1)
eq('B₀†B₀ + T  =  Trₐ(V†V)/d  ≤  I.')
para('In the product basis the agreeing row contains every visible block of V divided by √d. The sum of adjoint products is unchanged by a unitary change of the input pair basis. This proves the identity.',12.1)
para('In a purification, let u and v be the agreeing output amplitudes from the agreeing and disagreeing components of the original pair. Put g = ‖u‖² and h = ‖v‖². Then ‖u + v‖² = f and ‖u − v‖² ≤ s since changing the input sign preserves its norm. Taking the real inner product gives g − h ≤ √(sf).',12.1)
para('Write M for the block row of Bᵢ with i greater than zero, so h = Tr(M†M σ). Put L = I ⊗ T − (M†M) under partial transpose of its second term only. For a vector with hidden components xᵢ in the disagreeing sector, expansion gives',12.1)
eq('⟨x, Lx⟩ = Σᵢ<ⱼ ‖Bⱼ xᵢ − Bᵢ xⱼ‖².')
para('Hence 0 ≤ L ≤ 2I, by the squared triangle bound and T ≤ I. It follows that h − Tr[(I ⊗ T)σ] = −Tr(L σ<super>Γ</super>) ≤ 2N(σ). Fresh agreement is the expectation of B₀†B₀ in the hidden marginal. The agreeing sector contributes g to it. The other sector contributes at most s − a − Tr[(I ⊗ T)σ]. Combining proves the first inequality.',12.1)
para('In this basis the partial transpose of σ is a compression of that of ρ. The negative trace cannot increase, by its variational characterization. Every separable state has positive partial transpose. Inserting s ≤ 1 yields the test on page 1.',12.1)
note('Hidden.md gives the full notation and a consequence for two-dimensional projections. The proof makes no assumption about a bound on the hidden dimension.')
finish()

start(4,'A pulse that crosses the boundary','The qubit and its environment conserve a total charge')
para('Take a visible qubit and a four-level memory with one scalar label and three vector labels. Launch in the scalar label with the qubit paired to its reference in a singlet. Take the intended evolution to be identity. Write L for the isometric embedding of a qubit into the scalar sector. In the other sector use the three Pauli matrices to define')
eq('Ωξ = (Xξ ⊗ |1⟩ + Yξ ⊗ |2⟩ + Zξ ⊗ |3⟩) / √3.')
para('Rotate the two orthogonal copies L and Ω by an angle θ. Leave the orthogonal complement fixed. This is one unitary pulse. The Pauli matrices transform as a vector under common rotations. Both embeddings therefore intertwine the qubit rotation with the combined rotation, and the pulse preserves the total generator.')
head('Apply the pulse twice')
para('For θ = π/4, the first turn leaves equal weight in the two sectors. After the second turn all weight lies in the vector sector. Its three pair states are orthogonal to the intended singlet, so f = 0. A fresh comparison instead samples the normalized visible trace of the pulse. Its amplitudes are cos θ on the scalar and (2 + cos θ)/3 on each vector label.')
table([('Comparison','Correct probability','Value'),
       ('First turn','cos² θ','0.500000'),
       ('Fresh pair','[cos² θ + ((2 + cos θ)/3)²]/2','0.657135'),
       ('Two uninterrupted turns','cos²(2θ)','0.000000')],[9,191,410])
eq('p = 1/2 − √2/18,       N(σ) ≥ √2/18.')
para('The projected sector actually has negativity 1/2 in this example. The witness gives a conservative guarantee without knowing the hidden dimension. A device with no memory can attain equality in the original bound for any f. Take two identical real qubit rotations by half the angle arccos √f.')
head('The stronger question')
para('If all unitary memories are allowed, how small can p become at f = 0? For a qubit the exact answer is approximately 0.421294. A slightly unequal pair of pulses reaches it. Arc.md proves the general finite-step optimum. Ledger.md gives a convex test for histories with losses and an explicit realization for every feasible table.',12.1)
note('A pulse is an assumed physical capability. Charge.md specifies a finite clock and a charge-preserving circuit for the comparison. It does not identify this chosen charge with a particular force in nature.')
finish()
start(5,'A connection before a map','A stationary qubit coupled at one site of a finite wave network')
para('The same test can detect memory in a spatial model. Take a finite incidence operator C mapping vertex amplitudes to edge amplitudes. Let M = C†C have spectrum between zero and two, with mean one in the root state. Use the self-adjoint generator D with off-diagonal blocks C and C† and zero diagonal blocks. The coupling sets the time unit.')
para('Attach a three-component vector to every position away from the root. When the excitation leaves the root, apply the map Ω from page 4. Use its adjoint for arrival. Every other hop acts trivially on the accessible qubit and the vector. The resulting Hamiltonian is fixed, local in the graph and invariant under common rotations.')
head('Three rates from a single return signal and its complement')
para('Write A for the scalar root return amplitude after time t and F for the return after 2t. These are real averages of cos(t√λ) and cos(2t√λ) over the root spectrum of M. Write h for the exterior amplitude from the root after t. Let T be the exterior block of the propagator and T₀ the exterior propagator with the root disconnected.')
eq('a = A²,       f = F²,       c = A⁴ + ‖(T + 2T₀)h‖² / 9.')
para('The last expression includes the spin sectors populated only by replacement. Site.md derives it and proves a uniform positive score G = a + c − 1 − √f for short pulses. For t = 1/2 the score exceeds 1/600 throughout the stated class. Two finite periodic examples give a much larger value at t = 2/3.')
table([('Periods in three directions','Sites','First a','Fresh c','Score G'),
       ('8 × 8 × 8','512','0.618541','0.713400','0.088380'),
       ('4 × 8 × 16','512','0.618541','0.713400','0.088380')],[9,193,248,330,416])
note('Synthetic calculations rounded to six decimal places. The two scores differ by about 1.75 × 10⁻⁸. Both models violate the positive-partial-transpose bound under the stated intervention.')
head('The difference that remains hidden')
para('For increasingly large examples the slowest frequencies can separate without bound in ratio, while all short local records agree to increasingly high order in time. A longer measurement with a stable local reference can distinguish them. Transport.md gives time and sampling costs.',12.1)
para('The observer can establish a quantum connection well before resolving its carrier. The model supplies the network and the interaction. Selecting either of them from the conditions for observation remains open.',12.1)
finish()

start(6,'A proposed decision rule','Prospective experiment   /   No physical trials reported')
para('Use the two identical pulses on page 4 as the specified alternative. For each of 3,500 independent local launches choose fairly between the first two schedules. Run another 3,500 independent uninterrupted launches. Assume calibrated control of the replacement and an absolute error of at most 0.001 in each Bernoulli mean.')
head('Reject the positive-partial-transpose hypothesis only if both hold')
table([('Count','Required outcome'),
       ('Local errors, including every missing result','At most 1,540 of 3,500'),
       ('Uninterrupted correct answers','At most 10 of 3,500')],[9,306])
para('Under the hypothesis either the local error probability is at least 0.46 or final agreement is at least 0.0064. Including calibration allowances gives respective worst-case lower rates of 0.459 and 0.0054. The larger of the two lower binomial tails is below 1.91%. Against the specified pulses the sum of the two upper tails is below 1.85%.',12.3)
para('This calculation assumes independently repeated launches with fixed rates. The rates are predictions. The test has no claim to this power against every alternative. Failed isolation or a leaked schedule can simulate a violation. Adding an independent interference audit requires further launches.',12.3)
head('What has been checked')
para('The local release includes calculations for mixed states, selective loss, the wave Hamiltonian and finite-sample tails. Hidden.lean checks the exchange inequality and scalar reductions. The quantum proof, device construction and interpretation remain written results for independent review.',12.2)
head('Selected precedents')
refs=[('Giarmatzi and Costa. Witnessing quantum memory in non-Markovian processes.','1811.03722'),
      ('Vidal and Werner. A computable measure of entanglement.','quant-ph/0102117'),
      ('Pollock and colleagues. Operational Markov condition for quantum processes.','1801.09811'),
      ('Carignan-Dugas, Wallman and Emerson. Fidelity of composite channels.','1610.05296')]
for lab,key in refs:
    para(lab+' <link color="#006C6A" href="https://arxiv.org/abs/'+key+'">arXiv '+key+'</link>',10.8,5)
note('These works establish important precedents for memory witnesses, entanglement measures, intervention and fidelity bounds. This paper studies two specified rates and a state at a defined boundary in any compatible realization. Historical priority has not been established.')
finish()
c.save()
