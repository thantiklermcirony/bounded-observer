"""Exact rational certificates and explicit order-three energy-respecting devices."""
from fractions import Fraction as F
from math import sqrt,isqrt
import numpy as np

def coeff(k):
    a=[1]
    for _ in range(k):a=[7*x+y+z for x,y,z in zip(a+[0,0],[0]+a+[0],[0,0]+a)]
    return a

def arrays(k):
    b=coeff(k)
    pad=[0]+b+[0]
    diag=[F(1,2)*(F(x,x+y)+F(x,x+z)) for y,x,z in zip(pad,pad[1:],pad[2:])]
    off=[F(x*y,4*(x+y)**2) for x,y in zip(b,b[1:])]
    assert 0 not in off
    return b,diag,off

def interval(h,k):
    return list(range(max(0,-h),min(3,2*k+1-h)))

def pivots(h,k,diag,off,d):
    out=[]
    for i in interval(h,k):
        val=d[i]-diag[h+i]
        if out:
            assert out[-1]>0
            val-=off[h+i-1]/out[-1]
        out.append(val)
    return out

def dot(a,b):return sum(x*y for x,y in zip(a,b))

def ceilroot(r):
    n=10**19
    a=isqrt(r.numerator*n*n//r.denominator)
    return F(a if a*a*r.denominator==r.numerator*n*n else a+1,n)

def build(k,positive):
    b,diag,off=arrays(k)
    q=[F(1,2),F(1,4),F(1,4)] if positive else [F(1,6),F(5,12),F(5,12)]
    if not positive:
        d2=diag[0]
        d1=diag[0]+off[0]/(d2-diag[1])
        d0=diag[0]+off[0]/(d1-diag[1]-off[1]/(d2-diag[2]))
        d=[d0,d1,d2]
        left=q.copy()
        plan={}
        for h in [0,-1,-2]:
            col=[F(0)]*3
            I=interval(h,k)
            piv=pivots(h,k,diag,off,d)
            assert piv[-1]==0
            col[I[0]]=left[I[0]]
            for j,i in enumerate(I[:-1]):
                col[i+1]=col[i]*piv[j]**2/off[h+i]
            left=[a-x for a,x in zip(left,col)]
            assert min(left)>=0
            plan[h]=col
        assert not any(left)
        lower=upper=dot(d,q)
        print('k',k,'negative source. Optimal payments',*(str(x) for x in d))
        for h,col in plan.items():print('  Shift',h,'input weights',*(str(x) for x in col))
    else:
        assert k==3
        plan={0:q}
        d=diag[:3]
        for i in range(2):
            d[i]+=ceilroot(off[i]*q[i+1]/q[i])
            d[i+1]+=ceilroot(off[i]*q[i]/q[i+1])
        # Below the unrounded diagonal, every nonzero shift remains feasible.
        for h in range(-2,2*k+1):
            if h!=0:assert pivots(h,k,diag,off,[x-F(2,10**19) for x in d])[-1]>0
        upper=dot(d,q)
        lower=upper-F(2,10**19)
    for h in range(-2,2*k+1):
        piv=pivots(h,k,diag,off,d)
        assert piv[-1]>=0
    assert lower<=upper<=1
    print('Internal test maximum',str(upper) if lower==upper else 'bracket width 2e-19',f'{float(upper):.10f}')
    return q,plan,d,lower,upper

def implement(k,q,plan,cap):
    b,diag,off=arrays(k);n=len(b)
    B=np.sqrt(np.array(b)/9**k)
    P=np.zeros((2*n,2*n))
    base=np.kron(B,np.ones(2)/sqrt(2))
    energies=np.add.outer(np.arange(n),np.arange(2)).ravel()
    for e in range(n+1):
        v=base*(energies==e)
        P+=np.outer(v,v)/(v@v)
    close=lambda x,y:np.testing.assert_allclose(x,y,rtol=0,atol=5e-13)
    close(P@P,P);close(energies[:,None]*P,P*energies)
    c=np.zeros((n*len(plan),3))
    charge=[]
    for a,(h,v) in enumerate(plan.items()):
        assert h<=0
        charge.extend(np.arange(n)-h)
        for j in interval(h,k):c[a*n+j+h,j]=sqrt(v[j]/q[j])
    close(c.T@c,np.eye(3))
    close(np.array(charge)[:,None]*c,c*np.arange(3))
    for theta in np.arange(17)*2*np.pi/17:
        r=np.exp(1j*theta*np.arange(2))/sqrt(2)
        x=np.sqrt(list(map(float,q)))*np.exp(1j*theta*np.arange(3))
        signals=(c@x).reshape(-1,n)
        score=sum(np.linalg.norm(P@np.kron(z,r))**2 for z in signals)
        close(score,float(cap))
        close(sum(np.linalg.norm(z)**2 for z in signals),1)
    print('  Sector isometry and actual verifier matched at 17 common phases.')

for k,positive in [(2,False),(3,False),(3,True)]:
    q,plan,d,low,high=build(k,positive)
    implement(k,q,plan,high)
