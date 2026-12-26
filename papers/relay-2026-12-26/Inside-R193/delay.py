"""Closed coherent returns, finite resolution and failure controls."""
import numpy as np
rng=np.random.default_rng(4193)
def check(a,b):
    assert np.max(abs(a-b))<1e-9

def fourier(n):
    return np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)

def test(U,H,t):
    n=len(H)
    check(U.conj().T@U,np.eye(n))
    p=abs(U)**2/n
    D=np.diag(np.exp(-1j*t*H))
    J=np.diag(H)
    diff=H[:,None]-H[None,:]
    V=np.sum(p*diff**2)
    check(np.sum(p*diff),0)
    check(V,np.linalg.norm(J@U-U@J,'fro')**2/n)
    C=np.trace(U.conj().T@D@U@D.conj().T)/n
    check(C,np.sum(p*np.exp(-1j*t*diff)))
    check(np.linalg.norm(D@U-U@D,'fro')**2/n,2*(1-C.real))
    F=1-abs(C)**2
    assert -1e-10<=V-F/t**2<=V*(np.max(abs(diff))*t)**2/3+1e-10
    return V,F,C
for n in range(2,10):
    for _ in range(60):
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        test(U,rng.normal(size=n),rng.uniform(.05,2))
print("480 closed records, matched delay traces, finite bounds and generator costs.")
U=fourier(3)
h=.75
diff=9/32
c=np.hypot(1,h)
G=np.repeat((h*h*np.eye(3))[None,:,:],3,axis=0)
G[2,0,1]=G[2,1,0]=diff
for s in [-1,1]:
    check(test(U,np.ones(3),1)[1],0)
    for i in range(3):
        check(test(U,np.full(3,c),1)[1],0)
        for j in range(i+1,3):
            H=c*c+s*s*G[:,i,j]
            V,F,C=test(U,H,np.pi/diff)
            check(V,9/256 if (i,j)==(0,1) else 0)
            check(F,80/81 if (i,j)==(0,1) else 0)
for t in np.linspace(.01,2*np.pi/diff,400):
    V,F,_=test(U,c*c+G[:,0,1],t)
    check(F,1-((5+4*np.cos(diff*t))/9)**2)
print(f"Three modes. Gap {diff:.8f}, variance {V:.8f}, peak {80/81:.8f}.")
# Weak mixing between the first two states and the third.
P=np.eye(3,dtype=complex)
P[:2,:2]=fourier(2)
for angle in [0.,.01,.1,.5]:
    x,y=np.cos(angle),np.sin(angle)
    W=np.array([[1,0,0],[0,x,-y],[0,y,x]])@P
    V,F,_=test(W,c*c+G[:,0,1],np.pi/diff)
    check(V,2*diff**2*y*y/3)
    print(f"Mixing angle {angle:.2f}. Variance {V:.10f}, deficit {F:.8f}.")
U=np.array([[0,1],[1,0]])
for k in [1,2]:
    V,F,C=test(U,np.arange(2),k*np.pi)
    check(np.array([V,F,C]),np.array([1,0,(-1)**k]))
for t in [.7,1.92,5.4]:
    assert abs(1-abs(np.exp(1j*t))**2)<1e-12
print("Exact swap aliases and selected one-way phase control passed.")
