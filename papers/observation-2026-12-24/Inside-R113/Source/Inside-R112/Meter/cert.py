"""R112. Validated nonlinear evolution. Integer interval Taylor arithmetic.
The arithmetic and truncated-power-series primitives are from R111."""
from fractions import Fraction as F
from math import comb,isqrt
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Source/Inside-R111/Meter'))
from intervals import (Ball,asbox,unit,inverse,cover,widen,bounded,Jet,graph,zero)
def root(y):
    t=F(y)*unit**2
    m=isqrt(t.numerator//t.denominator)
    return Ball(m,m+1)
N=7
nu=F(1,10)
mu=F(1,1000)
d=[F(comb(12,6+j)*(2 if j else 1),4096) for j in range(N)]
k=[10*j for j in range(N)]
assert sum(d)==1
def start():
    y=list(map(asbox,[F(1,4),F(1,3),F(1,6),F(607,1920),F(1,12),F(1,12),F(1,3)]))
    assert F(607,1920)==(F(1,6)+F(9,20)+F(1,64))/2
    return y+[root(F(1,36)-(nu**2+mu)/3)]+[zero]*N+[asbox(nu)]*N+[zero]*4
def equations(eta):
    graph.clear()
    Y=[Jet() for _ in range(8+2*N+4)]
    a,b,r,h,i,j,f,m=Y[:8]
    u,v=Y[8:8+N],Y[8+N:8+2*N]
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
    rhs=[-2*h*a,-2*i*b,-theta*r,
       -theta*h+(f*Z+a*F(1,5))*F(3,2)+dust,
       -theta*i+f*W*F(3,2)+dust,
       -theta*j+D*p*p*F(3,2)+dust,
       -p*f,-theta*m-f*(Y2+K-Z-W)*F(1,2)]+v+[damp*x-speed*y*(l*l) for x,y,l in zip(v,u,k)]
    rhs.extend([a*0+1,r,Y[-4]*r,j])
    def jets(state,order):
        for w,x0 in zip(Y,state):w.a[:]=[x0]
        for coeff,op in graph:coeff.clear()
        for n in range(order):
            for coeff,op in graph:coeff.append(op(n))
            for w,g in zip(Y,rhs):w.a.append(g.a[n]/(n+1))
        return [w.a[:] for w in Y]
    return jets
def box_step(y,H,order,jets):
    tube=[widen(x) for x in y]
    span=Ball(0,H.hi)
    for _ in range(50):
        vals=jets(tube,1)
        ext=[a+span*g[1] for a,g in zip(y,vals)]
        if all(x.inside(t) for x,t in zip(ext,tube)):break
        tube=[t if x.inside(t) else widen(cover(x,t)) for x,t in zip(ext,tube)]
    else:raise ArithmeticError('first-exit inclusion')
    top=jets(tube,order)
    bottom=jets(y,order-1)
    end=[]
    for w,g in zip(top,bottom):
        x=w[-1]
        for coef in reversed(g):x=x*H+coef
        end.append(x)
    return end,tube
def verify(y,eta,end=False):
    a,b,r,h,i,j,f,m=y[:8]
    u,v=y[8:8+N],y[8+N:8+2*N]
    K=sum(x*x*q for x,q in zip(v,d))
    W=sum(x*x*(q*l*l) for x,q,l in zip(u,d,k))*b
    D=W*a*eta
    p=m*inverse(1+D)
    Z=a*F(1,96)
    finv=inverse(f)
    Y2=r*r*finv*finv/96
    alpha=eta*p*p*a*finv
    beta=5*eta*p*p*W
    gamma=eta*K*a
    assert all(t.lo>0 for t in y[:8])
    assert f.lo*4>unit
    if end:
        rho=r*mu+(m*p+f*(Y2+K+Z+W)+a/5)/2
        C=h*i+i*j+j*h-rho*F(3,2)
        assert C.lo<=0<=C.hi,C.show(12)
        return C
    assert sum(q*max(abs(t.lo),abs(t.hi)) for q,t in zip(d,u))<unit*F('.1')
    return max((alpha+gamma).hi,(alpha+beta+3*alpha*beta).hi)
def reading(y,dist=F('.003')):
    val=zero
    for u,l,q in zip(y[8:8+N],k,d):
        radius=asbox((dist*l)**2/2)
        cos=Ball(unit-radius.hi,unit)
        val+=q*(-1)**(l//10)*cos*u
    return val
def solve(eta,mesh=1,order=12):
    jets=equations(eta)
    y=start()
    verify(y,eta,True)
    best=0
    all_obs=[]
    maxerr=0
    marks=[y[-3:]]
    t=F(0)
    for count,ms in [(111*mesh,F(5,mesh)),(20*mesh,F(1,2*mesh)),(7*mesh,F(5,mesh))]:
        H=asbox(ms/1000)
        for _ in range(count):
            y,tube=box_step(y,H,order,jets)
            t+=ms/1000
            assert y[-4].lo<=t*unit<=y[-4].hi
            best=max(best,verify(tube,eta))
            res=verify(y,eta,True)
            maxerr=max(maxerr,res.hi,-res.lo)
            if ms<1:all_obs.append(reading(tube))
            if (10*t).denominator==1:marks.append(y[-3:])
    assert len(marks)==7 and t==F(3,5)
    band=Ball(min(t.lo for t in all_obs),max(t.hi for t in all_obs))
    print(eta,order,'X',band.show(10),'cone bound',Ball(0,best).show(5),'residual',Ball(0,maxerr).show(14))
    print('At t=0.6',*[t.show(9) for t in y[:8]])
    assert best<unit//4 and maxerr*10**10<unit
    lo,hi=(F(".0112"),F(".0126")) if eta==0 else (F(".0080"),F(".0094"))
    assert bounded(band,lo,hi)
    return band,marks
def contrast(marks,err):
    values=[]
    u=asbox(err)
    noise=Ball(-u.hi,u.hi)
    for s,t in zip(marks,marks[1:]):
        R,J,C=[b-a+noise*2 for a,b in zip(s,t)]
        values.append((J*inverse(R),C*inverse(R)))
    def slope(n):
        (x,y),(a,b)=values[n:n+2]
        return (b-y)*inverse(a-x)
    return slope(1)-slope(4)
if __name__=='__main__':
    for mesh,order in [(1,12),(2,11)]:
        for eta in [0,12]:
            band,marks=solve(eta,mesh,order)
            for error in (0,F("1e-8"),F("1e-7")):
                D=contrast(marks,error)
                print("Ruler estimate",error,D.show(10))
                if error<=F("1e-8"):
                    if eta==0:assert bounded(D,F("-.00009"),F(".00009"))
                    else:assert bounded(D,F(".00137"),F(".00155"))
                else:assert bounded(asbox(F('.00073')),F(D.lo,unit),F(D.hi,unit))
    print('PASS')
