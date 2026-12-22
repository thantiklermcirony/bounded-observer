"""Angular spectroscopy of the test in Curvature.md. No observations as input."""
from fractions import Fraction as Q
from math import comb,pi,sin
from curvature import derivatives,angle,point
import numpy as np
from math import sqrt

# Columns tensor, vector-pattern, scalar. Each polynomial averages to one.
weights=((1,6,1),(1,0,-1),(1,-2,1),(0,0,0,1))
def mean(w):return sum(Q(a,2*j+1) for j,a in enumerate(w))
def moment(w,m):return sum(Q(a,2*j+1+m) for j,a in enumerate(w))/mean(w)
def signals(d,L):
    # Integrate each truncated monomial directly using y=d+shift+L*x.
    if L==0:return [-80*point(d,5)]*4
    terms=[Q(0)]*4
    for c,h,p in derivatives(d+L,16,8,5):
        b=d+h
        a=max(b-L,Q(0))
        v=[((b+L)**(p+j+1)-a**(p+j+1))/(p+j+1) for j in range(7)]
        for k in range(4):
            terms[k]+=c*sum(comb(2*k,j)*(-b)**(2*k-j)*v[j] for j in range(2*k+1))/L**(2*k+1)
    return [-40*sum(t*w for t,w in zip(terms,col))/mean(col) for col in weights]
def inversion():
    mat=[[1.,1.,1.]]
    for n in (1,2):
        q=1/(n*pi)**2
        mom=(0,(-1)**n*2*q,(-1)**n*(4*q-24*q*q))
        mat.append([sum(x*a for x,a in zip(mom,w))/float(mean(w)) for w in weights[:3]])
    return np.array(mat)
def main():
    for m in [2,4]:
        print('angular moment',m,*[str(moment(w,m)) for w in weights[:3]])
    mat=inversion()
    inv=np.linalg.inv(mat)
    print('angular matrix T V S')
    for row in mat:print(*('%.10f'%a for a in row))
    print('inverse max row l1 %.9f'%np.linalg.norm(inv,np.inf))
    print('inverse last 2 columns max row l1 %.9f'%np.linalg.norm(inv[:,1:],np.inf))
    assert np.linalg.norm(inv[:,1:],np.inf)<9.51
    row=signals(Q(3,2),3)
    for i in [0,2]:assert row[i]==angle(Q(3),i==0)
    # The finite transform uses oddness and step 1/2.
    data=[]
    # twice sine at multiples of pi/6, coefficients of 1 and sqrt(3)
    twice=[(0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0)]
    accum=[]
    for L in [0,3,6,9]:
        trace=[signals(Q(j,2),L) for j in range(1,53)]
        assert all(x==0 for t in trace[2*(17+L)-1:] for x in t)
        assert max(abs(x) for t in trace for x in t)<Q(114,100)
        accum.append([[sum(t[k]*twice[j%12][a]/2 for j,t in enumerate(trace,1)) for a in (0,1)] for k in range(4)])
        data.append([float(a)+sqrt(3)*float(b) for a,b in accum[-1]])
    for k in range(4):
        residual=[sum(accum[L][k][a]*c for L,c in enumerate([0,5,128,243])) for a in (0,1)]
        assert all(isinstance(x,Q) for x in residual)
        if k<3:
            assert residual==[0,0]
            print('exact residual for','TVS'[k],': zero')
        else:
            a,b=residual
            low,high=Q(1732050,10**6),Q(1732051,10**6)
            assert low**2<3<high**2
            assert max(a+low*b,a+high*b)<-82
            print('counterexample 7x^6 residual %.8f'%(float(a)+sqrt(3)*float(b)))
    spectra=np.array(data)
    data=spectra[:3,:3]
    u=pi/3
    base=80*u**5*(sin(u)/u)**16*(sin(u/8)/(u/8))**8
    err=np.max(abs(data-mat*base))
    alias=160*Q(11,10)/11**11
    print('central spectral amplitude %.9f'%base)
    print('maximum numerical deviation < 7e-10', err<7e-10)
    assert err<7.e-10 and alias<Q(7,10**10)
    for truth in np.vstack((np.eye(3),[.5,.2,.3])):
        direct=data@truth
        inferred=inv@(direct/direct[0])
        assert max(abs(inferred-truth))<1e-9
        print('reconstructed T V S',*('%.8f'%(x if abs(x)>1e-9 else 0) for x in inferred))
    print('52 positive delays per offset including zero-response controls')
    return spectra.tolist()
if __name__=='__main__':main()
