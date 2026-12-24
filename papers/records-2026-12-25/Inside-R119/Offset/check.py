"""Autocorrelation bounds, finite placement and actual quantum effects."""
import numpy as np
from math import pi, sin, cos, sqrt
rng=np.random.default_rng(47119)
def normalized(x):return x/np.linalg.norm(x)
def sine(M):return normalized(np.sin(np.arange(1,M+2)*pi/(M+2)))
def corr(x,k):return x[:-k]@x[k:] if k>0 else x@x
def directions(x,H,prior):
    edges=np.convolve(x[:-1]*x[1:],prior)
    rows=np.stack((np.r_[0,edges],np.r_[edges,0]),axis=1)
    norm=np.linalg.norm(rows,axis=1)
    unit=np.tile([1/sqrt(2)]*2,(len(rows),1))
    unit[norm>0]=rows[norm>0]/norm[norm>0,None]
    return unit,sum(norm)/sqrt(2)
def errors(x,H,t):
    y=np.pad(x,1)
    V=np.stack((np.r_[0,y[:-1]],np.r_[y[1:],0]),axis=1)/sqrt(2)
    choices=np.pad(t,((1,1),(0,0)),constant_values=1/sqrt(2))
    assert np.max(abs(np.linalg.norm(choices,axis=1)-1))<1e-13
    s=np.array([np.sum((V-y[:,None]*choices[q:q+len(y)])**2)/4 for q in range(H+1)])
    M=len(x)-1
    lb=4/(M+2)**4
    bound=(1-cos(pi/(M+2))*(2-cos(pi/(H+2))))/2
    for k in range(1,(H+1)//2+1):
        assert 1-corr(x,2*k)<=4*k*sqrt(max(s))+1.e-12
        lb=max(lb,(1-cos(pi/(M//(2*k)+2)))**2/(16*k*k))
    assert max(s)+1e-12>=max(lb,bound)
    return s

def actual(x,H,t,q):
    # q is a physical shift on a fixed ladder. Include one vacant lower edge and two upper ones.
    K=len(x)+H+4
    energies=(np.arange(3)[:,None]+np.arange(K)[None,:]).ravel()
    F=np.zeros((3*K,3*K))
    for n in range(K+2):
        idx=np.flatnonzero(energies==n)
        k=n-3
        if len(idx)==3:
            left,right=t[k] if 0<=k<len(t) else [1/sqrt(2)]*2
            a=np.array([right,0.,left])
            b=np.array([0.,1.,0.])
            c=np.array([-left,0.,right])
            F[np.ix_(idx,idx)]=np.outer(a+b,a+b)/2+np.outer(c,c)
        else:F[idx,idx]=1
    assert np.linalg.norm(F@F-F)<1e-12
    assert np.linalg.norm((energies[:,None]-energies)*F)<1e-13
    c=np.zeros(K)
    c[2+q:2+q+len(x)]=x
    success=0
    for sign,P in [(1,F),(-1,np.eye(3*K)-F)]:
        state=np.kron(np.array([.5,sign/sqrt(2),.5]),c)
        d=state@P@state
        overlap=abs(state@(P@state))**2
        assert 1-overlap<2*(1-d)+1e-12
        success+=d/2
    return 1-success

def test():
    x=sine(2)
    t,j=directions(x,1,[.5,.5])
    a=errors(x,1,t)
    assert abs(j-(1+sqrt(5))/4)<1.e-14
    assert max(abs(a-(3-sqrt(5))/8))<1.e-14
    print('M=2 and H=1, sign errors from the full matrices',*(f'{actual(x,1,t,q):.12f}' for q in (0,1)))
    for trial in range(160):
        M=int(rng.integers(1,14))
        H=int(rng.integers(0,11))
        x=normalized(rng.random(M+1))
        pi0=rng.dirichlet(np.ones(H+1))
        t,j=directions(x,H,pi0)
        a=errors(x,H,t)
        assert abs(pi0@a-(1-j)/2)<1e-12
        q=int(rng.integers(0,H+1))
        assert abs(actual(x,H,t,q)-a[q])<1e-12
        angle=rng.uniform(-pi,pi,M+H+1)
        u=np.stack((np.sin(angle),np.cos(angle)),axis=1)
        assert pi0@errors(x,H,u)+1.e-12>=pi0@a
    print('160 displaced readers, 160 random competitors, 162 full projection tests passed.')
def builder(M,H):
    u=np.arange(1,M+2,dtype=float)
    x=normalized((u*(M+2-u))**2)
    k=np.arange(M+1+H)
    s=2/(k+1)-2/(M+H+1-k)
    t=np.abs(np.stack((1-s,1+s),axis=1))/np.sqrt(2*(1+s*s))[:,None]
    return max(errors(x,H,t))
def returns():
    for M in (1,2,3,5,8,15):
        for x in (sine(M),normalized(rng.random(M+1))):
            B=corr(x,1)
            S=(1+corr(x,2))/2
            for u in (0.,.5,1.,1/(1+B*B),.84):
                d=.5+B*sqrt(u*(1-u))
                sig=(u+(1-u)*S+2*B*sqrt(u*(1-u)))/2
                full=(sqrt(u)+B*sqrt(1-u))**2/2
                for s in (1,-1):
                    V=np.array([[sqrt(u),s*sqrt(1-u)],[s*sqrt(1-u),sqrt(u)]])/sqrt(2)
                    U=np.diag([1,-1])@V@np.diag([1,-1])
                    assert np.linalg.norm(U.T@U+V.T@V-np.eye(2))<1e-12
                    z=np.pad(x,1)
                    Y=V@np.stack([np.r_[z,0],s*np.r_[0,z]])/sqrt(2)
                    p=(Y[0,:-1]+s*Y[1,1:])/sqrt(2)
                    assert abs(np.sum(Y**2)-d)<1e-13
                    assert abs(p@p-sig)<1e-13
                    assert abs((p@z)**2-full)<1e-13
                assert sig<=(1+S+sqrt((1-S)**2+4*B*B))/4+1e-13
                assert full<=(1+B*B)/2+1e-13
    print('120 one-copy instrument projections and three score formulas passed.')

if __name__=='__main__':
    test()
    returns()
    print('Constructive worst errors. A column heading specifies the last allowed placement.')
    print('  M          H=1        H=floor(sqrt(M))     H=M (sine)')
    for M in (16,64,256,1024,4096):
        e=sin(pi/(2*(M+2)))**2
        print('%4d   %.6e     %.6e       %.6e'%(M,min(e,builder(M,1)),min(e,builder(M,int(sqrt(M)))),e))
