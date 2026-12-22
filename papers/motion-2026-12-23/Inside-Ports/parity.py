"""Parity test with a narrow pair alternative, a broad hidden alternative, and exact binomial arithmetic."""
from fractions import Fraction as Q
from math import pi, sqrt, comb, prod
from itertools import product
import numpy as np

T=(1,sqrt(2)/4,sqrt(3)/4)
words=list(product((1,-1),repeat=3))
z=np.array(list(map(prod,words)))
p=(1+.5*z)/8
goal=z/4
pair=np.array([(a*b+c)/4 for a,b,c in words])
def phase(t,x):
    return np.exp(2j*pi*t*x)

def gadget(g):
    assert g>0
    # In each data row the helper holds one bit. The diagonal offset is data-only.
    H=[];w=[];hi=[]
    for a,b,c in words:
        r=1-c/2
        D=4*g*g/r-r
        base=(1+a*b)/2-c/4
        mat=np.array([[base,g*(a+b)],[g*(a+b),base+D]])
        H.append(mat)
        if a==b:
            w.append(r*r/(4*g*g+r*r));hi.append(base+4*g*g/r)
        else:
            w.append(0);hi.append(base+D)
    return np.array(H),np.array(w),np.array(hi)

def fidelity(t,g=None):
    if g is None:return abs(p@phase(t,pair-goal))**2
    H,w,hi=gadget(g)
    return abs(p@(1-w+w*phase(t,hi-goal)))**2

def check_trial():
    assert abs(p.sum()-1)<1e-13 and np.isclose(p[z==1].sum(),.75)
    assert np.allclose(goal,(np.log(p)-np.mean(np.log(p)))/(2*np.log(3)))
    assert np.allclose((np.log(p)-np.mean(np.log(p)))/(2*np.log(3)),z/4)
    # Projection of the frequency vector on the pair subspace with the physical weights.
    rows=np.array([[1,a,b,c,a*b,a*c,b*c] for a,b,c in words])
    assert np.array_equal(z@rows,np.zeros(7))
    fit=np.linalg.lstsq(rows*np.sqrt(p[:,None]),goal*np.sqrt(p),rcond=None)[0]
    assert np.allclose(rows@fit,1/8)
    assert abs(p@((goal-rows@fit)**2)-3/64)<1e-13
    print('Frequency residual squared 3/64. Pair ceiling on average pass 15/16.')
    assert max(pair)-min(pair)==1
    assert abs(fidelity(1)-1)<1e-13
    print('Pair width 1, pass rates',' '.join('%.9f'%fidelity(t) for t in T))
    print('Pair average %.9f'%np.mean([fidelity(t) for t in T]))
    for g in [1,2,4,8,16,32]:
        H,w,hi=gadget(g)
        e,U=np.linalg.eigh(H)
        assert min(np.linalg.eigvalsh(H).ravel())>=-.25000001
        # Prove by a basis expansion that every term touches at most two physical bits.
        full=np.zeros((16,16))
        for k,m in enumerate(H):full[2*k:2*k+2,2*k:2*k+2]=m
        X=np.array([[0.,1],[1,0]]);Y=np.array([[0.,-1j],[1j,0]]);Z=np.diag([1.,-1.])
        for labs in product(range(4),repeat=4):
            if sum(i!=0 for i in labs)<3:continue
            M=np.ones((1,1))
            for i in labs:M=np.kron(M,[np.eye(2),X,Y,Z][i])
            assert abs(np.trace(M@full))/16<1e-10
        for t in (*T,*np.arange(101)/100):
            val=abs((p@(((U[:,0,:]**2)*phase(t,e)).sum(axis=1)*phase(-t,goal))))**2
            assert abs(val-fidelity(t,g))<1e-10
            assert val+1e-11>=(1-2*p@w)**2
        width=max(hi[w>0])-min(goal)
        assert abs(width-(1+8*g*g))<1e-10
        print('Helper g',g,'occupied width %.0f'%width,'minimum guarantee %.9f'%((1-2*p@w)**2),
            'passes',' '.join('%.9f'%fidelity(t,g) for t in T))
    print('All 4-bit gadget coefficients of weight above two vanish within 1e-10.')

def binom(n,k,p0):
    return sum(comb(n,i)*p0**i*(1-p0)**(n-i) for i in range(k+1))

def sample():
    # Independent runs, schedule chosen independently/uniformly per trial, no lost trials removed.
    for n,k in [(384,9),(512,12)]:
        null=Q(1,16)-Q(1,200)
        alt=Q(1,100)
        x=binom(n,k,null)
        y=1-binom(n,k,alt)
        print(n,'runs, at most',k,'failures. False flag <= %.10f, miss <= %.10f'%(float(x),float(y)))
        if n==512:assert max(x,y)<Q(1,250)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check_trial()
    sample()
