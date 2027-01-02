"""Finite deterministic pulse checks. NumPy and SciPy. No large-q extrapolation."""
from itertools import combinations
from collections import defaultdict
import numpy as np
from scipy.linalg import expm
if not __debug__:raise RuntimeError("Enable assertions")
rng=np.random.default_rng(567)
q=3
I=np.eye(q,dtype=complex)
dag=lambda u:u.conj().T
imag=lambda u:(u-dag(u))/(2j)
ad=lambda u,v:u@v@dag(u)
comm=lambda u,v:ad(u,v)@dag(v)
norm=lambda u:np.linalg.norm(u,2)
def herm():
    h=rng.standard_normal((q,q))+1j*rng.standard_normal((q,q))
    return (h+dag(h))/8
def triples(U):
    return [(i,j,k,U[i]@dag(U[j]),U[k]@dag(U[j])) for i,j,k in combinations(range(5),3)]
def action(U):
    return sum(norm0(U[i]@dag(U[j])@U[k]-U[k]@dag(U[j])@U[i]) for i,j,k in combinations(range(5),3))
norm0=lambda t:np.vdot(t,t).real/2
def variation(U,Y):
    v=0.
    for i,j,k,A,B in triples(U):
        H=imag(comm(A,B))
        u=Y[i]-ad(A,Y[j]);w=Y[k]-ad(B,Y[j])
        v+=np.vdot(H,u-ad(B,u)+ad(A,w)-w).real
    return v
def exponentword(V,n):
    w=I
    for u,p in zip(V,n):w=w@np.linalg.matrix_power(u,int(p))
    return w
def shift(i,j):
    return np.eye(5,dtype=int)[:,:4][i]-np.eye(5,dtype=int)[:,:4][j]

# A short real test. Two return terms and a conjugation by V1 V4 inverse.
weights=np.array([1.,0.,-1.,0.,0.])
n0=np.array([1,0,0,-1])
def directions(U,T):
    v=ad((U[0]@dag(U[4]))@dag(U[3]@dag(U[4])),T)
    W=sum(ad(u@dag(w),v) for u in U for w in U)/25
    return [r*(v+W) for r in weights]
def projected_force(U):
    # Direct dual acting on the ring derivative coordinates.
    total=np.zeros_like(I)
    for i,j,k,A,B in triples(U):
        H=imag(comm(A,B))
        x=H-ad(dag(B),H)
        z=ad(dag(A),H)-H
        y=-ad(dag(A),x)-ad(dag(B),z)
        total+=weights[i]*x+weights[j]*y+weights[k]*z
    W=sum(ad(u@dag(w),total) for u in U for w in U)/25
    V=[u@dag(U[-1]) for u in U]
    return ad(dag(exponentword(V,n0)),total+W)
def compile_terms(U,R):
    V=[u@dag(U[-1]) for u in U]
    ret=[(n0,1.)]+[(n0+shift(i,j),1/25) for i in range(5) for j in range(5)]
    result=[]
    for i,j,k,A,B in triples(U):
        x,y=shift(i,j),shift(k,j)
        small=comm(A,B)
        big=comm(np.linalg.matrix_power(A,R),np.linalg.matrix_power(B,R))
        # Test the exact finite residual identity for a simple finite h.
        a,b,c=weights[[i,j,k]]
        h=[(np.zeros(4,int),.15*(a-c)),(x,-.125*(a-b))]
        d=defaultdict(float)
        for n,r in ret:
            d[tuple(-n)]+=r*(a-c)
            d[tuple(-n-y)]+=r*(b-a)
            d[tuple(-n-x)]+=r*(c-b)
        for n,r in h:
            if r:result.append((r,ad(exponentword(V,n),big)))
            for u in range(R):
                for v in range(R):d[tuple(n+u*x+v*y)]-=r
        result.extend((c,ad(exponentword(V,n),small)) for n,c in d.items() if abs(c)>1e-14)
    return result

def scheduled(terms,D,N,s):
    pulse=I
    counts=0
    for c,w in terms:
        r=int(abs(c*s)*D/N)
        counts+=r
        if r:pulse=pulse@np.linalg.matrix_power(w if c*s>0 else dag(w),r)
    return np.linalg.matrix_power(pulse,N),N*counts

def rectangle(A,B,R):
    L=comm(A,B)
    big=comm(np.linalg.matrix_power(A,R),np.linalg.matrix_power(B,R))
    exact=I
    summed=0
    for v in range(R):
        for u in range(R-1,-1,-1):
            term=ad(np.linalg.matrix_power(B,v)@np.linalg.matrix_power(A,u),L)
            exact=exact@term
            summed+=imag(term)
    assert norm(exact-big)<5e-12
    n=R*R
    assert norm(imag(big)-summed)<=n*(n-1)*norm(L-I)**2/2+5e-12

for trial in range(10):
    U=[expm(1j*herm()) for i in range(5)]
    for _,__,___,A,B in triples(U):
        for R in (1,2,3,4):rectangle(A,B,R)
    T=herm()
    Y=directions(U,T)
    eps=1e-5
    d=(action([expm(1j*eps*y)@u for y,u in zip(Y,U)])-
       action([expm(-1j*eps*y)@u for y,u in zip(Y,U)]))/(2*eps)
    assert abs(variation(U,Y)-d)<2e-8
    assert abs(np.vdot(T,projected_force(U))-variation(U,Y))<1e-10
print("400 rectangle products, remainder bounds and ten two-return force derivatives passed.")

Z=[np.diag(np.exp(1j*rng.normal(size=q))) for i in range(5)]
E=[herm() for i in range(5)]
s=.73
print("exposure D    scaled sorting error   pulse error   word factors")
errors=[]
for N in (32,128,512,2048,8192):
    D=N*N
    U=[expm(1j*y/D)@z for z,y in zip(Z,E)]
    F=projected_force(U)
    terms=compile_terms(U,3)
    sorted_error=D*norm(F-sum(c*imag(w) for c,w in terms))
    pulse,counts=scheduled(terms,D,N,s)
    error=norm(pulse-expm(1j*s*D*F))
    assert np.linalg.norm(dag(pulse)@pulse-I)<2e-5
    errors.append([sorted_error,error])
    print(f"{D:10d}   {sorted_error:16.9f}     {error:12.8f}   {counts:10d}")
assert np.max(errors[-1])<.005
assert max(errors[-1])<max(errors[0])/40
print("Three-color fixed family only. Matrix powers stand in for repeated queries.")
