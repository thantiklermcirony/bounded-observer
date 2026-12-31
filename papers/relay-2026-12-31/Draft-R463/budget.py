"""Sharp cumulative survival. Clock matrices only, no experimental data."""
from math import pi,log,exp,sqrt
import numpy as np

def close(x,y):
    assert np.max(np.abs(x-y))<3e-9

def capacity(d,N,p):
    if d==0 or N==0:
        return 0.
    if d>=N:
        return N*p
    if p==1:
        return float(d)
    return -d*np.expm1(N/d*np.log1p(-p))

def cascade(d,N,p):
    if d>N or d==0:
        raise ValueError
    W=np.eye(d+1,dtype=complex)
    t=(1-p)**(.5/d)
    s=sqrt(max(0,1-t*t))
    for i in range(1,d+1):
        z=t*np.exp(2j*pi*(i-1)/N)
        W[[0,i]]=np.array([[z.conjugate(),s],[-s,z]])@W[[0,i]]
    return W

def inspect(W,a,state,N):
    B=W[a:,a:]
    x=W[a:,:a]
    X=x@state@x.conj().T
    p=float(np.trace(X).real)
    Z=np.eye(len(B),dtype=complex)
    c=[]
    for _ in range(N):
        c.append(float(np.trace(X).real))
        Z-=X
        X=B@X@B.conj().T
    close(np.trace(Z).real,len(B)-sum(c))
    assert np.linalg.eigvalsh(Z)[0]>=-2e-9
    assert np.linalg.det(Z).real>=(1-p)**N-2e-9
    assert sum(c)<=capacity(len(B),N,max(0,min(1,p)))+2e-9
    return np.array(c)

def mixed():
    rng=np.random.default_rng(753)
    k=0
    for n in range(2,13):
        for a in range(1,n):
            for _ in range(8):
                z=lambda t:rng.normal(size=(t,t))+1j*rng.normal(size=(t,t))
                W=np.linalg.qr(z(n))[0]
                M=z(a)
                state=M@M.conj().T
                state/=np.trace(state)
                inspect(W,a,state,2*n+1)
                k+=1
    return k

if __name__=='__main__':
    tested=0
    for N in range(1,27):
        for d in range(1,N+1):
            for p in [0.,.07,.35,.5,.81,.96,1.]:
                W=cascade(d,N,p)
                close(W.conj().T@W,np.eye(d+1))
                close(abs(W[0,0])**2,1-p)
                close(np.linalg.matrix_power(W[1:,1:],N),np.eye(d)*(1-p)**(.5*N/d))
                v=inspect(W,1,np.ones((1,1)),N)
                close(v.sum(),capacity(d,N,p))
                tested+=1
    print('cascade optima checked',tested,'random controllers with arbitrary spectra',mixed())
    for N,d in [(8,3),(12,4),(12,8)]:
        x=inspect(cascade(d,N,.5),1,np.ones((1,1)),N)
        print('N=%d d=%d mean %.7f endpoint %.7f'%(N,d,x.mean(),x[-1]))
    assert (1000*986-999*499)**986*1000**13 < 499**999*986**986
    N=999
    lo,hi=.499,.501
    # Use p_2 plus N-1 later probabilities. Optimize the upper bound
    # over the feasible p_2 interval by checking the derivative sign.
    for d in range(1,N+1):
        c=lambda p:capacity(d,N,p)-p
        if d==1:
            z=lo
        elif d==N:
            z=hi
        else:
            z=max(lo,min(hi,1.-exp(-log(N)*d/(N-d))))
        if c(z)>=(N-1)*lo:
            print('inactive dimension >=',d,'total >=',d+1)
            print('previous, threshold, passing %.9f %.9f %.9f'%(
                capacity(d-1,N,hi)-hi,(N-1)*lo,c(z)))
            break
    for p in [.5,.499,.249,.2485]:
        d=next(k for k in range(1,N+1) if capacity(k,N,.501)>=N*p)
        print('threshold mean',p,'requires total',1+d)
