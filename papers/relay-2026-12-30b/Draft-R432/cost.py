"""Exact rational Fourier checks for the star and a sampling-cost example."""
from fractions import Fraction as Fr
from math import sin,pi,log
from filter import kernels
import numpy as np

def f(q,k):
    return max(Fr(0),1-Fr(abs(k),q))
def v(M,k):
    return 2*f(2*M,k)-f(M,k)
def p(M,k):
    return v(M,k)-(v(M,k-3*M)+v(M,k+3*M))/2
print("leaves  nonnegative gaps  variation lower bound at h=1  one-period endpoint")
for n in [1,2,3,5,7,9]:
    M=2**n-1
    d=2**(-n)
    assert all(p(M,k)==1 for k in range(-M,M+1))
    assert sum(p(M,k) for k in range(-5*M,5*M+1))==0
    low=2*M*M*d/sin(d)
    assert low>=2*M*M
    print(f"{n:6d}  {M+1:16d}  {low:30.4f}  0")
assert 2*(2*Fr(25,6)+4)==Fr(74,3)
print("Exact Fourier moments and endpoints verified. Single-line variation times h = 74/3.")
# Single-frequency kernel from the actual signed estimator.
h=pi
t,z,w,dw=kernels(h,np.array([2.]),512)
u,v=z@abs(w),z@abs(dw)
# ZZ gives four nonzero commutators of absolute coefficient two.
lam=6*(2*u+u*u+(h*v)**2)+16*h*h*v
assert 2500<=lam<=2900
for err in [1.,.01]:
    print(f"ZZ example, approximate sufficient trials at one-sided 95%, absolute margin {err:.2f}: {2*(lam/err)**2*log(20):.2e}")
print("Conservative range estimate for this sampler only. No lower bound on trials.")
