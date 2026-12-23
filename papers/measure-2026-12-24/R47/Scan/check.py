"""Reconstruct what the two-source phase experiment actually identifies."""
import math
from itertools import product
from fractions import Fraction as F
import numpy as np

def sinc(x):
    return math.sin(math.pi*x)/(math.pi*x) if x else 1.

def coefficients(n,uniform=False):
    # condition on the orientation 01. Each orientation pair contributes twice.
    if uniform:
        return {(i,j):F(1,n*n) for i,j in product(range(n),repeat=2)}
    h={}
    for a,c in product(range(1<<n),repeat=2):
        z=a^c
        if z and not a&(z&-z):
            pair=a.bit_count(), c.bit_count()-1
            h[pair]=h.get(pair,0)+1
    assert len(h)==n*n
    return {k:F(v,sum(h.values())) for k,v in h.items()}

def defect(w,Y,x,tag,u,v):
    return sum(float(h)*(1-sinc(Y[2+i+j+x]-tag[x]-u[i]-v[j])) for (i,j),h in w.items())

def fringe(n,Y,x,tag,u,v,theta):
    # Direct dense array with one block per total load, in the bare bit basis.
    m=1<<n
    size=m*m
    state=np.zeros(size,complex)
    rotations=np.empty(size,complex)
    swap=np.zeros((size,size),complex)
    pu,pv=[0]+list(np.cumsum(u)),[0]+list(np.cumsum(v))
    for a,c in product(range(m),repeat=2):
        i,j=a.bit_count(),c.bit_count()
        k=a*m+c
        state[k]=np.exp(1j*theta*(pu[i]-pv[j]))/m
        rotations[k]=np.exp(1j*theta*(Y[1+i+j+x]-tag[x]))
        for l in range(n):
            if ((a>>l)&1)!=((c>>l)&1):
                if ((a>>l)&1)==0:
                    swap[(a^(1<<l))*m+(c^(1<<l)),k]=1
                break
    X=swap+swap.T
    J=1j*(swap-swap.T)
    # Re X/cos and complementary Y/sin settings, geometry and body separate.
    c=np.vdot(state,rotations.real*(X@state)).real
    s=np.vdot(state,rotations.imag*(J@state)).real
    direct=np.vdot(state,rotations*(swap@state))
    assert abs(c+s-2*direct.real)<1e-12
    return (c+s)/(1-1/m)

def equations(n):
    # Unknowns Y(2),...,Y(2n+1), tag[0:2], u, v.
    rows=[]
    for x,i,j in product(range(2),range(n),range(n)):
        r=[0]*(4*n+2)
        r[x+i+j]=1
        r[2*n+x]=r[2*n+2+i]=r[3*n+2+j]=-1
        rows.append(r)
    # exact rank by integer row elimination
    count=0
    for col in range(4*n+2):
        pivot=next((j for j in range(count,len(rows)) if rows[j][col]),None)
        if pivot is None:continue
        rows[count],rows[pivot]=rows[pivot],rows[count]
        r=rows[count]
        for j in range(count+1,len(rows)):
            t=rows[j]
            if t[col]:rows[j]=[r[col]*a-t[col]*b for a,b in zip(t,r)]
        count+=1
    return count

def check():
    for n in range(2,12):
        assert equations(n)==4*n-2
    rng=np.random.default_rng(47)
    for n in (2,3,4):
        w=coefficients(n)
        for _ in range(10):
            u,v=rng.uniform(-3,3,(2,n))
            tag=rng.normal(size=2)
            Y=rng.normal(size=2*n+3)
            theta=rng.uniform(-math.pi,math.pi)
            for x in (0,1):
                got=fringe(n,Y,x,tag,u,v,theta)
                expected=sum(float(q)*math.cos(theta*(Y[2+x+i+j]-tag[x]-u[i]-v[j]))
                             for (i,j),q in w.items())
                assert abs(got-expected)<1e-12
    print('60 dense phase comparisons, exact calibration ranks through n=11 passed.')
    n=8
    w=coefficients(n)
    balanced=coefficients(n,True)
    print('n=8 minimum weight (all matches, balanced)',min(w.values()),min(balanced.values()))
    tag=[2,3]
    f=list(range(n))
    print('Model / binary success / scan deficit / equal-load scan deficit')
    for name,fn in [
        ('square root, squared readout',lambda e:e),
        ('power .51, squared readout',lambda e:e**1.02),
        ('linear, squared readout',lambda e:e**2),
        ('odd congruence alias',lambda e:e+2*(e//5)),
        ('linear, linear readout',lambda e:e),
        ('one rare endpoint changed',lambda e:e+2*(e==2))]:
        Y=[fn(e) for e in range(2*n+2)]
        binary=(1+(1-2**(-n))*sum(float(q)*math.cos(math.pi*(Y[2+x+i+j]-tag[x]-i-j))
                                  for x in range(2) for (i,j),q in w.items())/2)/2
        d=sum(defect(w,Y,x,tag,f,f) for x in (0,1))/2
        b=sum(defect(balanced,Y,x,tag,f,f) for x in (0,1))/2
        print('%-31s %.10f %.10g %.10g'%(name,binary,d,b))
        if name.startswith(('linear, squared','odd congruence')):
            assert d>.1 and abs(binary-(1-2**(-n-1)))<1e-12
    for n in range(2,14):
        h=coefficients(n,True)
        for _ in range(30):
            u,v=rng.normal(0,.0003,(2,n))+np.arange(n)
            tag=rng.normal(0,.0003,2)+np.array([2.,3.])
            Y=(np.arange(2*n+2)+rng.normal(0,.0003,2*n+2))
            eps=sum(defect(h,Y,x,tag,u,v) for x in (0,1))/2
            assert 3*eps*n*n<1
            err=max(abs(np.diff(Y[2:])-np.diff(tag)[0]))
            assert err<=n*math.sqrt(6*eps)+1.e-10
    print('360 tests with unknown nuisance calibrations passed.')

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    check()
