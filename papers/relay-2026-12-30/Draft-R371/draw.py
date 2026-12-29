"""Generate two vector illustrations in the working directory."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

ink="#152D3B"
muted="#4C626B"
sea="#006D67"
rust="#A64D21"
pale="#EEF4F2"
def box(x,y,w,h,col,r=2):
    c.setFillColor(HexColor(col))
    c.roundRect(x,y,w,h,r,fill=1,stroke=0)
def label(x,y,msg,size=11,col=ink,bold=False,mid=False):
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    c.setFillColor(HexColor(col))
    (c.drawCentredString if mid else c.drawString)(x,y,msg)
def init(name,h,title):
    global c
    c=Canvas(name+'.pdf',pagesize=(520,h),invariant=1)
    c.setTitle(title)
    c.setAuthor("Daniel John Murray")
    box(0,0,520,h,pale,7)
init('figure',169,'Two sources with identical clock readings')
label(15,145,"Two possible causes of the same reading",15,ink,True)
for x,msg in [(121,"Source"),(275,"Clock drop on every link"),(448,"Pulse response")]:
    label(x,119,msg,11,muted,True,True)
for y,name,col,num,p in [(78,"A",sea,"1","0%"),(44,"B",rust,"1/2","35.94%")]:
    label(17,y+5,"Model "+name,12,col,True)
    label(121,y+5,num,14,col,True,True)
    for i in range(8):
        x=181+i*24
        box(x,y,21,20,"#D7E4E1")
        label(x+10.5,y+6,"1",11,ink,True,True)
    label(448,y+5,p,14,col,True,True)
label(15,15,"Static response per unit of loading. The last column is the chance of an excitation after a local pulse.",10.6,muted)
c.showPage()
c.save()
init('band',152,'The silent middle')
label(16,128,"A clock can miss a change that the material carries",14,ink,True)
label(16,109,"Clock drop per link, divided by the transferred source strength",11,muted)
x0=47
for i in range(32):
    x=x0+14*i
    box(x,42,12,48 if i<12 or i>=20 else 2,sea if i<12 or i>=20 else rust,1)
for x,name in [(x0+84,"Left 3/8"),(x0+224,"Silent 1/4"),(x0+364,"Right 3/8")]:
    label(x,21,name,11,ink,True,True)
label(23,83,"2",12,sea,True)
label(23,40,"0",12,rust,True)
c.showPage()
c.save()
