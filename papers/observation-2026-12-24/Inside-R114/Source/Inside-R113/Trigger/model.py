"""R113. Validated evolution to each density trigger, including parameter sensitivities."""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Source/Inside-R112/Meter'))
from cert import (F, Jet, asbox, graph, Ball, N, d, k, start, box_step, unit,
                  zero, mu, bounded, inverse,root)
class Series:
    def __init__(self,*vs):self.a=vs
    def __neg__(self):return Series(*(-v for v in self.a))
    def __add__(self,t):
        if isinstance(t,Series):return Series(*(a+b for a,b in zip(self.a,t.a)))
        return Series(self.a[0]+t,*self.a[1:])
    __radd__=__add__
    def __sub__(self,t):return self+-t
    def __rsub__(self,t):return -self+t
    def __mul__(self,t):
        if isinstance(t,Series):
            return Series(*(sum(self.a[j]*t.a[m-j] for j in range(m+1)) for m in range(len(self.a))))
        return Series(*(v*t for v in self.a))
    __rmul__=__mul__
    def inv(self):
        z=self.a[0].inv()
        out=[z]
        for m in range(1,len(self.a)):
            out.append(-z*sum(self.a[j]*out[m-j] for j in range(1,m+1)))
        return Series(*out)

w1,w2=F(1,20),F(23,200)
B=F(1,4096)
xiMax=F('0.00005')
w3=F(1,40)
size=8+2*N+5
def build(parameter,axis,first,order,load=B):
    graph.clear()
    Y=[Jet() for _ in range((order+1)*size)]
    vls=[Series(*Y[i::size]) for i in range(size)]
    a,b,r,h,i,j,f,m=vls[:8]
    const=Y[0]*0
    eta=Series(const+parameter,*[const+int(axis=='eta' and i==1) for i in range(1,order+1)])
    u,v=vls[8:8+N],vls[8+N:8+2*N]
    s,t,J,K2,K3=vls[-5:]
    amount=Series(const+load,*[const+int(axis=='load' and i==0)*B for i in range(order)])
    theta=h+i+j
    K=sum(x*x*q for x,q in zip(v,d))
    W=sum(x*x*(q*l*l) for x,q,l in zip(u,d,k))*b
    D=W*a*eta
    p=m*(1+D).inv()
    Z=a*F(1,96)
    finv=f.inv()
    Y2=r*r*finv*finv*F(1,96)
    start1=(1-s*(1/w1)) if first<=1 else s*0
    start2=1-s*(1/w2)
    start3=(1-s*(1/w3)) if first==0 else s*0
    rate1=start1*start1
    rate2=start2*start2
    M=1+(rate1+rate2-2)*amount
    pressure=(start1*(2/w1)+start2*(2/w2))*amount
    fluid=r*(F(3,4)*mu)*(M-pressure)
    speed=b*(1-p*p*a*eta*finv)
    damp=p-theta
    rb=f*W*F(3,2)
    rc=D*p*p*F(3,2)
    invth=theta.inv()
    rhs=[-2*h*a,-2*i*b,-theta*r,
       -theta*h+(f*Z+a*F(1,5))*F(3,2)+fluid,
       -theta*i+rb+fluid,-theta*j+rc+fluid,
       -p*f,-theta*m-f*(Y2+K-Z-W)*F(1,2)]+v+[damp*x-speed*y*(l*l) for x,y,l in zip(v,u,k)]
    rhs=[g*invth for g in rhs]
    rhs.extend([s*0+1,invth,rate1*invth,rate2*invth,start3*start3*invth])
    jetsout=[w.a[j] for j in range(order+1) for w in rhs]
    def jets(state,order):
        for w,x0 in zip(Y,state):w.a[:]=[x0]
        for coeff,op in graph:coeff.clear()
        for n in range(order):
            for coeff,op in graph:coeff.append(op(n))
            for w,z in zip(Y,jetsout):w.a.append(z.a[n]/(n+1))
        return [w.a[:] for w in Y]
    return jets
def enclose(lo,hi,mesh=2,order=9,degree=1,axis='eta',xi=(-xiMax,xiMax),load=B):
    assert degree in (0,1,3)
    y=start()+[zero]*(size*degree+1)
    assert axis in ('eta','shear','load')
    L,U=xi
    y[5]=y[5]+Ball(asbox(L).lo,asbox(U).hi)
    q=F(4,3)*(F(607,1920)+F(1,12))
    y[7]=Ball(root(F(217,9000)+q*L).lo,root(F(217,9000)+q*U).hi)
    if axis=='shear' and degree:
        y[size+5]=asbox(1)
        for n in range(1,degree+1):
            z=asbox(q) if n==1 else zero
            y[n*size+7]=inverse(y[7])*(z-sum(y[m*size+7]*y[(n-m)*size+7] for m in range(1,n)))/2
    ans=[]
    for first,M in [(0,5),(1,5),(2,13)]:
        jets=build(Ball(asbox(lo).lo,asbox(hi).hi),axis,first,degree,load)
        for _ in range(mesh*M):
            y,tube=box_step(y,asbox(F(1,200*mesh)),order,jets)
            assert all(z.lo>0 for z in tube[:8])
        s=[w3,w1,w2][first]
        assert y[size-5].lo<=s*unit<=y[size-5].hi
        assert bounded(y[size-4], [F('.05'),F('.10'),F('.24')][first], [F('.06'),F('.11'),F('.26')][first])
        # Energy constraint evaluated independently at the fixed event.
        a,b,r,h,i,j,f,m=y[:8]
        u,v=y[8:8+N],y[8+N:8+2*N]
        energy=sum(x*x*q for x,q in zip(v,d))
        W=sum(x*x*(q*l*l) for x,q,l in zip(u,d,k))*b
        D=Ball(asbox(lo).lo,asbox(hi).hi)*W*a
        P=m*inverse(1+D)
        source=mu*r*(1+load*((1-s/w2)**2+max(0,1-s/w1)**2-2))
        rho=source+(m*P+f*(r*r*inverse(f*f)/96+energy+W+a/96)+a/5)/2
        constraint=h*i+i*j+j*h-F(3,2)*rho
        assert constraint.lo<=0<=constraint.hi
        idx=[1,3,2][first]
        ans.append([y[(n+1)*size-idx] for n in range(degree+1)])
    return ans[1:]+ans[:1]
