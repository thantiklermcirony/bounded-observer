"""All energy-ordered rosters up to a topological ordering of the parents."""
from check import profiles,positive
from itertools import combinations,product,permutations
from collections import Counter
from fractions import Fraction as Q

kids='xyzw'
parents='ACB'
keys=kids+parents
def choices(p):
    pairs=list(combinations(keys[:keys.index(p)],2))
    for n in range(1,4):
        for group in combinations(pairs,n):
            if len(set(sum(group,())))==2*n:
                yield tuple((p,)+pair for pair in group)
def labeled(rows,perm):
    d=dict(zip(keys,perm))
    return frozenset((d[p],frozenset((d[u],d[v]))) for p,u,v in rows)
def maps():
    return (''.join(a+b) for a in permutations(kids) for b in permutations(parents))
def orbit(seed):return {labeled(seed,k) for k in maps()}

hi=orbit(['Axy','Czw','BAx','BCw','Bzy'])
lo=orbit(['Axy','Czw','ABw','CBx','Bxw'])
assert hi.isdisjoint(lo)
swaps=[s for s in maps() if all(s[keys.index(y)]==x for x,y in zip(keys,s))
       and s[4:]!=parents]
def pair_all(s):return all(a!=b for a,b in zip(kids,s[:4]))
counts=Counter()
weak=Counter()
for gs in product(*(choices(p) for p in parents)):
    rows=sum(gs,())
    size=len(rows)
    if size<4 or len(set(sum(rows,())))<7:continue
    counts[size,'all']+=1
    record=labeled(rows,keys)
    sym=[s for s in swaps if labeled(rows,s)==record]
    if not sym:continue
    t,n=profiles(keys,rows)
    if not positive(t.values()) or len(set(t.values()))!=7:continue
    if not any(map(pair_all,sym)):
        weak[size,n]+=1
        continue
    counts[size,'admitted']+=1
    if size<5:
        assert n>=3
        continue
    assert n==2 and size==5
    if record in hi:counts[size,'upper']+=1
    elif record in lo:counts[size,'lower']+=1
    else:raise AssertionError(rows)
print('Ordered parent roster counts, with all seven participants.')
for d in range(4,8):
    print(d,'rows, considered',counts[d,'all'],'admissible',counts[d,'admitted'],
          'upper',counts[d,'upper'],'lower',counts[d,'lower'])
assert counts[5,'upper']==counts[5,'lower']==24
print('Allow a fixed leaf, additional rosters by (rows, dimension):',dict(sorted(weak.items())))
# A specific obstruction: packet x and w remain fixed under reflection.
rows=['Axy','Cxz','Bxw','ByC','BzA']
assert labeled(rows,'xzywCAB')==labeled(rows,keys)
t,n=profiles(keys,rows)
assert n==3 and len(set(t.values()))==7 and positive(t.values())
for x in (1,5):
    e=dict(x=x,y=2,z=2,w=4,A=x+2,C=x+2,B=x+4)
    assert all(e[p]==e[i]+e[j] for p,i,j in rows)
    print('Fixed leaf, same reflected y,z energy, B/A =',Q(e['B'],e['A']))
