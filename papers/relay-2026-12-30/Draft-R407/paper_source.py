"""Build the R407 short paper. Python 3.12, ReportLab, Cambria and Calibri."""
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
c=Canvas('Snapshots.pdf',pagesize=A4,invariant=1)
c.setCreator('Bounded Observer research programme')
c.setAuthor('Daniel John Murray')
c.setTitle('How many readings reveal quantum memory?')
c.setSubject('Bounded Observer R407. Strict separations at every finite order for dynamical maps and the role of recurrence.')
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
    txt(left,H-36,'BOUNDED OBSERVER    /    RESEARCH PAPER                                          R407', 'Heavy',10,teal)
    txt(right,H-36,'30 DECEMBER 2026','Heavy',10,grey,'right')
    line(left,H-46,right,H-46,teal,1.6)
    line(left,44,right,44,teal)
    txt(left,27,'Daniel John Murray     /     AI-assisted research draft     /     Written results for review','Sans',9.5,grey)
    txt(right,27,f'{n}    /    7','Heavy',10,teal,'right')
    txt(left,H-89,title,'Bold',22 if n==1 else 23)
    y=H-105
    if subtitle:
        txt(left,y-4,subtitle,'Heavy',12,teal)
        y-=22
def para(s,size=12.4,space=9,col=ink,leading=1.345):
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
    assert y>=49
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



start(1,'How many readings reveal quantum memory?',
      'Strict separation at every finite order for qubit dynamical maps')
para('<b>Daniel John Murray</b>   /   Bounded Observer research programme',11.4)
para('<b>Abstract.</b> A qubit is prepared repeatedly and read at one chosen time per launch. For every integer k at least three, we construct a motion for which every choice of fewer than k times has a classical memory explanation, yet one choice of k times has none. The shorter choices range over a continuum. The classical simulator keeps the visible qubit and an unrestricted history of ordinary labels. It can choose a different strategy for each list of times.')
para('One time-independent Hamiltonian in finite dimension suffices on a fixed observation interval. On the whole half-line we give bounded continuous-spectrum and finite dissipative examples. We prove an obstruction for finite closed dynamics and give a four-time test with explicit error bounds. These are mathematical predictions within quantum theory.')
head('The same qubit, three consistent readings at a time')
Y=y-31
x=[left+168+84*j for j in range(4)]
for j,s in enumerate(['Reset','Axis 0°','Axis 60°','Axis 120°']):
    txt(x[j],Y+10,s,'Heavy',11,ink,'mid')
for i in range(5):
    h=Y-12-22*i
    txt(left+3,h-3,'Classical tree exists' if i<4 else 'Common tree excluded','Heavy',11,teal if i<4 else rust)
    line(x[0],h,x[-1],h,'#C9D5D9',1.2)
    for j in range(4):
        dot(x[j],h,4.8,'#D4E1E3' if i==j else teal if i<4 else rust)
y=Y-119
note('Figure 1. Each of the first four rows omits one time. The proof covers all triples in the window, including times between those shown. Each dot denotes a separate set of launches.')
head('The question left by the three-time experiment')
para('Beyer and colleagues [1] demonstrated the distinction between pair and triple explanations. They identify two tasks at higher order. One needs a witness against a complete list and actual classical explanations for all shorter choices. A numerical search failing to find another violation would leave the second task open.')
para('Our construction arranges for the first active reading to cost the simulator one opportunity to keep a quantum state. It can then answer the remaining questions from a common measurement exactly up to a chosen limit. The cost of the clock and the return of the input determine how long that limit lasts.')
finish()

start(2,'One record for several questions','01     /     The simulator and a finite set of qubit measurements')
para('<b>Experiment.</b> The channel at time t maps an unknown qubit input to its output at t. All clocks start at preparation. A list consists of unconditional channels in increasing time order. A classical explanation [1] is an ordered tree of quantum instruments on the qubit. Each node may depend on every earlier classical outcome. The requested list is known in advance. Neither the input nor an external reference is available as extra side information.')
para('Refine the first instrument to one Kraus operator K per label. At each later time the contribution from this label is the unnormalized state KρK† followed by a trace-preserving channel. This necessary condition will suffice for exclusion. For existence we supply the full tree. We require no match to experiments that intervene at intermediate times.')
head('A measurement family with one missing question')
para('Write n = k − 1, θ = π/(2n), and take n equatorial unit vectors u<sub rise="-2.5" size="9">j</sub> at angles jπ/n for j from 0 to n − 1. With σ the Pauli vector, the two effects are (I ± η u<sub rise="-2.5" size="9">j</sub> · σ)/2. Denote by E<sub rise="-2.5" size="9">j</sub> the channel measuring these effects and preparing the corresponding Z eigenstates. Let R replace every input by the positive Z eigenstate. Use the planar family of [2] and its geometry [6] with')
eq('c = 1/(n sin θ),     d = 1/((n − 2) sin θ + sin 2θ),     η = (c + d)/2.',13.3)
para('We have c &lt; d because sin 2θ &lt; 2 sin θ. The denominator of d is at least one by the triangle inequality for a path along chords joining antipodes. We give the common measurement explicitly.')
head('Proof for every proper subset')
para('Delete one axis and order the remaining vectors w<sub rise="-2.5" size="9">i</sub> = η u<sub rise="-2.5" size="9">i</sub> in a half turn. Append the negative of the first as the final endpoint. Form one generator g<sub rise="-2.5" size="9">i</sub> per consecutive step, equal to half of that step. Their lengths sum to η/d &lt; 1. There is one double angular gap, and all other gaps are π/n. This includes the single segment when n = 2.')
para('Use paired effects |g<sub rise="-2.5" size="9">i</sub>| (I ± ĝ<sub rise="-2.5" size="9">i</sub> · σ)/2 and fill any leftover probability with the remaining multiple of I. To answer question j, preserve each observed sign for steps before j, reverse it for steps from j onward, and use a fair coin on the leftover. The signed sum of generators is twice the partial sum minus the total. It equals w<sub rise="-2.5" size="9">j</sub> by telescoping, so the desired effects follow. Smaller lists and repetitions are obtained by keeping or reusing answers.')
note('A fresh launch is essential. Several sequential measurements on the same specimen would define a different experiment. Throughout, the classical record is allowed to grow without a fixed cap.')
finish()

start(3,'Why every short list works','02     /     A complete classical instrument tree and the opposing inequality')
para('Consider the channel at t given by a(t) times the identity channel plus 1 − a(t) times F(t), where F(t) is any convex mixture of R and the binary channels on page 2. Assume 0 ≤ a(t) ≤ 1 and a(t) is nonincreasing. Nothing constrains how the other weights move.')
head('Construct the classical tree for at most n times')
para('Draw a single uniform number on [0, 1]. Pass the qubit unchanged at times for which the draw is at most a(t). The remaining times are one suffix of the list. Preselect one mixture component of F at each of these active times, using private randomness. Only finitely many resulting schedules occur on a fixed list.')
para('<b>First active component R.</b> Measure the common parent for the binary questions remaining after this time. There are at most n − 1. Store their answers and output the reset state. Prepare later outputs from the record, including any further resets.')
para('<b>First active component E.</b> Rotate its axis onto Z, dephase using a fair choice of I or Z, then flip with probability (1 − η)/2. Keep the sampled unitary label. Its average gives E. At the next time, undo that unitary and measure the parent on the original input. Use the answer for that time and save the rest. When there is no later time no reversal is needed.')
para('These operations give the requested unconditional maps at every selected time. Different lists permit different parents. A single common parent for all lists is precisely what can fail.')
head('Exclude n + 1 times')
para('Let ε be the first probability of reading one on I/2. For later time j + 1 prepare a fair random sign at launch along u<sub rise="-2.5" size="9">j</sub>, measure Z and multiply the result by that sign. Let W be the mean over the n later settings. Any common tree satisfies')
eq('W ≤ c + 2√ε.')
para('In each first branch replace the output by the reset with the same probability. A normalized qubit with population z on one differs in trace norm from reset by at most 2√z, by its determinant. Sum with branch weights and average the two inputs. Concavity gives a change at most 2√ε after any conditional channel. Only a parent measurement remains. A parent effect p(I + v · σ) contributes at most p times the mean absolute projection of v on the axes. Here |v| ≤ 1 and the p sum to one, since the effects add to I. The largest mean is c. Orient the axes toward v and sum n consecutive vertices of the regular 2n-gon. The geometric sum has length 1/sin θ.')
finish()

start(4,'Build the clock into the device','03     /     A single Hamiltonian for all choices of observation time')
para('Set b = (η − c)/2 and δ = b/n. Choose times t<sub rise="-2.5" size="9">j</sub> = π − b + jδ for 0 ≤ j ≤ n. The first target is R and the others are the n binary channels in order. We construct all these maps on a single trajectory starting at time zero, with a fixed pure environment independent of the input.')
head('A finite, closed system')
para('A clock with m = n + 1 levels has energies ω<sub rise="-2.5" size="9">l</sub> = 2πl/(mδ), l from 0 to n. Its free vector at t has entries exp[−iω<sub rise="-2.5" size="9">l</sub>(t − t<sub rise="-2.5" size="9">0</sub>)]/√m. The vectors at the selected times form an orthonormal basis by the sum of roots of unity. Write G for the clock generator and use units with the reduced Planck constant equal to one.')
para('Add a five-level register, initially idle in level zero. Its free generator L has only two nonzero entries, one half in positions (0,1) and (1,0). In the four active levels each target channel is realized by a unitary on qubit and register starting in level one. Indeed each qubit channel has at most four Kraus operators in a minimal list by its Choi rank. Stack them into an isometry and complete its two columns to a unitary.')
para('Control these unitaries by the selected clock basis and extend them by identity on idle. Call this fixed gate V. Suppressing tensor identities, take')
eq('H = V (G + L) V†,                    a(t) = cos²(t/2).')
para('Because V† fixes the launch, evolution is free evolution followed by V. Tracing removes the cross terms between idle and active and between distinct clock positions. Thus F(t) is exactly the mixture on page 3 with weights equal to the squared overlaps of the free clock with each selected basis vector. At each knot its specified target has weight one.')
head('The two halves meet')
para('On [0, π] the idle weight decreases. All shorter choices therefore admit the tree on page 3. At the first knot a<sub rise="-2.5" size="9">0</sub> = sin²(b/2) ≤ b²/4 and ε = a<sub rise="-2.5" size="9">0</sub>/2. At later knots the identity part contributes zero to the signed Z contrast for equatorial inputs. Consequently')
eq('W ≥ η(1 − a₀) > c + √(2a₀).')
para('Indeed ηa<sub rise="-2.5" size="9">0</sub> + √(2a<sub rise="-2.5" size="9">0</sub>) ≤ b²/4 + b/√2 &lt; 2b. The full list therefore has no classical tree. Rescaling H fits any prescribed nonzero duration. The finite environment has 5(n + 1) levels. At 2π the flag is again idle and the visible channel has returned to identity.')
finish()

start(5,'What if the observer can wait?','04     /     The long-time boundary of the result')
para('<b>Pair test.</b> Let s be the Bloch length of the early output on I/2. Let f be the probability of recovering a Bell pair at a later time when only one half goes through the device. If the two channels admit a classical tree, then')
eq('f ≤ (1 + √(1 − s²))/2.')
para('To see this, write K†K = p(I + r v · σ) per first Kraus label, with unit v and 0 ≤ r ≤ 1. The same singular values on either side give s ≤ Σ pr and Σ p = 1. For the later conditional Kraus operators B<sub rise="-2.5" size="9">l</sub> the branch contributes Σ |Tr(B<sub rise="-2.5" size="9">l</sub>K)|²/4 to f. Expand K into singular vectors. Each singular value multiplies a vector of transition amplitudes indexed by l with norm at most one by trace preservation. The triangle inequality bounds the contribution by (Tr |K|)²/4 = p(1 + √(1 − r²))/2. Sum and use concavity. See also [3, 4].')
head('Recurrence rules out permanent separation in finite dimension')
para('For a fixed finite closed Hamiltonian, the unitary returns arbitrarily close to identity arbitrarily late [5]. Sample the energy phases at multiples of any desired delay. Partition the finite phase torus into sufficiently small boxes. Two samples fall in one box, so at their time difference every phase is near zero modulo 2π. The Bell return approaches one.')
para('If every pair were classical, the bound forces every early channel to preserve I/2. Each such qubit channel is a mixture of unitaries. Proper rotations reduce its Bloch matrix to signed diagonal form, whose four Pauli mixture weights are the nonnegative Bell eigenvalues of its Choi state. Sample each desired unitary, undo the preceding one before applying the next and retain the labels. This simulates any finite list, excluding the proposed permanent separation.')
head('A bounded Hamiltonian that does allow it')
para('Keep the clock with δ = 1 and first time 8/b. Use a continuous switch on [0, 1] with generator multiplication by x and initial wavefunction √(2(1 − x)). Project onto this initial vector for idle. On its orthogonal complement use the same controlled dilations with a separate four-level blank. The conjugation argument survives. The squared Fourier amplitude is')
eq('a(t) = 4[t² − 2t sin t + 2(1 − cos t)] / t⁴.',13.5)
para('It starts at one. Its derivative for t &gt; 0 is −16[t cos(t/2) − 2 sin(t/2)]²/t⁵. Thus it decreases and is at most 16/t² for t ≥ 2. This meets the first-knot bound on page 4 and the shorter-list condition on the whole half-line. Spectral width is below 1 + 2π, while the environment now has infinitely many spectral values.')
finish()

start(6,'A four-time experiment','05     /     An explicit decision rule with two sources of uncertainty')
para('Take n = 3 on the finite clock, with η = (2/3 + √3 − 1)/2. For this test replace b by π/20 in the schedule. The four clock energies are 0, 30, 60, 90. The environment has 20 levels. Read at 57, 58, 59 or 60 in units of π/60. The shorter-list proof is unchanged. A sharper inequality allows this wider spacing.')
head('A classical bound for three later axes')
para('Choose half the runs for the first time with input I/2 and record Z with mean S. Otherwise choose one of the three later settings uniformly and record the signed Z result from page 3. Denote the probability of a positive score by P(plus). Then every common classical tree obeys')
eq('W + S ≤ 5/3,                 P(plus) = (2 + W + S)/4 ≤ 11/12.')
para('Use p, r, v as on page 5. For an axis u, the branch contribution to the signed contrast is at most half the trace norm of K(u · σ)K†. Its determinant is −p²(1 − r²) and its trace is 2pr(v · u). Thus the bound is p√(1 − r² + r²(v · u)²). Projecting v into the plane and normalizing can only increase it. If the projection is zero use any planar unit vector.')
para('For planar angle α let y<sub rise="-2.5" size="9">j</sub> = sin²(α − jπ/3) and x<sub rise="-2.5" size="9">j</sub> = √(1 − r²y<sub rise="-2.5" size="9">j</sub>). The three y values sum to 3/2 and their squares sum to 9/8. Put P(z) = 1/2 + (z − 1/4) − (4/9)(z − 1/4)². For 0 ≤ x ≤ 1 the difference P(x²) − x equals (4/9)(x − 1/2)²(1 − x)(2 + x). The mean of the x values is at most the mean of P(x²), namely 1 − (r² + r⁴)/6. This is at most 5/3 − r because (1 − r)²[(r + 1)² + 3] ≥ 0. Sum with weights p and use S ≤ Σ pr.')
head('Expected signal and decision')
para('The model gives S = cos²(π/40) and W = η[1 + cos²(π/60) + cos²(π/120)]/3. Thus P(plus) is 0.92310116. Allow up to 0.0005 systematic error in this probability, independently justified on either side. Use 80,000 independent identical launches and fix the rule before collecting data.')
table([('Quantity','Decision or bound'),('Reject the common classical tree','At least 73,600 plus scores'),('False rejection under the calibrated null','Below 0.002'),('Miss under this particular calibrated model','Below 0.0047')],[10,286])
note('Upper binomial tails are bounded by their first mass divided by one minus the next-to-first mass ratio. The design supplement gives exact integer comparisons. All figures are prospective. No trial data were used.')
finish()

start(7,'What the test would settle','06     /     Scope, extensions and reproducibility')
para('A violation under trusted preparation, scoring and timing excludes every common classical history of the specified kind for these four channels. No restriction is imposed on the number of ordinary labels. The visible quantum system must stay a qubit. Extra quantum degrees of freedom, leaking the setting, selection of successful trials or drift across launches could invalidate that comparison.')
para('The claim about all shorter choices follows from the dynamics we constructed. Finitely many observations on an unidentified box cannot certify all the other times by interpolation alone. In this example waiting until 2π reveals the memory in a pair of readings. Access to a longer span and access to more times are different resources.')
head('Further results in the accompanying proofs')
para('<b>Fewer clock levels.</b> Rotor and Costs replace the discrete list by one rotating equatorial measurement. A five-level phase reference and two switches give logarithmic growth of both environment dimension and spectral width on a fixed interval. Matching lower growth is proved for the specified survival switch. With two dissipative switches the finite part can stay fixed at every order. The rates and wait change, and the reservoir remains a physical input.')
para('<b>Sharper tests.</b> Contrast gives the sharp displacement-dependent ceiling for n equatorial settings and constructs an attaining ordered tree. Recurrence extends the late-return argument to any finite visible dimension. A return of probability f forces the earlier tuple within √(1 − f) of a classical tuple in maximum normalized Choi trace distance, if each earlier time can pair classically with that return.')
para('<b>Checks.</b> Four and Threshold contain ten Lean statements about supporting algebra and scalar bounds. The operator results here are written proofs. Seven Python calculations check synthetic channels, simulators, clock constructions and design probabilities. The package includes transcripts and a verifier. This draft used AI assistance and awaits independent scrutiny.')
head('References')
for i,(s,uri) in enumerate([
    ('Beyer et al. Observation of Genuine Multi-Time Quantum Memory. See eqs. 1-2, p. 5 and Supplement IV.','https://arxiv.org/abs/2611.17268'),
    ('Andrejic and Kunjwal. Joint measurability structures realizable with qubit measurements. Corollary 8.','https://arxiv.org/abs/2003.00785'),
    ('Gregoratti and Werner. Quantum Lost and Found. Proposition 2.','https://arxiv.org/abs/quant-ph/0209025'),
    ('Bäcker, Beyer and Strunz. Quantum memory precludes mixed-unitary dynamics. Theorem 1.','https://arxiv.org/abs/2603.17010'),
    ('Bocchieri and Loinger. Quantum Recurrence Theorem. Physical Review 107, 337 (1957).','https://doi.org/10.1103/PhysRev.107.337'),
    ('Yoshino et al. Joint measurability of coplanar POVMs. Theorem 1.3.', 'https://arxiv.org/abs/2609.38836')],1):
    para(f'<b>[{i}]</b> {s} <link href="{uri}" color="{teal}">{uri}</link>',10.5,4,grey,1.19)
finish()
c.save()
