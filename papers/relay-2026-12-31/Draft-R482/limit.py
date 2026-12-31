"""R482. Proper-output loss, exact arithmetic and concrete unitary witnesses."""
from fractions import Fraction as F
import numpy as np

def features(m):
    a,b,c=m
    d=len(a)
    x,y,z=[u.conj().T@v for u,v in ((a,b),(b,c),(c,a))]
    s=[abs(np.trace(w))**2 for w in (x,y,z)]
    k=np.trace(x@z@y).real
    t=np.prod([np.trace(w) for w in (x,y,z)]).real
    f=(d**3-5*d+d*sum(s)+2*t-k)/(6*(d**3-d))
    return np.array([*s,k,t,f])

def bounds(d,u):
    a=F(1,d*d)
    L=1+u-6*a+max(-u/3,u-1)
    H=1+u-6*a+2*u/3+2*a*(1-u/3)
    return L/(6*(1-a)),H/(6*(1-a))

def test():
    for d in range(2,501):
        e=F(d*d+2,16*(d*d-1))
        for u in (F(0),F(3,4),F(3)):
            lo,hi=bounds(d,u)
            assert hi-lo<=2*e
            if u==F(3,4):assert hi-lo==2*e
        if d%2==0:
            fplus=F(1,4)+F(3,4)*F(d**3-4*d,6*(d**3-d))
            fminus=F(3*d**3//2-6*d,6*(d**3-d))
            assert (fminus,fplus)==bounds(d,F(3,4))
            assert (fplus-fminus)/2==e
            if d in [2,4,6,8,16,64,500]:
                print('D',d,'F low',fminus,'F high',fplus,'best worst error',e)
            if d<=32:
                I=np.eye(d)
                z=np.diag([1,-1]*(d//2))
                x=I[np.arange(d)^1]
                b=0.5*I+1j*np.sqrt(3)/2*z
                assert np.array_equal(x@z,-z@x)
                pos=(features((I,I,I))+3*features((I,x,z)))/4
                neg=features((I,b,b.conj().T))
                for v in pos,neg:assert np.max(abs(v[:3]-d*d/4))<1e-9
                assert max(abs(pos[-1]-float(fplus)),abs(neg[-1]-float(fminus)))<1e-10
    print('Exact bounds D=2..500 and direct even-dimensional devices D=2..32 passed.')
if __name__=='__main__':test()
