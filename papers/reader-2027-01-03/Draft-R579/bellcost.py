"""Raw, unmitigated two-sign comparison. Deterministic probability recursions."""
from math import sqrt,log,exp
import numpy as np
from scipy.stats import binom,hypergeom,nbinom
from scipy.special import logsumexp

mu_v,mu_p = .858458004,.620892998
p,q = (1+mu_v)/2,(1+mu_p)/2
a,b = p*(1-q),(1-p)*q
r = a+b
theta = a/r
alpha = .01
goal = .99
cut = log(1/alpha)
maxd = 2048
m = np.arange(maxd+1)
H = lambda x,y:x*log(x/y)+(1-x)*log((1-x)/(1-y))

def fixed():
    # First m discordances, fixed m.
    k = binom.isf(alpha,m,.5).astype(int)+1
    size = binom.sf(k-1,m,.5)
    power = binom.sf(k-1,m,theta)
    assert size.max()<=alpha and binom.sf(k-2,m,.5).min()>alpha
    i = np.flatnonzero(power>=goal)[0]
    assert power[:i].max()<goal
    print("First deterministic upper-tail sign test")
    print("discordances %d, needed positive %d, size %.9f, power %.9f"%(i,k[i],size[i],power[i]))
    print("expected scheduled pairs %.6f, completion p99 %.0f"%(i/r,i+nbinom.ppf(.99,i,r)))
    first_cap = int(i+nbinom.ppf(goal/power[i],i,r))
    assert power[i]*binom.sf(i-1,first_cap,r)>=goal>power[i]*binom.sf(i-1,first_cap-1,r)
    print("first cap retaining 99%% power for this rule: %d pairs"%first_cap)
    # Best fixed m via randomization at k-1.
    rnd = (alpha-size)/binom.pmf(k-1,m,.5)
    assert min(rnd)>=0 and max(rnd)<1
    npower = power+rnd*binom.pmf(k-1,m,theta)
    j = np.flatnonzero(npower>=goal)[0]
    print("Randomized fixed sign m=%d, reject if >=%d or w.p. %.8f at %d, power %.9f"%(j,k[j],rnd[j],k[j]-1,npower[j]))
    # Fixed number of scheduled pairs. Conditional on # discordances (requires iid).
    for n in range(1,800):
        u=binom.pmf(m[:n+1],n,r)
        candidate=u@power[:n+1]
        if candidate>=goal:
            print("First fixed scheduled count with ordinary conditional sign tail: %d, power %.9f"%(n,candidate))
            break
    else:
        raise ArithmeticError("no fixed pair count found")
    for n in [400,929,16000]:
        ixs=np.arange(n+1)
        # For 16000 the residual tail above the 2048-discordance table matters.
        weights=binom.pmf(ixs,n,r)
        threshold=binom.isf(alpha,ixs,.5).astype(int)+1
        tsize=weights@binom.sf(threshold-1,ixs,.5)
        tpower=weights@binom.sf(threshold-1,ixs,theta)
        print("Fixed sign N=%d, null at matched r %.9f, power %.9f"%(n,tsize,tpower))
    # Two conditionally independent binomial groups. Fisher tail at N=400 per group.
    n=400
    totals=np.arange(2*n+1)
    ks=hypergeom.isf(alpha,2*n,totals,n).astype(int)+1
    assert hypergeom.sf(ks-1,2*n,totals,n).max()<=alpha
    ixs=np.arange(n+1)
    mask=ixs[:,None]>=ks[ixs[:,None]+ixs[None,:]]
    fpower=binom.pmf(ixs,n,p)@mask@binom.pmf(ixs,n,q)
    print("Fisher N=400 per arm, power %.9f"%fpower)
    assert fpower>=goal

def sign_dp(t,bet):
    # First crossing at each discordance index. c[k] is surviving probability mass.
    good,bad=log(2*bet),log(2*(1-bet))
    c=np.ones(1)
    surv=np.ones(maxd+1)
    for j in range(1,maxd+1):
        u=np.zeros(j+1)
        u[1:]+=t*c
        u[:-1]+=(1-t)*c
        k=(cut-j*bad)/(good-bad)
        assert abs(round(k)-k)>1e-9
        threshold=int(np.ceil(k))
        if bet==.75:
            assert 3**(threshold-1)<(100<<j)<=3**threshold
        u[threshold:]=0
        c=u
        surv[j]=c.sum()
    return surv

def sequential(bet):
    surv=sign_dp(theta,bet)
    null=sign_dp(.5,bet)
    c=theta/sqrt(2*bet)+(1-theta)/sqrt(2*(1-bet))
    tail=10*c**maxd/(1-c)
    assert tail<1e-25 and surv[-1]<1e-25
    assert 1-null[-1]<=alpha
    print("Sequential conditional sign LR (no time limit), bet %.9f"%bet)
    good,bad=log(2*bet),log(2*(1-bet))
    needed=np.ceil((cut-m*bad)/(good-bad)).astype(int)
    fixed_power=binom.sf(needed-1,m,theta)
    fixed_size=binom.sf(needed-1,m,.5)
    for n in range(1,maxd+1):
        probs=binom.pmf(m[:n+1],n,r)
        if probs@fixed_power[:n+1]>=goal:
            print("Terminal-only LR 100 first qualifying N=%d power %.9f null at matched r %.9f"%(
                 n,probs@fixed_power[:n+1],probs@fixed_size[:n+1]))
            break
    else:
        raise ArithmeticError("no terminal LR count")
    print("mean discordances %.8f, mean pairs %.8f, null crossing %.9f"%(
        surv[:-1].sum(),surv[:-1].sum()/r,1-null[-1]))
    print("conditional information lower bounds, 99%% power %.8f, certain decision %.8f"%(
        H(goal,alpha)/(r*H(theta,.5)),cut/(r*H(theta,.5))))
    u=(p+q)/2
    print("independent composite lower bound, 99%% power %.8f"%(H(goal,alpha)/(H(p,u)+H(q,u))))
    # Average survival after N scheduled pairs, and check the capped mean using Wald.
    sums=np.cumsum(np.r_[0,surv[:-1]])
    stops={}
    tmean=0.
    for n in range(maxd+1):
        v=binom.pmf(m[:n+1],n,r)
        pn=1-v@surv[:n+1]
        for level in [.5,.9,.95,.99]:
            if level not in stops and pn>=level:
                stops[level]=n
                print("first N at %.2f power is %d, attained %.9f"%(level,n,pn))
        if pn>=goal:
            tn=v@sums[:n+1]/r
            assert abs(tmean-tn)<1e-7
            print("Capped mean %.8f, null at matched r %.9f"%(tn,1-v@null[:n+1]))
            print("Terminal-only LR at sequential cap, power %.9f"%(v@fixed_power[:n+1]))
            # Shared same-cap conditional design, just evaluate after every batch.
            if bet==.75:
                print("Cap 476, expected purchases (recorded crossing inside purchased batch)")
                for width in [1,8,16,32,64,128,476]:
                    bought=sum(min(width,n-j)*(binom.pmf(m[:j+1],j,r)@surv[:j+1]) for j in range(0,n,width))
                    print("batch",width,"pairs %.6f"%bought)
            break
        tmean+=1-pn
    assert len(stops)==4

def bounded_mix(least,num):
    # Raw sign difference is in [-2,2]. Discrete state s = sum((V-P)/2).
    lam=np.geomspace(least,2.,num)
    limit=4096
    # On day n the first permitted integer s is found by monotone bisection.
    n=np.arange(1,limit+1)
    lo=np.zeros_like(n)
    hi=n+1
    while np.any(hi-lo>1):
        mid=(lo+hi)//2
        z=logsumexp(2*(mid[:,None]*lam-n[:,None]*lam**2),axis=1)-log(num)
        assert min(abs(z-cut))>1e-10
        yes=z>=cut
        hi=np.where(yes,mid,hi)
        lo=np.where(yes,lo,mid)
    u=np.ones(1)
    survival=[1.]
    for j,k in enumerate(hi,1):
        new=np.zeros(2*j+1)
        new[2:]+=a*u
        new[1:-1]+=(1-r)*u
        new[:-2]+=b*u
        new[j+k:]=0
        u=new
        survival.append(u.sum())
    S=np.asarray(survival)
    med=np.flatnonzero(S<=.5)[0]
    cap=np.flatnonzero(S<=.01)[0]
    print("Hoeffding mixture %.3f..2 x %d capped at %d, mean %.6f, median %d, p99 %d, remaining %.4g"%(
          least,num,limit,S[:-1].sum(),med,cap,S[-1]))
    assert S[-1]<1e-9
if __name__=="__main__":
    print("p %.9f q %.9f positive %.9f negative %.9f discordance %.9f theta %.9f"%(p,q,a,b,r,theta))
    fixed()
    sequential(theta)
    sequential(.75)
    bounded_mix(.01,40)
    bounded_mix(.005,50)
