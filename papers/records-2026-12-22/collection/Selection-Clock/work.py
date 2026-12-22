"""Deterministic finite ladder checks. Each gap measured in k_B T units."""
from math import exp,log,log1p,comb,sqrt,ceil,floor
from selection import J
from itertools import product
def h(w):return 1/(1+exp(w))
def gain(q,k,step):
    # Expected energy transfer, B excited label 0, incoming probability q.
    x=q;E=0
    for j in range(k,-1,-1):
        y=h(j*step)
        E+=j*step*(y-x)
        x=y
    return E
def best(q,m,step):
    return max(0,min(m,0 if q>=.5 else (m if q<=0 else floor(log((1-q)/q)/step))))
def small(m):
    d=1/m
    for s in range(1,10):
        q=s/10
        k=best(q,m,d)
        assert abs(max(gain(q,l,d) for l in range(m+1))-gain(q,k,d))<1e-13
        exact=0
        for bits in product((0,1),repeat=k+2):
            b=bits[0];w=q if b else 1-q
            shift=0
            for i,t in enumerate(bits[1:]):
                j=k-i
                w*=h(j*d) if t else 1-h(j*d)
                shift+=j*(t-b)
                b=t
            exact+=w*shift*d
        assert abs(exact-gain(q,k,d))<1e-12
def sample(L,zeros,K,m,d):
    den=comb(L,K)
    total=0
    for r in range(max(0,K-L+zeros),min(zeros,K)+1):
        weight=comb(zeros,r)*comb(L-zeros,K-r)/den
        total+=weight*gain((zeros-r)/(L-K),best(r/K,m,d),d)
    return total*(L-K)/L
if __name__=='__main__':
    for m in range(1,9):small(m)
    print('checked 72 exact tree sums against the mean (floating point)')
    for q in [.1,1-.795552746,.49,.5,0.]:
        print('input zero frequency',round(q,9),'limit %.9f'%J(1-2*q))
        for n in [100,1000,10000,100000]:
            K=ceil(sqrt(n));m=K;d=1/sqrt(m)
            nq=round(q*n)
            v=sample(n,nq,K,m,d)
            cap=J(1-2*nq/n)
            assert v<=cap+1e-12
            print('b',n,'sample',K,'work/bit %.9f ceiling %.9f'%(v,cap))
    for p in (.5,.893935042,.9,.795552746):
        gap=log(3)
        print('one gap, P1 %.9f work/input bit %.9f'%(p,gap*(p+h(gap)-1)))
