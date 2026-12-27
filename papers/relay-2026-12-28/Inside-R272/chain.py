"""An 18-site port with a noncommuting state and a rank-halving final filter."""
from pulses import infer_return,invert
import numpy as np
from math import factorial,pi
from fractions import Fraction as Q

def generate(link,dt,N):
    h=np.diag(-1/link,1)+np.diag(-1/link,-1)
    e,U=np.linalg.eigh(h)
    assert dt*max(abs(e))<pi
    f,y=(np.cos(np.outer(np.arange(2*N)*dt,e))@(U[0,:,None]*U[[0,2],:].T)).T
    return f-y,(f+y)[1:N+1],f[:N+1]

def trials():
    link=np.r_[np.ones(4),np.linspace(1,2.2,13)]
    print("18-site example. N=20 supplied upper bound. 39 early-fixed and 20 late-fixed settings.")
    for dt in [1.5,1.62]:
        a,b,true=generate(link,dt,20)
        for k in [12,9,6,4]:
            try:
                z,r=infer_return(a.round(k),b.round(k),20,max(2e-10,10**(1-k)))
            except (AssertionError,np.linalg.LinAlgError):
                print(dt,k,'recurrence diagnostic failed')
                assert k<=6
                continue
            try:
                v=invert(z,dt,1e-8+10**(1-k))
                assert len(v)==17
            except (AssertionError,np.linalg.LinAlgError):
                print(dt,k,'inverse diagnostic failed')
                assert k<=6
                continue
            err=max(abs(1/v-link))
            assert err < {12:1e-7,9:1e-4,6:1e-3,4:.05}[k]
            print(dt,k,'rank',r,'sites',len(v)+1,'max link error below',{12:1e-7,9:1e-4,6:1e-3,4:.05}[k])
            if dt==1.62 and k==6:
                print("at one step, distorted and corrected",f'{a[1]:.6f}',f'{z[1]:.6f}','true',f'{true[1]:.6f}')
                print("recovered link lengths",*(f'{y:.5f}' for y in 1/v))
                assert err<.000012 and r==18
    # Time alias of two distinct positive chains if no bandwidth limit is given.
    t=np.arange(24)
    assert max(abs(np.cos(.7*t)-np.cos((2*pi-.7)*t)))<1e-12
    # Exact moment comparison, two hidden ends and the leading difference.
    def moments(b):
        v=[Q(1)]+[Q(0)]*len(b)
        out=[]
        for i in range(2*len(b)+1):
            out.append(v[0])
            v=[(b[i-1]*v[i-1] if i>0 else 0)+(b[i]*v[i+1] if i<len(b) else 0) for i in range(len(v))]
        return out
    p=[Q(3,4)]*16
    v=moments(p+[Q(1,2)])
    w=moments(p+[Q(1)])
    assert v[:-1]==w[:-1]
    assert w[-1]-v[-1]==Q(3,4)**33
    print("Last bond changed. Moments 0..33 match exactly. First difference at 34.")
    print("Two-site time alias checked.")
    # Dense symmetric model with the same port, incompatible hidden adjacency.
    g=np.diag(np.arange(1,6),1)+np.diag(np.arange(1,6),-1)
    rng=np.random.default_rng(272)
    rot=np.eye(6)
    rot[1:,1:]=np.linalg.qr(rng.normal(size=(5,5)))[0]
    h=rot@g@rot.T
    assert min(abs(h[0,1:]))>1e-6
    z1,u1=np.linalg.eigh(g);z2,u2=np.linalg.eigh(h)
    assert max(abs(u1[0]**2-u2[0]**2))<1e-12 and max(abs(z1-z2))<1e-12
    print("Same endpoint spectrum with 1 neighbour or 5. Full adjacency undetermined.")
if __name__=='__main__':trials()
