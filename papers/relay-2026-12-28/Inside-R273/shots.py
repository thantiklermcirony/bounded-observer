"""Four readout bases, flagged losses and finite counts. Simulated launches only."""
import os
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[name]="1"
import numpy as np
from math import sqrt,log,expm1
from scipy.special import betaincinv
from passive import adj,annihilator,lift,launch,check
from swap import swaps,moved

def branches(U,rho,c,b,j):
    T=len(b)
    cols=launch(U,c,T)
    bins=1<<(2*T)
    a=annihilator(len(U).bit_length()-1,0)
    V=np.linalg.matrix_power(U,T)
    D=sum(1<<(2*i) for i in range(T))
    ref=cols[D::bins]
    H,P,L,B=[np.zeros_like(U,dtype=complex) for _ in range(4)]
    for i,t in enumerate(b):
        v=np.linalg.matrix_power(U,i)
        B+=t*adj(adj(v)@a@v)
        H+=t*(-1)**i*cols[(D^(1<<(2*i)))::bins]
        P+=t.conjugate()*(-1)**(i+1)*cols[(D^(1<<(2*i+1)))::bins]
        idx,sign=moved(D,i,j)
        L+=t*sign*cols[idx::bins]
    factor=((1+c)/2)**T
    eta=2*(1-c)/(1+c)
    check(H,(-1)**T*sqrt(eta)*factor*V@B)
    check(P,(-1)**T*sqrt(eta)*factor*V@adj(B))
    def p(x):return np.trace(x@rho@adj(x)).real
    def pair(x,y):return [p(x),p(y)]
    def compare(x,y):return pair((x+y)/sqrt(2),(x-y)/sqrt(2))
    data=np.array([pair(ref,L),compare(ref,L),compare(ref,1j*L),pair(H,P)])
    assert data.min()>-1.e-12 and data.sum(axis=1).max()<1+1.e-12
    return np.maximum(0,data)

def margin(data,eta):
    ref,bright=data[0]
    z=(data[1:3,0]-data[1:3,1])/2
    return bright-z@z/ref-eta*data[3].sum()

def certificate(counts,eta,delta=.01):
    # Columns are first pattern, second pattern, flagged loss, other.
    # Rows are D/L, real pair, imaginary pair, H/P.
    n=counts[0].sum()
    assert (counts>=0).all() and n>0 and (counts.sum(axis=1)==n).all()
    u=delta/8
    eps=sqrt(-log(u)/(2*n))
    ref,bright=counts[0,:2]/n-eps
    if ref<=0:return -np.inf
    z=(np.abs(counts[1:3,0]-counts[1:3,1])+counts[1:3,2])/(2*n)+eps
    k=counts[3,:3].sum()
    ctrl=-expm1(log(u)/n) if k==0 else min(1.,k/n+eps)
    return bright-z@z/ref-eta*ctrl

def exact_tail(counts,eta,delta=.01,window=None):
    # Eleven marginal binomial bounds. Rows may have dependent pattern counts.
    n=counts[0,0].sum()
    assert (counts>=0).all() and n>0 and (counts.sum(axis=2)==n).all()
    def lower(k):
        return np.where(k==0,0.,betaincinv(np.maximum(k,1),n-k+1,delta/11))
    def upper(k):return 1-lower(n-k)
    ref,bright=lower(counts[:,0,:2].T)
    if window is not None:
        # The lower reference bound also upper-bounds the constant tap gain.
        alpha=np.maximum(ref,1.e-300)**(1./(2*window))
        eta=2*(1-alpha)/alpha
    both=counts[:,1:3,:2]
    lo=lower(both)
    hi=upper(both+counts[:,1:3,2:3])
    z=np.max(hi-lo[:,:,::-1],axis=2)/2
    ctrl=upper(counts[:,3,:3].sum(axis=1))
    return np.where(ref>0,bright-np.sum(z*z,axis=1)/np.maximum(ref,1.e-300)-eta*ctrl,-np.inf)

def sample(rng,data,n,reps,loss):
    # An erasure can be much more probable on one result than another.
    retain=data*(1-loss[:,:2])
    remaining=1-data.sum(axis=1)
    other=remaining*(1-loss[:,2])
    probs=np.column_stack([retain,(data*loss[:,:2]).sum(axis=1)+remaining*loss[:,2],other])
    return np.stack([rng.multinomial(n,p,size=reps) for p in probs],axis=1)

def main():
    rng=np.random.default_rng(3535)
    b=np.array([-1,0,1])/sqrt(2)
    c=1/3
    eta=1.
    ordinary,fermionic=swaps()
    pair=[branches(U,np.eye(4)/4,c,b,1) for U in (ordinary,fermionic)]
    check(margin(pair[0],eta),32/729)
    check(margin(pair[1],eta),0.)
    print('Swap margins at c=1/3:',*[round(margin(x,eta),8) for x in pair])
    for n in [500,2000,5000,10000,25000]:
        for miss in [0,.005,.02,.05]:
            rates=[]
            for data in pair:
                counts=sample(rng,data,n,1000,np.full((4,3),miss))
                rates.extend([sum(certificate(x,eta)>0 for x in counts),int(sum(exact_tail(counts,eta)>0)),int(sum(exact_tail(counts,None,window=3)>0))])
            print('Reject',n,'%.3f'%miss,*rates)
    failures=np.zeros(3,dtype=int)
    for i in range(48):
        size=1+i%3
        k=2**size
        W=np.linalg.qr(rng.normal(size=(size,size))+1j*rng.normal(size=(size,size)))[0]
        b=rng.normal(size=3)+1j*rng.normal(size=3)
        b/=np.linalg.norm(b)
        rho=np.diag(rng.random(k))
        rho/=rho.trace()
        c=rng.uniform(-.2,.95)
        data=branches(lift(W),rho,c,b,i%3)
        eta=2*(1-c)/(1+c)
        assert margin(data,eta)<2.e-11
        counts=sample(rng,data,10000,100,rng.uniform(0,.025,(4,3)))
        failures+=[sum(certificate(x,eta)>0 for x in counts),sum(exact_tail(counts,eta)>0),sum(exact_tail(counts,None,window=3)>0)]
    print('48 free systems. Positive certificates in 4800 simulated loss trials:',failures)
    print('Columns after n, loss: ordinary then fermionic, each bounded / binomial / self-calibrated.')
    print('Each row uses 1000 experiments per swap, n launches PER basis.')
    print('One fixed mask, threshold delta=0.01 per experiment. Power is simulated.')
if __name__=='__main__':main()
