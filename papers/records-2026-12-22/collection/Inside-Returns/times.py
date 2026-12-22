"""Finite return test, visible subspaces and exceptions. Run with NumPy."""
from itertools import product
from math import pi
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions.")

def adj(x):
    return x.conj().T

def check(x,y):
    assert np.max(np.abs(x-y))<3e-10

def assess(W,J,steps=16):
    d=J.shape[1]
    I=np.eye(d)
    check(adj(W)@W,np.eye(len(W)))
    check(adj(J)@J,I)
    C=[I]
    Y=J.copy()
    for _ in range(steps):
        Y=W@Y
        C.append(adj(J)@Y)
    B=C[1]
    S=B+adj(B)
    gap=(2*d+2*np.trace(C[2]).real-np.trace(S@S).real)
    residual=(W+adj(W))@J-J@S
    check(gap,np.linalg.norm(residual)**2)
    pred=[I,B]
    for n in range(2,steps+1):
        pred.append(pred[-1]@S-pred[-2])
    errors=[np.linalg.norm(x-y) for x,y in zip(C,pred)]
    for k,e in enumerate(errors):
        assert e<=k*(k-1)/2*np.linalg.norm(residual)+1e-9
    return C,gap,errors

def model(edges,v=.8):
    n=max(map(max,edges))+1
    s=np.array(list(product([1,-1],repeat=n)))
    d=len(s)
    p=np.prod([1+v*s[:,i]*s[:,j] for i,j in edges],axis=0)
    p=np.sqrt(p/p.sum())
    rate=(1+v*v)*(1+3*v*v)/(8*n)
    K=np.eye(d)
    for x in range(d):
        for i in range(n):
            y=x^(1<<i)
            f=rate*p[y]**2/(p[x]**2+p[y]**2)
            K[x,x]-=f
            K[y,x]+=f
    A=K*p[None,:]/p[:,None]
    check(A,A.T)
    eig,V=np.linalg.eigh(A)
    L=(V*np.sqrt(np.maximum(1-eig**2,0)))@V.T
    I=np.eye(d)
    J=np.vstack((I,0*I))
    U=np.block([[A,L],[L,-A]])
    R=2*J@J.T-np.eye(2*d)
    W=R@U
    S=p[:,None]*s
    return J,U,R,W,S

for name,graph in [('line',[(0,1),(1,2),(2,3)]),
                   ('ring',[(0,1),(1,2),(2,3),(0,3)]),
                   ('fork',[(0,1),(0,2),(0,3)])]:
    J,U,R,W,S=model(graph)
    C,g,err=assess(W,J)
    check(g,0)
    check(max(err),0)
    Q=np.linalg.qr(S,mode='reduced')[0]
    small,gsmall,es=assess(W,J@Q)
    A=C[1]
    tail=A@Q-Q@(Q.T@A@Q)
    check(gsmall,4*np.linalg.norm(tail)**2)
    assert (gsmall>1e-7)==(name=='fork')
    alternate,altgap,_=assess(U,J)
    check(alternate[1],C[1])
    assert altgap>.2
    check(altgap,4*np.trace(np.eye(len(A))-A@A))
    print('%-4s  full gap=0  spins gap=%.10f  alternative gap=%.8f'%
          (name,abs(gsmall),altgap))
    for z in [0.,1.]:
        H=R-U+z*(np.eye(len(R))-R)
        lam,vec=np.linalg.eigh(H)
        def transform(t):
            return (vec*np.exp(-1j*t*lam))@vec.T
        t=pi/4
        D,gap,e=assess(transform(t),J)
        check(gap, 4*np.linalg.norm((np.eye(len(R))-J@J.T)@transform(t).real@J)**2)
        if not z:
            check(gap,0)
            check(max(e),0)
        else:
            assert gap>.1
        # Only the first compression is used for interpolation after saturation.
        B=D[1]
        f,V=np.linalg.eigh((B+adj(B))/2)
        angle=np.arccos(np.clip(f,-1,1))
        for u in [.17,1.57,4.11,-.81]:
            ratio=(u/t)*np.sinc(u*angle/(pi*t))/np.sinc(angle/pi)
            pred=(V*np.cos(angle*u/t))@adj(V)+(B-adj(B))/2@((V*ratio)@adj(V))
            if not z: check(pred,J.T@transform(u)@J)
    if name=='fork':
        print('Fork first compression shared by W and U, second average %.10f vs %.10f'%
              (np.trace(C[2])/len(A),np.trace(alternate[2])/len(A)))
        print('Max fork spin-only forecast error by step 16 (Frobenius) %.9f'%max(es))

# Full first and second amplitudes can agree away from saturation.
data=[]
for n in (3,4):
    I=np.eye(n)
    C,g,_=assess(np.roll(I,1,axis=0),I[:,:1])
    data.append((np.array(C[:4]).ravel().tolist(),g))
assert data==[([1.,0.,0.,1.],2.),([1.,0.,0.,0.],2.)]
print('Cyclic shift controls, steps 0..3 and gap:',data)
# Integer-time phases do not determine a continuous frequency without a bound.
check(np.exp(-2j*pi*np.arange(9)),1)
check(np.exp(-2j*pi*.5),-1)
print('Aliased pair: integer amplitudes identical, half-step +1 vs -1.')
print('PASS: steps 0..16, gap, error bound, real-time interpolation, controls.')
