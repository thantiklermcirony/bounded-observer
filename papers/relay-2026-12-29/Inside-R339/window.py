"""Finite chain synthesis, conditional unknown-time examples and recurrence."""
import numpy as np
import itertools as it
from scipy.linalg import expm
from math import pi
def blank(z,m):
    w=np.asarray(z)/(2*pi*m)
    w=w-np.rint(w)
    return (np.sinc(m*w)/np.sinc(w))**2
def chain(m):
    e=(np.arange(m)-(m-1)/2)/m
    V=np.linalg.qr(np.vander(e,increasing=True))[0]
    J=(V.T*e)@V
    J2=np.diag(np.diag(J,1),1)+np.diag(np.diag(J,-1),-1)
    assert np.linalg.norm(J2-J)<1.e-10
    return J2
for m in (2,3,4,5,7,9,12):
    J=chain(m)
    for x in np.linspace(-3*pi*m,3*pi*m,47):
        assert abs(abs(expm(-1j*x*J)[0,0])**2-blank(x,m))<1.e-9
print("329 direct nearest-neighbour pointer evolutions passed.")

def star(levels,u,m):
    # Average over first slot. Conditional product over other slots is order-independent.
    x=np.asarray(levels)-np.mean(levels)
    u=np.asarray(u)
    fails=[]
    for i,v in enumerate(x):
        q=np.ones(u.shape)
        for j,w in enumerate(x):
            if i!=j:
                q*=1-(1-blank((v+w)*u,m))*(1-blank((v-w)*u,m))
        fails.append(q)
    return 1-np.mean(fails,axis=0)
def explicit(e,u,m):
    # Four copies and 6 two-level pointers, conditioned only on carrier indices.
    x=np.asarray(e)-np.mean(e)
    J=chain(m)
    r=2*(len(x)-1)
    co=[]
    for i in range(r):
        co.append(np.kron(np.eye(m**i),np.kron(J,np.eye(m**(r-1-i)))))
    mask=[k for k,bits in enumerate(it.product(range(m),repeat=r))
          if any(bits[j] and bits[j+1] for j in range(0,r,2))]
    hits=[]
    for p in it.permutations(x):
        z=[d for y in p[1:] for d in (p[0]-y,p[0]+y)]
        h=np.einsum('i,ijk->jk',z,co)
        psi=expm(-1j*u*h)[:,0]
        hits.append(np.linalg.norm(psi[mask])**2)
    return np.mean(hits)
for e in [[-1,-.5,.5,1],[-1,-1,1,1],[-2,0,0,0]]:
    for u in [.85,3.4]:
        assert abs(star(e,u,2)-explicit(e,u,2))<1e-10
print('144 full conditional six-bit bank evolutions checked against the product formula.')
M=1024
times=np.linspace(32,512,20001)*pi
assert np.max(abs(star([-1,1,-1,1],times,M)))==0
v=star([-1,1,-.5,.5],times,M)
assert v.min()>=127/128
print('M=1024. 20001 samples of [32*pi,512*pi]. Minimum mark %.10f. Analytic lower bound %.7f.'%(v.min(),127/128))
assert abs(star([1,-1,.5,-.5],4*pi*M,M))<1.e-12
print('Known recurrence at 4*pi*M. All marks erased by continued evolution.')
for m in [16,64,1024]:
    t=pi*m/4
    h=star([1,-1,.5,-.5],t,m)
    print('M=%4d  u=pi*M/4  mark %.8f'%(m,h))
