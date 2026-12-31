"""Synthetic tests of the local filters and one fair randomization in R503.
The full local expectation table is compared, including a nonuniform source.
"""
import numpy as np
from hidden import factor, products, check, readings, basis, symmetric_part

rng = np.random.default_rng(503)
kron = np.kron


def source(d):
    g = rng.normal(size=(d,d))
    a = g @ g.T + .2*np.eye(d)
    return a/np.trace(a)


def corner(is_complex):
    i,u,j,sym,full = factor(is_complex)
    p = (i+j@u)/2 if is_complex else i
    check(p@p,p)
    check(p@u,u@p)
    for a in sym:
        m = p@((a+u.T@a@u)/2)@p
        check(m, p*np.trace(m)/np.trace(p))
    # Polarization of the skew component, through the same supplied turn.
    for a in full:
        x = a-a.T
        b = -u@x/2
        check((i+b).T@u@(i+b)-u-b.T@u@b,x)
    return i,u,j,sym,full,p


def trial(ca, cb):
    i,u,j,sym,a,p = corner(ca)
    k,v,l,obs,b,q = corner(cb)
    I = kron(i,k)
    U,V = kron(u,k),kron(i,v)
    Z = U@V
    F = kron(p,q)
    local = products(sym,obs)
    joint = products(a,b)
    span = basis(symmetric_part(joint))
    # Every skew pair from four local congruences per side or fewer.
    augmented = local + products([x-x.T for x in a],[x-x.T for x in b])
    check(len(basis(augmented)),len(span))
    ranks = []
    effects = []
    for s in (-1,1):
        e = F@(I+s*Z)/2
        check(e@e,e)
        check(e,e.T)
        effects.append(e)
        ranks.append(int(np.linalg.matrix_rank(e,tol=1e-10)))
    assert min(ranks)>0
    visible_before = 0
    for _ in range(12):
        rho = source(len(I))
        raw, hidden = [], []
        for s,e in zip((-1,1),effects):
            d = e@rho@e
            assert np.trace(d)>0
            d /= np.trace(d)
            raw.append(readings(d,local))
            d = (d+U@d@U.T)/2
            check(np.trace(d@Z),s)
            hidden.append(readings(d,local))
        check(*hidden)
        visible_before += int(np.max(abs(raw[0]-raw[1]))>1e-8)
    label = ('C' if ca else 'R')+' x '+('C' if cb else 'R')
    print(f'{label}    {str(ranks):10s}    {visible_before:2d}/12          0/12')
    if ca and cb:
        K = kron(j,l)
        for s in (-1,1):
            block = (I+s*K)/2
            check(block@F@Z,s*block@F)
            assert np.trace(block@F)>0
        # One central block receives arbitrarily small, positive weight.
        for eps in (.1,.01,.001):
            rho = (I+(1-2*eps)*K)/len(I)
            assert np.linalg.eigvalsh(rho).min()>0
            c = np.trace(rho@effects[0])/np.trace(rho@F)
            check(c,eps)
            n = int(np.ceil(np.log(.05)/np.log1p(-eps)))
            assert (1-c)**n <= .05 < (1-c)**(n-1)
            print(f'  Rare sign {eps:.3f} needs {n:4d} accepted draws for 95% detection.')


print('Pair     ranks (-,+)   local difference before / after fair coin')
for ca in (False,True):
    for cb in (False,True):
        trial(ca,cb)
print('In either fixed complex orientation exactly one sign survives.')
