"""Reciprocal and nonreciprocal matrix checks. All examples synthetic."""
import numpy as np

rng=np.random.default_rng(202)
def normal(a,b):
    return rng.normal(size=(a,b))+1j*rng.normal(size=(a,b))
def rank(A):
    return sum(np.linalg.svd(A,compute_uv=False)>1e-8)
def imag(A):
    return (A-A.conj().T)/(2j)

cnt=major=0
for sym in [True,False]:
 for d in range(1,8):
  for r in range(1,d+1):
   for p in range(1,d+1):
    for trial in range(4):
     # D=old minus new response, positive loss in both.
     b=normal(d,d)
     a=normal(d,d)
     L=normal(d,r)/np.sqrt(d)
     Q=normal(d,p)
     if sym:
        a,b,L,Q=[v.real for v in (a,b,L,Q)]
     Y=np.eye(d)+a@a.conj().T/d
     T=b+b.conj().T-1j*Y
     Z=L@L.conj().T
     D=T-1j*Z
     E=T+1j*Z
     G=np.linalg.inv(D)
     H=np.linalg.inv(E)
     X=L.conj().T@G@Q
     Xminus=L.conj().T@H@Q
     left=Q.conj().T@G@L
     old=Q.conj().T@G.conj().T@Y@G@Q
     new=X.conj().T@X
     whole=imag(Q.conj().T@G@Q)
     assert np.allclose(whole,old+new)
     err=Q.conj().T@(G-H)@Q
     assert np.allclose(err,2j*left@Xminus)
     assert rank(X)==rank(Xminus)==rank(new)
     assert rank(err)>=rank(left)+rank(X)-r
     if sym:
        assert np.allclose(left,X.T)
        if 2*rank(X)>r:
            major+=1
            assert rank(err)>0
     cnt+=1
print(cnt,"passive matrices. Optical identity, two boundary limits and rank bounds passed.")
print(major,"reciprocal majority cases visible")

count=0
for r in range(1,12):
 for p in range(1,10):
  for k in range(r//2+1,min(p,r)+1):
   # Random singular subspaces. The new loss is X* X, the cusp is X^T X.
   A=np.linalg.qr(normal(r,k))[0]
   B=np.linalg.qr(normal(p,k))[0]
   sigma=np.geomspace(1,.2,k)
   X=A@np.diag(sigma)@B.conj().T
   C=X.T@X
   h=2*k-r
   eig=np.linalg.svd(C,compute_uv=False)
   assert eig[h-1]+1e-12>=sigma[-1]**2
   assert np.allclose(np.linalg.norm(C)**2,np.linalg.norm(C.real)**2+np.linalg.norm(C.imag)**2)
   count+=1
print(count,"majority cases passed the nonzero singular value bound")
for r in range(2,14,2):
 k=r//2
 X=np.vstack([np.eye(k),1j*np.eye(k)])/np.sqrt(2)
 assert np.allclose(X.T@X,0) and np.allclose(X.conj().T@X,np.eye(k))
print("At exact half rank nonzero loss and zero leading cusp coexist for r=2,4,...,12.")

# Even a flat onset with all derivatives zero gives a difference at finite detuning.
for a in [.5,.25,.125]:
    jump=1/np.expm1(1/a)
    T=1-1j
    physical=(T-1j*jump)**-1
    continued=(T+1j*jump)**-1
    assert abs(physical-continued)>0
    assert abs(physical-continued-2j*jump*physical*continued)<1e-14
    print(f"toy flat opening, x={a*a:.6f}, inverse contrast {abs(physical-continued):.9f}")
