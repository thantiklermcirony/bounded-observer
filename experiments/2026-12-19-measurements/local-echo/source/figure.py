"""Optional vector artwork for the paper. Requires reportlab."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as H
ink='#142D3C';teal='#006B64';copper='#AE481D';grey='#567481'
c=canvas.Canvas('two-stations.pdf',pagesize=(510,195))
c.setTitle('Two radius-two neighbourhoods')
def circ(x,y,r,label,col,outline=False):
    c.setFillColor(H('#FFFFFF' if outline else col));c.setStrokeColor(H(col));c.setLineWidth(1.4)
    c.circle(x,y,r,stroke=1,fill=1)
    c.setFillColor(H(col if outline else '#FFFFFF'));c.setFont('Helvetica-Bold',10.5)
    c.drawCentredString(x,y-3.6,label)
for offset,name,ys,xs,pairs,ex in [
    (0,'A',[0,1],[2,3,0,1,4,5],[(2,3,1),(4,5,1)],[2,2,0,0,1,1]),
    (262,'B',[2,3],[4,5,7,6,2,3],[(0,1,1),(3,4,1),(2,5,2)],[1,1,0,0,1,1])]:
    c.saveState();c.translate(offset,0)
    c.setFillColor(H('#F1F6F6'));c.roundRect(0,0,248,195,7,fill=1,stroke=0)
    coord=[24+40*i for i in range(6)]
    c.setStrokeColor(H(grey));c.setLineWidth(1.2)
    for z,yr in enumerate(ys):
        yx=64+z*120
        c.line(124,172,yx,125)
        for i in range(z*2,z*2+4):c.line(yx,125,coord[i],76)
        circ(yx,125,12,'Y'+str(yr),ink)
    circ(124,172,13,name,ink)
    c.setStrokeColor(H(teal));c.setLineWidth(2.2)
    for i,j,l in pairs:
        x1,x2=coord[i],coord[j]
        if l==1:c.line(x1,76,x2,76)
        else:c.bezier(x1,76,x1+20,46,x2-22,46,x2,76)
    c.setStrokeColor(H(copper));c.setFillColor(H(copper));c.setLineWidth(1.7)
    for x,n in zip(coord,ex):
        for k in range(n):
            u=x+(k-(n-1)/2)*22
            c.line(x,76,u,32)
            c.circle(u,32,2.4,fill=1,stroke=0)
    for x,v in zip(coord,xs):circ(x,76,11,'X'+str(v),teal,True)
    c.setFillColor(H(copper));c.setFont('Helvetica-Bold',10)
    c.drawCentredString(124,10,str(sum(ex))+' OUTGOING LINKS')
    c.restoreState()
c.showPage();c.save()
