"""Flat, finite receiver replay for MaterialRead. Not a curved evolution.
Uses NumPy and SciPy. The exact tail bound is independent of quadrature.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb,factorial
import numpy as np
from scipy.special import roots_jacobi
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
def indices(d):
    return sorted((a for a in product(range(d+1),repeat=4) if sum(a)<=d),key=lambda a:(sum(a),a))
A=indices(5)
C=indices(10)
assert len(A)==comb(9,4)==126 and len(C)==1001
assert len(C)+19*len(A)==3395
assert {tuple(x+y for x,y in zip(a,b)) for a in A for b in A}==set(C)
print('Four-dimensional basis, calibration, total pairs:',len(A),len(C),len(C)+19*len(A))
# The kernel inside the cone, divided by its leading mass difference.
# 0 <= (h^2/4) * ((4-u0)^2 - sum ui^2) <= 1/16 for h <= 1/10.
def coefficient(j):
    return Q((-1)**j*(4**(j+1)-1),3*factorial(j)*factorial(j+1))
assert abs(coefficient(1))/16==Q(5,32)
assert all(abs(coefficient(j+1))<=5*abs(coefficient(j))/((j+1)*(j+2)) for j in range(30))
L=8
tail=abs(coefficient(L+1))*Q(1,16)**(L+1)
assert tail<Q(1,10**17)
print('Continuum Gram eigenvalues between 27/32 and 1 at h <= 1/10. Series tail after degree 8 below 1e-17.')
# Quadrature exact for this truncated polynomial, including products of
# two degree-5 functions with the 16th-degree kernel (2*14-1 >= 26).
m=14
x,w=roots_jacobi(m,20,20)
w=w/w.sum()
# Orthonormal polynomial probes by a weighted QR, adjust signs.
V=np.vander(x,6,increasing=True)
R=np.linalg.qr(np.sqrt(w[:,None])*V,mode='r')
H=np.linalg.inv(R)
P=V@H
assert np.allclose(P.T@(w[:,None]*P),np.eye(6),rtol=0,atol=1e-11)
# A calibration reading for each raw monomial. The full matrix is
# reconstructed from those readings, without inserting the kernel.
def read(h):
    grid=np.meshgrid(x,x,x,x,indexing='ij')
    s=(4-grid[0])**2-sum(t*t for t in grid[1:])
    assert s.min()>=6 and s.max()<=25
    W=w[:,None,None,None]*w[None,:,None,None]*w[None,None,:,None]*w[None,None,None,:]
    K=sum(float(coefficient(j))*(s*h*h/4)**j for j in range(L+1))
    weighted=W*K
    def moments(z,U):
        return np.einsum('ia,jb,kc,ld,ijkl->abcd',U,U,U,U,z,optimize=True)
    rec=moments(weighted,np.vander(x,11,increasing=True))
    # Ignore every value of total degree above ten.
    cal=np.zeros_like(rec)
    for a in C:cal[a]=rec[a]
    # First express probe products in a separable basis of raw powers.
    v=np.array([np.kron(np.kron(np.kron(H[:,a],H[:,b]),H[:,c]),H[:,d]).reshape(6,6,6,6)
                for a,b,c,d in A])
    B=np.array([[v[i][a] for a in A] for i in range(len(A))])
    raw=np.array([[cal[tuple(i+j for i,j in zip(a,b))] for b in A] for a in A])
    gram=B@raw@B.T
    vals=np.linalg.eigvalsh(gram)
    assert vals[0]>27/32 and vals[-1]<1+1e-10
    # Physical signal f(Y)=1+Y0+Y1^2-Y2^3+2 Y3^4+Y0^2 Y1 Y2 Y3.
    t,a,b,c=h*(3+grid[0]),h*grid[1],h*grid[2],h*grid[3]
    z=1+t+a*a-b**3+2*c**4+t*t*a*b*c
    probes=moments(weighted*z,P)
    y=np.array([probes[u] for u in A])
    coeff=B.T@np.linalg.solve(gram,y)
    highest=A.index((2,1,1,1))
    assert abs(coeff[highest]/h**5-1)<1e-5
    # Ignoring the response matrix introduces a finite bias.
    naive=(B.T@y)[highest]/h**5
    return vals[0],vals[-1],naive
for h in [0.10,0.08,0.06,0.04]:
    lo,hi,naive=read(h)
    assert abs(naive-1)>1e-4
    print(f'h={h:.2f}  Gram range {lo:.5f}..{hi:.5f}  uncalibrated fifth coefficient {naive:.5f}  calibrated within 0.00001 of 1')
print('One degree-5 test in a prescribed flat field. No simulated nonlinear observation.')
