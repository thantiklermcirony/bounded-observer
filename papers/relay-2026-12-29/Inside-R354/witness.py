"""Exact pair sampling, support failures, echo rates and examples."""
from fractions import Fraction as F
from itertools import product, permutations
from math import ceil, log


def read(pairs, b, policy='independent'):
    score = loss = F(0)
    for change, n, weight in pairs:
        k = len(change)
        contrasts = [k*x-b*n for x in change]
        draw = {'independent': list(product(range(k),repeat=2)),
                'distinct': list(permutations(range(k), 2)),
                'same': [(x,x) for x in range(k)]}[policy]
        score += weight*F(sum(contrasts[x]*contrasts[y] for x,y in draw),len(draw))
        loss += weight*(sum(change)-b*n)**2
    if policy == 'independent':
        assert score == loss
    return score


def rates(squares, p, q):
    assert len(squares)<=min(p,q) and all(0<=a<=1 for a in squares)
    t = sum(squares,F(0))
    x,y,z = t/p, t/q, sum(a*a for a in squares)/t
    assert 1>=z>=max(x,y) and max(z-y,z-x)>=abs(x-y)
    for a,r in ((x,p),(y,q)):
        assert (sum((w-a)**2 for w in squares)+(r-len(squares))*a*a)==(z-a)*t
    return x,y,z


if __name__ == '__main__':
    # A direct sum of two transpositions. Each pair has unit source change
    # in one direction and its negative in reverse. Both directions occur.
    for changes in ([(1,0),(0,1)], [(-1,0),(0,-1)], [(1,0),(0,-1)]):
        pairs = [(tuple(d*z for z in c), d, F(1,4)) for c in changes for d in (-1,1)]
        fit = sum(n*sum(c)*w for c,n,w in pairs)/sum(n*n*w for _,n,w in pairs)
        print('changes',changes,'slope',fit,'residual',read(pairs,fit),
              'score(+1)',read(pairs,1),'score(-1)',read(pairs,-1))
        if fit==1:
            vals = [read(pairs,1,r) for r in ('independent','distinct','same')]
            print('independent / distinct / same:', *vals)
            assert vals==[0,-1,1]
    assert read([(c,n,2*w) for c,n,w in pairs[:2]],1)==0 and read(pairs,1)==2
    count=0
    for m in range(1,5):
        for singular in product((F(1),F(1,2),F(1,3),F(0)),repeat=m):
            if not sum(singular):continue
            for p,q in product(range(m,m+3),repeat=2):
                rates(singular,p,q)
                count+=1
    print('spectra and ranks:',count)
    print('unequal sides:',*rates([F(1)]*16,25,16))
    print('same sizes, nonuniform channel:',*rates([F(1),F(0)],2,2))
    print('all 11 fresh successes:',f'{float(F(16,25)**11):.8f}')
    print('trials for 0.05 absolute two-sided, 95 percent:',ceil(162*log(40)/.05**2))
