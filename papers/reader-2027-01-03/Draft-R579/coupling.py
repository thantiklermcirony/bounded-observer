"""Sharp worst fixed-horizon miss risk with conditional marginal constraints."""
from math import ceil,log
import numpy as np
p,q=.929229002,.810446499
delta=p-q
bmax=min(1-p,q)
bref=(1-p)*q
N=660
print("Conditional positive-probability bounds p>=%.9f and q<=%.9f"%(p,q))
print("discordance range at equality %.9f to %.9f"%(delta,delta+2*bmax))

def worst(cap,adaptive):
    # Integer check of every boundary. k positives, l negatives, ties ignored.
    k=np.arange(cap+1,dtype=int)
    need=np.array([next(j for j in range(cap+2) if 3**i<100<<(i+j)) for i in range(cap+1)])
    alive=k[None,:]>=need[:,None]
    alive=alive.astype(float)
    surv=alive.copy()
    out=[1.0]
    # Length n continuation from every feasible starting count at that horizon.
    for a in range(cap,0,-1):
        x=surv[:a,:a]
        pos=surv[1:a+1,:a]
        neg=surv[:a,1:a+1]
        base=(1-delta)*x+delta*pos
        extra=pos+neg-2*x
        if adaptive:
            y=base+bmax*np.maximum(0.,extra)
        else:
            y=base+bref*extra
        surv=alive[:a,:a]*y
        out.append(float(surv[0,0]))
    s=np.array(out)
    assert np.max(np.diff(s))<1e-10 and s.min()>0
    return s

def main():
    # Reproduce the independently computed iid answer before allowing a variable coupling.
    iid=worst(476,False)
    assert abs(1-iid[-1]-.990032757)<5.1e-10
    assert abs(iid[:-1].sum()-150.99558574)<1e-7
    print("independent check, power by 476 %.10f"%(1-iid[-1]))
    s=worst(N,True)
    assert np.min(s[:len(iid)]-iid)>-1e-12
    first=np.flatnonzero(s<=.01)[0]
    assert first>476 and first<=N
    print("worst power by 476 %.10f"%(1-s[476]))
    print("first 99%% guarantee %d, powers at previous and current %.10f %.10f"%(first,1-s[first-1],1-s[first]))
    rate=(delta+bmax)*log(1.5)+bmax*log(.5)
    assert rate>0
    bound=(log(100)+log(1.5))/rate
    print("log drift at least %.10f, upper bound on mean pairs %.8f"%(rate,bound))
    # A worst policy for the miss chance need not maximize mean cost.
    print("upper bound on capped mean at first 99%% guarantee %.8f"%min(bound,s[:first].sum()))
if __name__=="__main__":
    main()
