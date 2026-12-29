"""Build the R403 short paper. Python 3.12, ReportLab, Cambria and Calibri."""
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
c=Canvas('Unread.pdf',pagesize=A4,invariant=1)
c.setCreator('Bounded Observer research programme')
c.setAuthor('Daniel John Murray')
c.setTitle('What an unread clock can remember')
c.setSubject('Bounded Observer R403. Partial measurements, classical state counts and a reconstruction from stopping times.')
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
    txt(left,H-36,'BOUNDED OBSERVER    /    RESEARCH PAPER                                          R403', 'Heavy',10,teal)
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

start(1,'What an unread clock can remember','Two binary readings, a fixed four-tick cycle and a test of finite classical memory')
para('Read both clocks every time and sixteen classical states suffice. Sometimes leave one clock unread and the same apparatus can produce records that no fixed finite classical state count can reproduce exactly.',15.1)
para('We prove this for a two-qubit model with one fixed free step. A change in which questions the observer asks produces a rotation that never exactly repeats. The device can signal the end of the experiment through its own answers. A separate result works backwards from the terminal probabilities to a rotating two-level algebra, even when the measurement apparatus has unknown internal operations.')
head('One cycle, two ways to read it')
fill(left,y-136,width,136,'#F0F6F5')
for k in range(5):
    x=left+142+78*k
    txt(x,y-19,'tick '+str(k),'Heavy',10.4,grey,'mid')
    line(x,y-28,x,y-117,'#C7D9D7',.7)
for j,(a,values) in enumerate([('Both signs',[0,2,4]),('First sign only',[0,2,4]),('First sign only',[0,1,4])]):
    yy=y-43-j*34
    txt(left+13,yy-4,a,'Heavy',11.9,ink)
    line(left+142,yy,left+454,yy,'#789792',1.15)
    for k in values:
        dot(left+142+78*k,yy,9,teal if j==0 else rust)
        txt(left+142+78*k,yy-3,'AB' if j==0 else 'A','Heavy',8.7,'#FFFFFF','mid')
y-=144
note('Dots mark the questions read. For the last two rows, compare the first and last A signs. The middle result can be discarded. A full reading launches the device before the first cycle.')
head('What is being counted')
para('A classical rival can use stochastic transitions, fresh randomness and invasive readings. Every internal state that can change a future response counts. The scorekeeper can store the record but cannot send it back. A continuously variable classical state can reproduce the probabilities. The distinction concerns finite classical memory.')
para('The written derivation assumes a finite quantum model and specific measurements for the forward prediction. The tests are calculations on constructed systems. No experimental data enter this paper. The mathematical question is which parts of the motion an observer can infer from the records that observer can physically produce.',12.1)
finish()

start(2,'What a complete record determines','The four-state outcome and the sixteen-state clock')
para('Let X and Z be the Pauli matrices. Subscripts label two qubits. Use the two questions A = Z₁ and B = Z₂. We take the time unit so the generators below are dimensionless and set the duration of a tick to π/4.')
eq('H = (X₁ + Z₁ X₂) / √2                    U = (I − iH) / √2')
para('The two terms anticommute, so H² = I. Free motion for time t is I cos t − iH sin t. Four ticks give −I, which leaves every state unchanged. A complete projective read prepares the basis vector for the reported signs. Squaring the three possible amplitudes gives the whole transition table.')
table([['Change after n ticks','Probability','At n = 1','At n = 2'],
       ['Neither sign','cos²(nπ/4)','1/2','0'],
       ['A alone','sin²(nπ/4) / 2','1/4','1/2'],
       ['B alone','sin²(nπ/4) / 2','1/4','1/2'],
       ['Both signs','0','0','0']],[10,182,324,409])
para('A simulator can keep the last answer pair and a counter modulo four. At each read it samples the table and resets the counter. This also works when the next gap depends on previous outcomes.')
head('Why sixteen states are necessary here')
para('Assume all four initial pairs are available and the simulator has one fixed stochastic step and a fixed read operation. The answer pairs form a square. Each of its eight directed neighbor transitions has a nonzero Fourier component with period four. A finite chain must supply that component from a recurrent class of at least four states. At a unit-modulus eigenvalue, all possible successors of a maximal entry advance its phase by the same angle.')
para('A recurrent class reachable from one starting answer must sometimes emit that answer because every fourth tick returns it with certainty. It can never emit the opposite answer. Thus a class can serve at most two starting answers, which must be neighbors. A shared class can supply only their two directed transitions. A private class supplies at most two as well. Four classes are necessary.')
note('Ticks.md gives the full proof for an arbitrary period q. Grid.md proves a finite noisy extension. The step model assumes that the readout cannot consult the elapsed count.')
finish()

start(3,'The record left by a partial reading','The middle answer can be forgotten while its effect remains')
para('After the initial joint read, leave B alone. Make the two kinds of attempts shown on page 1. An attempt succeeds when the final A value differs from the initial one. On a failure repeat the same attempt. No failed attempt is discarded from the resource count.')
para('In the observable algebra of this model, the remaining predictions can be represented by a direction w in a real plane. Initially it points along the first axis up to the recorded sign of B. A failed attempt leaves it fixed. A successful attempt replaces w by w − 2u(u · w). The axis u and the success probability follow by compressing the projectors onto the two measured outcomes of A.')
table([['Instruction','Intermediate read','Axis u','Flip probability'],
       ['F','tick two','(1, 0)','1/2'],
       ['G','tick one','(1, √2) / √3','3/8']],[10,120,260,384])
para('Apply F to success, then G to success. A returns to its initial sign. The product of the two reflections is a rotation by θ, with cos θ = −1/3. After n completed rounds the expected product of the original and final B readings is cₙ = cos(nθ).')
fill(left,y-153,width,153)
theta=__import__('math').acos(-1/3)
cx,cy=left+79,y-77
c.setStrokeColor(HexColor('#9DBFBA'));c.setLineWidth(1);c.circle(cx,cy,55)
for n in range(4):
    xx=cx+55*cos(n*theta);yy=cy+55*sin(n*theta)
    line(cx,cy,xx,yy,teal if n<3 else rust,1.1);dot(xx,yy,3.3,teal if n<3 else rust)
    txt(cx+66*cos(n*theta),cy+65*sin(n*theta)-3,str(n),'Heavy',10,ink,'mid')
tx=left+186
txt(tx,y-18,'Predicted mean sign product','Heavy',11,ink)
line(tx,y-78,right-15,y-78,grey,.65)
for j,label in [(1,'+1'),(0,'0'),(-1,'−1')]:
    txt(tx-6,y-81+44*j,label,'Sans',9,grey,'right')
for n in range(15):
    xx=tx+7+19.8*n;yy=y-78+44*cos(n*theta)
    line(xx,y-78,xx,yy,teal if yy>y-78 else rust,2)
    dot(xx,yy,2.5,teal if yy>y-78 else rust)
    if n%2==0:txt(xx,y-136,str(n),'Sans',9.7,grey,'mid')
txt(right-14,y-148,'Completed rounds','Sans',9,grey,'right')
y-=162
eq('c₀ = 1                 c₁ = −1/3                 cₙ₊₂ = −(2/3)cₙ₊₁ − cₙ')
para('The direction never repeats exactly. The numbers 3 to the power n times cₙ are integers, and each after the first is −1 modulo three. This follows by applying the cosine recurrence. Thus cₙ cannot return to one at a positive n. A failed attempt restores the direction, so no exponentially rare selection of successful paths is needed.',12.2)
note('The real plane is a representation of the record probabilities. It supplies no spatial axes. Partial.md and Spin.md derive the update and the rotation.')
finish()
start(4,'A trial that stops on its own','One fixed rule, including failures and timeouts')
para('Try F up to 16 times. If all fail, read B and stop. After a success, try G up to 48 times. If G succeeds, count one completed round and begin again with F. Otherwise finish with score zero. No independent coin tells the device when to stop.')
para('When the device stops on F after n completed rounds, multiply the initial and final B answers by cₙ and by the weight below. With L = 20,000 and M = 262,144, the weight is the number of ways to write n = j + l with 0 ≤ j &lt; L and 0 ≤ l &lt; M, divided by L. It rises to one, stays there and falls to zero. End the run with zero once n exceeds L + M − 2.')
head('How the classical bound works')
para('At each round boundary a device with k states has a matrix P of probabilities to continue into each next state. Let b be the signed mean contribution of a stop in the present round. The absolute value of each entry of b is bounded by the corresponding missing row mass of P. This allows the rival to choose when to stop.')
para('Each continued round contributes one power of P. Write Q = exp(−iθ)P. Summing the first M powers of Q applied to b gives a vector of modulus at most one in every component, since the available stopping probabilities telescope. Average its first L translates by Q to get V. Its real part gives the expected weighted score. Cancelling the interior terms gives a maximum error of 2/L between V and QV.')
para('The k entries of V are points in a plane. Successive rotations of the direction of a longest point need nearly the same projection. Among k + 1 directions two must use the same point. Their angular separation limits the length of that point. Stop.md gives the inequality and the exact angular gap of 2/243 for k = 16.')
para('In the ideal model each visit stops normally with probability 2 to the power −16. It advances with the chance of at least one success in each capped instruction. The score follows by summing the weights times the probability of a normal stop at n times the square of cₙ.',12)
table([['Predicted mean score','Bound or calculation'],
       ['Any qualifying classical device with at most 16 states','At most 0.1944'],
       ['Ideal two-qubit device, including timeouts','0.423015']],[10,350])
para('A threshold of 0.30 over 900 independent trials gives a one-sided error below 0.7% in either specified regime. The mean number of visits to F is about 64,651 per ideal trial. The worst case takes 72,228,608 ticks. This is a theoretical design with demanding coherence and control requirements.',12.1)
finish()

start(5,'Reading the inference backwards','What follows when the measurement hardware is unknown?')
para('Consider the records of a device with arbitrary quantum operations inside each round. Keep the total trial count and count ordinary stops by round. Let rₙ be the chance of stopping after n completed rounds and sₙ the difference between the probabilities of positive and negative terminal products. These probabilities include the cost of reaching that round.')
eq('rₙ = η aⁿ                   sₙ = η aⁿ cos(nθ)                   0 < a < 1')
para('Suppose these laws hold exactly, with a nonrepeating phase as on page 3. Assume finite quantum memory, one fixed round operation and no access to the external record. Then a normalized form of the continuation dynamics contains a rotating two-level algebra. This implication needs no assumed measurement axes or internal Hamiltonian.')
head('Why a rotation is forced')
para('Remove states from which no terminal event can ever occur. Divide the continuation map by the observed factor a. The ordinary stop sequence bounds its powers on reachable states. Taking the long-time Fourier average at the observed phase now gives a nonzero operator that acquires precisely this phase each round.')
para('Normalize the surviving map by a positive invariant weight and restrict to the support of an invariant state. A unit-modulus eigenoperator on this support preserves multiplication under evolution. Its high powers must vanish since otherwise a finite-dimensional map would have infinitely many eigenvalues. The part that carries vectors from outside its range into that range gives a pair of orthogonal projections and a connecting operator. Together they form the rotating two-level algebra. Mode.md gives the proof, including singular weights.')
head('What the same record fails to determine')
para('Insert a positive filter on the continuing states and undo it in the terminal measurement. With an allowed failure outcome the two terminal sequences can remain unchanged. The probabilities of reaching another round can differ.')
table([['Constructed example','Ordinary terminal sequences','Complete first round'],
       ['Unfiltered','Same','50.00%'],
       ['Filtered','Same','64.67%']],[10,173,382])
note('These examples use a = 1/2 and η = 1/8. The extra observation to keep is the number of visits to each round, including trials that end in failure.')
finish()

start(6,'What the observer can conclude','A guide to testing the claim and its limits')
para('Observation has two roles in this example. It reports an answer. It also changes which information the apparatus can carry into the next question. Changing what is read changes the memory required to explain the resulting record.',14.4)
head('Three claims with different evidence')
para('<b>Finite comparison.</b> The score on page 4 compares two explicit classes. The classical bound allows stochastic resets, but the round operation must stay the same. Hidden access to a round number changes the comparison. A continuous classical direction can reproduce the model. The cost of the recorder, protected memory and timekeeping must be included in a physical implementation.')
para('<b>Exact reconstruction.</b> Page 5 concerns an ideal sequence of probabilities. With an independently established dimension bound d, the first d² + 2 exact values of each sequence suffice by a linear recurrence. Finite error is different. A small depolarization contracts the rotation yet changes any fixed finite list of probabilities by arbitrarily little.')
para('<b>Wider programme.</b> In the frequency-minimal network a paired clock can be derived from exact joint records under a specified measurement update. If that update secretly resets a hidden switch, the complete record can persist with zero influence between the two signs. Inverse.md gives the construction. Generalizing these distinctions to the dynamics of an entire physical universe remains open.')
head('Reproduction and context')
para('The R403 reading guide links the working proofs, source code, synthetic calculations and selected Lean statements. The numerical checks include the four-tick propagation, the reflection branches, the two independent expressions for the stopped score and the filtering counterexample. No physical trials or independent referee reports are claimed.',11.8)
refs=[('Ambainis and Freivalds. Quantum finite automata and state costs.','quant-ph/9802062'),
      ('Bonderson, Freedman and Nayak. Measurement-only transformations.','0808.1933'),
      ('Novotny, Alber and Jex. Asymptotic properties of quantum Markov chains.','1208.0764'),
      ('Rahaman. Multiplicative properties of quantum channels.','1701.06205'),
      ('Cilluffo and colleagues. Biasing discrete quantum trajectories.','2007.15659')]
for lab,key in refs:
    para(lab+' <link color="#006C6A" href="https://arxiv.org/abs/'+key+'">arXiv '+key+'</link>',10.4,4)
finish()
c.save()
