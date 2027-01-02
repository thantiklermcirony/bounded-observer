"""R583. Distinct irreducible systems with identical one-delay port channels."""
from fractions import Fraction as F
from math import comb, prod, pi, sqrt
import numpy as np

def tilts(y):
    x=(F(45,7)-4*y-F(15,14)/y)/4
    z=(F(15,14)/y-4*x)/2
    assert 8*x+4*y+2*z==F(45,7)
    assert 4*x*y+2*y*z==F(15,14)
    return x,y,z

def residue(y):
    x,y,z=tilts(y)
    return 8*x*x+4*y*y+2*z*z-F(45,14)

def seq(y):
    return F(8,15)*prod(4*u*(1-u) for u in tilts(y))

def tail(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))

def parameters():
    assert residue(F(32,100))==F(43553,3136000)
    assert residue(F(33,100))==F(-256369,2964500)
    l,h=F(32118,100000),F(32119,100000)
    assert residue(l)>0>residue(h)
    x0,_,z0=tilts(l)
    x1,_,z1=tilts(h)
    # x,y increase below 1/2, z decreases above 1/2 throughout the bracket.
    assert 0<x0<x1<F(1,2)<z1<z0<1 and h<F(1,2)
    assert F(15,56)/h**2>1 and F(15,14)/h**2>4
    assert seq(l)>F(3323,10000) and seq(h)<F(3325,10000)
    assert 1-(1-seq(l))**12>F(992,1000)
    assert 1-(1-seq(h))**11<F(99,100)
    assert tail(23,3,F(1,100))<F(1525,1000000)
    assert tail(23,3,F(32,100))>F(99046,100000)
    print('Rational bracket residual signs: + at 0.32118, - at 0.32119')
    print('Three empties on one specimen: probability between %.9f and %.9f'%(float(seq(l)),float(seq(h))))
    print('Ideal power in 12 trials above %.8f'%float(1-(1-seq(l))**12))
    print('3/23 under 0.01 event error: false positive <= %.9f, power >= %.9f'%(
        float(tail(23,3,F(1,100))),float(tail(23,3,F(32,100)))))
    for _ in range(65):
        mid=(l+h)/2
        if residue(mid)>0:l=mid
        else:h=mid
    params=list(map(float,tilts((l+h)/2)))
    print('Four-level tilts: '+' '.join('%.12f'%x for x in params))
    return params

def block(m,params):
    # W = 1 and T = pi. Basis |port,hidden>.
    d=len(params)+1
    H=np.zeros((2*d,2*d))
    H[-1,-1]=m*d-1
    for j,a in enumerate(params,1):
        pair=np.ix_([d+j-1,j],[d+j-1,j])
        v=np.array([sqrt(a),sqrt(1-a)])
        H[pair]=(m*j-1)*np.eye(2)+np.outer(v,v)
    sigma=np.diag(.5**np.arange(d))
    sigma/=np.trace(sigma)
    rho=np.kron(np.diag([2/3,1/3]),sigma)
    assert np.linalg.norm(rho@H-H@rho)<1.e-12
    mu=np.trace((H[d:,d:]-H[:d,:d])@sigma)
    assert abs(mu-(m-5/14))<1.e-12
    shift=H[:d,d:]
    assert np.linalg.matrix_rank(np.column_stack([np.linalg.matrix_power(shift,k)[:,0] for k in range(d)]))==d
    E,V=np.linalg.eigh(H)
    U=lambda t:(V*np.exp(-1j*t*E))@V.conj().T
    A=U(pi)[:d,d:]
    s=np.linalg.matrix_power(A,3)
    p3=np.trace(s@sigma@s.conj().T).real
    assert p3<1.e-20 if d==3 else .3323<p3<.3325
    # Independent extremal-energy convolution in units W.
    low=high=[0]
    for copies in range(1,m+2):
        lo=[10**9]*(len(low)+d)
        hi=[-10**9]*len(lo)
        for k in range(d+1):
            for i in range(len(low)):
                lo[i+k]=min(lo[i+k],low[i]+m*k-int(k>0))
                hi[i+k]=max(hi[i+k],high[i]+m*k-int(k==d))
        assert all(x<=y for x,y in zip(hi[:-1],lo[1:]))==(copies<=m)
        low,high=lo,hi
    return sigma,U

def checks():
    params=parameters()
    units=np.eye(4).reshape(4,2,2)
    count=0
    for m in (1,2,3,5):
        for par in ([.5,.5],params):
            sigma,U=block(m,par)
            d=len(sigma)
            for t in np.linspace(-2*pi,2*pi,81):
                w=U(t)
                p=(6/7)*np.sin(t/2)**2
                f=np.exp(-1j*m*t)*(3/7*np.exp(1j*t)+.5+1/14*np.exp(-1j*t))
                for X in units:
                    M=w@np.kron(X,sigma)@w.conj().T
                    red=np.trace(M.reshape(2,d,2,d),axis1=1,axis2=3)
                    z,u,v,y=X.flat
                    answer=np.array([[(1-p/2)*z+p*y,np.conj(f)*u],[f*v,p*z/2+(1-p)*y]])
                    assert np.linalg.norm(red-answer)<2.e-12
                    count+=1
    print('Stationarity, interaction shifts, local mean and activation depth matched for 8 Hamiltonians')
    print('One-delay channel matrix-unit comparisons to common formula:',count)

if __name__=='__main__':checks()
