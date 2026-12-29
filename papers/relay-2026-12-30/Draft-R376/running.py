"""Continuous clock with memory. Exact alternating check and seeded matrix tests."""
from fractions import Fraction as F
from math import sqrt
import numpy as np
assert __debug__

def mul(x,y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]

def pair(l,w):
    return (l*l/(l*l+w*w),l*w/(l*l+w*w))

def alternate(l):
    z=[pair(t,F(1)) for t in (l,1/l)]
    p=(F(1),F(0))
    q=p
    moments=[]
    for j in range(3):
        p=mul(p,z[j%2])
        q=mul(q,z[(j+1)%2])
        moments.append((p[0]+q[0])/2)
    y=2*l/(l*l+1)
    assert moments==[F(1,2),F(0),-y*y/4]
    print('alternating',l,1/l,'signed',*[str(c) for c in moments],
          'third agreement',(1+moments[-1])/2)
for l in [F(1),F(2),F(3),F(5)]:
    alternate(l)

rng=np.random.default_rng(621376)
def check(n,directed):
    pi=rng.uniform(.2,2,n)
    pi=pi/pi.sum()
    d=np.sqrt(pi)
    # Unmarked jumps are reversible. Marked flow has equal row/column sums.
    G=rng.uniform(0,.25,(n,n))
    G=(G+G.T)/2
    G-=np.diag(G.sum(1))
    J=rng.uniform(0,.1,(n,n))
    J=(J+J.T)/2
    if directed:
        J[np.arange(n),(1+np.arange(n))%n]+=rng.uniform(.04,.35)
    k=J.sum(1)/pi
    J=J/np.outer(d,d)
    K=np.diag(k)-G/np.outer(d,d)
    val,P=np.linalg.eigh(K)
    assert min(val)>0
    rt=(P*np.sqrt(val))@P.T
    ir=(P/np.sqrt(val))@P.T
    V=ir@J@ir
    u=rt@d/sqrt(pi@k)
    I=np.eye(n)
    assert np.linalg.norm(V@u-u)+np.linalg.norm(V.T@u-u)<1e-10
    assert np.linalg.norm(V,2)<=1+1e-11
    w=rng.uniform(0,2*k.mean())
    D=np.linalg.inv(K-1j*w*I)
    H=K@D
    U=2*H-I
    a,b,c=[(u@H@np.linalg.matrix_power(V@H,j)@u).real for j in range(3)]
    palm=d*k/(pi@k)
    raw=[(palm@D@np.linalg.matrix_power(J@D,j)@(k*d)).real for j in range(3)]
    assert np.max(np.abs(np.array([a,b,c])-raw))<1e-10
    delta=2+4*(b-a)
    assert delta>=-1e-11 and abs(delta-1-(u@U@V@U@u).real)<1e-10
    e=V@U@u+U.conj().T@u
    y=U.imag@u
    assert np.linalg.norm(e)**2<=2*delta+1e-10
    assert np.linalg.norm(H@V@H@u-.5j*y-.5*H@e)<1e-10
    mismatch=sum((P.T@u)**2*(val-w)**2/(val**2+w*w))
    assert mismatch<=np.linalg.norm(U.real@u)**2+1e-10
    assert np.linalg.norm(U.real@u)**2<=1+4*c+2*sqrt(2*max(0,delta))+1e-10
    f=V.T@U@u+U.conj().T@u
    assert np.linalg.norm(f)**2<=2*delta+1e-10
    assert abs(4*c + y@y - 2*y@(I-V)@y - (f@H@e).real)<1e-10
    assert np.linalg.norm(U.real@u)**2<=1+4*c+2*delta+1e-10
for directed in [True,False]:
    for n in [3,4,7,10]:
        for _ in range(100):
            check(n,directed)
print('800 finite clocks passed. Direct marked process, transformed moments and bounds.')
