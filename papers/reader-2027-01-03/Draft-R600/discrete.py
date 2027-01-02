"""Conditional 3D local channel. Exact arithmetic and small direct polar checks."""
import os
for v in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[v]='1'
from fractions import Fraction as Q
from math import comb,isqrt
from itertools import combinations
import numpy as np

A=Q(689,1386)
B=1-A
u=-4*A+5*B
v=A-B
def net(n,b,m):
    return (m-4*n+9*b,m+n-2*b)

def arithmetic():
    assert (u,v)==(Q(729,1386),Q(-8,1386))
    assert u*2+v*9==1 and u*8+v*729==0
    assert -4*2+9==1==5*2-9
    assert 8215-8213==2 and 1229-1220==9
    nodes=(0,1220,1229,2749,2756,2788,3400,4211,4241,5220,5229,6622,6626,8213,8215,10000)
    levels=[0]+[a*n for n in nodes[1:] for a in (1,-1)]
    M=80**3//2
    m=M//2
    j=isqrt(M)
    pairs=0
    for n in levels:
        for b in range(-j,j+1):
            r,s=net(n,b,m)
            assert 2*(r-m)+9*(s-m)==n
            assert net(n+1,b,m)==(r-4,s+1)
            assert net(n+1,b+1,m)==(r+5,s-1)
            assert M//4+5<r<3*M//4-5 and M//4+1<s<3*M//4-1
            pairs+=1
    assert sum((j-abs(i))**2 for i in range(-j,j+1))*3==2*j**3+j
    delta=sum((max(0,j-abs(i))-max(0,j-abs(i-1)))**2 for i in range(-j,j+1))
    assert delta==2*j
    print('L=80. All 31 logical levels, exact count and route identities on',pairs,'(n,b) pairs.')
    print('Weights',A,B,'linear and cubic responses 1, 0. Envelope J',j,'shift squared',Q(3*delta,2*j**3+j))

def cube(L):
    # K = 0.1 times the inverse positive nearest-neighbour Laplacian on the zero-mean space.
    d=4*np.sin(np.pi*np.arange(L)/L)**2
    den=d[:,None,None]+d[None,:,None]+d[None,None,:]
    den[0,0,0]=1
    h=.1/den
    h[0,0,0]=0
    k=np.fft.ifftn(h).real
    mean=h.mean()
    m43=np.mean(h**(4/3))
    assert abs(k[0,0,0]-mean)<1.e-12
    assert abs(np.sum(k*k)-np.mean(h*h))<1.e-12
    assert np.sum(k**4)<m43**3
    assert np.sum(abs(k)**3)<=np.sqrt(np.mean(h*h)*m43**3)
    # Averages of signed phase sines, divided by their positive attenuation.
    # Each a,b entry is multiplied by N. Independent of the unknown uniform signal.
    e=k[::2]
    o=k[1::2]
    def phases(f):
        return 2*np.array([[np.sum(f(4*e)),np.sum(f(18*o))],
                           [np.sum(f(18*o)),np.sum(f(81*e))]])
    t=np.array([float(u),float(v)])
    a=np.array([-4,1])
    first=phases(lambda x:x)
    third=phases(lambda x:x**3/6)
    total=phases(np.sinh)
    alias=np.sum(e**3)-np.sum(o**3)
    assert abs(t@first@t-h[L//2,0,0]*(2*t[0]-9*t[1])**2)<2.e-10
    assert abs(t@third@t-4*(8*t[0])**2*alias/6)<2.e-11
    assert alias<3*.1*mean**2+1.e-13 # at least one |k_x| >= pi/3
    assert min(np.linalg.eigvalsh(total))>0
    assert t@total@t<a@total@a
    print('%3d   %.8f   %.8f   %.9f    %.8f    %.8f'%
          (L,mean,a@third@a,t@third@t,a@total@a,t@total@t))

def finite():
    # Direct dense single-raising maps, at M=10. No asymptotic error estimate is applied.
    M=10
    rng=np.random.default_rng(600)
    subsets=[]
    for k in range(M+1):
        s=np.zeros((comb(M,k),M))
        for i,idx in enumerate(combinations(range(M),k)):
            s[i,list(idx)]=1
        subsets.append(s)
    D=comb(M,M//2)
    maps=[]
    for k in range(M):
        x=(subsets[k+1]@subsets[k].T==k)*(2/M)
        R=np.zeros((D,D))
        R[:len(x),:x.shape[1]]=x
        l,_,r=np.linalg.svd(R)
        U=l@r
        assert np.linalg.norm(U.T@U-np.eye(D))<1e-11
        maps.append((R,U))
    checks=0
    for _ in range(6):
        g=rng.normal(size=M)*.08
        for charge in (2,9):
            z=np.exp(-1j*charge*g).mean()
            basis=[np.pad(np.exp(1j*charge*((s-.5)@g))/np.sqrt(len(s)),(0,D-len(s))) for s in subsets]
            for k,(R,U) in enumerate(maps):
                a,b=basis[k:k+2]
                ck=2*np.sqrt((M-k)*(k+1))/M
                err=np.linalg.norm(R@a-ck*z*b)**2/ck**2
                adj=np.linalg.norm(R.T@b-ck*z.conjugate()*a)**2/ck**2
                vf=(M-k-1)*(1-abs(z)**2)/((k+1)*(M-1))
                vr=k*(1-abs(z)**2)/((M-k)*(M-1))
                assert abs(err-vf)<1e-12 and abs(adj-vr)<1e-12
                cost=np.linalg.norm(U@a-z/abs(z)*b)**2
                assert cost<=2*(vf+vr)/abs(z)**2+1e-11
                checks+=1
    # Cyclic residual coordinate. Synthetic phases make the combined map circulant.
    d=25
    shift=np.roll(np.eye(d),1,axis=0)
    for _ in range(64):
        p,q=rng.uniform(-np.pi,np.pi,2)
        x=np.exp(1j*(-4*p+q))
        y=np.exp(1j*(5*p-q))
        R=float(A)*x*np.eye(d)+float(B)*y*shift
        l,_,r=np.linalg.svd(R)
        U=l@r
        target=np.ones(d)/np.sqrt(d)
        assert np.linalg.norm(U.T.conj()@U-np.eye(d))<1.e-11
        mu=float(A)*x+float(B)*y
        assert np.linalg.norm(U@target-target*mu/abs(mu))<1.e-11
    print('Dense polar comparisons',checks,'plus 64 synthetic checks of the two-route combination.')

if __name__=='__main__':
    arithmetic()
    print('L    K00          cubic A      cubic mixed    full sine A   full sine mixed  (variances times N)')
    for L in (8,16,32,64,128):
        cube(L)
    finite()
