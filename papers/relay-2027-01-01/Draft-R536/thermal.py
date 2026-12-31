"""Finite-capacity accounting and held-out launch tests. Standard Python only."""
from pathlib import Path
from collections import defaultdict
from statistics import mean, median
from math import log, exp, log2, sqrt, isclose
import csv

def optimum(t,c,bits):
    C=sum(c)
    a=sum(j*k for j,k in zip(t,c,strict=True))/C
    g=exp(sum(k*log(j) for j,k in zip(t,c,strict=True))/C)
    return C*(a-2**(bits/C)*g),C*log2(a/g)

def swap_check():
    # All finite battery states, including both boundaries.
    count=0
    for K in range(1,13):
        def pulse(a,b,q):
            level=q+a-b
            if 0<=level<=2*K:
                return b,a,level
            return a,b,q
        for a in range(K+1):
            for b in range(K+1):
                for q in range(2*K+1):
                    c,d,r=pulse(a,b,q)
                    assert pulse(c,d,r)==(a,b,q)
                    assert 3*c+2*d+r==3*a+2*b+q
                    if q==K:assert r-q==a-b
                    count+=1
    print('Energy conserving, exactly recurring battery swaps checked',count)

def theorem_checks():
    # Constant r when uncertainties differ by a common factor only.
    for scale in (.01,1,100):
        w,n=optimum([4*scale,scale],[10,10],0)
        assert isclose(w,10*scale) and isclose(n,20*log2(1.25))
    # One noisy word. Independent load of one erased fair bit.
    for p in (0,.125,.25,.5):
        t=[4-3*p,1+3*p]
        w,n=optimum(t,[10,10],1)
        assert isclose(n,-10*log2(1-(.6*(1-2*p))**2),abs_tol=1e-12)
        target=2**(1/20)*sqrt(t[0]*t[1])
        gain=[target/s for s in t]
        assert isclose(sum(10*log2(a) for a in gain),1)
        true=10*((4-4*gain[0])+(1-gain[1]))
        wrong=10*((1-gain[0])+(4-4*gain[1]))
        assert isclose((1-p)*true+p*wrong,w)
        print(f"Binary reading error {p:5.3f} zero-work bits {n:.6f} work with 1-bit load {w:.6f}")
    # Same old thermal ratio and overall total energy, unequal capacities.
    for eps in (.001,.5):
        cold=1/(1+99*eps)
        w,n=optimum([100*cold,cold],[eps,1-eps],0)
        assert isclose(w,1-(100**eps)*cold)
        print(f"Hot share {eps:.3f} ratio 100 same energy 1, ideal work {w:.6f}")

def diagnostics(k,d):
    # Two mirrored folds with independent bodies in each fold. Average within a cloud.
    c=(3*d-1)/2
    C=8*c
    loads=[k[::2],k[1::2]]
    net=base=ex=guess=high=low=0
    for j in range(2):
        pilot=loads[j]
        test=loads[1-j]
        ranks=sorted(range(8),key=lambda i:pilot[i])
        H=sum(test[i] for i in ranks[4:])
        L=sum(test[i] for i in ranks[:4])
        # Fixed response, with and without an extra seven bits of entropy.
        current=H+L
        target=H/1.5+L*1.5
        q=current-2**(7/C)*target
        w,n=optimum([z/c for z in test],[c]*8,7)
        assert q<=w+1e-8
        net+=q/2
        base+=(current-target)/2
        ex+=w/2
        guess+=n/2
        high+=H/2
        low+=L/2
    return net,base,ex,guess,high,low

def read(path):
    data=defaultdict(list)
    with path.open(encoding='utf-8-sig',newline='') as f:
        r=csv.reader(f)
        assert len(next(r))==22
        for x in r:
            assert len(x)==22
            dim,index,cond=x[:3]
            values=list(map(float,x[3:]))
            assert min(values)>0
            drift,switch,contrast=values[:3]
            data[int(dim),cond].append((int(index),drift,switch,contrast,*diagnostics(values[3:],int(dim))))
    assert set(data)=={(d,s) for d in (3,4,5) for s in
                       ('before','release','closed','coast','fixed','restored')}
    for rows in data.values():
        assert [r[0] for r in rows]==list(range(32))
    for d in (3,4,5):
        assert all(x[3]==y[3] for x,y in zip(data[d,'release'],data[d,'fixed'],strict=True))
    return data

def summarize(data):
    for d in [3,4,5]:

        print(f"D={d}. Energy normalized to 64 at launch.")
        print("phase     n    ratio     reset*    best7*        net7    no-load    pay   mean7   trained*    bits*")
        for cond in ('before','release','closed','coast','fixed','restored'):
            rows=data[d,cond]

            ids,drift,switch,contrast,net,base,ex,guess,high,low=list(zip(*rows))
            H,L=mean(high),mean(low)
            C=4*(3*d-1)
            best=H+L-2**(7/C)*2*sqrt(H*L)
            bits=C*log2((H+L)/(2*sqrt(H*L)))
            assert best+1e-8>=mean(net)
            print(f"{cond:8} {len(rows):2} {median(contrast):8.2f} {median(guess):9.3f} {median(ex):10.5f} {median(net):10.5f} {median(base):10.5f} {sum(w>0 for w in net):4} {mean(net):9.5f} {best:9.5f} {bits:9.3f}")
        print(f"Median potential removed {median(switch):.5f}. Max absolute energy residual / 64 {max(drift):.6f}")
        for vs in ("closed","coast","fixed"):
            n=sum(p[4]>q[4] for p,q in zip(data[d,'release'],data[d,vs],strict=True))
            print(f"Release beats {vs} on {n} paired launches.")
        # Accessible work from the same snapshot is not a new allocation at each look.
        nu=[min(r[4]-64*r[1],r[4]-r[2]) for r in data[d,'release']]
        print(f"Net7 exceeds both switch and absolute numerical drift for {sum(n>0 for n in nu)}/32.")
        # No-load model reduces exactly to a finite battery exchange for energies 3a and 2b.
        for z in data[d,'release']:
            assert isclose(z[5],z[8]/3-z[9]/2,abs_tol=1e-10)

if __name__=='__main__':
    swap_check()
    theorem_checks()
    for stem in ('thermal.csv','thermal_other.csv'):
        print(stem)
        summarize(read(Path(__file__).with_name(stem)))

