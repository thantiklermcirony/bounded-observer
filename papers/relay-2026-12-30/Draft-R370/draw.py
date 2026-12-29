"""Run in a build directory with ReportLab, then compile Boundary.tex twice."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

c=Canvas("figure.pdf",pagesize=(520,170),invariant=1)
c.setTitle("The first disagreement")
c.setAuthor("Daniel John Murray")
sea="#006D67"
ink="#152D3B"
rust="#A64D21"
muted="#526872"
def words(x,y,msg,col=ink,size=12,bold=False,centre=False):
    c.setFillColor(HexColor(col))
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    (c.drawCentredString if centre else c.drawString)(x,y,msg)
def box(x,y,w,h,col,r=3):
    c.setFillColor(HexColor(col))
    c.roundRect(x,y,w,h,r,fill=1,stroke=0)
box(0,0,520,170,"#F0F5F3",8)
words(14,147,"Which starting states still give only yes?",ink,15,True)
for i,s in enumerate(["First read","Second read","Third read"]):
    words(168+i*99,123,s,muted,11,True,True)
words(468,123,"All yes",muted,11,True,True)
for row,(name,col,sets) in enumerate([("Detector A",sea,[(0,1),(0,),(0,)]),("Detector B",rust,[(2,3),(2,),()])]):
    y=86-row*38
    words(14,y+6,name,col,12,True)
    for i,states in enumerate(sets):
        x=129+i*99
        for j in range(4):
            box(x+20*j,y,18,22,col if j in states else "#DCE4E2")
            words(x+20*j+9,y+7,str(j),"#FFFFFF" if j in states else "#687D82",11,j in states,True)
    words(468,y+5,"1 / 4" if not row else "0",col,15,True,True)
words(14,16,"One forward wait fixes 0 and cycles 1 to 2, 2 to 3, 3 to 1. Each start is equally likely.",muted,11)
c.showPage()
c.save()
