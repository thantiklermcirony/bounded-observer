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
C=Canvas('The-Missing-Record.pdf',pagesize=A4,invariant=1)
C.setAuthor("Daniel John Murray")
C.setTitle("The missing record | Bounded Observer R571")
C.setSubject("Identifiability in a finite five-door quantum transfer model")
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
    label(pad+29,36,'BOUNDED OBSERVER     /     R571',10,'SB',sea)
    label(W-pad,36,section,10,'SB',muted,'right')
    box(pad,48,w,.6,rule)
    box(pad,786,w,.6,rule)
    label(pad,804,'Daniel John Murray    /    Research draft for independent review    /    2 January 2027',10,'S',muted)
    label(W-pad,804,f'{n}    /    5',10,'SB',sea,'right')
    label(pad,91,title,28,'MB')
    global pos
    pos=108
def para(txt,sz=12.0,lead=16,gap=10,face='M',c=ink):
    global pos
    assert all(fm.getFont(face).face.charToGlyph.get(ord(ch)) for ch in re.sub('<[^>]*>','',txt)),txt
    p=Paragraph(txt,ParagraphStyle('t',fontName=face,fontSize=sz,leading=lead,textColor=HexColor(c)))
    _,h=p.wrap(w,900)
    p.drawOn(C,pad,H-pos-h)
    pos+=h+gap
def sub(t):
    global pos
    label(pad,pos+15,t,15,'SB',sea)
    pos+=24
def math(t,sz=13):
    global pos
    box(pad,pos,w,33,light)
    box(pad,pos,2,33,sea)
    assert fm.stringWidth(t,'M',sz)<w-16,t
    label(W/2,pos+21,t,sz,'M',ink,'center')
    pos+=44
def finish():
    print(C.getPageNumber(),round(pos,2))
    assert pos<791
    C.showPage()

page(1,'The missing record','01    /    THE QUESTION')
para('When can an observer distinguish two laws that give the same return measurements?',17,21,12,'S',sea)
para('<b>Abstract.</b> In a finite quantum transfer model, reversing the orientation of five labelled spin tables leaves every open boundary return and every ordinary ring trace unchanged. This holds for any ordered sequence of layers. A calibrated count on one side can distinguish the orientations. Randomly relabelling the doors hides even that difference. We show how to recover the sign with return records tied to the same sample, and exhibit an exact failure of the shortest natural test.')
sub('Why keeping the sample matters')
para('An observer records a route through five reversible transformations, called doors. A second reading counts how many particles occupy site A halfway through two layers. Consider two ways to pair the readings.')
for j,words in enumerate([('New sample','Return on U','Count on V','Sign lost'),('Same sample','Return on U','Count on U','Sign recoverable')]):
    box(pad,pos,w,33,light if j else '#EFF2F4')
    for i,(off,txt) in enumerate(zip([10,116,241,362],words)):
        label(pad+off,pos+21,txt,11.5,'SB' if i in (0,3) else 'S',(sea if j else muted) if i in (0,3) else ink)
    pos+=37
pos+=4
para('U and V are independent tuples in the first row. Both rows assume an exchangeable law. The second uses a designed return statistic and a nonzero site response on a set of positive probability.',10.6,13,12,'S',muted)
sub('Three consequences')
para('<b>1. A minimum of four labels.</b> A transcript mentioning at most three doors leaves two that can be swapped unseen. This swap exchanges the two orientations. Four labels can suffice, although one four-step return can also fail exactly.')
para('<b>2. A finite remedy.</b> A signed combination of returns has a correlation of known sign for every full-support law. Its path budget depends on the color dimension. The proof gives no practical bound on how many samples will be needed.')
para('<b>3. A remaining ambiguity.</b> A second family keeps even the full spectrum and all one-particle dynamics fixed. A two-spin experiment distinguishes its members if the pulses have a common calibration.')
sub('The physical question')
para('A theory of an observer must account for the record connecting the two readings. Which operation preserves that link when the observer, the sample and the apparatus all obey the same dynamics?')
para('The results concern a finite mathematical model. Identifying layers with time and preparing the reference operations are additional hypotheses.',11,14,5,'S',muted)
finish()

page(2,'Two orientations, one return','02    /    THE MODEL')
para('For q ≥ 2 let five q by q unitary matrices U<sub>i</sub> act in paired colors V<sub>i</sub> = U<sub>i</sub> ⊗ conj(U<sub>i</sub>). Write N = q² and n = 4N. Each of two hands has two sites A, B, two spins and N colors. Choose five labelled unit vectors g<sub>i</sub> in four real dimensions with mutual inner products −1/4. Map a row (a,x,y,z) to G = aI + i(xX + yY + zZ) using the Pauli matrices. The alternative replaces every G by its adjoint.')
sub('One layer')
para('Use site blocks with upper right V<sub>i</sub>, lower left ±V<sub>i</sub>† and zeros on the diagonal. Call the plus block Y<sub>i</sub> and the minus block X<sub>i</sub>. For b &gt; 0 set B = I<sub>spin</sub> ⊗ ((5+b)I − ∑Y<sub>i</sub>) and C = ∑ G<sub>i</sub> ⊗ X<sub>i</sub>. The blocks of the one-particle transfer T in hand order are')
math('T₁₁ = B⁻¹,     T₁₂ = −B⁻¹C,     T₂₁ = T₁₂†,     T₂₂ = B + C†B⁻¹C .')
para('Triangular elimination gives T positive with determinant one. On fermionic Fock space take the exterior lift Γ(T) multiplied by det B. The open return is its product between full-lower boundary vectors. The ordinary ring is the trace over all occupations.')
sub('Equality for every ordered history')
para('The replacement sends C to −C† and T to ST⁻¹S, with S exchanging hands. For an ordered product M the alternative therefore gives S(M†)⁻¹S. Complementary minors send the determinant of the lower diagonal block to its conjugate. The ring factor det(I + M) also goes to its conjugate. Both are real since complex conjugation followed by spin iY and exchange of the color factors commutes with each layer and the hand projections. The common scalar factors agree.')
sub('A signed count inside the same particle sector')
para('For two equal layers let E embed the lower hand. At midpoint the occupied space is the range of TE with orthogonal projector Q. Under reversal Q becomes I − SQS. Indeed TE is orthogonal to the inverse transfer applied to the upper hand. With P projecting onto A, the count at A has mean Tr(PQ). Thus for σ = ±1,')
math('Y = (count at A − 2N) / (2N),        E[Y | U, σ] = σ m(U),        m = Tr(PQ) / (2N) − 1 .',12.4)
para('The count uses both hands and both spins, with all colors included. Exactly n particles remain in the system. At q = 2 the first example on page 4 has a mean count of about 7.993923 in the reference convention. Its reflected counterpart gives about 8.006077. The signed difference is small even though the equality of unmarked data is exact.')
para('Here Q in m uses the reference orientation. The reader keeps the same meaning of occupied and empty in both descriptions. If the apparatus also undergoes the particle-hole change, it records identical outcomes.',11,14,5,'S',muted)
finish()

page(3,'A finite test of the sign','03    /    THE DERIVATION')
para('Any even permutation of the doors acts on the simplex by a proper four-dimensional rotation. In quaternion coordinates it is a pair of spin frame changes. An odd permutation composes this with adjunction and reverses m. Thus for an exchangeable law a site count alone has the same distribution in both models. The argument also applies along any classical transcript that leaves two door labels unused.')
sub('Measuring the routes')
para('For an alternating closed word w, let χ<sub>w</sub> be the squared modulus of its fundamental trace divided by q². It is the return probability when the route acts on one leg of a maximally entangled pair. Assume conditionally independent trials on a frozen tuple. We seek a bounded statistic X whose conditional mean is a positive factor times m.')
sub('A polynomial numerator')
para('Remove the paired identity line where C vanishes. Write d = 4(N − 1) for the remaining hand size. Let E₁ and E₂ embed the two hands. Use P for the site-A projection on one hand. In block-row notation define')
math('L = [ B, C  /  −C†, B ],       K = E₁† L⁻¹ E₂,       W = (I + K†K)⁻¹ .')
para('The occupied space is the graph with upper K and lower I. The removed line contributes zero excess. Consequently 2Nm = Tr W(K†PK − PK†K). Form the double block D(s) with diagonal blocks L and L†, upper right E₂ exp(−sP) E₂† and lower left −E₁ exp(sP) E₁†. Schur elimination gives')
math('det D(s) = |det L|² det(I + K† exp(sP) K exp(−sP)) .')
para('Its logarithmic derivative at zero is 2Nm. Exchanging the two block rows makes D Hermitian. In real paired-color coordinates, exchange the block rows of I + zD and multiply on the right by spin iY. The result is skew-symmetric. The Pfaffian identity makes det(I + zD) a polynomial square. The root normalized at z = 0 has positive leading coefficient r(s), since the Schur determinant stays positive for real z ≥ 0. Hence r′(0) = N m r(0).')
para('The root coefficient of degree 2d follows from the trace expansion of half the log determinant. Each product of traces expands into closed paths, each color trace equal to Nχ<sub>w</sub> − 1. One differentiated step is door-free. Even parity bounds total length by 2d − 2. Expand r(0)m in monomials of χ. Draw one in proportion to its absolute coefficient. Multiply its sign by the path bits. Writing Z for the sum of absolute coefficients,')
math('E[XY | σ] = σ E[r(0)m²] / Z .')
finish()

page(4,'The limits of the test','04    /    COUNTEREXAMPLES')
sub('Four labels can suffice')
para('Let A be the signed mean of χ over the first four letters of all 120 permutations of the five labels, weighted by permutation parity. With a₀ the determinant of the first four reference spin rows and h = 5+b, a uniform expansion gives')
math('m = −480 a₀ A / h⁶ + O(h⁻⁸) .')
para('The quartic spin trace difference is four times the oriented volume. Lower orders cancel. Thus for a fixed full-support tuple law independent of b, the correlation is nonzero outside isolated b values by analyticity. The following two examples use q = 2, b = 3/4 and a₀ = −5√5/16. Exact integer reconstruction certifies both signs.')
for j,values in enumerate([('Tuple','Signed mean A','Site excess m','Sign of mA'),('First','−608 / 10935','−0.000759592812','Positive'),('Second','208 / 98415','−0.000012679119','Negative')]):
    box(pad,pos,w,24,[ink,light,'#EFF2F4'][j])
    for i,(x,v) in enumerate(zip([9,89,231,395],values)):
        label(pad+x,pos+16,v,11,'SB' if not j or i==3 else 'S','#FFFFFF' if j==0 else (sea if j==1 else red) if i==3 else ink)
    pos+=25
pos+=7
para('Uniform relabelling preserves each product. Add a small Haar component to each law, then mix to make the mean product exactly zero. By exchangeability every single four-step return then has zero correlation with the count. The longer statistic on page 3 still succeeds. The two m values are rounded. The supplied notes specify all matrices and bounds.')
sub('What even a complete spectrum misses')
para('On the paired identity line, apply phase exp(iφ) whenever both upper spins occupy the same site. Conjugating the dynamics by this local phase leaves all spectra, all open returns and one-particle dynamics unchanged. Launch two upper spins at A. At equal free probabilities of A and B, half the pair probability lies on the same site. Only those amplitudes acquire the relative phase. The probability of passing a projection onto the free output is cos²(φ/2), zero at φ = π. This tests a fixed coherent comparison.')
para('The supplementary local test recovers the same phase by rotating whole groups of modes at site A. It uses no color address. Its signal is finite, and averaging over repeated preparations pays for fluctuations in the other modes.')
para('<b>What remains open.</b> The experiment requires a prepared sample, a clock and calibrated operations. A physical theory would need to explain how an observer inside the model obtains them and which operations have the same meaning across candidate laws.')
box(pad,pos,w,.6,rule)
pos+=7
para('Reproduction package    /    Local and Handed give the sign proofs. Dressing gives the phase test. Mark.lean checks selected algebra only. These results have not been tested on a physical system.',10.4,13,5,'S',muted)
para('Mathematical context    /    M. R. Zirnbauer, Particle-Hole Symmetries in Condensed Matter (arXiv 2004.07107). D. E. Knuth, Overlapping Pfaffians (arXiv math/9503234).',10.4,13,0,'S',muted)
finish()
page(5,'When both averages vanish','05    /    A SECOND TEST')
para('A second launch site removes the need to know the elapsed time. The cost is a way to match two preparations. This is the same statistical requirement as the route experiment on page 1.',15,19,12,'S',sea)
sub('Two launches')
para('On the paired identity line the lower hand starts full and the upper empty. Launch spin one into the upper hand at A or B. Put spin two at A into an equal superposition of the hands. Read the complex coherence between those hands at A. Varying the launch and superposition signs cancels all contributions from the remaining colors. The full pulse sequence and subtraction are in Dressing, sections 3 and 4.')
para('Let a and b be the two complex contrasts, one per launch site. Write z = exp(iφ). The site propagators for the upper first spin and the upper and lower second spin may be any three two-site unitaries U, V and W. Let η denote a common phase offset. Then')
math('a = F (z⁻¹ − 1),       b = F (z − 1),       F = η |U₁₂|² V₁₁ conj(W₁₁) .')
para('Starting together, the initial pair phase survives only if spin one leaves A. Starting apart, the final phase occurs only if it arrives at A. Unitarity makes those two probabilities equal. The factors that remain are the common propagation and readout of spin two.')
sub('What can be inferred')
para('The identity b = −za eliminates the unknown F. If the settings see the same distribution of drift and the mean of a is nonzero, z is minus the ratio of the means. Randomly reversing the common readout sign can make both means vanish.')
para('Instead, make two independent readings conditional on the same drift, with one launch of each type. Let X and Y be the respective single-trial scores, with conditional means a and b. Then')
math('−E[Y conj(X)] = z E[|a|²] .')
para('Whenever this moment is nonzero, its direction recovers the phase. Independent sign reversals on the two readings erase the moment. A zero result cannot distinguish absence of the interaction from loss of a usable reference.')
para('The numerical check used 90 half-filled evolutions and 136 additional block propagators. It tests identities of conditional means. It supplies no measured apparatus error, physical clock or mechanism for keeping two samples synchronized.',11,14,5,'S',muted)
finish()
C.save()
