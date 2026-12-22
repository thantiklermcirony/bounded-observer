"""Render the illustrated report on Windows with the local typefaces."""
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.lib.colors import HexColor as color
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import math,json
W,H=612,824
for tag,name in [('R','segoeui'),('B','segoeuib'),('G','georgia'),('M','consola')]:
    fm.registerFont(TTFont(tag,'C:/Windows/Fonts/'+name+'.ttf'))
c=canvas.Canvas('The-Ninth-Tick.pdf',pagesize=(W,H))
c.setTitle('The ninth tick | Bounded Observer')
c.setAuthor('Bounded Observer research project')
N='#112d3e';ink='#2e3550'; T='#006a65'; O='#a24b23'; muted='#496574'; light='#d8d9e4'; bg='#fbfaf7'; mint='#e4f2ee'; sand='#faede5'; white='#ffffff'; ice='#91e6d3'
def tx(x,y,t,size=11,font='R',col=ink,align='left'):
    wd=fm.stringWidth(t,font,size)
    if align=='center':x-=wd/2
    if align=='right':x-=wd
    assert x>=2 and x+wd<W-2,(x,wd,t)
    c.setFont(font,size); c.setFillColor(color(col));c.drawString(x,H-y,t)
def box(x,y,w,h,col,rad=0):
    c.setFillColor(color(col));c.roundRect(x,H-y-h,w,h,rad,stroke=0,fill=1)
def line(x,y,a,b,col=light,lw=.7):
    c.setStrokeColor(color(col));c.setLineWidth(lw);c.line(x,H-y,a,H-b)
def dot(x,y,r,col):
    c.setFillColor(color(col));c.circle(x,H-y,r,stroke=0,fill=1)
def para(x,y,s,w=516,sz=11.4,ld=16.3,font='R',col=ink,maxy=None):
    for t in simpleSplit(s,font,sz,w):
        tx(x,y,t,sz,font,col)
        y+=ld
    if maxy and y-ld>maxy:print('Check height',y-ld,maxy,s[:50])
    return y
def section(y,s):
    tx(48,y,s,17,'G',N)
def head(n,label,title,subtitle):
    box(0,0,W,H,bg)
    tx(48,39,'BOUNDED OBSERVER     /     RETURNS                                  '+label,9.5,'B',T)
    line(48,54,564,54)
    tx(48,100,title,29,'G',N)
    para(48,130,subtitle,515,12.3,17,'R',ink,166)
    foot(n)
def foot(n):
    line(48,773,564,773)
    tx(48,795,'20 DEC 2026      /      RESEARCH DRAFT      /      BOUNDED OBSERVER',8.5,'B',muted)
    tx(564,795,'%02d   /   12'%n,9.4,'B',muted,'right')
def cite(x,y,s,url):
    tx(x,y,s,9.3,'B',T)
    c.linkURL(url,(x,H-y-2,x+fm.stringWidth(s,'B',9.3),H-y+11),relative=0,thickness=0)
def note(y,title,body,h=83):
    box(48,y,516,h,mint,6)
    tx(62,y+20,title,10.5,'B',T)
    para(62,y+39,body,487,10.6,14.5,'R',ink,y+h-6)
def nextp():c.showPage()
def table(y,cols,names,rows):
    box(48,y,516,26,N)
    for x,n in zip(cols,names):tx(x,y+17,n,9,'B',white)
    y+=26
    for i,row in enumerate(rows):
        box(48,y,516,27,white if i%2 else '#eaf0ef')
        for j,(x,t) in enumerate(zip(cols,row)):tx(x,y+18,t,10.6,'R' if j!=1 else 'B',ink if j!=1 else N)
        y+=27
    return y
def series(xs,ys,col,lw=2):
    path=c.beginPath()
    for i,(x,y) in enumerate(zip(xs,ys)):
        if i==0:path.moveTo(x,H-y)
        else:path.lineTo(x,H-y)
    c.setStrokeColor(color(col));c.setLineWidth(lw);c.drawPath(path,stroke=1,fill=0)


def heading(y,t):
    tx(48,y,t,19,'G',N)
A='#a2512a'; gold='#ffdda9'; blue='#b2c4d5'; violet='#ecdff0'
def cap(y,s):tx(48,y,s,9.6,'B',T)
def finish(paper):
    tx(48,755,'DETAILS     /     '+paper,9.2,'B',muted)
    nextp()
def fact(y,tag,body,col=T):
    line(48,y-15,564,y-15)
    tx(48,y+5,tag,10.2,'B',col)
    para(178,y+5,body,385,11.2,15.6,'R',ink,y+53)
def block(y,k,b,col=T):
    tx(48,y,k,16,'G',col)
    para(48,y+24,b,515,11.5,16.5,'R',ink,y+76)
def lbl(x,y,s,sz=10.2,col=muted):tx(x,y,s,sz,'B',col,'center')


def oval(x,y,r,col,lw=1):
    c.setStrokeColor(color(col));c.setLineWidth(lw)
    c.circle(x,H-y,r,stroke=1,fill=0)
def chart(x,y,w,h,X,Y,xlabel,ylabel,fx=str,fy=str):
    f=lambda v:x+w*(v-X[0])/(X[-1]-X[0])
    g=lambda v:y+h-h*(v-Y[0])/(Y[-1]-Y[0])
    for v in X:
        line(f(v),y,f(v),y+h,light,.5)
        tx(f(v),y+h+15,fx(v),9,'R',muted,'center')
    for v in Y:
        line(x,g(v),x+w,g(v),light,.6)
        tx(x-8,g(v)+3,fy(v),9,'R',muted,'right')
    tx(x,y-12,ylabel,9.6,'B',muted)
    tx(x+w,y+h+34,xlabel,9.6,'B',muted,'right')
    return f,g


from math import sin,cos,pi
from lifetime import exact
def log(name):return json.loads(Path(name+'.json').read_text(encoding='utf8'))
def circ(x,y,n,r,col,number=False,offset=0):
    oval(x,y,r,col,1.5)
    for j in range(n):
        a=offset+2*pi*j/n
        u=x+r*cos(a);v=y+r*sin(a)
        dot(u,v,8 if number else 4,col)
        if number:lbl(u,v+3,str(j+1),8.7,white)
def summary(y,s):
    para(48,y,s,515,11.6,16.8,'R',ink,y+77)
def badge(x,y,name,number,col=T):
    box(x,y,160,85,white,5)
    lbl(x+80,y+39,number,22,col)
    lbl(x+80,y+64,name,9.6,muted)
def legend(x,y,s,col):
    line(x,y-3,x+19,y-3,col,2.7)
    tx(x+26,y,s,10.1,'B',col)

# Cover
box(0,0,W,H,bg)
box(0,0,W,412,N)
tx(46,44,'BOUNDED OBSERVER     /     RESEARCH PAPER                                        20 DEC 2026',9.4,'B',ice)
line(46,61,566,61,muted)
tx(42,133,'The ninth tick',53,'G',white)
para(48,173,'Can a record help the object carrying it stay in place? What would the same idea require of a theory of gravity?',510,14.6,22,'R',white)
for y,steps,label in [(274,'AAAABBBBB','A then B'),(342,'BBBBBAAAA','B then A')]:
    tx(48,y+4,label,11,'B',white)
    for i,ch in enumerate(steps):
        x=146+44*i
        if i<8:line(x,y,x+44,y,muted,1.4)
        dot(x,y,14.4,ice if ch=='A' else gold)
        lbl(x,y+4,ch,11,N)
        if y==342:lbl(x,y+35,str(i+1),10,white)
line(344,248,344,365,muted)
line(300,248,300,365,muted)
tx(48,463,'The same two journeys, in opposite orders',20,'G',N)
summary(497,'Two paths take four and five ticks. At the ninth tick a signal can return by either order. If its passage has changed the system, the two returns can reveal a difference that neither path revealed on its own.')
line(48,565,564,565)
tx(48,598,'THE RECORD',10.2,'B',T)
tx(321,598,'THE GEOMETRY',10.2,'B',T)
para(48,620,'A reversible device can use one bit to keep a quantum payload inside. Swapping the bit, then correcting its use, tests the causal role of that record.',235,11.1,16)
para(321,620,'A lattice with two waiting times can imitate a smooth clock field. The simplest version misses half the solar bending. Moving matter demands more information.',241,11.1,16)
tx(48,738,'MATHEMATICAL RESULTS    /    PUBLISHED COMPARISONS    /    PROPOSED TEST',9.5,'B',muted)
foot(1);nextp()

# 2
head(2,'THE CARRIER','A memory with two return paths','Send an object through a junction just as a marker passes it. The object carries a blank flag and an unknown quantum state. The marker writes a zero or a one.')
box(48,182,516,216,white,8)
circ(224,278,4,66,T,True,-pi/4)
circ(388,278,5,66,O,True,0)
line(290,278,322,278,N,2.3)
line(306,278,306,353,N,1.6)
dot(306,278,9,N);dot(306,278,3,white)
lbl(224,283,'4 ticks',14,T)
lbl(388,283,'5 ticks',14,O)
lbl(306,374,'An unequal return can escape here',10,muted)
section(441,'One flag, one extra wait')
summary(470,'The first loop takes four ticks, plus one if the environment says so. The second takes four, plus one if the carried flag says so. A correct flag makes both amplitudes arrive together. The junction sends the whole state back into the loops.')
summary(553,'A wrong flag makes one return early. Part of it leaves by the outward channel. On the next tick the other returns alone. After many such returns the probability of still being here tends to zero.')
note(646,'What the device had to start with','The channels, junction, marker, relative arrival time and coherent scattering are supplied. The same update repeats at every tick. The object can disappear from this region while its full state continues elsewhere.',89)
finish('Carrier §§1–2   /   Lifetime §§1–2   /   carrier.py')

# 3
head(3,'INTERVENTIONS','Which part did the work?','Ask the same physical question in every trial. At a chosen tick, can a reader still recover the unknown quantum state without leaving the two loops?')
box(48,187,516,264,white,7)
f,g=chart(91,230,446,159,[0,20,40,60,80,100],[0,25,50,75,100],'Ticks since loading','Probability inside (%)')
loss=[float(t) for t in exact(4,5,100)]
for vals,col in [([1]*101,T),([(1+v)/2 for v in loss],N),(loss,O)]:
    xp=[0];yp=[vals[0]]
    for i in range(1,101):xp.extend([i,i]);yp.extend([vals[i-1],vals[i]])
    series(list(map(f,xp)),[g(100*v) for v in yp],col,2.05)
legend(63,477,'Intact or rescued',T)
legend(237,477,'Independent swap',N)
legend(419,477,'Flipped flag',O)
summary(517,'At tick 100 the intact case retains 100%. A flipped flag leaves 3.00%. Replacing the flag with an independent fair bit leaves 51.50% on average. The original bit is still present on an unused wire, beyond the reach of this response.')
note(620,'The rescue is the important comparison','Keep the incorrect flag but reverse which value produces the wait. Retention returns to 100%. Keeping the correct flag and reversing the response alone causes the loss again. The effect depends on how the flag is used.',105)
finish('Carrier §§3–5   /   Carrier.lean   /   Return.html')

# 4
head(4,'THE LIFETIME','When a wrong delay still works','The exact solution depends on a phase comparison at a shared return time. Different path lengths can retain some of the initial state indefinitely.')
table(191,[62,190,313,456],['Path lengths','Permanent share','Mean exit tick','Both phases'],[
('4 and 4','All','Infinite','Half turn'),
('4 and 5','None','20.25','Half turn'),
('4 and 6','None','12.5','Half turn'),
('4 and 12','One half','Infinite','Half turn'),
('5 and 7','One sixth','Infinite','Half turn')])
section(405,'Compare the journeys on the same clock')
summary(432,'Find the earliest time that a whole number of laps fits on both paths. Count how many half turns each path has accumulated. If the two counts have the same parity, some amplitude can stay. Otherwise it all escapes. The formula also works for arbitrary phases and splitting ratios.')
summary(530,'For four and five ticks, an error of up to 0.02 radians on each phase, held fixed, still leaves more than 99% inside after 100 ticks when the flag is right. Independent losses of coherence at every tick are much more damaging.')
note(624,'The infinite-time qualification','An outgoing line makes permanent escape meaningful. On a finite closed ring the escaped state can come back. All comparisons through tick 100 were checked in a finite reversible implementation before any return from outside.',104)
finish('Lifetime §§2–5   /   Lifetime.lean   /   lifetime.py')

# 5
head(5,'THE PROPOSED TEST','Can the traveller leave a trace?','A separate experiment asks whether the surroundings behave as if their effects were fixed before the traveller arrived. Its key measurement is a single time bin.')
for j,(label,k,start,end,sub) in enumerate([('Early control',4,0,4,'Four ticks on both paths'),
        ('Late control',4,5,9,'Wait five ticks before launch'),
        ('Probe',9,0,9,'Four plus five, in either order')]):
    y=209+j*65
    tx(48,y,label,11.2,'B',N)
    tx(48,y+17,sub,9.7,'R',muted)
    for i in range(9):
        box(212+38.5*i,y-5,34,23,(T if j<2 else O) if start<=i<end else '#dce4e5',3)
        lbl(229+38.5*i,y+11,str(i+1),9.4,white if start<=i<end else muted)
section(405,'A limit with no fitted phase')
summary(435,'If each arm has a pre-existing phase for every tick and the traveller never changes it, the chance of escaping on tick 9 in the probe cannot exceed the average first-return escape rate in the two controls. Even correlated random phases obey this bound.')
summary(529,'Now give the device one shared two-state register. The two paths change it in different ways. Both controls predict zero escape, yet the probe gives 25%. Ordinary classical waves with two internal components can reproduce the same result.')
note(630,'A way to lose the test','With 40 probes and 40 randomly timed controls, five probe exits and zero control exits would cross the one-sided 5% threshold. The ideal detection probability is 98.4%. This experiment is a proposal. No trials have been run.',101)
finish('Ninth §§1–4   /   Ninth.lean   /   ninth.py')

# 6
head(6,'RESOURCE ACCOUNTING','The price of writing again','Remembering a single message and remembering a fresh one every tick are different tasks. A reversible device must account for the old information each time it writes.')
for x,t,b in [(53,'First stream','Request'),(222,'Second stream','Previous value'),(391,'At each site','Stored bit')]:
    box(x,190,161,117,white,5)
    tx(x+12,215,t,10.4,'B',T)
    tx(x+12,281,b,12,'G',N)
    for i,k in enumerate(([1,0,0,1,0] if x==53 else [0,1,0,0,1])):
        dot(x+23+i*28,246,8,T if k else '#d9e0e4')
        lbl(x+23+i*28,249,str(k),8.2,white if k else N)
section(359,'Timing can pay the cost')
summary(392,'One reversible rule can store each fresh request if another incoming lane brings a copy of the preceding local value. Each lane can look like a string of random bits when inspected separately. Changing just their alignment can remove the benefit.')
summary(483,'On a ring of 20 sites, 40 consecutive correct answers at a single site certify continuing operation everywhere under this ideal deterministic rule. With three independent, uniformly random tracks the chance of that initial agreement is one in about a trillion.')
note(608,'Where necessity ends','A single bit can track the running parity of a stream indefinitely. Recovering each latest request with the original input lane preserved puts different demands on the device. A conclusion about memory has to name the task, allowed controls and prepared resources.',114)
finish('Resource §§1–6   /   Resource.lean   /   resource.py')


# 7
head(7,'THE SPATIAL RULE','Which signal is light?','Move from two loops to a three-dimensional lattice. A four-component wave moves through local gates. Even in this simple world, a detector can report several speeds.')
for i,(name,num) in enumerate([('Long waves near the origin',1),('Fast packet in one band',math.sqrt(1.5)),('Outermost response',math.sqrt(3))]):
    y=210+61*i
    tx(48,y,name,11.1,'B',N)
    box(234,y-12,280*num/math.sqrt(3),14,[T,N,O][i],2)
    tx(558,y,'%.3f'%num,10.7,'M',ink,'right')
tx(48,373,'Original massless rule. Units are lattice spacing per tick.',10.1,'R',muted)
section(418,'What went wrong with the original walk')
summary(449,'The fastest disturbance can be extremely faint. A second problem is more serious. Giving long waves a mass still leaves other low-frequency modes at large momentum. A detector working near the origin could miss them.')
summary(544,'A revised sequence of local rotations removes the extra zero-frequency modes in the free walk over a specified parameter range. It changes the short-wave response, mixes the two handed sectors and needs a new calibration of long-wave speed.')
note(647,'A choice of physics remains','The lattice, dimension, spin matrices and an equal long-wave speed along the three coordinate axes were supplied. This step alone cannot establish why physical space has those properties.',89)
finish('Wave §§1–8   /   Repair §§1–5   /   wave.py and repair.py')

# 8
head(8,'A SMOOTH LIMIT','Can two waits make one clock?','Let a site hold the wave for either one tick or two before release. A changing local fraction of longer waits can give the wave a smoothly varying speed.')
box(48,186,516,185,white,5)
for j,off in enumerate([.1,.6]):
    acc=off
    for i in range(67):
        prev=math.floor(acc)
        acc+=.5+.35*cos(2*pi*i/67)
        box(62+7.3*i,216+j*31,5.8,18,T if math.floor(acc)>prev else '#d2dfe2',1.1)
legend(66,296,'Two ticks',T);legend(216,296,'One tick','#60717b')
tx(64,337,'Two arrangements with the same smooth target fraction of longer waits.',10.7,'R',muted)
section(410,'What the proof covers')
summary(440,'On a fixed time interval, initially smooth waves in this rule approach a curved Dirac equation as the sites get finer. Every bounded frequency window with suitable endpoints has the right number of modes. The static bits are part of the preparation.')
table(527,[62,229,396],['Sites along the test axis','First state error','Second state error'],[
('32','0.4399','0.4694'),('128','0.1329','0.1313'),('256','0.0681','0.0676')])
para(48,679,'These relative errors use an independent continuum calculation. A rough mass pattern exposed a missing term in the first proof. The corrected argument keeps the spatial gate on that term.',516,10.9,15.4)
finish('Clock §§1–6   /   Clock.lean   /   binaryclock.py')

# 9
head(9,'SOLAR OBSERVATIONS','Half the bending is missing','Calibrate the gravitational strength using slow orbits. If all processes simply wait longer, with no corresponding change to spatial scale, a ray bends too little.')
box(48,183,516,181,white,6)
for i,(label,num,col) in enumerate([('Only the wait changes',.876,O),('Einstein benchmark',1.751,T)]):
    y=219+52*i
    tx(62,y,label,11,'B',col)
    box(218,y-13,285*num/1.751,16,col,3)
    tx(549,y,f'{num:.3f}',11,'M',N,'right')
tx(62,328,'Calculated angles in arcseconds at a nominal solar impact radius.',10.5,'R',muted)
section(411,'Two comparisons constrain the result')
summary(440,'The simplest model predicts zero for the spatial response parameter called gamma. The Cassini radio link gave 1.000021 with a quoted uncertainty of 0.000023. A separate radio-source deflection study found 0.9998 with uncertainty 0.0003.')
cite(48,523,'Cassini   /   Bertotti, Iess and Tortora','https://www.nature.com/articles/nature01997')
cite(310,523,'Radio deflection   /   Fomalont et al.','https://arxiv.org/abs/0904.3992')
summary(568,'Increasing the strength of the waiting effect would change the slow orbits as well. A second response is needed if the same calibrated model is to account for both. Letting the internal mass rotation change gives one way to supply it.')
note(653,'Evidence boundary','These are retrospective comparisons with reported fits under their stated solar models. The two angles shown above illustrate calculations. They are not two raw observations.',84)
finish('Rays §§1–7   /   rays.py')

# 10
head(10,'THE PREDICTION','What the second bend could tell us','Suppose leading light bending and the next slow-orbit coefficient agree with Einstein. Under those calibrations, two site types constrain the next term in the bending angle.')
box(48,185,516,137,N,6)
tx(67,214,'SECOND-ORDER DIFFERENCE AT A NOMINAL SOLAR IMPACT RADIUS',9.5,'B',ice)
tx(66,263,'3.65 microarcseconds',29,'G',white)
tx(67,296,'One third of the Schwarzschild second-order term.',11.3,'R',white)
table(352,[62,329,462],['Prescription','Coefficient','Size of term'],[
('Two site types with the calibrated slope','5.00 × pi','14.60 µas'),
('Equal split on a logarithmic scale','4.00 × pi','11.68 µas'),
('Schwarzschild exterior','3.75 × pi','10.95 µas')])
summary(502,'The numbers refer to a ray travelling from far away to far away. Real observations also depend on geometry, plasma, rotation, solar shape and the uncertainty of the first-order fit. This comparison has not been settled here by measurement.')
note(612,'Why a third type changes the claim','Three fixed site types can encode the Schwarzschild curve over the indicated range of waits. At the nominal solar radius one of them would occur only once in about 178 billion sites in that encoding. We still need a law that produces the proportions.',115)
finish('Stretch §§1–7   /   Source §5   /   stretch.py and source.py')

# 11
head(11,'MOVING SOURCES','What a single clock cannot see','Compare two ideal directed streams at a fixed transverse momentum transfer. A scalar calibrated on resting matter assigns each stream exactly the same strength.')
table(189,[62,290,425],['Normalized interaction','Scalar product','Relativistic test'],[
('Travelling in the same direction','4','0'),
('Travelling in opposite directions','4','8')])
section(320,'A six-component test')
summary(351,'Assume linear response to conserved stress and require the same calibration in the rest frames of six sideways-moving sources, including one at rest. These measurements determine a full six-component response at the chosen transfer. A scalar accounts for only one independent component.')
summary(450,'There is an observational reason to require a response to motion. Gravity Probe B measured a frame-dragging drift of −37.2 ± 7.2 milliarcseconds per year. Einstein’s prediction was −39.2. A static field insensitive to the direction of Earth’s rotation gives no such spin-dependent effect.')
cite(48,539,'Gravity Probe B   /   Everitt et al.   /   published drift estimates','https://arxiv.org/abs/1105.3456')
note(596,'What the six count measures','The count describes independent linear responses at one transfer. Gravitational wave polarizations are a different question. The laboratory frame comparisons, calibration and linearity remain assumptions. A theory must also specify how fields propagate between sources.',123)
finish('Source §§1–4   /   Source.lean   /   source.py')

# 12
head(12,'THE OPEN STEP','Does matter write the field?','The revised wave can respond to a weak directional field. A comparison of two settings can read how strongly that wave would couple back. The test includes the effect of spin.')
rows=log('coupling')['errors']
box(48,180,516,248,white,5)
f,g=chart(99,230,429,140,[0,1,2,3,4],[0,.1,.2,.3],'Samples along the test axis','Operator error',lambda i:str(16*2**i))
for col,j in [(O,3),(T,1)]:
    xs=[f(i) for i in range(5)]
    ys=[g(row[j]) for row in rows]
    series(xs,ys,col,2)
    for x,y in zip(xs,ys): dot(x,y,3.1,col)
legend(78,459,'Full response, worst of ten',T)
legend(311,459,'One response with spin omitted',O)
summary(503,'At 256 sites the largest numerical error with the full coupling was below 0.0001. Without the spin term, one error stayed near 0.23. The test uses a known target and a supplied field. It needs four additional internal components.')
summary(594,'The next physical question is whether moving matter can create and update those directional fields under one local rule, with conserved resources and no outside scheduler. Neither the existence of this response nor the memory result proves that nature selects the construction.')
tx(48,714,'13 calculation suites    /    72 Lean statements    /    Interactive experiment in Return.html',10,'B',T)
finish('Coupling §§1–5   /   coupling.py   /   README.md')
c.save()

