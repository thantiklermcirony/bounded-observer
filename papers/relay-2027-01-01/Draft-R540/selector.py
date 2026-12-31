"""Exhaustive check by counts of a source with access to the audit subset."""
from evidence import N, X, p, F, C, binomial, transform
from itertools import product

def check(k):
    # The source knows the uniformly chosen positions. Within each group the
    # flags are exchangeable. Only the uninspected positions depend on a hit.
    fail=(1-p)**k
    fill=p/(1-fail)
    assert 0<fill<=1
    w=[F(0)]*(N+1)
    seen=[F(0)]*(k+1)
    outside=F(0)
    for j,l in product(range(k+1),range(N-k+1)):
        a=fill if j else F(0)
        v=C(k,j)*p**j*(1-p)**(k-j)*C(N-k,l)*a**l*(1-a)**(N-k-l)
        w[j+l]+=v
        seen[j]+=v
        outside+=v*l
    assert outside==(N-k)*p and sum(t*w[t] for t in X)==N*p
    assert sum(w)==1 and w[0]==fail and seen==binomial(k)
    other=transform(k,w)
    tv=sum(abs(u-v) for u,v in zip(other,seen))/2
    assert tv>0 if 1<k<N else tv==0
    # A single fixed, labelled position has hit probability p even after
    # conditioning on whether it was selected, if that event is possible.
    print(k, 'unsampled fill given hit',fill if k<N else 'n/a',
          'optimal full success',f'{float(1-w[0]/2):.12f}',
          'TV against a newly independent audit',f'{float(tv):.12f}')

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable Python assertions.")
    for k in range(1,14): check(k)
    print('All 13 exact subset and marginal checks passed.')
