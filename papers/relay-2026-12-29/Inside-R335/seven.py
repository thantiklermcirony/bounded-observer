"""R335. Exact support, moments and conditional CHSH on the R334 seven-label table."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product

# Same weighted patterns as Six-comparisons-R334/marginals.py.
tables=[
 [('136','',3),('035','',3),('036','',6)],
 [('13','2',1),('35','4',1),('36','4',1),('03','2',1),
  ('03','1',2),('36','5',2),('16','3',1),('05','3',1),('06','3',2)],
 [('3','12',2),('3','45',2),('1','23',1),('5','34',1),
  ('6','34',1),('0','23',1),('0','13',2),('6','35',2)],
 [('', '123',6),('', '345',6)]]


def distribution(settings):
    p = Counter()
    for low, high, weight in tables[sum(settings)]:
        answers = [tuple(map(int, x)) for x in permutations(low + high)
                   if ''.join(sorted(x[j] for j in range(3) if settings[j])) == high]
        for a in answers:
            p[a] += F(weight, 12*len(answers))
    assert sum(p.values()) == 1
    return p


def sign(x):
    return (x > 3) - (x < 3)


def event(d, pred):
    return sum(m for a, m in d.items() if pred(a))


def certificate(laws):
    parties = range(3)
    pairs = {}
    for key, d in laws.items():
        for i, j in combinations(parties, 2):
            k = i, j, key[i], key[j]
            p = Counter()
            for a, m in d.items():
                p[a[i],a[j]] += m
            assert pairs.setdefault(k, p) == p
    assert len(pairs) == 12
    for (i,j,x,y), p in pairs.items():
        target = 1 if x or y else -1
        assert p[3,3] == 0
        assert all(3 in a or sign(a[0])*sign(a[1]) == target for a in p)
        for k in range(2):
            assert event(p, lambda a: a[k] == 3) == F(1,3)
            assert sum(m*sign(a[k]) for a,m in p.items()) == 0
            assert sum(m*sign(a[k])**2 for a,m in p.items()) == F(2,3)
        assert sum(m*sign(a)*sign(b) for (a,b),m in p.items()) == F(target,3)
    print('12 pair tables independent of the third setting. No pair reports (3,3).')
    print('Each sign mean 0, second moment 2/3. Pair products LL -1/3, LS SL SS 1/3.')
    for i in parties:
        j, k = (u for u in parties if u != i)
        for fixed in (0,1):
            chsh = 0
            for x,y in product((0,1), repeat=2):
                settings = [0]*3
                settings[i],settings[j],settings[k] = fixed,x,y
                d = laws[tuple(settings)]
                weight = event(d, lambda a: a[i] == 3)
                assert weight == F(1,3)
                for u in (j,k):
                    assert event(d, lambda a: a[i]==3 and sign(a[u])==1) == weight/2
                corr = sum(m*sign(a[j])*sign(a[k]) for a,m in d.items() if a[i]==3)/weight
                chsh += (1 if x or y else -1)*corr
            assert chsh == 4
    print('All six fixed-site conditionings on label 3 give unbiased signs and CHSH 4.')
    # Expected pair products, in LL, SS, LS order.
    ll = ss = ls = 0
    for (_,_,x,y), d in pairs.items():
        corr = sum(m*sign(a)*sign(b) for (a,b),m in d.items())
        if x != y:
            ls += corr
        elif x:
            ss += corr
        else:
            ll += corr
    witness = 20*2 + 5*2 + 28*ll - 2*ss - 12*ls
    assert (ll,ss,ls,witness) == (-1,1,2,-4)
    print('Aggregate LL SS LS:',ll,ss,ls,'Gram witness:',witness,'required >= 0')


if __name__ == '__main__':
    certificate({k: distribution(k) for k in product((0,1),repeat=3)})
