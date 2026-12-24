"""Compare a future-table quotient to exhaustive lookup-table realizations."""
from itertools import product
from collections import Counter
xs=range(3)
def classes(out,ans,nxt):
    part=list(zip(out,ans))
    while True:
        nxtpart=[(out[i],ans[i],part[nxt[i]]) for i in xs]
        if len(set(nxtpart))==len(set(part)):break
        part=nxtpart
    return max(len({part[i] for i in xs if out[i]==x}) for x in set(out))
def feasible(out,ans,nxt,m):
    # Require a single deterministic answer and next pair for each used pair.
    # Arbitrary actions on unused pairs complete the table.
    for mem in product(range(m),repeat=3):
        pairs=list(zip(out,mem))
        rows={(pairs[i],ans[i],pairs[nxt[i]]) for i in xs}
        if len(rows)==len(set(pairs)):return True
    return False
def minimum(out,ans,nxt):
    return next(m for m in range(1,4) if feasible(out,ans,nxt,m))
bins=list(product(range(2),repeat=3))
counts=Counter()
for nxt,out,ans in product(product(xs,repeat=3),bins,bins):
    c=classes(out,ans,nxt)
    assert c==minimum(out,ans,nxt)
    assert c==minimum([(x,1-x) for x in out],ans,nxt)
    with_label=min(minimum(list(zip(out,tag)),ans,nxt) for tag in bins)
    assert with_label==(c+1)//2
    counts[c]+=1
assert sum(counts.values())==1728
print('PASS private states and maintained labels for 1728 three-history labs')
print('Minimum private alphabet, number of labs',sorted(counts.items()))
# Two identical answers now, with an option to expose a remembered distinction.
x=[0,0,0]; a=[0,0,1]
assert minimum(x,a,[0,1,2])==2
assert minimum(x,a,[0,2,2])==3
assert minimum([0,1,0],a,[0,2,2])==2
print('PASS three histories, two current answers, third class exposed by recall')
