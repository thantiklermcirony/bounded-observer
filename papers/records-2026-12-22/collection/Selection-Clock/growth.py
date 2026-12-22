"""Allocation competition. Units of information and relative growth are bits."""
from math import log2, ceil
import numpy as np
from scipy.special import logsumexp
from scipy.linalg import solve
from scipy.special import xlogy

N=450
L2=np.log(2.)
menu=[.85,1.,1.043122863,1.05,1.1025]

def channel(n,A):
    from math import comb
    x=np.arange(-n,n+1,2)/n
    b=np.array([np.log(float(comb(n,i)))-n*L2 for i in range(n+1)])
    l=b[:,None]+b[None,:]+n*A*np.outer(x,x)
    l-=logsumexp(l)
    marg=logsumexp(l,axis=1)
    return x,l,marg,b

def calc(n,A):
    x,l,m,b=channel(n,A)
    joint=np.exp(l)
    p=np.exp(m)
    score=(l-m[:,None]-m[None,:])/L2
    avg=(score*joint).sum()
    var=((score-avg)**2*joint).sum()
    fixed=((l-m[:,None]-b[None,:])*joint).sum()/L2
    f=np.tanh(A*x)
    assert abs(fixed-n*p@(A*x*f-np.log(np.cosh(A*x)))/L2)<1.e-9
    # Independent evaluation of the asymptotic variance of calibrated scores.
    K=np.exp(l-m[:,None])
    w=np.sqrt(p)
    c=(np.sum(K*score,axis=1)-avg)*w
    S=np.exp(l-(m[:,None]+m[None,:])/2)
    assert max(abs(S@w-w))<1.e-11 and max(abs(c-c[::-1]))<1.e-11
    # Symmetric subspace only, orthogonal to the slow odd direction.
    T=np.eye(n+1)
    U=(T+T[::-1])[:(n+2)//2]
    U=U/np.linalg.norm(U,axis=1)[:,None]
    D=U@(T-S+np.outer(w,w))@U.T
    V=U@c
    alpha=solve((D+D.T)/2,V,assume_a='pos')
    assert np.linalg.norm(D@alpha-V)<1.e-9
    eff=var+2*(V@alpha)
    if n==4:
        # Full multi-step path oracle for variance and a mixture bank.
        exact(n,A,p,K,score,S,c,var)
    # Frozen 3-action table. Encode mean less than -1/4, within, above +1/4.
    Z=np.eye(3)[np.sign(x).astype(int)*(abs(x)>.25)+1]
    coarse=Z.T@joint@Z
    t=np.trace(coarse)
    marg=Z.T@p
    H=-xlogy(marg,marg).sum()/L2
    Q=.85*np.eye(3)+.05*np.ones((3,3))
    gain=(coarse*np.log2(Q/marg[None,:])).sum()
    assert abs(gain-H-t*log2(.9)-(1-t)*log2(.05))<1.e-10
    return avg,var,eff,fixed,H,t,gain

def exact(n,A,p,K,score,S,c,var):
    from itertools import product
    h=4
    total=0.
    for seq in product(range(n+1),repeat=h+1):
        pairs=list(zip(seq,seq[1:]))
        weight=p[seq[0]]*np.prod([K[a,b] for a,b in pairs])
        L=sum(score[a,b] for a,b in pairs)
        total+=weight*L*L
    oracle=total-(h*(p[:,None]*K*score).sum())**2
    formula=h*var+2*sum((h-j)*c@np.linalg.matrix_power(S,j-1)@c for j in range(1,h))
    assert abs(oracle-formula)<1.e-10

def budget(best,rival,M,eps=.01):
    delta=best[0]-rival[0]
    assert delta>0
    # iid stationary pairs for adaptive mixture. Carry 1% of 5% error for likelihood tails.
    d=2*log2(M)+2*log2(2/eps)
    a=((1-.05+eps)/(.05-eps)*(best[1]+rival[1]))**.5
    t=ceil(((a+(a*a+4*delta*d)**.5)/(2*delta))**2)
    var=t*(best[1]+rival[1])
    assert t*delta>d and var/(var+(t*delta-d)**2)+eps<=.05
    # Consecutive ticks with true calibrated tables.
    chain=ceil(19*(best[2]+rival[2])/delta**2)
    return t,chain

def banks():
    # Same stream of outcome tuples and three-channel reference. Compare direct
    # enumeration of all fixed allocations to the factorized adaptive update.
    from itertools import product
    size=4
    vals=[channel(size,a) for a in [.85,1.05,1.25]]
    n=len(vals)
    weights=np.full((n,2,n),1./n)
    cue=[[0,2,4],[1,4,3],[2,4,4],[1,3,4],[1,1,3],[0,3,1]]
    out=[[1,4,3],[2,4,4],[1,3,4],[1,1,3],[0,3,1],[2,4,2]]
    direct=np.zeros(n)
    for j in range(n):
        for models in product(range(n),repeat=n):
            score=1./n**n
            for x,y in zip(cue,out):
                for i,h in enumerate(models):
                    _,joint,p,_=vals[h]
                    score*=np.exp(joint[x[i],y[i]]-p[x[i]] if j==i else p[y[i]])
            direct[j]+=score
    for x,y in zip(cue,out):
        for i in range(n):
            for j,(_,l,p,_) in enumerate(vals):
                weights[i,0,j]*=np.exp(p[y[i]])
                weights[i,1,j]*=np.exp(l[x[i],y[i]]-p[x[i]])
    factors=weights.sum(axis=2)
    fact=factors[:,1]/factors[:,0]*np.prod(factors[:,0])
    assert np.max(abs(fact/direct-1))<1e-12
    print('factorized bank and direct 81-table replay agree')

if __name__=='__main__':
    banks()
    for a in menu:calc(4,a)
    print('five independent path variance checks passed')
    print('A, full gain, iid variance, chain variance rate, fixed-binomial gain, H(three), agreement, 90/5/5 gain')
    rows=[calc(N,a) for a in menu]
    for a,r in zip(menu,rows):
        print(a,*('%.8f'%v for v in r))
    print('best vs rival, adaptive fresh pairs, calibrated consecutive ticks, sufficient per comparison')
    best=rows[2]
    for j,a in enumerate(menu):
        if j!=2:print(menu[2],a,*budget(best,rows[j],len(menu)))
