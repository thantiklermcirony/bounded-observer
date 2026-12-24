"""A directed derivative enclosure over the entire coupling range."""
from cert import (F, Jet, asbox, graph, Ball, N, d, k, start, box_step, unit,
                  zero, mu, bounded, inverse,root)
class Tangent:
    def __init__(self,x,dx):
        self.x,self.dx=x,dx
    def __neg__(self):return Tangent(-self.x,-self.dx)
    def __add__(self,t):
        if isinstance(t,Tangent):return Tangent(self.x+t.x,self.dx+t.dx)
        return Tangent(self.x+t,self.dx)
    __radd__=__add__
    def __sub__(self,t):return self+-t
    def __rsub__(self,t):return -self+t
    def __mul__(self,t):
        if isinstance(t,Tangent):return Tangent(self.x*t.x,self.dx*t.x+self.x*t.dx)
        return Tangent(self.x*t,self.dx*t)
    __rmul__=__mul__
    def inv(self):
        g=self.x.inv()
        return Tangent(g,-self.dx*g*g)
size=8+2*N+5
def build(parameter,axis):
    graph.clear()
    Y=[Jet() for _ in range(2*size)]
    vls=[Tangent(u,v) for u,v in zip(Y[:size],Y[size:])]
    a,b,r,h,i,j,f,m=vls[:8]
    const=Y[0]*0
    eta=Tangent(const+parameter,const+int(axis=='eta'))
    u,v=vls[8:8+N],vls[8+N:8+2*N]
    e,B,g,C,L=vls[-5:]
    theta=h+i+j
    K=sum(x*x*q for x,q in zip(v,d))
    W=sum(x*x*(q*l*l) for x,q,l in zip(u,d,k))*b
    D=W*a*eta
    p=m*(1+D).inv()
    Z=a*F(1,96)
    finv=f.inv()
    Y2=r*r*finv*finv*F(1,96)
    dust=r*(F(3,4)*mu)
    speed=b*(1-p*p*a*eta*finv)
    damp=p-theta
    rb=f*W*F(3,2)
    rc=D*p*p*F(3,2)
    rhs=[-2*h*a,-2*i*b,-theta*r,
       -theta*h+(f*Z+a*F(1,5))*F(3,2)+dust,
       -theta*i+rb+dust,-theta*j+rc+dust,
       -p*f,-theta*m-f*(Y2+K-Z-W)*F(1,2)]+v+[damp*x-speed*y*(l*l) for x,y,l in zip(v,u,k)]
    rhs.extend([rb*r.inv(),e*r,rc*r.inv(),g*r,j])
    jetsout=[w.x for w in rhs]+[w.dx for w in rhs]
    def jets(state,order):
        for w,x0 in zip(Y,state):w.a[:]=[x0]
        for coeff,op in graph:coeff.clear()
        for n in range(order):
            for coeff,op in graph:coeff.append(op(n))
            for w,z in zip(Y,jetsout):w.a.append(z.a[n]/(n+1))
        return [w.a[:] for w in Y]
    return jets
def enclose(lo,hi,steps=48,order=10,axis='eta',xi=(0,0)):
    jets=build(Ball(asbox(lo).lo,asbox(hi).hi),axis)
    y=start()+[zero]*(size+1)
    L,U=xi
    y[5]=y[5]+Ball(asbox(L).lo,asbox(U).hi)
    q=F(4,3)*(F(607,1920)+F(1,12))
    y[7]=Ball(root(F(217,9000)+q*L).lo,root(F(217,9000)+q*U).hi)
    if axis=='shear':
        y[size+5]=asbox(1)
        y[size+7]=inverse(y[7])*q/2
    yy=[]
    for n in range(steps):
        y,tube=box_step(y,asbox(F(6,25*steps)),order,jets)
        assert all(z.lo>0 for z in tube[:8])
        if (n+1)*12==5*steps:yy.extend([y[size-1],y[-1]])
    assert len(yy)==2
    return y[size-1],y[-1],*yy
def forward(eta):
    value,*_=enclose(eta,eta)
    center=F(value.lo+value.hi,2*unit)
    assert value.hi-value.lo < 2*unit*F('1e-12')
    return center
def fit(reading):
    # Reading and iterates are rational. Invert the monotone curve by
    # bisection, using directed evaluations and a stop on uncertain sign.
    a,b=F(0),F(12)
    for _ in range(14):
        m=(a+b)/2
        s=forward(m)
        if abs(s-reading)<=F('1e-12'):
            a=b=m
            break
        if s<reading:a=m
        else:b=m
    return (a+b)/2
if __name__=='__main__':
    M=F('0.00005')
    for steps,order in ((48,10),(60,9)):
        for axis in ['eta','shear']:
            for lo in (0,4,8):
                v,g,t,h=enclose(lo,lo+4,steps,order,axis,(-M,M))
                print(steps,order,axis,lo,lo+4,h.show(12),g.show(12))
                if axis=='eta':
                    assert bounded(h,F('4.6e-8'),F('5.3e-8'))
                    assert bounded(g,F('5.1e-7'),F('8.2e-7'))
                else:
                    assert bounded(h,F('.097'),F('.098'))
                    assert bounded(g,F('.224'),F('.226'))
    marks=[]
    for eta,x in [(0,0),(12,0),(0,M),(6,0)]:
        v,_,t,_=enclose(eta,eta,xi=(x,x))
        print(eta,x,'log stretch',t.show(12),v.show(12))
        marks.append(v)
    assert marks[0].hi<marks[1].lo<marks[1].hi<marks[2].lo
    reading=F('0.01891809539')
    assert bounded(marks[3],reading-F('1e-8'),reading+F('1e-8'))
    estimate=fit(reading)
    assert abs(estimate-6)<F('.021')
    print('Calibrated example',reading,'estimate',estimate)
    print('PASS')
