"""Exact-interval witnesses and approximate-source budget. NumPy."""
import numpy as np
from math import sqrt, log
from margin import bound

if not __debug__:raise RuntimeError('Use assertions.')
tol=5e-12
def limits(u,v):
    a=sqrt(u*v);b=sqrt((1-u)*(1-v))
    return max(0,a-b),abs(a-b),a+b

def finite(e,h,k):
    _,_,z,base,_=bound(e)
    t=sqrt(e)
    def mass(s):return max(0,sqrt(s)-2*sqrt(2)*t)**2/(1+6*t)
    low=limits(mass(h),mass(k))[0]
    penalty=sqrt((1-low**2)*(1+6*t))
    return max(0,base-(z+penalty)**2)

def check():
    rng=np.random.default_rng(250352)
    count=0
    for u in np.arange(21)/20:
        for v in np.arange(21)/20:
            a=sqrt(u*v);b=sqrt((1-u)*(1-v))
            x=np.array([sqrt(u),sqrt(1-u),0.])
            low,low2,high=limits(u,v)
            for c in np.linspace(low,high,17):
                cs=max(-1,min(1,(c-a)/b)) if b>0 else 0
                y=np.array([sqrt(v),sqrt(1-v)*cs,sqrt(1-v)*sqrt(1-cs**2)])
                assert abs(x@y-c)<tol
                assert abs(y@y-1)<tol
                count+=1
            for c in np.linspace(low2,high,17):
                cs=max(-1,min(1,(c*c-a*a-b*b)/(2*a*b))) if a*b else 0
                if c==low2:cs=-1
                y=np.array([sqrt(v),sqrt(1-v)*complex(cs,sqrt(1-cs**2))])
                assert abs(abs(x[:2]@y)-c)<tol
                count+=1
    print("Two or three label directions:",count,"witnesses, endpoints included.")
    def rand(*shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
    for d in (8,9,12):
        for _ in range(250):
            t=rand(d,4)
            rho=t@t.conj().T/np.linalg.norm(t)**2
            b=rand(2,2);b=b/np.linalg.norm(b,axis=0)
            M=np.kron(b,np.eye(4))
            w=np.real(np.diag(M.conj().T@rho[:8,:8]@M)).reshape(2,4).sum(axis=1)
            lo,m,hi=limits(*w)
            c=abs(np.vdot(b[:,0],b[:,1]))
            assert (m if d==8 else lo)-tol<=c<=hi+tol
    for r in range(1,5):
        for _ in range(100):
            T=rand(r,6);T=T/np.linalg.norm(T,axis=0)
            z=rand(r,4);z/=np.linalg.norm(z);S=z@z.conj().T
            raw=np.kron(T,np.eye(4)).conj().T@z.flatten()
            assert np.max(abs(np.diag(T.conj().T@S@T)-(abs(raw)**2).reshape(6,4).sum(axis=1)))<tol
    print("750 mixed states and 400 six-observer compressions agreed.")
    l,_,h=limits(.9,.8)
    print(f"With 90% and 80% coverage: transfer probability from {l*l:.2f} to {h*h:.2f}.")
    for e in (1e-6,1e-7,1e-8):
        print(f"At private error {e:g}, both measured sums >= 0.99: floor {finite(e,.99,.99):.6f}")
    print("Example source budget per word for 0.0025 one-sided error and 1% joint failure:",
          int(np.ceil(log(800)/(2*.0025**2))))
check()
