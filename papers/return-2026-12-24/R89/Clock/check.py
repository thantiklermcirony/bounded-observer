"""Two independent checks. Spin path and a programmed joint propagator."""
from pathlib import Path
from itertools import product
from math import comb, factorial, sqrt, sin, cos, pi
from runpy import run_path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

tape=run_path(str(Path(__file__).resolve().parents[1]/'Tape/check.py'))
legal,gate=tape['legal'],tape['gate']

def law(h,t):
    c,s=cos(pi*t/2),-1j*sin(pi*t/2)
    return np.array([sqrt(comb(h,j))*c**(h-j)*s**j for j in range(h+1)])

def scalar(h):
    links=np.array([pi/2*sqrt(j*(h+1-j)) for j in range(1,h+1)])
    H=np.diag(links,1)+np.diag(links,-1)
    e,V=np.linalg.eigh(H)
    assert np.max(np.abs(e-(np.arange(h+1)-h/2)*pi))<1e-11
    assert np.max(np.abs(V[0]**2-abs(law(h,0.5))**2))<1e-11
    for k in range(h+1):
        moment=sum((-1)**j*comb(h,j)*j**k for j in range(h+1))
        assert moment==(0 if k<h else (-1)**h*factorial(h))
    for t in [0,0.01,0.5,0.7,1.0,1.93,2.0]:
        z=V@(np.exp(-1j*t*e)*V[0])
        assert np.linalg.norm(z-law(h,t))<1e-11
    return links

def programmed(h):
    # Sum over all commands and every legal data vector, including unpadded.
    pairs=[(p,d) for p in range(1<<h) for d in range(1<<(h+1)) if legal(d)]
    idx={a:i for i,a in enumerate(pairs)}
    m=len(pairs)
    v=np.arange(1,m+1,dtype=float)+1j*np.arange(m)[::-1]
    v/=np.linalg.norm(v)
    states=[v]
    rows,cols,w=[],[],[]
    for i,k in enumerate(scalar(h),start=1):
        dest=[idx[p,gate(d,i,(p>>(i-1))&1,i<h)] for p,d in pairs]
        assert sorted(dest)==list(range(m))
        dest=np.array(dest)
        nxt=np.empty_like(v)
        nxt[dest]=states[-1]
        states.append(nxt)
        rows.extend(i*m+dest)
        cols.extend((i-1)*m+np.arange(m))
        w.extend([k]*m)
    M=(h+1)*m
    H=coo_matrix((w,(rows,cols)),shape=(M,M)).tocsr()
    H+=H.T
    v0=np.r_[v,np.zeros(M-m,complex)]
    states=np.array(states)
    for t in (0.125,0.5,0.7,1,1.3,1.875,2):
        exact=law(h,t)[:,None]*states
        measured=expm_multiply(-1j*t*H,v0).reshape(h+1,m)
        assert np.linalg.norm(measured-exact)<1e-11
        assert np.linalg.norm(np.sum(abs(measured)**2,axis=1)-abs(law(h,t))**2)<1e-11
    assert np.linalg.norm(states[-1]-v)>0.01
    print(f'joint programmed Hamiltonian h={h} dimension={M} checked complex states at 7 times')
    print('Same clock counts as idle links despite different final data. Full return at 2T.')

def rival():
    a=np.array([sqrt(.5),.5,sqrt(.5)])
    e,V=np.linalg.eigh(np.diag(a,1)+np.diag(a,-1))
    assert np.allclose(e,[-1,-.5,.5,1])
    for t in (pi,3*pi/2):
        p=abs(V[-1]@(np.exp(-1j*t*e)*V[0]))**2
        assert abs(p-((2*sin(t/2)-sin(t))/3)**2)<1e-12
        assert (p>sin(t/3)**6)==(t==pi)
    print('Width 2 at t=pi. Fastest perfect clock 27/64 loses to rival 4/9.')

if __name__=='__main__':
    for h in range(1,65): scalar(h)
    print('h=1..64 eigenvalues, spectral weights, signed moments, dynamics passed')
    programmed(4)
    rival()
