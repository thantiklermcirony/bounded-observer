"""Critical-scale and rare-mode tests. All calculations are synthetic."""
from fractions import Fraction as F
from math import log, exp, cosh, sinh
import numpy as np
from scipy.linalg import expm
from screen import adj, tr, hs, effect, check, bounds, close, le

def pair(l,plus):
    u=l*l
    v=u*u/3
    a=np.diag([v,-v,0.])-(u+v)*np.eye(3)
    a[0,1]=2*u
    return a if plus else a.T

def formula(l,t,plus):
    u=l*l
    v=u*u/3
    a=t*v
    b=2*t*u*(sinh(a)/a if a else 1)
    z=1+2*cosh(2*a)+b*b
    p=(exp(2*a)+(b*b if plus else 0))/z
    return log(2)*(p-1/3),z*exp(-2*t*(u+v))/3

def row(l,plus):
    A=pair(l,plus)
    Q=effect(3)
    K=expm(A/8)
    M,X,d=check([K],Q)
    q=tr(Q@(A+adj(A))).real
    close(q,2*log(2)*l**4/9)
    for i in range(9):
        c,s=formula(l,i/8,plus)
        close(s,tr(X[i]))
        close(c*s,M[i])
    gram,simple=bounds(K)
    pred=(6*M[4]-8*M[2])/q
    error=32*np.linalg.norm(Q,2)*simple/q
    le(abs(pred-M[8]/q),error)
    return [c/q,s,pred,error,M[8]/q]

def poly_mul(p,r):
    t=[0]*(len(p)+len(r)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(r):
            t[i+j]+=a*b
    return t

def poly(p,x):
    return sum(c*x**i for i,c in enumerate(p))

def exact():
    a=F(1,2)
    for m in range(2,11):
        p=[1,-2,1]
        for k in range(1,m):p=poly_mul(p,[-1,2**k])
        assert sum(p)==sum(i*c for i,c in enumerate(p))==0
        for j in range(m):assert poly(p,a**j)==0
        assert poly(p,a**m)!=0
    p=poly_mul([1,-2,1],poly_mul([-1,2],[-1,4]))
    s=sum(c for c in p if c>0)
    assert sum(-c for c in p if c<0)==s
    gap=poly(p,a**4)
    print("Integer pair",p,"modes per label",s,"raw gap",gap)
    assert poly(p,F(1,2))==poly(p,F(1,4))==0 and gap
    for N in (s,100,1000,10000):
        def sums(k):
            return (sum(max(c,0)*a**(k*j) for j,c in enumerate(p)),
                    sum(max(-c,0)*a**(k*j) for j,c in enumerate(p)))
        def probability(k,side):
            x,y=sums(k)
            return (N-s+(x if side else y))/(3*N-2*s+x+y)
        for k in range(3):assert probability(k,True)==probability(k,False)
        print("N %5d   N times clock gap %.9f"%(N,log(2)*N*(probability(4,True)-probability(4,False))))
    # Noncommuting labels via a continuously tilted projector.
    for times in [[.12, .4], [np.sqrt(2)/3, np.pi/5, .88]]:
        p=[1,-2,1]
        for t in times:p=poly_mul(p,[-exp(-t),1])
        C=2*max(map(abs,p))
        m=len(p)-1
        L=np.diag([-i/2 if i<=m else 0 for i in range(1,3*m+1)])
        mats=[]
        for sign in (1,-1):
            w=(1+sign*np.array(p[1:])/C)/2
            U=np.vstack([np.diag(np.sqrt(w)),np.diag(np.sqrt(1-w)),np.zeros((m,m))])
            mats.append(U@U.T)
        R=mats[0]-mats[1]
        close(np.trace(R@L),0)
        for t in times+[1.]:
            g=np.trace(R@expm(2*t*L))
            close(g,poly(p,exp(-t))/C)
            assert (abs(g)<1.e-12)==(t!=1)
    print("Exact grids m=2..10 and two real-time tilted examples passed.")

def main():
    print("l     pair   clock/q  survival  forecast/q  radius/q  raw/q")
    for l in (.6,.3,.15,.08,.04,.02,.01):
        for plus in [True,False]:
            data=row(l,plus)
            print("%.2f   %s   "%(l,"+" if plus else "-")+" ".join("%9.6f"%x for x in data))
            if l==.01:le(abs(data[0]-(5 if plus else -1)),1.e-6)
    exact()

if __name__=="__main__":main()
