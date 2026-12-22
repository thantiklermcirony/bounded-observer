"""Reconstruct the valid path, the early-time window and the two/four-site test."""
from itertools import product
from fractions import Fraction as Q
from math import sqrt
import numpy as np
from scipy.fft import dst
import meter as r

if not __debug__:raise RuntimeError('Keep assertions enabled.')

def controls():
    # The unknown old word and tag are swapped to the source before these links.
    # They are spectators for all five, including for coherent superpositions.
    hits=0
    for e,n,d in product(r.addresses,range(2),range(2)):
        B=r.links(e,n,d)
        V=r.history(B).reshape(6,r.n,2)*sqrt(6)
        r.check(V[0],r.start)
        for i,b in enumerate(B):
            r.check(V[i+1],b@V[i])
            r.check(b.T@V[i+1],V[i])
            r.check(b.T@b@b.T,b.T)
        r.check(V[-1],(-1)**(n+d)*np.stack([r.basis(r.a(b,d)) for b in range(2)],axis=1))
        for w,h,b in product(r.words,(0,1),(0,1)):
            # Recover the actual final physical labels after the last swap.
            old=(w,b,h)
            aux=(1,1,1)
            load=((aux,b,0),(w,h))
            r.check(V[0,:,b],r.basis(load[0]))
            k=np.argmax(np.abs(V[-1,:,b]))
            mid,cell,bit=r.states[k]
            out=((load[1][0],cell,bit),(mid,load[1][1]))
            assert out==((old[0],old[1],d),(aux,old[2]))
            assert sum(out[0][0])+sum(out[1][0])+out[0][1]==sum(w)+3+b
            hits+=1
    assert hits==2592
    print('Five forward and adjoint links match for 24 devices. Load and return labels:',hits)

def clock():
    ntest=0
    for L,m in [(64,1),(128,1),(1824,8),(7200,32),(28928,16)]:
        # Exact path eigenbasis via type-I sine transform.
        e=np.zeros(L);e[0]=1
        coef=dst(e,type=1,norm='ortho')
        en=2*np.cos(np.pi*np.arange(1,L+1)/(L+1))
        peak=0
        for t in np.linspace(L/4,L/3,31):
            x=dst(coef*np.exp(-1j*t*en),type=1,norm='ortho')
            r.check(np.vdot(x,x),1)
            wrong=np.linalg.norm(x[:7*m])**2
            assert wrong<=8*(7*m/L)**2 + 2*(5/6)**L + 1e-12
            peak=max(peak,wrong)
            ntest+=1
        print('L %5d  M %2d   max sampled early mass %.7f   bound %.7f'%(L,m,peak,8*(7*m/L)**2+2*(5/6)**L))
    assert ntest==155
    print('Path times checked:',ntest)

def common(n,c):
    x=np.array(list(product(range(3),repeat=n)))
    R=np.array([[1,0,c],[0,1,0],[c,0,1]])/3
    s=np.ones((1,1))
    for i in range(n):s=np.kron(s,R)
    k=x.sum(1)
    return s*(k[:,None]==k)

def four():
    W=np.zeros((9,9))
    W[2,6]=W[6,2]=1
    WW=np.kron(W,W)
    def eval_state(n,draw):
        return sum(float(p)*common(n,float(c)) for p,c in draw)
    fixed=[(Q(1),Q(4,5))]
    burst=[(Q(64,81),Q(9,10)),(Q(17,81),Q(0))]
    for n in [1,2,3]:r.check(eval_state(n,fixed),eval_state(n,burst))
    r.check(eval_state(1,fixed),np.eye(3)/3)
    for name,draw in [('fixed',fixed),('burst',burst)]:
        R=eval_state(4,draw)
        r.check(np.diag(R),np.ones(81)/81)
        a=sum(p*c**2 for p,c in draw)
        b=sum(p*c**4 for p,c in draw)
        r.check(np.trace(eval_state(2,draw)@W)*9/2,float(a))
        r.check(np.trace(R@WW)*81/4,float(b))
        print('%-6s  scaled pair %s  scaled disjoint pairs %s   variance %s'%(name,a,b,b-a*a))
    assert Q(64,81)+Q(17,81*2**16)<Q(79013,100000)
    print('Equal reduced states through three sites. Burst ceiling at M=16 < 0.79013.')

if __name__=='__main__':
    controls()
    clock()
    four()
