"""Numerical checks for the energy, interval and lifetime arguments in Return."""
from math import sqrt
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
TOL=3.e-11

def eq(x,y):
    np.testing.assert_allclose(x,y,rtol=TOL,atol=TOL)

def mins(x):
    a=np.asarray(x)
    rows=[]
    while len(a):
        rows.append(a.sum())
        a=np.minimum(a[:-1],a[1:])
    return np.array(rows)

def pot(x):
    return mins(x).sum()

def intervals():
    count=0
    for n in range(1,8):
        for row in product(range(3),repeat=n):
            f=np.array(row,dtype=int)
            m=np.r_[mins(f),0,0]
            h=mins(np.r_[0,f]+np.r_[f,0])
            assert h[0]==2*m[0]
            assert np.all(h[1:]>=m[:n]+m[2:n+2])
            assert h.sum()>=2*m.sum()+m[0]-m[1]
            assert m[0]-m[1]>=max(f)
            count+=1
    print('Interval minima and shifted sums checked on',count,'nonnegative packets.')

def check_bound(c,after,A,r):
    # A[n,i,k] is the norm of the transition with common transfer label k.
    n=len(c)
    k=(n+1)**2//4
    C=c.sum()
    loss=C-after.sum()
    delta=np.maximum(0,c-after).sum()
    assert C<=1+TOL and loss>=-TOL and loss<=delta+TOL
    h=sqrt(2*max(0,loss))
    eq((A*A).sum(axis=2),1)
    D=np.diff(A,axis=0)
    lam=(c[:,None,None]*D*D).sum()/4
    assert lam<=loss+TOL
    R=(c[:,None]*A[1:,0]*A[:-1,1]).sum()
    assert r<=R+TOL
    if min(c)>1.e-12:
        assert R*R<=8*C*C*lam*(1/c).sum()+TOL
    L=A[1:]*A[:-1]/2
    q=np.minimum(L[:,0],L[:,1])
    M=c[:,None]*q
    B=M.max(axis=0).sum()
    assert R*R/4-h<=M.sum()+TOL and M.sum()<=n*B+TOL
    split=np.stack([q,q,L[:,0]-q,L[:,1]-q],axis=1)
    variation=(np.minimum(c[:-1],c[1:])[:,None,None]*np.abs(np.diff(split,axis=0))).sum()
    assert variation<=6*h+TOL
    pieces=(c[:,None,None]*split).reshape(n,-1)
    split_sum=sum(pot(f) for f in pieces.T)
    assert split_sum+TOL>=pot(c)-k*(lam+3*h)
    t=np.zeros(n)
    for j in range(n):
        for i in (0,1):
            for pos,a in enumerate(L[j,i]):
                if a:
                    m=j+i+pos-n-1
                    assert 0<=m<n
                    t[m]+=c[j]*a
    assert np.all(t+TOL>=after)
    eq(t.sum(),C-lam)
    assert pot(t)+TOL>=split_sum+B
    assert pot(t)<=pot(after)+k*(loss-lam)+TOL
    bound=4*n*(pot(after)-pot(c)+k*loss)+4*(3*n*k+1)*h
    assert R*R<=bound+TOL
    assert bound<=4*n*k*delta+4*(3*n*k+1)*sqrt(2*delta)+TOL

S=np.array([1,1,-1,-1])
U=np.array([1,-1,1,-1])

def random_channels():
    rng=np.random.default_rng(79036)
    total=0
    for n in (1,2,3,5,8):
        d=n+1
        for repeat in range(50):
            # Each charge sector maps to a superposition of final reference level
            # and record. Additional environment energy identifies k=m-j.
            V=np.zeros((2*n+2,4,d,2,d),complex)
            A=np.zeros((d,2,2*n+2))
            for j in range(n+2):
                basis=[(i,j-i) for i in [0,1] if 0<=j-i<d]
                g=rng.normal(size=(4*d,len(basis)))+1j*rng.normal(size=(4*d,len(basis)))
                iso=np.linalg.qr(g)[0].reshape(4,d,-1)
                for m in range(d):
                    pos=m-j+n+1
                    for col,(i,a) in enumerate(basis):
                        V[pos,:,m,i,a]=iso[:,m,col]
                        A[a,i,pos]=np.linalg.norm(iso[:,m,col])
            W=V.reshape(-1,2*d)
            eq(W.conj().T@W,np.eye(2*d))
            rank=repeat%d+1
            g=rng.normal(size=(d,rank))+1j*rng.normal(size=(d,rank))
            rho=g@g.conj().T
            rho/=rho.trace()
            if repeat%4==0:
                signs=np.where(np.arange(d)<=repeat%d,1,-1)
                rho=(rho+rho*signs[None,:]*signs[:,None])/2
            out=np.einsum('klmia,ab,klnib->mn',V,rho,V.conj(),optimize=True)/2
            eq(np.trace(out),1)
            off=np.einsum('klma,ab,klmb->l',V[:,:,:,1,:],rho,V[:,:,:,0,:].conj(),optimize=True)
            r=abs(np.dot(U,off.real)-1j*np.dot(U*S,off.imag))
            c=np.abs(np.diag(rho,1))
            after=np.abs(np.diag(out,1))
            check_bound(c,after,A,r)
            total+=1
    print('All intermediate bounds passed for',total,'covariant instruments with mixed or pure inputs.')

def apparatus(n):
    d=n+1
    q=1/sqrt(3)
    diag0=(1+S*q)/4
    diag1=(1-S*q)/4
    upper=U*q*(1-1j*S)/4
    amp=np.stack([np.sqrt(diag0),upper/np.sqrt(diag0)],axis=1)
    eq(np.abs(amp[:,1])**2,diag1)
    M=np.zeros((4,2*d,2*d),complex)
    for j in range(n+2):
        source=[(i,i*d+j-i) for i in [0,1] if 0<=j-i<d]
        for i,a in source:
            for _,b in source:
                M[:,b,a]=amp[:,i]/sqrt(len(source))
    eq(sum(L.conj().T@L for L in M),np.eye(2*d))
    H=np.diag(np.r_[np.arange(d),np.arange(d)+1])
    eq(H@M,M@H)
    return M

def transition(n):
    T=(2*np.eye(n)+np.eye(n,k=1)+np.eye(n,k=-1))/4
    T[0,0]+=(sqrt(2)-1)/4
    T[-1,-1]+=(sqrt(2)-1)/4
    return T

def explicit(n):
    d=n+1
    M=apparatus(n)
    rho=np.ones((d,d),complex)/d
    c=np.ones(n)/d
    q=1/sqrt(3)
    T=transition(n)
    A=np.zeros((d,2,2*n+2))
    for i,j,l in product(range(2),range(d),range(2)):
        A[j,i,n+1-l]=np.linalg.norm(M[:,d*l:d*(l+1),d*i+j])
    for _ in range(9):
        E=np.array([[np.trace((M0.conj().T@M0)[i*d:(i+1)*d,j*d:(j+1)*d]@rho)
                     for i,j in [(0,0),(0,1),(1,1)]] for M0 in M])
        eq(E[:,0],(1+S*q)/4)
        eq(E[:,2],(1-S*q)/4)
        eq(E[:,1],U*q*(1-1j*S)*c.sum()/4)
        out=[]
        for i in (0,1):
            A0=M[:,:,i*d:(i+1)*d]
            full=(A0@rho@A0.conj().transpose(0,2,1)).sum(axis=0)
            out.append(full[:d,:d]+full[d:,d:])
        p=np.dot(np.arange(d),np.diag(rho-out[0])).real
        w=np.dot(np.arange(d),np.diag(out[1]-rho)).real
        eq(p,n/(2*d))
        eq(w,p)
        R2=2*q*q*c.sum()**2
        assert R2<=(p+w)*(2-p-w)+TOL
        rho=(out[0]+out[1])/2
        eq(np.diag(rho),np.ones(d)/d)
        eq(np.diag(rho,1),T@c)
        check_bound(c,T@c,A,sqrt(R2))
        c=T@c

def decay(n):
    T=transition(n)
    c=np.ones(n)/(n+1)
    i=np.arange(n)
    price=2*i*(n-1-i)+n*(2+sqrt(2))
    eq(price-T@price,np.ones(n))
    budget=(n-1)*(n-2)/3+n*(2+sqrt(2))
    eq(price.mean(),budget)
    eq(np.linalg.solve(np.eye(n)-T,c).sum()/c.sum(),budget)
    q=1/sqrt(3)
    vals=[]
    for t in [0,1,10,100,n*n]:
        vals.append(q*(np.linalg.matrix_power(T,t)@c).sum())
    # Starting at use 1. Threshold is half of the initial contrast.
    init=c.sum()
    m=0
    while c.sum()>init/2:
        c=T@c
        m+=1
        assert m<20*n*n
    return ' '.join('%0.8f'%x for x in vals)+(' %d %0.8f'%(m,budget))

if __name__=='__main__':
    intervals()
    random_channels()
    for n in range(1,13):
        explicit(n)
    print('Histogram, signed energy drifts and coherence recursion matched 108 exact-channel updates.')
    print('Closed exchange. Mean tagged energy drift in gap units.')
    for a in [0.5,1/sqrt(3)]:
        print('b=v=%0.10f  lower bound %0.10f'%(a,(1-sqrt(1-2*a*a))/2))
    print('N is the maximum reference energy. a=1/sqrt(3) throughout.')
    print('N   b=v after 0, 1, 10, 100, N^2 prior uses, uses to half, sum of all v divided by initial v')
    for n in [1,2,4,8,16,32,64]:
        print('%2d'%n,decay(n))
