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
C=Canvas('One-Scale-Per-Vertex.pdf',pagesize=A4,invariant=1)
C.setAuthor("Daniel John Murray")
C.setTitle("One scale per vertex | Bounded Observer R572")
C.setSubject("The index of the flat periodic Regge Hessian in dimensions three and four")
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
    label(pad+29,36,'BOUNDED OBSERVER     /     R572',10,'SB',sea)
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

def row(vals,head=False):
    global pos
    if head:box(pad,pos,w,23,ink)
    else:box(pad,pos+23,w,.6,rule)
    for j,(x,t) in enumerate(zip([9,224,305,394],vals)):
        label(pad+x,pos+16,t,11,'SB' if head or not j else 'S','#FFFFFF' if head else ink)
    pos+=24
page(1,'One scale per vertex','01    /    THE RESULT')
para('The sign of the flat periodic Regge Hessian in three and four dimensions',15,19,15,'SB',sea)
para('Daniel John Murray   ·   Bounded Observer research programme   ·   R572',11,14,14,'S',muted)
para('<b>Question.</b> Imagine a repeating web of rigid simplices. Let their edge lengths vary slightly, keeping shared edges consistent. The gravitational action rises along some combinations of changes and falls along others. Does the number of rising directions depend on how the web is stitched together?')
math('Positive index  =  N − 1       for N vertices in a period',15)
para('<b>Proposed theorem.</b> Take a flat Euclidean covering, periodic with respect to a full lattice of translations, with N vertex and E edge orbits. Use a locally finite face-to-face triangulation with positive simplex volumes. In four dimensions require strict Delaunay. Each simplex has an empty circumsphere with no extra site on it. In three dimensions the count holds without that restriction.')
sub('Counting all independent length changes')
row(['Periodic matrix','Positive','Negative','Zero'],True)
row(['Three dimensions','N − 1','E − 4N − 2','3N + 3'])
row(['Four dimensions','N − 1','E − 5N − 5','4N + 6'])
row(['Example in 4D, N = 11, E = 223','10','163','50'])
pos+=12
para('Each zero direction comes from moving vertices within flat space or changing the size and shape of the period. A uniform scale change is among them. On strict Delaunay meshes the remaining independent vertex scales already span a maximal subspace with positive sign.')
sub('Why the sign matters')
para('An absolute determinant discards which directions made a real Gaussian integral diverge. This count locates those directions and fixes the phase of one specified rotation at a given N. It also gives a scale response with a definite first correction to a smooth description.')
para('<b>Scope.</b> This research draft invites independent scrutiny. Its inputs include the Euclidean geometry, action and boundary condition. The full proof has yet to be formalized. The checks are mathematical and synthetic.',11.4,15,6,'M',muted)
finish()

page(2,'Where the positive sign comes from','02    /    LOCAL SCALE')
para('Use independent squared lengths s<sub>ij</sub>. At a hinge h of codimension two let A<sub>h</sub> be its measure and ε<sub>h</sub> the angular deficit, two pi minus the sum of interior angles. Use the Hessian K of the sum of A<sub>h</sub> ε<sub>h</sub>. The opposite overall sign exchanges the two sign counts. At a flat embedding the Schläfli identity leaves just the pairing of measure and deficit variations.')
sub('A field on the corners')
para('Assign a real number u<sub>i</sub> to every vertex. Vary s<sub>ij</sub> by s<sub>ij</sub>(u<sub>i</sub> + u<sub>j</sub>), denoting the resulting vector by Cu. For each edge e, let w<sub>e</sub> be the volume of its dual Voronoi facet divided by the length of the edge. Count all lifted incidences, including edges to translated copies. On a strict Delaunay mesh the scale formula is exact.')
math('K[Cu, Cu]  =  c Σ w (Δu)²                c = 2 in 3D,   c = 6 in 4D')
para('Here Δ is the endpoint difference. The constant field changes no angle. Every other periodic field differs somewhere on the connected cover. Each weight is positive, so there are at least N − 1 rising directions.')
sub('How a local rotation gives the formula')
para('Within a simplex move each vertex radially from the circumcenter at its assigned fractional rate. Since all the radii agree, the edge changes are exactly Cu. In a plane transverse to a hinge, each ray rotates by the signed circumcenter height times the inward derivative of the affine scale on the facet.')
para('Adding the heights from opposite simplices gives the dual segment length. Pair the deficit change with the change in hinge measure and sum first over a facet. The facet divergence identity leaves the tangential gradient along each hinge. The signed supports of the dual polygon then give twice its area.')
para('In three dimensions the hinge is an edge. In four it is a triangle. The triangle gradient energy uses half the cotangent of each opposite angle. Summing the resulting signed supports on the three-dimensional dual of an edge gives three times its volume. Together these factors give six.')
para('<b>Reader check.</b> Conformal.md gives the full derivation. The script conformal.py computes one side from simplex angle derivatives and the other from independent half-space intersections.',11.3,15,5,'M',muted)
finish()

page(3,'Can curvature hide in the sums?','03    /    THE KERNEL')
para('In three dimensions each edge equation reads one deficit derivative. In four dimensions it combines the derivatives of many triangles. In principle those terms could cancel while individual triangles still carry curvature. The following local construction addresses exactly that possibility.')
sub('The geometry around a single vertex')
para('Center a Voronoi cell on a vertex. Use the vectors to its neighbours as unnormalized facet normals. In a fixed simple chamber its volume V is a quartic polynomial of the supports b. Denote its fourth derivative by G. Write T for the first variation of the local Gram entries induced by a squared-length variation x.')
math('M = G contracted with T                M b = 4 (Kx) on the incident edges')
para('For different neighbours j and k meeting a common dual face, M<sub>jk</sub> is the deficit derivative on their triangle with the center divided by its area. Two support derivatives give a polygon area divided by the area of a parallelogram. Contracting the two remaining derivatives differentiates the sector angles. The factors of two cancel.')
sub('A nonnegative quantity whose sum is zero')
para('If Kx vanishes, Mb vanishes at every site. This is the primitive condition in the volume algebra of a simple four-dimensional polytope. Timorin’s Hodge–Riemann theorem then says that the pairing of T with M is nonnegative, with equality precisely when M vanishes.')
para('Translation invariance of volume gives a separate identity at the two ends of every edge. Added over a period, those identities cancel the sum of all the local pairings, triangle by triangle. Consequently each local matrix vanishes. Every individual deficit derivative must be zero.')
sub('Returning to the flat cover')
para('Develop the varied simplices through adjacent facets. The first-order return around each hinge is trivial. These loops generate the relations on the simply connected cover, giving a consistent vertex motion. Periodicity allows an additional affine strain. Removing rigid motions leaves d(N − 1) + d(d + 1)/2 independent flat variations.')
para('Four.md includes a quantitative residual bound uniform under repetition. Three.md gives the development argument and a separate three-dimensional proof.',11.3,15,5,'M',muted)
finish()
page(4,'What happens when edges change','04    /    THE GLOBAL COUNT')
para('In four dimensions, start on the lattice whose generator Gram matrix has diagonal 4/5 and off-diagonal −1/5. Split each cube into chains of coordinate increments. An integer square exceeds or equals its argument. Applying this to every pair of ordered coordinate differences proves the empty-sphere condition, with equality only along the chosen chain.')
sub('Two exact reference calculations')
para('At zero frequency the five remaining signs after removing flat strains are all negative. At phase −1 in every generator the eleven remaining signs include one positive. The kernel calculation is valid for every phase with conjugation in the pairing. Its rank stays constant on the connected set of nontrivial phases, so the second count holds throughout that set.')
sub('Pass through an empty sphere containing six sites')
para('At a generic change there are two possible triangulations of one local region. At the crossing the Hessians agree after padding any missing edge with zero. On a resolution retaining every Voronoi facet, the limiting support Hessian still has only translations in its kernel by Izmestiev’s rank theorem. The projected nonnegative form therefore has a continuous limit.')
row(['Change','Edges','Rising','Falling'],True)
row(['Three simplices to three','Same','Same','Same'])
row(['Two simplices to four','Add one','Same','Add one'])
pos+=12
para('For the second move, continue the smaller triangulation briefly across the change. The exact difference in the forms is a negative square with nonzero coefficient on the new edge. It is independent of the old coordinates after an invertible shear. This is the reason the rising count survives even when the matrix size changes.')
sub('Recover the desired period')
para('Connect the sites to the reference by moving a large repeated cell, perturbing its copies independently in the interior of the path. This separates simultaneous events. The shortest period exceeds thirty covering radii, avoiding identified sites at a change. For any sufficiently large repeat count M, Fourier decomposition gives the periodic index plus (M − 1) copies of the nontrivial index, totalling MN − 1. Two distinct admissible M fix both counts.')
para('Global.md details the path and the two counts. Four.md derives the local square. Grid.md gives the exact reference matrices and an independent determinant certificate.',11.3,15,5,'M',muted)
finish()

page(5,'A reading that survives hiding sites','05    /    CONSEQUENCES')
para('<b>One choice of integral.</b> Factor out the null space and take the complement orthogonal to the vertex scales with respect to K. It is negative definite. For the exponential of half the quadratic form, rotate each independent positive coordinate by a positive quarter turn. This gives a convergent Gaussian with phase i raised to N − 1. Reversing the rotation conjugates it. The model has yet to select that choice.')
sub('Two retained readings')
para('Read u as the real amplitude on that rotated contour. The variance of an endpoint difference equals the effective resistance between those vertices divided by c. Integrating out hidden vertices preserves this value if the induced connections are retained. Simply dropping those vertices generally fails.')
sub('A smooth leading term and a signed correction')
para('Give all vertices equal norm weight. Take physical wave number t along a fixed unit direction. Denote the period volume by V and the projected edge displacements by a. The lowest scale stiffness has the following expansion.')
math('λ(t) = (cV/N) t² [1 − B t² + O(t⁴)]                 B > 0')
para('Flux balance in every Voronoi cell cancels the linear response. The second moment over the whole period is V times the identity. At fourth order, B is the sum of two terms divided by V. The first is the sum of w a⁴ over edges divided by twelve. The second is a nonnegative relaxation term computed by solving one weighted graph equation. Thus a smooth quadratic law strictly overestimates the small-wave stiffness.')
para('On one irregular four-dimensional web with 13 sites the five tested directions gave B between 0.020027 and 0.028465 in the chosen units. An independent rational calculation on 42 graphs checked the expansion including loops. No physical length scale was fitted.')
sub('What a referee can check')
para('Start with Global.md and Contour.md. The archive includes the six arguments, code, numerical transcripts and 17 supporting Lean statements. The geometry, Hodge–Riemann argument and full index theorem remain written mathematics. This study supplies no physical measurement or derivation of spacetime from observer assumptions.',11.5,15,8)
para('Sources are linked at the steps that use them, including Timorin (1999), Izmestiev (2010), Izmestiev and Schlenker (2010), Glickenstein (2011), and Dittrich, Kamiński and Steinhaus (2014). Prepared with AI assistance. All calculations are open to independent review.',10.8,14,2,'S',muted)
finish()
C.save()
