"""Directed Taylor enclosures for two positive null streams plus the material."""
from fractions import Fraction as F
import intervals as q
u=q.unit
box=q.box
eps=F('1e-8')
amp=F('0.3')
def sweep(sign,N,order):
    data=q.start(sign,2*eps,eps)
    hits=[]
    boxes=[]
    def visit(state):
        boxes.append(state)
    def inspect(state,left,right):
        z,t,p,x,v,w,b,U,E,B,L,J,R,D=state
        if left.lo<=box(F("4.77")).hi and right.hi>=box(F("4.75")).lo:
            h=4*z*(1-z)
            delta=-amp*h*h*h*x*(x*x-1)*D
            assert sign==-1 and q.bounded(delta,F(".0004"),F(".0011")),delta.show()
            hits.append(delta)
    step=box((1-2*eps)/N)
    for _ in range(N):
        left=data[1]
        data,_=q.advance("active",amp,data,step,1,order,visit=visit)
        inspect(boxes.pop(),left,data[1])
    stop=data[1]
    assert data[0].lo<=u<=data[0].hi
    if sign==1:
        assert stop.hi<box(F("4.75")).lo and not hits
    else:
        assert stop.lo>box(F("4.77")).hi and stop.hi<box(F("4.91")).lo and hits
    print("N",N,"order",order,"sign",sign,"exit area",stop.show())
    if hits:
        bound=q.Ball(min(x.lo for x in hits),max(x.hi for x in hits))
        print("Overlapping boxes",len(hits),"early H0-H",bound.show(10))
    end=F("5.2")
    final,minimum=q.advance('free',amp,data,end-stop,N//5,order)
    assert minimum>0 and final[1].lo*5<=26*u<=final[1].hi*5
    print("At 5.2 R",final[12].show(),"stretch",final[10].show())
print("lambda",q.load,"beta",q.beam)
for n,d in [(200,10),(256,11)]:
    for s in (1,-1):sweep(s,n,d)
print('PASS')
