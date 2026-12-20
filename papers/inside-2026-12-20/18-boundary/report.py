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
c=canvas.Canvas('The-Cost-of-a-Boundary.pdf',pagesize=(W,H))
c.setTitle('The Cost of a Boundary | Bounded Observer')
c.setAuthor('Bounded Observer research project')
N='#192947';ink='#2e3550'; T='#116165'; O='#944522'; muted='#496574'; light='#d8d9e4'; bg='#fbfaf7'; mint='#e4f2ee'; sand='#faede5'; white='#ffffff'; ice='#bce6ec'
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
    tx(48,39,'BOUNDED OBSERVER     /     THE COST OF A BOUNDARY                                  '+label,9.5,'B',T)
    line(48,54,564,54)
    tx(48,100,title,29,'G',N)
    para(48,130,subtitle,515,12.3,17,'R',ink,166)
    foot(n)
def foot(n):
    line(48,773,564,773)
    tx(48,795,'20 DEC 2026      /      RESEARCH DRAFT      /      BOUNDED OBSERVER',8.5,'B',muted)
    tx(564,795,'%02d   /   08'%n,9.4,'B',muted,'right')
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
A='#a2512a'; gold='#ffbc84'; blue='#b2c4d5'; violet='#ecdff0'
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


from math import sin,cos,pi,log10
def arrow(x,y,a,b,col,lw=1.8):
    line(x,y,a,b,col,lw)
    t=math.atan2(b-y,a-x)
    for d in (-.50,.50):line(a,b,a-8*cos(t+d),b-8*sin(t+d),col,lw)
def ellipse(x,y,a,b,col,lw=1):
    c.setStrokeColor(color(col));c.setLineWidth(lw)
    c.ellipse(x-a,H-y-b,x+a,H-y+b,stroke=1,fill=0)
def tag(x,y,s,t,col=T):
    tx(x,y,s,21,'G',col)
    tx(x,y+21,t,10,'B',muted)
def page(n,label,title,subtitle):head(n,label,title,subtitle)
def data(name):return json.loads(Path(name+'.json').read_text())


def bottom(y,title,text):note(y,title,text,732-y)
def txt(y,s,last=None):return para(48,y,s,515,11.5,16.3,'R',ink,last)
def grid(x,y,step,n,cover=False,paint=0):
    from square import signal,square
    inn=signal(n-1,4*n)[1]
    pins={square(p) for p in inn if sum(p)%2==0}
    for u in range(-n//2,n//2+1):
        for v in range(-n//2,n//2+1):
            X=x+step*u
            Y=y+step*v
            rim=max(abs(u),abs(v))==n//2
            shade=(blue if cover else muted) if (u,v) in pins else (gold if cover else A) if rim else (ice if cover else T)
            if paint and not rim and (u,v) not in pins:
                shade= T if paint==2 or (abs(u)==n//4 and (v==0 or v in [1,2,4,8] and v<n//4)) else light
            dot(X,Y,step*(.16 if (u,v) in pins else .278),shade)
def key(x,y,col,t,cover=False):
    dot(x,y-3,4,col)
    tx(x+10,y,t,10.4,'B',white if cover else ink)
def panel(y,k,b,col=T):
    tx(48,y,k,17,'G',col)
    txt(y+24,b,y+88)
def h(p):
    return -p*math.log2(p)-(1-p)*math.log2(1-p)
def plot(x,y,w,h,X,Y,xname,yname,fx=str,fy=str):
    return chart(x,y,w,h,X,Y,xname,yname,fx,fy)

box(0,0,W,H,N)
tx(45,44,'BOUNDED OBSERVER      /      RESEARCH DRAFT                                      20 DEC 2026',10,'B',ice)
line(45,61,567,61,'#53607c')
tx(43,134,'The Cost of a Boundary',42,'G',white)
para(46,178,'Which records can an observer combine in time?',513,17,22,'R',blue)
grid(306,408,22,16,True)
key(108,627,blue,'Visited vertex',True)
key(264,627,ice,'Interior hole',True)
key(419,627,gold,'Outer rim',True)
line(45,666,567,666,'#53607c')
para(46,706,'After 15 ticks, keeping whole sites costs 60 bits. Combining records can bring the cost down to 57. Even a quantum observer needs time to save the first bit.',512,14.1,20.2,'G',white)
tx(47,793,'FINITE MODELS     /     WRITTEN PROOFS AND SELECTED LEAN CHECKS',8.5,'B',blue)
nextp()

page(2,'01     /     THE QUESTION','Which boundary is cheapest?',
 'Start a pulse in a web. Some sites answer, others stay silent. Even behind the front there are holes. Leave a strip one link wide between those that answered and the outside.')
for x,n,b in [(123,4,'3 ticks'),(306,8,'7 ticks'),(489,16,'15 ticks')]:
    grid(x,273,132/n,n)
    lbl(x,373,b,11,N)
key(116,413,muted,'Visited vertex')
key(265,413,T,'Interior hole')
key(410,413,A,'Outer rim')
txt(456,'The diagrams show the same web at three scales. Rotate the coordinates so that the visited odd sites sit at the centres of the cells. Only the cell corners are drawn. The coloured strip includes both the holes and the outer rim.',516)
panel(556,'Two separate operations','The pulse tells us where to place the boundary. To measure the cost, prepare a fresh quantum state with a minus sign whenever the two ends of a link both read one. Count the entropy in bits on the chosen side.')
bottom(649,'What we assumed','The web supplies four neighbours, a shared tick and a particular update. We count travelled links. The construction leaves space, time and the matter law as inputs.')
finish('Square §§1–4    /    Room §1')

page(3,'02     /     EXACT COUNTS','One gap, two different costs',
 'A cut made of whole sites has a unique best choice. Fill every interior hole and leave the outer rim outside. If the strip can rearrange its information, the minimum falls.')
table(193,[60,148,263,387,493],['Ticks','Half shared','Unrestricted','Whole sites','Saving'],
    [[str(r['n']-1),'%g'%(r['corrected_bits']/2),str(r['corrected_bits']),str(r['site_bits']),str(r['saved_bits'])] for r in data('locality')[1:]])
para(48,402,'All values except ticks are in bits. Half the mutual information is a lower bound. The unrestricted column gives the entanglement of purification in this particular state.',515,10.5,14.4,'R',muted)
panel(475,'Why the answer is exact','The two sides see private random bits and a common string they can both read. Every purification must preserve the common string. The private bits can be kept locally at no extra cost across the cut.')
panel(573,'An explicit way to do it','At each hole combine its bit with one bit from the top rim, one from the right rim and the corner bit. The transformation reverses itself. Applying it twice restores the original records.')
bottom(664,'When the radius doubles','At times one tick short of a power of two the saving grows by one bit on each doubling. Both costs still grow in proportion to the edge.')
finish('Room §§2–3    /    Square §§3–5    /    square.json')

page(4,'03     /     TIME','A cost for the first bit',
 'What if the information has to travel? Give each gate a maximum reach of R links. Allow d successive layers of gates on the strip, with each output retained on one side or the other.')
grid(170,294,12,16,False,1)
tx(310,227,'Two sets of holes',17,'G',N)
para(310,258,'Each green set can read the same three combinations of hidden bits. For a short circuit, neither can have heard from the orange rim.',248,11.4,16.4)
para(310,345,'That duplication keeps a minimum amount of information across the cut.',248,11.4,16.4)
box(48,426,516,62,N,6)
tx(306,464,'Saving any bit requires  d × R ≥ (ticks + 1) / 4',14,'M',ice,'center')
txt(532,'At 15 ticks a propagation budget below four links cannot improve on 60 bits. This is a necessary condition. We have no claim that the first saving occurs exactly at four links.',586)
txt(611,'A separate construction reaches the full saving with gates spanning at most four links. For a 127-tick signal the checked circuit uses 757 layers and reduces 508 bits to 502.',660)
para(48,698,'The lower bound includes arbitrary local quantum gates with initially independent auxiliary registers. The upper bound uses reversible binary additions.',515,10.8,14.6,'B',T)
finish('Locality §§1–4    /    Locality.lean    /    locality.json')

page(5,'04     /     THE CLOCK','The minimum can have a corner',
 'Place one excitation across three sites. The inside carries probability ¼ + t, the strip carries ½ and the outside carries ¼ − t. The pure state varies smoothly with t.')
x,y=plot(99,215,415,196,[-.2,-.1,0,.1,.2],[.2,.4,.6,.8,1.],'Shift t from the balanced state','Entropy in bits')
ts=[i/1000 for i in range(-200,201)]
for s,cl in [(1,A),(-1,'#6882ac')]:
    series([x(t) for t in ts],[y(h(.25+s*t)) for t in ts],cl,1.5)
series([x(t) for t in ts],[y(h(.25-abs(t))) for t in ts],T,3)
dot(x(0),y(h(.25)),4.2,N)
tx(x(0)+12,y(h(.25))+5,'0.8113',10.8,'B',N)
key(82,472,A,'Inside alone')
key(232,472,'#6882ac','Outside alone')
key(402,472,T,'Minimum')
panel(526,'At the balance point the best side changes','Even the unrestricted minimum follows the lower of the two curves. Its slope is about +1.585 from the left and −1.585 from the right. A single linear clock cannot have both slopes on the same smooth change.')
bottom(642,'A maximum is possible without a derivative','This does not rule out an equilibrium hypothesis in a particular vacuum. It shows why a smooth first-order clock law needs proof for the permitted changes of state.')
finish('Clock §§1–2    /    Clock.lean    /    clock.json')

page(6,'05     /     A CLOSED SYSTEM','What can change unseen?',
 'In a second three-site example the energy distribution of the entire closed system is conserved. Every measurement on the inside alone gives the same probabilities as before.')
for j,(a,b,cc) in enumerate([(.5,.25,.25),(.5,.1526454,.3473546)]):
    y=227+j*111
    tx(48,y+4,['Start','Later'][j],11,'B',N)
    for i,(xx,v) in enumerate(zip([163,294,425],[a,b,cc])):
        dot(xx,y,38*math.sqrt(v/.5),[T,muted,A][i])
        lbl(xx,y+3,'%.3f'%v,9.7,white)
        if j:lbl(xx,y+59,['Inside','Strip','Outside'][i],10,N)
    line(337,y,384,y,muted,1.4)
    tx(560,y+4,['0.8113','0.9317'][j],13,'B',T,'right')
tx(560,186,'BITS',9,'B',muted,'right')
para(48,438,'Circle area gives probability. The excitation moves only between the strip and the outside. The numbers at right show the minimum entropy across the split.',515,10.7,15,'R',muted)
panel(506,'This is a test of what the clock can see','The inside probability stays at one half and the whole inside density matrix stays fixed. The least entropy rises. An inside-only instrument cannot track this change. A device that also reads the strip is a different instrument.')
bottom(629,'What the example rules out','Purity and energy conservation alone do not force the minimum to stand still. One must specify the state, which exchanges are allowed, and the physical law that could compensate the change.')
finish('Clock §§2–4    /    motion.json    /    601 time samples')

page(7,'06     /     A TEST','Compare two observation radii',
 'Suppose a clock weighs energy near the centre of a ball more heavily than energy near the rim. The same disturbance seen at two radii can test how those weights change.')
cap(198,'TWO WEIGHTS THAT AGREE AT LONG WAVELENGTHS')
table(217,[62,237,375],['Spatial profile','Radius 1','Radius 5.8'],[
    ('Quadratic','+0.930526','−0.002680'),
    ('Alternative','+0.930540','+0.002169')])
para(48,331,'Model amplitudes at spatial frequency 1 in reciprocal length units. We chose the second radius near a zero of the first response. No observations entered this comparison.',515,10.7,15,'R',muted)
panel(413,'The sign changes','The profiles agree at the centre, have the same slope at the rim, the same total and the same second moment. At the larger radius the two answers have opposite signs. The separation survives the specified narrow frequency spread and an absolute error of 0.0001.')
panel(538,'An unknown source can cancel','Take a map of the responses at each radius. Average the first map with the second weight and the second map with the first weight. If both respond linearly to the same energy distribution, the two results must agree.')
bottom(648,'A stronger assumption','The test needs calibrated first variations at both radii. It cannot be inferred from a single long-distance or small-ball limit. The matched data are still missing.')
finish('Radii.md    /    radii.py    /    radii.json')

page(8,'07     /     JOINING THE TESTS','One system has to pass them all',
 'These results identify three choices that a deeper theory would have to make. The boundary, the clock and the conserved source must describe the same physical system.')
fact(207,'Boundary','State which degrees of freedom are accessible and how long they can interact. An unrestricted entropy minimum can require a long circuit.')
fact(285,'Clock','Check both directions of a perturbation. Compare to a directly calculated generator under the same conditions. An entropy difference can have a corner.')
fact(363,'Energy','Determine the stress independently. Test both observation radii. Then test whether the geometry really compensates changes in the room.')
section(465,'Even the threshold has three meanings')
txt(497,'In a family with exponentially many types, the echo count can be finite while the entropy diverges. The entropy can be finite while its first response to the gap width diverges. The three questions share a threshold and can disagree exactly there.',558)
para(48,590,'Read Threshold.md for this example. Its paired states are stipulated. The calculation makes no claim about the observed particle spectrum or gravity.',515,10.8,15.4,'R',muted)
bottom(651,'Verification boundary','Six numerical suites and 31 named Lean results check finite calculations and selected implications. The full entropy and locality proofs remain written arguments. There are no new laboratory measurements.')
finish('README.md    /    Threshold.md    /    Proof-audit.txt')
c.save()
