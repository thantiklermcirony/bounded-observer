"""How many hidden phase labels suffice? Finite Pauli-spin packet construction."""
import numpy as np
from math import ceil, floor, sqrt, pi, comb
from collections import defaultdict
if not __debug__:raise RuntimeError('Enable assertions')
def check(x,y):assert np.allclose(x,y,atol=2.e-9,rtol=2.e-10),(x,y)
def spin_weights(n):
    # Per magnetic state, including all multiplicity copies.
    m=n//2
    p=np.prod(1-.5/np.arange(1,m+1,dtype=float))
    out=[]
    for j in range(m+1):
        out.append(p*(2*j+1)/(m+j+1))
        p*=(m-j)/(m+j+1)
    check(sum((2*j+1)*w for j,w in enumerate(out)),1)
    if n<=1024:
        for j,w in enumerate(out):
            check(w,(comb(n,m-j)-comb(n,m-j-1) if j<m else 1)/2**n)
    return out
def run(n):
    # n even. j near sqrt(n), m in the a fixed range of latitudes.
    h=n**(-.25)
    L=8*ceil(2/(8*h))
    r=np.arange(L)
    ks=np.arange(0,L,2)
    phi=2*pi*ks/L
    V=np.sqrt(2/L)*np.sin(pi*r[:,None]/L)*np.exp(-1j*np.outer(r,phi))
    check(V.conj().T@V,np.eye(len(ks)))
    cells=defaultdict(lambda:np.zeros(6))
    selected=0; worst=0.
    for j,mass in enumerate(spin_weights(n)):
        if not sqrt(n)/2<=j<=1.25*sqrt(n):continue
        if n==1024:
            z=np.arange(-j,j+1)
            upper=np.diag(np.sqrt((j-z[:-1])*(j+z[:-1]+1)),-1)
            x=(upper+upper.T)/sqrt(n)
            y=(upper-upper.T)/(1j*sqrt(n))
            check(1j*(x@y-y@x),np.diag(-4*z/n))
        for first in range(ceil(j/3),floor(5*j/6)-L+2,L):
            m=first+r
            step=np.sqrt((j-m)*(j+m+1))
            # Statistics of each packet via tridiagonal formulas.
            prob=abs(V)**2
            mean_z=m@prob
            mean_up=step[:-1]@(V[1:].conj()*V[:-1])
            mean_up2=(step[:-2]*step[1:-1])@(V[2:].conj()*V[:-2])
            a,b=2*mean_up.real/sqrt(n),2*mean_up.imag/sqrt(n)
            ab=4*(j*(j+1)-m**2@prob)/n
            a2=ab/2+2*mean_up2.real/n
            b2=ab/2-2*mean_up2.real/n
            C=-4*mean_z/n
            center=2*step[L//2]*np.exp(1j*phi)/sqrt(n)
            ai,bi=np.rint(center.real/h),np.rint(center.imag/h)
            if n==1024:
                W=np.zeros((len(z),len(ks)),complex)
                W[m+j,:]=V
                for G,val in [(x,a),(y,b),(x@x,a2),(y@y,b2),(1j*(x@y-y@x),C)]:
                    check(np.diag(W.conj().T@G@W),val)
            assert max(C)<=-2*h*h/3+1.e-12
            cost=a2-2*ai*h*a+(ai*h)**2+b2-2*bi*h*b+(bi*h)**2
            worst=max(worst,cost.max()/h**2)
            for i in range(len(ks)):
                for orientation in (-1,1):
                    # Rotation by pi around x sends y,z to -y,-z.
                    cells[(ai[i],orientation*bi[i],orientation)]+=mass*np.array([1,a[i],orientation*b[i],a2[i],b2[i],orientation*C[i]])
                    selected+=1
    assert len(cells)<=((10/h)+3)**2
    remaining=np.array([1.,0,0,1.,1.,0])-sum(cells.values())
    kept=1-remaining[0]
    assert 0<kept<1
    cells['complement']=remaining
    F=0.
    for key,row in cells.items():
        p=row[0];_,a,b,a2,b2,C=row/p
        S=(a2+b2-a*a-b*b)/2
        c=abs(C)/2
        assert S>=c-1e-11
        if key!='complement':
            assert c>=h*h/3-1.e-11
            assert S<=worst*h*h/2+1.e-11
        F+=.5*p*c*c/(S+sqrt(max(0.,S*S-c*c)))
    assert F>=kept*h*h/(18*worst)-1.e-11
    print(f'{n:8d} {L:4d} {len(cells):6d} {selected:9d} {kept:9.6f} {worst:9.4f} {sqrt(F)/h:10.6f}')
print('n          L      K   packets      mass  cost/h^2    lower/h')
for k in [10,12,14,16,18,20]:
    run(2**k)
print('K counts reference phase labels including the complement.')
print('Packet counts group identical multiplicity copies. The last column uses lambda=1/2.')
print('Checked spin-operator moments by direct matrices at n=1024, with reduced slots only.')
