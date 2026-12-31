"""Finite memory extrapolation. Python 3.11 with NumPy, assertions enabled."""
from math import comb
import numpy as np

def coefficients(d,k):
    return [(-1)**(d-1-j)*comb(k,j)*comb(k-j-1,d-1-j) for j in range(d)]

def checks():
    count=0
    for d in range(2,20):
        assert sum(x*x for x in coefficients(d,d)[1:])==comb(2*d,d)-2
        for k in range(d,d+10):
            # Check three counts. Closed form, Taylor coefficient, hook sum.
            for j,h in enumerate(coefficients(d,k)):
                r=d-1-j
                m=k-d+1
                # Group by smallest entry of the weakly increasing list.
                hook=sum(comb(d-i,r)*comb(d-i+m-1,m-1) for i in range(1,d+1))
                assert h==(-1)**r*hook
                assert h==sum((-1)**(l-j)*comb(k,l)*comb(l,j) for l in range(j,d))
                count+=1
    print('Exact coefficient comparisons',count)
    for d in (2,3,4,6,10,27):
        print('D',d,'next over training mean bound',(d-1)*(comb(2*d,d)-2))

def lower(d,k,gap):
    z=np.exp(1j*gap*np.arange(d))
    v=np.vander(z,N=d,increasing=True).T
    target=np.array(coefficients(d,k),float)
    target[0]=0
    w=np.linalg.solve(v,target)
    psi=np.sqrt(abs(w)/sum(abs(w)))
    h=np.conj(w)/abs(w)*psi
    assert abs(np.vdot(h,psi))<1e-12
    s=np.eye(d)-2*np.outer(h,h.conj())
    assert np.linalg.norm(s@s-np.eye(d))<1e-12
    def p(j):
        return np.linalg.norm(s@(z**j*psi)-z**j*(s@psi))**2/4
    ratio=p(k)/sum(p(j) for j in range(1,d))
    return ratio/(target@target)
def examples():
    for d in range(2,7):
        for k in [d,d+3]:
            v=[lower(d,k,x) for x in [.2,.1,.03]]
            assert .98<v[-1]<1.000005 and v[0]<v[1]<v[2]
            print('Reflection D=%d count=%d fractions of ceiling %.6f %.6f %.6f'%(d,k,*v))
    rng=np.random.default_rng(54501)
    for d in range(2,9):
        for _ in range(8):
            z=np.exp(2j*np.pi*rng.random(d))
            a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            s=np.linalg.qr(a)[0]
            b=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            b/=np.linalg.norm(b)
            def fail(t):
                u=np.diag(z**t)
                return np.linalg.norm((s@u-u@s)@b)**2/4
            start=sum(fail(t) for t in range(1,d))
            for t in range(d,d+6):
                coef=np.linalg.solve(np.vander(z,N=d,increasing=True),z**t)
                assert np.all(abs(coef)<=np.abs(coefficients(d,t))+1e-4)
                assert fail(t)<=start*sum(h*h for h in coefficients(d,t)[1:])+1e-12
    print('56 arbitrary-source devices checked for six subsequent counts')
if __name__=='__main__':
    checks()
    examples()
