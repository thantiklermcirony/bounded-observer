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
C=Canvas('Five-Ticks.pdf',pagesize=A4,invariant=1)
C.setAuthor("Daniel John Murray")
C.setTitle("Five ticks | Bounded Observer R574")
C.setSubject("When return times exclude passive reversible dynamics")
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
    label(pad+29,36,'BOUNDED OBSERVER     /     R574',10,'SB',sea)
    label(W-pad,36,section,10,'SB',muted,'right')
    box(pad,48,w,.6,rule)
    box(pad,786,w,.6,rule)
    label(pad,804,'Daniel John Murray    /    Research draft for independent review    /    2 January 2027',10,'S',muted)
    label(W-pad,804,f'{n}    /    5',10,'SB',sea,'right')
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
page(1,"Five ticks","01    /    THE EXPERIMENT")
para("<b>When can a sequence of clicks rule out a hidden reversible process?</b>",15,20,12,"S",sea)
para("A detector asks the same question after each turn of two qubits. Have both returned to zero? There is a setting at which a reversible three-state walk can reproduce the probabilities of all sixteen four-tick records. Give the detector one more tick and no finite reversible walk of the specified kind can reproduce the distribution.")
sub("One extra tick changes the answer")
para("Take a retained coherence of z = 1/32. Compare the monitor with the closest reversible construction below. Bars give the probability of seeing no return up to the indicated tick.",12,16)
def survive(z):
    u,v,c=.5,.25,-z/2
    for i in range(5):
        yield u+v
        u,v,c=v/2,u/2+v/4-c/2,z*(v-c)/2
q=list(survive(1/32))
for i in [3,4]:
    for j,kind in enumerate(['Monitor','Reversible walk']):
        val=q[i]+(121/49152 if i==4 and j else 0)
        label(pad,pos+13,str(i+1)+' ticks' if not j else '',11,'SB')
        label(pad+61,pos+13,kind,11)
        box(pad+150,pos+2,val*1460,13,red if j else sea)
        label(pad+163+val*1460,pos+13,f'{100*val:.4f}%',11,'SB')
        pos+=21
    pos+=9
para("The optimal discrepancy is 121/49152 in total variation, about 0.246 percentage points. These are exact model predictions. Five ticks specify the duration of a trial. Resolving a small difference can require many independent trials.",11.8,16.4,13)
sub("What the detector sees")
para("Start in the state 00. Rotate both qubits about x by a quarter turn. Test for 00 without resolving the other possibilities. On a miss, preserve a fraction z of the coherence between the symmetric single excitation and the state 11. Repeat. A click restarts the process. At z = 0 the two missed alternatives are fully distinguished and the extra result is discarded.")
sub("What the comparison allows")
para("A passive detector reads membership in a fixed set of states of a finite, time-homogeneous Markov chain with detailed balance. Begin at a single port or in the stationary distribution conditioned on the port set. Permit any number of hidden states. The five-tick test leaves the equilibrium port probability uncalibrated.")
para("<b>Scope.</b> An irreversible machine can pass this test. The separate cost of copying the entire record is a question about memory. No hardware results enter either calculation.",11.6,15.5,8,"S",muted)
finish()

page(2,"Two tests from one clock","02    /    SEPARATION")
para("Let T be the first positive return time and put S(n) = Pr(T > n + 1). In the reversible comparison, restrict the transition matrix to the states outside the port. This matrix K is self-adjoint in the stationary inner product. Detailed balance identifies the outward flow with the inward flow at every outside state.")
math("S(n) = (1, (I − K) Kⁿ 1) / π(port) = Σ w(j) θ(j)ⁿ")
para("Each spectral weight is the squared projection length of the constant vector times (1 − θ) / π(port). The eigenvalues lie between −1 and 1. Thus even with negative eigenvalues, the average of every polynomial square is nonnegative. Take the squares of 3θ − 2 and 4θ² − θ − 1.")
math("W3 = 4 S(0) − 12 S(1) + 9 S(2)")
math("W5 = S(0) + 2 S(1) − 7 S(2) − 8 S(3) + 16 S(4)")
sub("The monitor violates at least one test")
para("Use coordinates u and v for the unnormalized missed populations and c for their real off-diagonal term times √2 after rephasing. Start after one miss at (1/2, 1/4, −z/2). At step n, S(n) = u + v. One more rotation, projection and dephasing gives")
math("(u’, v’, c’) = (v/2, u/2 + v/4 − c/2, z(v − c)/2)")
para("Iterating yields W3 = 27/64 − 15z/8 − 9z²/8 and W5 = z(−1 + 5z/4 + z² − z³/2). For 0 < z ≤ 1/4 the latter is at most −5z/8. From 1/4 to 1 the former is at most −15z/32. Normalize each by its range to get")
math("min(W3 / 12, W5 / 16) ≤ −5z / 128")
para("At full coherence W3 = −165/64. At zero coherence both tests pass. The determinant of the three-by-three matrix of S(i + j) for i, j from zero to two is −z(1 + z)³/512. Its sign supplies a further check of the obstruction.")
para("<b>Formal scope.</b> Returns.lean checks the square inequalities for finite positive moment data and the monitor algebra from the recurrence. The spectral reduction and instrument derivation are written arguments.",11.8,16,8,"S",muted)
finish()

page(3,"Why four ticks can fall short","03    /    SHARPNESS")
para("Suppose 0 < z ≤ (19 − √321)/20, approximately 0.05418. Fit a two-mode recurrence to the first four survival probabilities. Its coefficients a and b are fixed by S(n + 2) = a S(n + 1) + b S(n) for n = 0, 1.")
math("a = (1 − 19z + 10z²) / [4(1 − 5z)]       b = (2 + 7z − 7z²) / [8(1 − 5z)]",12)
sub("A lower bound that can be attained")
para("Let L send each power of t to its survival moment. Apply it to the square of p(t) = t² − at − b. For any reversible candidate this is nonnegative. For the monitor the first two recurrence equations cancel all but the residual at the next moment.")
math("L(p²) = S(4) − a S(3) − b S(2) = −z(1 + z)² / [16(1 − 5z)]")
para("The corresponding scores on the six first-return bins have range one. The expectation difference therefore lower-bounds total variation. Conversely a two-mode killed chain with one extra state at the port matches the first four moments and realizes zero residual. The positivity and normalization checks appear in Sharp.md.")
para("Clicks reset both processes. Through five ticks only the two words beginning with four misses can differ. Their probability shifts have opposite signs and exactly the magnitude of the residual. This proves the same optimum for first-return bins and complete binary words, even if mixtures of the comparison class are admitted.")
sub("What advance knowledge changes")
para("A separate calibration of the stationary port probability at one third imposes an additional constraint. In that case the worst-case horizon is four ticks. The calibration supplies information outside the trial. At strong coherence the simpler three-tick test already succeeds.")
sub("Why playing the record backwards misses the effect")
para("Start instead in the maximally mixed triplet state. The rotation matrix is symmetric under transposition and the resolved measurement operators are real diagonal. Each resolved word has probability proportional to a squared matrix norm preserved by transposition. Summing over discarded outcomes preserves reversal symmetry. The visible record can be reversible even when a passive hidden reversible explanation fails.")
finish()

page(4,"What if the machine has memory?","04    /    CLASSICAL COPIES")
para("Now allow irreversible classical transitions. Count internal states in a time-homogeneous machine whose transition also emits a click or a miss. There is a sharp distinction between copying five ticks and copying an instrument that can run indefinitely.")
sub("At full coherence, exactly four states copy five ticks")
para("Include tick zero. The six survival probabilities are 1, 3/4, 11/16, 19/64, 27/256 and 99/1024. Any model with at most three states, padded if needed, must have a three-by-three nonnegative miss matrix A. The survival values fix its characteristic polynomial by three independent recurrence equations.")
math("p(X) = X³ − (5/12) X² + (5/24) X − 1/6")
para("This forces the trace of A² to equal −35/144. Every entry of A² must be nonnegative. Four states suffice. On a miss send states 0, 1, 2, 3 to 1, 2, 3, 1 with probabilities 3/4, 11/12, 19/44, 27/76 respectively. Start in state zero and reset there on a click. The fifth miss reuses the second conditional probability. This matches all 32 words. Through four ticks a smaller three-state machine still works.")
sub("An indefinitely repeated instrument")
row(['Retained coherence','Lower limit','Copy with','Conclusion'],True)
for t in [('0','2','2','Exact'),('Positive through 1/2','4','4','Exact'),('0.999','13','14','Bounded'),('0.99999','177','201','Bounded'),('0.999999','211','214','Bounded'),('1','Unbounded','No finite copy','Ideal limit')]:
    row(t)
pos+=13
para("At z = 1 three modes are visible with modulus one half. The two complex modes have phase cosine −3/4. Their phases cannot be roots of unity, in conflict with the peripheral spectrum of a finite nonnegative matrix on reachable states. The complete proof and the separate bounds below perfect coherence appear in Memory.md.",12,16.5)
para("Through N ticks at perfect coherence the minimum lies between max(1, N − 2) and N. A finite counter can keep the age since a click. A fixed short record cannot establish unbounded memory.",11.9,16,8,"S",muted)
finish()

page(5,"From prediction to measurement","05    /    REPRODUCTION")
para("The four OpenQASM circuits preserve a separate flag for each tick. No later step reads an earlier flag. A fresh environment qubit can record partial information about the missed state. Read the five flags at the end and keep every shot, including runs with no return.")
sub("A test specified before collecting any data")
para("Record the first click per trial. Average the corresponding entries in each row. The comparison requires both expectations to be nonnegative.",12,16.6)
for j,items in enumerate([['First click','1','2','3','4','5','None'],['W3','0','4','−8','1','1','1'],['W5','0','1','3','−4','−12','4']]):
    if j==0:box(pad,pos,w,23,ink)
    else:box(pad,pos+23,w,.6,rule)
    for col,txt in enumerate(items):
        label(pad+[10,138,200,262,324,386,448][col],pos+16,txt,11,'SB','#FFFFFF' if not j else ink)
    pos+=24
pos+=12
para("For n independent shots at each fixed setting, add L √(log(800)/(2n)) to each sample mean, with L = 12 or 16. These eight one-sided bounds have joint coverage of at least 99%. A negative upper bound conflicts with the comparison class under the measurement assumptions. A failed zero-coherence control calls the implementation into question. Include independent error budgets before interpreting a device result.")
para("<b>Tested in simulation.</b> Independent ideal statevectors agreed with the separate recurrence for all 32 words and six first-click bins at each of four settings to within 10⁻¹². No physical trial has been run.",12,16,10,"S",sea)
sub("How this connects to the geometry study")
para("A return clock also probes a reversible walk. With calibrated gains, visit indicators recovered the predicted pinned scale covariance on two synthetic irregular meshes. After 400,000 excursions per mesh the relative errors were 0.426% and 0.342%. Both calculations used the same assumed geometry. They test internal consistency. They do not identify the geometry of nature.",12,16.6)
sub("Sources and checks")
para("Monitor.md and Sharp.md contain the derivations, including the five-tick result with no initial trigger in stationarity. Memory.md gives the realization certificates. Mesh.md and Run.md specify the simulations and the proposed experiment. Returns.lean contains 22 supporting declarations. See the study guide for file hashes and replay instructions.",11.3,15,7,"S",muted)
para("Related work on classical and quantum realizations includes Fanizza, Lumbreras and Winter, arXiv 2209.11225, section 2.3. For a different first-detection experiment see arXiv 2402.15843. The memory argument uses established positive-realization methods.",11.3,15,5,"S",muted)
finish()
C.save()
