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
C=Canvas('A-Room-for-a-Record.pdf',pagesize=A4,invariant=1)
C.setAuthor("Daniel John Murray")
C.setTitle("A room for a record | Bounded Observer R600")
C.setSubject("Conditional limits on storing a quantum record in an expanding material")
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
    label(pad+29,36,'BOUNDED OBSERVER     /     R600',10,'SB',sea)
    label(W-pad,36,section,10,'SB',muted,'right')
    box(pad,48,w,.6,rule)
    box(pad,786,w,.6,rule)
    label(pad,804,'Daniel John Murray    /    Research draft for independent review    /    2 January 2027',10,'S',muted)
    label(W-pad,804,f'{n}    /    5',10,'SB',sea,'right')
    label(pad,91,title,28,'MB')
    global pos
    pos=111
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
    assert pos < 782
    C.showPage()


def path(points,cl=sea,width=1.2):
    C.setStrokeColor(HexColor(cl));C.setLineWidth(width)
    z=C.beginPath()
    for i,(x,y) in enumerate(points):
        (z.lineTo if i else z.moveTo)(x,H-y)
    C.drawPath(z)
def circle(x,y,r,cl):
    f(cl);C.circle(x,H-y,r,fill=1,stroke=0)
def caption(t):
    para(t,10.7,13.3,12,'S',muted)
def kicker(t):
    para(t,15,19,13,'SB',sea)
def dimpanel():
    global pos
    y=pos
    box(pad,y,w,143,light)
    for j,(s,r) in enumerate([('One direction','linear growth'),('Two directions','logarithmic growth'),('Three directions','bounded')]):
        u=pad+(j+.5)*w/3
        label(u,y+20,s,12,'SB',ink,'center')
        a=7 if j==0 else 5 if j==1 else 4
        b=1 if j==0 else a
        d=1 if j<2 else a
        for n in range(d):
            for k in range(b):
                pts=[]
                for i in range(a):
                    x=u+(i-(a-1)/2)*15+(k-(b-1)/2)*10
                    v=y+68+(k-(b-1)/2)*6-(n-(d-1)/2)*15
                    if k:path([(x-10,v-6),(x,v)],rule,.8)
                    if n:path([(x,v+15),(x,v)],rule,.8)
                    pts.append((x,v))
                path(pts,sea,.85)
                for a1,b1 in pts:circle(a1,b1,2.1,sea)
        label(u,y+130,r,11.8,'SB',sea,'center')
    pos+=150
page(1,"A room for a record","01    /    QUESTION")
kicker("How the shape of a growing room affects a stored quantum phase")
para("Daniel John Murray   ·   Bounded Observer programme   ·   Local research edition",11.6,14,17,'S',muted)
para("<b>Question.</b> When a material device records the universe around it, its own pressure changes the same universe. Can a quantum record survive the information carried away by that disturbance?")
para("<b>Result.</b> In a specified model the answer depends on how the room grows. With the cross section fixed, the longest waves eventually reveal the recorded sum to the environment. With all three growing together, we construct one recovery whose loss of coherence falls inversely with the number of cells. An independent interaction with the uniform mode sets a lower bound of the same order.")
dimpanel()
caption("Figure 1. Long-wave contribution to the spatially averaged action variance at fixed resolution, shown by number of growing directions. The middle case concerns field variance. Its optimal record recovery remains open.")
sub("What the observer must preserve")
para("A device might identify which gas was present while losing the ability to interfere with a reference. We require the stronger task. An unavailable reference is initially entangled with 31 alternatives. After the write and recovery, success means passing a projection onto the ideal phase-shifted joint state.")
para("<b>Scope.</b> We assume Einstein evolution, a material clock, a finite interaction band and a specified quantum state of the linearized fields. The derivation is conditional. It gives no empirical measurement or selection of the dimension of our universe.",11.8,16.1)
para("<b>One important caution.</b> The one-direction limit also makes the assumed field fluctuations grow without bound. The result about lost information is a property of the linear model. It cannot be extrapolated to arbitrarily large physical rooms.",11.8,16.1)
finish()

page(2,"Where a missing signal goes","02    /    PHYSICS")
kicker("A change of direction can silence one reading and strengthen two others.")
para("The gas has six possible velocity distributions. All six begin with identical total energy, momentum, pressure and geometry. The direction of faster transverse expansion rotates along the room. The material records integrated proper time weighted by its density. Its internal phase stops changing when density falls below three eighths of the initial value.")
sub("Turn one long wave")
para("Launch a small longitudinal momentum wave. Let θ be its angle to the twist axis and set u = sin² θ. After removing the common inverse-wave-number factor, the leading action response at the original frequency is A times (1 − 3u/2). Two sidebands displaced by four inverse length units each have magnitude B times u/2. Across all six histories, |A| is between 0.000018 and 0.000020, and B lies between 0.004315 and 0.004318.")
def angleplot():
    import math as mt
    global pos
    y=pos
    box(pad,y,w,166,light)
    l=pad+38;r=W-pad-30
    X=lambda a:l+(r-l)*a/90
    Y=lambda a:y+34+72*(1-a)
    for value in [-.5,0,1]:
        path([(l,Y(value)),(r,Y(value))],rule,.7)
        label(l-6,Y(value)+3,str(value),9.5,'S',muted,'right')
    t=mt.degrees(mt.asin((2/3)**.5))
    for a in (0,30,t,90):
        label(X(a),y+157,('54.74' if a==t else str(a))+'°',10.2,'S',muted,'center')
    path([(X(t),Y(1)),(X(t),Y(-.5))],muted,.75)
    for j,(z,t1) in enumerate([(sea,'Original  /  A'),(red,'Each sideband magnitude  /  (B/2)')]):
        path([(l+176*j,y+17),(l+176*j+15,y+17)],z,2.4)
        label(l+176*j+22,y+20,t1,10.5,'SB',z)
        curve=lambda a:mt.sin(mt.radians(a))**2
        path([(X(k/4),Y(curve(k/4) if j else 1-1.5*curve(k/4))) for k in range(361)],z,2.1)
        circle(X(t),Y(2/3 if j else 0),3,z)
    pos+=173
angleplot()
caption("Figure 2. Each curve is divided by its own coefficient. The zero at about 54.74° appears for a longitudinal input. Independent transverse momentum fluctuations can fill in that zero.")
para("<b>A decision test.</b> At 90° the ratio of shifted to original magnitudes falls in six disjoint intervals from 221.283 to 234.464. A common gain cancels. At exact alignment the closest pair stays distinct at 0.1215% relative error per magnitude and can overlap at 0.1216%. See Ratio.md.",11.2,14.5,6)
sub("Why room shape matters")
para("One wave’s squared response grows as the inverse square of its wave number. In three growing directions the count in a thin shell shrinks quadratically near zero, making the average finite. If length X grows much faster than equal widths W, a surviving axial term grows like X/W². Keeping that term bounded requires area to grow at least proportionally to length.")
caption("Derivation and 216 launch checks in Transverse.md and transverse.txt. The reported angle is a limit as wavelength tends to infinity. It is not an exact finite-frequency null.")
finish()

page(3,"One number, many arrangements","03    /    RECOVERY")
kicker("A single correction works without being told which gas wrote the signal.")
para("Divide the room into blocks one full twist long. Three of the 500 original cells in each block can carry the alternatives below. The remaining cells are in the centered blank level. On alternating axial blocks, negate and reverse the two alternatives.")
def blocks():
    global pos
    y=pos
    box(pad,y,w,100,light)
    for i,(title,arr) in enumerate([('Bit 0',['6626','1220','6626','14,472']),('Bit 1',['6622','1229','6622','14,473']),('Difference',['−4','+9','−4','+1'])]):
        for z,a in enumerate([title]+arr):
            u=pad+[16,120,212,304,418][z]
            label(u,y+24+i*30,a,12.4,'SB' if not z or i==2 else 'S',sea if i==2 else ink)
        if i<2:box(pad+16,y+33+i*30,w-32,.55,rule)
    pos+=108
blocks()
caption("The last column gives the sum, in integer level units. Changing a bit always adds one. A balanced arrangement cancels the repeating background.")
para("For a desired total n, prepare an equal superposition of every arrangement with n more ones than half the blocks. At every uniform field strength the sum gives exactly the desired phase. The decoder can later move coherently between neighboring totals without measuring which arrangement was used.")
sub("Two ways to move by one")
para("The direct route flips a single bit. The second route flips two neighboring bits and reverses one single flip. Both add one unit overall. A slow disturbance is practically the same at neighboring sites. Its cubic contribution to the pair therefore has weight eight. Reversing one flip leaves weight seven.")
math("Direct weight 7, alternate weight −1      ·      (7 × 1 − 7) / 6 = 0")
para("The decoder combines these routes and takes a unitary polar factor. The full argument controls the mismatch between neighbors and the error of converting each step into a unitary. It works even when the field displacements fail to commute. Calibration uses the family of six possible responses. The calculation on 250 odd harmonics per history leaves less than 0.001888 radians of alternating phase after one common adjustment.")
caption("See Coherent.md for the operator proof, Room.md for the mapping to material cells and angles.txt for all six numerical intervals. No gas label is given to the decoder.")
finish()

page(4,"What the rate means","04    /    MATHEMATICS")
kicker("The strongest result concerns a power law. Its useful finite size is unknown.")
para("Let N = 500 L³ be the total number of original cells, with L even. Use the nominal 31 logical weights. Let E(N) be the smallest worst-case probability of failing the reference test across the six histories, with the same recovery for all. Exact calibration means that every word supporting a logical alternative has precisely its total.")
math("0.6039  <  lim inf  N E(N)   ≤   lim sup  N E(N)  <  ∞",14.2)
sub("The lower bound")
para("The homogeneous motion couples to the same total that carries the signal. Two logical alternatives leave different packets there. No reorganization inside a fixed total can change those packets. Their overlap bounds the recoverable interference. The calculation uses the six homogeneous response coefficients and the variance of the prescribed level distribution.")
sub("The upper bound")
para("The field displacements have a complex Gram matrix. Its real part controls damping. Its imaginary part records the order of the displacements. The canonical pairing identity bounds the latter by the pressure response, even when individual responses grow strongly at long wavelengths.")
para("On a three-dimensional grid the average multiplier stays bounded. The fourth powers of the corresponding spatial kernel are summable. In the recovered state, the remaining troublesome term is cubic. The two-route correction removes its zero-frequency singularity. This gives a norm error proportional at most to the inverse square root of volume. Squaring gives the rate above.")
sub("A separate exact limit for one layer")
para("For errors that are polynomials in mean-subtracted local levels, the same alphabet can correct every polynomial up to degree 15 on a sufficiently large slice. Degree 16 is impossible for more than one site. The proof uses the 31 roots of a polynomial fixed by the alphabet. A sufficient size is 2 × 10²³ cells. Fifteen cells suffice for degree two.")
caption("These are separate mathematical results. Slice.md concerns a finite polynomial error space. It does not assume that an evolving field stops at degree 15.")
finish()

page(5,"What could overturn the result?","05    /    REVIEW")
kicker("Three assumptions should be tested before making a physical claim.")
sub("1    The interaction keeps a fixed band of waves")
para("A sharp frequency cutoff can turn admissible cell pressures into a negative material coefficient between cells. We retain this failure and use the same positive averaging filter in both room shapes. Pairing adjacent cell readings preserves the obstruction in a narrow room even though the filter removes the highest frequency. An exact finite set of canonical pairs per block can reproduce those smeared readings, including their commutators. The construction chooses that set using the desired readings. It leaves open how the material would select it locally and what additional disturbances an actual instrument would see.")
sub("2    The spatial dynamics are quadratic")
para("The linear response is propagated through the entire write, but the resulting quantum model omits higher spatial interactions. A small local correction could accumulate across the array. The decisive calculation is to extract the first omitted term that reveals the total, then bound its effect compared with the inverse-volume loss. R599 already found a nonlinear tidal contribution in a related pattern.")
sub("3    A recovery operation is available")
para("A record shared across a room need not be accessible to anyone at a particular place. To attain the stated rate, one observer must have access to a positive fraction of these blocks. On the specified expanding backgrounds the required proper time grows at least as fast as volume. The writing material by itself supplies neither the recovery circuit nor indefinite storage.")
sub("Review guide")
para("<b>Model and proof.</b> Read Room.md, Transverse.md, Coherent.md and Projection.md in the R600 folder. Discrete.md gives an independent real-noise construction. Support.md treats the number of arrangements. Slice.md studies the original local alphabet.",11.6,15.3,8)
para("<b>Reproduction.</b> The accompanying package contains six numerical transcripts, five Lean files with 43 supporting declarations and the earlier models. Run the supplied verifier with strict transcript and Lean checking. The principal analytical proofs await independent review.",11.6,15.3,8)
caption("The finite projection uses Theorem 0.1 of E. Bierstone and P. D. Milman, Semianalytic and subanalytic sets, Publ. Math. IHÉS 67 (1988).   doi.org/10.1007/BF02699126")
caption("Research draft prepared with AI assistance   ·   Correspondence   madmanmuzza15@gmail.com")
finish()
C.save()
