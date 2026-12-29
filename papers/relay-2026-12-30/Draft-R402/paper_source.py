"""Build the R402 short paper. Python 3.12, ReportLab, Cambria and Calibri."""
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
c=Canvas('TwoClocks.pdf',pagesize=A4,invariant=1)
c.setAuthor('Daniel John Murray')
c.setTitle('When two clocks have to agree')
c.setSubject('Bounded Observer R402. The cost of a signal and its visible motion.')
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
    txt(left,H-36,'BOUNDED OBSERVER    /    RESEARCH PAPER                                          R402', 'Heavy',10,teal)
    txt(right,H-36,'30 DECEMBER 2026','Heavy',10,grey,'right')
    line(left,H-46,right,H-46,teal,1.6)
    line(left,44,right,44,teal)
    txt(left,27,'Daniel John Murray     /     AI-assisted research draft     /     Written results for review','Sans',9.5,grey)
    txt(right,27,f'{n}    /    6','Heavy',10,teal,'right')
    txt(left,H-89,title,'Bold',28 if n==1 else 24)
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

start(1,'When two clocks have to agree','A preparation bound, a hidden motion and a test with three readings')
para('Two stations can each record a signal, wait, and ask the same question again. Why should the pattern of returns at one station tell us anything about the other?',15)
para('In a finite quantum system there is a precise case in which the connection is forced. First, the device uses the least initial order compatible with two noisy averages. Second, the responding sign has just enough frequencies for the observed delay in its response to the control. Under those conditions its entire observable motion is fixed up to a change of basis by its local return. Additional motion at the control station can only multiply that return by another valid return signal.')
head('One prediction with a direct failure case')
para('The solid curve is a three-step example. It gives the signal return and also the control return when both stations are minimal. A rotating extra sign at the control changes the latter into the dashed curve. The two must still vanish together wherever the solid curve vanishes.')
def plot(y,fs,names,ys=(-1,1)):
    x0=left+28
    wid=width-42
    top=y-12
    bot=y-149
    X0=lambda t:x0+t*wid
    Y0=lambda z:bot+(z-ys[0])*(top-bot)/(ys[1]-ys[0])
    for z in sorted(set([ys[0],0,ys[1]])):
        line(x0,Y0(z),x0+wid,Y0(z),'#ADC4C5')
        txt(x0-7,Y0(z)-3,str(z),'Sans',10,grey,'right')
    for j,s in enumerate(['0','T / 2','T','3T / 2','2T']):
        xx=X0(j/4);txt(xx,bot-16,s,'Sans',10,grey,'mid')
        line(xx,bot,xx,top,'#D6E3E3',.45)
    for i,(fn,lab,col) in enumerate(zip(fs,names,[teal,rust])):
        c.setDash([4,3] if i else [])
        p=c.beginPath()
        for k in range(501):
            t=k/500
            (p.moveTo if k==0 else p.lineTo)(X0(t),Y0(fn(t)))
        c.setStrokeColor(HexColor(col));c.setLineWidth(1.8);c.drawPath(p)
        xx=x0+224*i
        line(xx,bot-36,xx+18,bot-36,col,1.8);c.setDash([])
        txt(xx+24,bot-39,lab,'Heavy',10.5,col)
    return bot-56
y=plot(y,[lambda t:cos(pi*t)**3,lambda t:cos(pi*t)**3*cos(4*pi*t)],
       ['Signal return     cos³(wt)','Control with extra motion     cos³(wt) cos(4wt)'])
para('Figure 1. Exact model curves with wT = π/2. The horizontal coordinate is elapsed time. A return is a signed correlation, which can be negative. These are calculated predictions.',10.4,9,grey)
head('What the result establishes')
para('A particular economy of preparation and response selects a part of the dynamics. A second route uses an extra measurement instead of a frequency count. Neither approach shows that nature must choose either condition. The experiment is proposed here, with no new laboratory data.')
finish()

start(2,'1   What a noisy answer can force','All logarithms in the proofs are natural. Divide by log 2 for bits.')
para('Take a finite system of dimension D. A sign is a Hermitian matrix squaring to the identity. The controller has anticommuting signs X and Z. The receiver has a sign B initially commuting with both. In the two Z sectors, X interchanges matched bases and B has identical blocks. Write A(t) for the Heisenberg evolution under a constant Hamiltonian and τ for trace divided by D.')
para('Require Z(T) = Z. On separate identical preparations ρ measure c = Tr(ρX) and the mean product g of the receiver and controller labels at time T. Thus g = Tr(ρF) with F = ZB(T). Orient the questions so 0 &lt; c,g &lt; 1. Write J = log D − S(ρ) for the initial entropy deficit. The cost includes all hidden systems.')
eq('J  ≥  j(c) + j(g)       with       2j(x) = (1+x) log(1+x) + (1−x) log(1−x)',12.5)
para('<b>Equality forces B(T) to reverse sign between the two control sectors.</b> The reversal holds as an operator identity for every input to the remaining system. The measured averages themselves can be small.')
head('Proof')
para('Write B(T) as two sign blocks B₊ and B₋, unitarily equivalent because Z returns intact. Put L = (B₊ − B₋)/2 and M = (B₊ + B₋)/2. Then F = I ⊗ L + Z ⊗ M. The two matrices L and M anticommute and L² + M² = I. The spectrum of L is symmetric. The invertible part of M pairs opposite eigenvalues of L, and trace zero balances any remaining eigenvalues ±1.')
para('For positive fields a,b take K = aX + bF. Relative entropy against the Gibbs state gives J ≥ ac + bg − log τ(exp K). Squaring K gives (a²+b²)I + 2ab X ⊗ L. Odd moments vanish by the symmetry of L and the two control traces. Thus τ(exp K) is the average, over eigenvalues r of L², of')
eq('f(r) = ½ [cosh √(a²+b²+2ab√r) + cosh √(a²+b²−2ab√r)].',13)
para('The power series has nonnegative coefficients and a strictly positive linear term in r. Hence f(r) ≤ f(1) = cosh a cosh b, with equality only at r = 1. Take a = artanh c and b = artanh g. This proves the bound. Equality forces L² = I, so M = 0. It also forces the Gibbs state, which factors into (I+cX)/2 on the control and (I+gL)/(D/2) on the rest. Both factors are normalized. The measured Z branch is now fair and independent of the rest.')
para('The cost needs independent calibration. Two means alone are insufficient. Price.md gives the sharp bound at partial influence and a test of the cost using at most eight simultaneous copies.',10.5,5,grey)
finish()

start(3,'2   Why the whole signal is constrained','A statement about the measured algebra, independent of a spatial drawing')
para('Let C(t) = τ[B B(t)]. Its Fourier weights are squared matrix entries divided by D, grouped by energy differences. Count the distinct frequencies N with nonzero weight, including negative frequencies and any zero. Use the real inner product τ(AB) on Hermitian matrices.')
para('Let d be the first derivative order at zero for which the derivative of B(t) fails to commute with X. A graph distance, if supplied, bounds this order from below. Cancellations can delay a response. At the preparation minimum, D₁ = B(T) anticommutes with X, so such an order must exist.')
head('A single missing direction')
para('The orbit span of B has dimension N. Its frequency components are orthogonal and the first N derivatives starting with order zero are a basis by Vandermonde inversion. At least d+1 frequencies are therefore required. Suppose N equals d+1. The first d derivatives span directions unchanged by conjugation with X. The final direction D₁ is reversed. Consequently')
eq('B(t) = E(t) + C(t−T) D₁,                X E(t) X = E(t).')
para('The reversed part of the square B(t)² vanishes. This implies E(t)D₁ + D₁E(t) = 0 whenever C(t−T) is nonzero, hence everywhere by continuity and analyticity. Shifting time now proves')
eq('B(t) B(s) + B(s) B(t) = 2 C(t−s) I.')
head('A Hamiltonian on the orbit')
para('Orthonormalize the derivatives in order to obtain P₀ through P<sub>d</sub>. The identity above makes them pairwise anticommuting signs. The generator of differentiation is skew in trace inner product. It can raise derivative order by at most one. Its matrix in this basis therefore has entries only immediately above and below the diagonal, with opposite signs.')
para('Writing b<sub>j</sub> for the positive recurrence coefficients, direct commutation gives the Hamiltonian H = (i/2) Σ b<sub>j</sub> P<sub>j−1</sub> P<sub>j</sub> + H<sub>rest</sub>, where the sum runs from 1 to d and H<sub>rest</sub> commutes with all the P signs. The coefficients are fixed by derivatives of C. The remaining Hamiltonian is unconstrained on degrees of freedom invisible to this signal.',leading=1.55)
para('For equally spaced examples one can take C(t) = cos<super>d</super>(wt). Nonuniform frequency examples also exist. The counted derivatives describe a route through observables, which need not coincide with a route through physical space.',10.6,5,grey)
finish()

start(4,'3   What two stations must agree on','A second clock can contribute only a valid extra return')
para('Define a third sign Y = iX D₁, using the earlier time T. It anticommutes with D₁ and with every E(t) on page 3. Thus it anticommutes with the entire orbit. The same holds for its time translates. The product Y Y(t) therefore commutes with the orbit. Since X = −iY D₁, cycling the trace to symmetrize the two orbit factors gives')
eq('Cx(t) = τ[Y Y(t) D₁ B(T+t)] = C(t) Cy(t).')
para('Here Cx(t) and Cy(t) denote the normalized returns of X and Y. In frequency space the weights convolve. A sum of two ordered supports of sizes n and m has at least n+m−1 distinct entries. To see this, add the smallest frequency in the second list to the entire first list, then add its remaining entries to the largest frequency in the first list. Positive weights prevent cancellation.')
para('If X also has only d+1 frequencies, Y has a single frequency, necessarily zero. Then τ[(Y(t)−Y)²] = 0, hence Y is conserved. Both original return curves agree. If Z is continuously conserved as well, Y and Z form an anticommuting conserved pair. A stationary two-level degree of freedom survives, possibly distributed across the apparatus.')
head('A failure invisible at the chosen visit')
para('Drop the minimum count. Take two equal sectors, each with two qubits and a spectator. The control signs are Pauli X and Z on the first, and Bob reads Pauli Z on the second. Use H = ν Z ⊗ Y<sub>B</sub>/2 for ν = 1 and 5 respectively. Only in the second sector multiply the control X by a spectator Pauli X rotating at frequency two. At T = π/2 both sectors reverse Bob’s sign between control branches. Both permit the minimum-order state on page 2.')
eq('C(t) = (cos t + cos 5t)/2,           Cx(t) = (cos t + cos 5t cos 2t)/2.',12.8)
para('At π/4 the first return is zero while the second is √2/4. A product by another return cannot explain them. Here d = 1 and N = 4. A perfect switch at one time does not suffice.')
head('What an observed mismatch would mean')
para('The result tests a conjunction of assumptions. A mismatch could reflect extra frequencies, inaccurate calibration, a failure of the cost minimum or different time standards. The forward experiment on page 5 helps separate these possibilities.')
finish()

start(5,'4   A test with only forward waits','Two or three ordinary projective readings on each fresh tracial preparation')
para('The critical projection is P(A) = (A − XAX)/2. It retains the part reversed by X. Its squared norm on B(t), computed with normalized trace, measures the influence q(t). The full reversal means q(T) = 1. An extra reading in the middle can reveal this quantity even when the free dynamics cannot be reversed.')
head('What to record')
para('<b>Two reads.</b> Read B at launch and again at 2T. Estimate the mean product. First consider the ideal case in which it is a fixed sign σ. Then B(2T) = σB on the entire system, because the squared distance in normalized trace is zero.')
para('<b>Three reads.</b> Insert a projective X measurement at time 2T−t, keeping the outer times the same. Ignore the middle answer. Multiply the difference between the two-read and three-read product means by σ to get m(t).')
para('Discarding the middle outcome maps the state there to (A + XAX)/2. Pulling the end readings into that frame gives m(t) = στ[B(t−2T) P(B(t))]. The signed return therefore gives m(t) = q(t). The negative argument is a change of coordinates in the calculation. The experiment only runs forward.')
head('One average replaces a frequency count')
para('If m(T) = 1, then D₁ = B(T) is entirely reversed. Its component in B(t) is C(t−T). Orthogonal projection gives the nonnegative difference')
eq('m(t) − C(t−T)² = τ[(P(B(t)) − C(t−T) D₁)²].',13)
para('Choose t uniformly on [0,2T]. Estimate the average of the first term using the two schedules above. For the squared return, multiply two independent scores with the same random delay |t−T|. The square of a single binary score is always one and gives no information.')
para('If the mean difference vanishes, continuity gives the equality throughout the interval, and analyticity gives it at every time. The decomposition on page 3 follows even without a minimum frequency count. Its Clifford identity and the return product on page 4 still hold. This argument alone does not locate D₁ at the end of the derivative basis.')
para('<b>A finite check.</b> Insert X at 3T/2. The difference in product means before multiplying by σ must equal C(5T/2) C(T/2) under the stated single-direction law. This identity also holds without a period assumption. Page 4’s two-sector device misses it by 0.5. Echo.md gives a proposed 2,048-preparation test with false rejection below 1% for independent, identically prepared trials.',11.4,6)
para('Exact equality is an ideal limit. Echo.md gives finite-error bounds for this interval, including imperfect return, and a seven-time matrix test that can reject a proposed product even when every pointwise magnitude test passes.',10.8,5,grey)
finish()

start(6,'5   The limits of an inference','One return can conceal two different ways of storing a signal')
para('Consider a receiver return C(t) = 0.9 + 0.1 cos t and a response that begins at second order in time. Set T = π. In one realization the entire apparatus participates in the same way. In another, a fifth of the dimensions carries a fully responsive route with return (1+cos t)/2 and the rest is idle. The two tracial returns agree exactly. Their capabilities differ.')
head('What the same local return permits')
rows=[('Construction','Influence q(T)','Largest equal biases c = g'),
      ('Homogeneous chain','0.36','0.89443'),
      ('One fifth active','0.20','1.00000')]
for i,row in enumerate(rows):
    fill(left,y-25,width,25,ink if not i else (paper if i==1 else '#F1F3F2'))
    for off,s in zip([10,185,317],row):
        txt(left+off,y-17,s,'Heavy' if i==0 else 'Sans',11.1,'#FFFFFF' if not i else ink)
    y-=25
y-=12
para('The maximum influence averaged across the whole state space is larger for the homogeneous chain. But concentrating the preparation on the responsive fifth makes two perfect biases possible. The optimal joint state then occupies a quarter of that fifth. The exact least order for this target is log₂ 20, or 4.322 bits. Joint.md derives the constrained optimization, including boundary cases.')
head('Which claims are ready to test?')
para('The calculations compare mechanisms inside finite quantum theory. They require specified instruments, a controlled preparation and repeatable timing. A real device may have unobserved states, extra spectral lines or a different response to a measurement. An experiment must bound those effects. No experiment or independent referee verdict is reported here.')
para('The companion package gives full derivations, synthetic tests and Lean checks of selected algebraic steps. It leaves open why a physical system would minimize its initial order, which degrees of freedom make the observations possible and which law governs the invisible part. These questions prevent a claim of universal physical closure.',11.9)
head('Related work and reproducibility')
refs=[('Coles, Kaniewski and Wehner. Equivalence of wave-particle duality to entropic uncertainty.','1403.4687'),
      ('Kaniewski, Tomamichel and Wehner. Entropic uncertainty from effective anti-commutators.','1402.5722'),
      ('Hosur, Qi, Roberts and Yoshida. Chaos in quantum channels.','1511.04021'),
      ('Bravyi. Lagrangian representation for fermionic linear optics.','quant-ph/0404180')]
for lab,key in refs:
    para(lab+' <link color="#006C6A" href="https://arxiv.org/abs/'+key+'">arXiv '+key+'</link>',10.0,3)
para('Local sources in R402 include Price.md, Route.md, Echo.md and Joint.md. Use the project guide and verify.py to reproduce the finite calculations.',10,3,grey)
finish()
c.save()
