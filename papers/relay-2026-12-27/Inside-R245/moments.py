"""The thirteen-state example. Exact moments and independent matrix reading."""
import sympy as s
import math
import itertools
import numpy as np

u=s.sqrt(2)
x=[2-u,2+u]
w=[(2+u)/4,(2-u)/4]
dirs=[tuple(sign if i==j else 0 for i in range(3)) for j in range(3) for sign in (-1,1)]
mom=[s.expand(sum(a*b**k for a,b in zip(w,x))) for k in range(5)]
assert mom==[1,1,2,6,20]
cnt=0
for ex in itertools.product(range(4),repeat=3):
    if sum(ex)>3:continue
    target=0 if any(j%2 for j in ex) else (1 if sum(ex)==0 else s.Rational(1,3))
    discrete=s.Rational(sum(math.prod(a**b for a,b in zip(d,ex)) for d in dirs),6)
    for k in range(4):
        assert mom[k]*discrete==math.factorial(k)*target
        cnt+=1
print(cnt,"exact moments including dependent readings. Radial values",mom)
print("Next test. Atomic 20, continuum 24, threshold 22. Strict absolute error below 2 suffices.")
freq=np.array([[float(s.sqrt(b))*y for y in (1,)+d] for b in x for d in dirs])
wt=np.array([float(a*s.exp(b)*s.pi/6) for a,b in zip(w,x) for _ in dirs])
A=np.zeros((13,13));A[0,1:]=A[1:,0]=np.sqrt(wt)
assert abs(np.linalg.norm(A,2)**2-wt.sum())<1e-12
for k in range(5):
    diag=np.r_[0,np.exp(-freq[:,0]**2)*freq[:,0]**(2*k)]
    assert abs((A@np.diag(diag)@A)[0,0]/np.pi-float(mom[k]))<1e-11
p,q=freq[:2]
product=1.
for h in ([.125,0.,0.,0.],[.125,.25,0.,0.]):
    U=np.diag(np.r_[1.,np.exp(1j*freq@h)])
    val=(A@(U-U.conj().T)@A)[0,0]
    assert val.imag>0 and abs(val.real)<1e-12
    print("Displacement",h,"response imaginary part %.7f"%val.imag)
    product*=(p@h)*(q@h)
assert product<0
print("An explicit strictly negative product %.10f"%product)
