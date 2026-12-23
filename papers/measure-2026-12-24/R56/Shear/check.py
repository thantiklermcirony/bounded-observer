"""Exact arithmetic for the curvature response and a periodic dust example."""
from fractions import Fraction as Q
if not __debug__: raise RuntimeError('Enable assertions')

def factor(K,l):
    assert l>0 and l>3*K
    x=Q(3*K,l-3*K)
    assert Q(l)*x/(3*(1+x))==K
    assert 1+x>0
    return x

for k in (-1,0,1):
    for ell in (3,8,27,100):
        if ell>3*k:
            print('K',k,'lambda',ell,'scalar multiplier',factor(k,ell))
count=0
for k in range(-6,7):
    for ell in range(max(1,3*k+1),101):
        for d in (Q(-2,3),0,Q(3,5)):
            z=Q(3)*d/(3*k-ell)
            Sq=Q(2,3)*ell*(ell-3*k)*z*z
            assert Sq/6-d*d==factor(k,ell)*d*d
            assert Sq>=0
            if k>=0:assert Sq>=6*d*d
            for T in (0,Q(1,10),2):
                residual=Sq/6-d*d+Q(T*T)/6
                if residual<0:assert k<0
                if d:
                    b=residual/d**2
                    assert ell*b/(3*(1+b))>=k
                count+=1
print(count,'single-mode and residual-power substitutions, conditional on eigenvalue availability')
u=Q(3,5)
assert 1-u*u==Q(4,5)**2
var=(Q(5,4)-1)/9
exact=Q(4,9)
wrong=exact-var
assert var==Q(1,36) and wrong==Q(5,12)
assert (exact-wrong)/exact==Q(1,16)
print('Volume rate squared',exact,'variance',var,'variance-only prediction',wrong)
print('Relative underestimate',float((exact-wrong)/exact))
assert 4-u*u==Q(91,25)
lo,hi=Q('0.02330'),Q('0.02331')
assert (1-hi)**4<Q(91,100)<(1-lo)**4
print('Best one-rate relative error between',float(lo),float(hi))
assert 3*(Q(11,10)-1)<Q(1,3)
print('Blind slab example t0=1, t1=1331/1000, d=1/3. Light reach 3/10.')
print('All rational checks passed.')
