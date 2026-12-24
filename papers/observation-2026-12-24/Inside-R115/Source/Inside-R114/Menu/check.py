"""R114 finite frequency menu checks. Only the standard library is used."""
from fractions import Fraction as Q
from itertools import product
from math import prod, comb

if not __debug__:
    raise RuntimeError('Assertions required')

def alternate(menu, support):
    best = {1: [], -1: []}
    for k in menu:
        old=best.copy()
        for sign in (1,-1):
            if sign>0 or k in support:
                best[sign]=max(old[sign],old[-sign]+[(k,sign)],key=len)
    return max(best.values(),key=len)

def changes(signs):
    v=[s for s in signs if s]
    return sum(a!=b for a,b in zip(v,v[1:]))

def witness(menu, weights):
    selected=alternate(menu,weights)
    ks=[k for k,s in selected]
    z=[k*k for k in ks]
    d=len(z)-1
    raw=[Q(selected[-1][1],prod(t-u for u in z if u!=t)) for t in z]
    assert all(a*s>0 and (s>0 or k in weights) for a,(k,s) in zip(raw,selected))
    scale=min([weights[k]/(-2*a) for a,k in zip(raw,ks) if a<0] or [Q(1,10000)])
    new={k:weights.get(k,0)+scale*a for k,a in zip(ks,raw)}
    assert min(new.values())>0
    assert all(sum(t**j*a for a,t in zip(raw,z))==0 for j in range(d))
    assert sum(t**d*a for a,t in zip(raw,z))==selected[-1][1]
    return d

nchecks=0
for n in range(1,8):
    menu=list(range(1,n+1))
    for mask in range(1,2**n):
        weights={k:Q(1,100*n) for k in menu if mask>>(k-1)&1}
        opts=[(-1,0,1) if k in weights else (0,1) for k in menu]
        brute=max(map(changes,product(*opts)))
        assert witness(menu,weights)==brute
        nchecks+=1
print(nchecks,'nonempty supports checked exhaustively against all legal signs')
launch={10*j:Q((1+(j>0))*comb(12,6+j),409600) for j in range(7)}
assert sum(launch.values())==Q(1,100)
for menu,expected in [(list(launch),6),(range(61),12),(range(108),13)]:
    d=witness(menu,launch)
    assert d==expected
    print(len(menu),'candidates,',d,'switches,',d+4,'early readings')
    print(' '.join(('+' if sign>0 else '-')+str(k) for k,sign in alternate(menu,launch)))
# A single positive node plus an empty alternative.
F,E,eta=Q(1,3),Q(9,1600),Q(6)
mix=Q(1,100)
new=(F+eta*E)/(1+3*mix)
eta2=(new-F)/E
assert 0<eta2<12 and eta2!=eta
assert (F+eta*E)==(F+eta2*E)*((1-mix)*1+mix*4)
print('d=1 fourth-term compensation, eta 6 vs',eta2)
print('PASS')
