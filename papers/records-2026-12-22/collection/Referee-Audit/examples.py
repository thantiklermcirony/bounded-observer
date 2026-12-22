"""Exact checks for the reviewers' examples, with no participant or sensor data."""
from itertools import product, permutations
from fractions import Fraction as Q
from math import factorial, prod
from collections import Counter

if not __debug__: raise RuntimeError('Assertions must be enabled')
def cycles(s):
    unseen=set(range(len(s)))
    n=0
    while unseen:
        n+=1
        i=next(iter(unseen))
        while i in unseen:
            unseen.remove(i)
            i=s[i]
    return n
def alternating(q,k):
    tot=sum((-1)**(k-cycles(s))*q**cycles(s) for s in permutations(range(k)))
    assert tot==prod(q-i for i in range(k))
    return tot
for k in range(1,8):
    w=Q(k*2-1,2)
    assert min(alternating(w,j) for j in range(k+1))>0
    assert alternating(w,k+1)<0
    assert alternating(k,k+1)==0
    print('identity weight',w,'positive through',k,'then negative',alternating(w,k+1))
# Visibility of a balanced two-path state with a two-state path marker.
# Expand the two components directly. The '+' and '-' settings realize
# extrema for these real detector states.
for t in map(Q,[0,Q(1,5),Q(1,3),Q(1,2),Q(3,4),1]):
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert x*x+y*y==1
    hi=((1+x)**2+y*y)/4
    lo=((1-x)**2+y*y)/4
    assert (hi-lo)/(hi+lo)==x and hi+lo==1
    print('marker overlap',x,'fringe extrema',lo,hi)
# Scores by simulating the actions and counts at every tick, including the
# instant when checking ends. No use of the adjacent-score identity.
def replay(T,c,p,k):
    turns='m'*T if k is None else 'm'*k+'w'*(c-1)+'c'+'m'*(T-k-c)
    number=0;gain=Q(0);checked=False
    for act in turns:
        number+=int(act=='m')
        checked=checked or act=='c'
        gain+=number*(Q(1,2)-(0 if checked else p))
    return gain
for T in (6,20):
    p=Q(3,20)
    scores={k:replay(T,2,p,k) for k in [*range(T-1),None]}
    print('horizon',T,'best, skip',max(scores,key=scores.get),float(max(scores.values())),float(scores[None]))
    if T==20:
        assert max(scores,key=scores.get)==5
        assert scores[5]==Q(175,2) and scores[None]==Q(147,2)
        print('schedule advantages at 4,5,6',*[float(scores[x]) for x in (4,5,6)])
    else:assert max(scores,key=scores.get)==None
# Evaluate all 16 encoders and all 16 decoders, allowing correlated errors.
bit=(0,1);codes=list(product(bit,repeat=4))
def independent(e,p,d):
    return {row:prod(q if b else 1-q for b,q in zip(row,(e,p,d))) for row in product(bit,repeat=3)}
def compare(probs):
    assert sum(probs.values())==1
    ef=sum(w*(-1)**(i^j) for (i,j,k),w in probs.items())
    ed=sum(w*(-1)**(i^k) for (i,j,k),w in probs.items())
    best=0;winning=[]
    for rule in codes:
        tab=Counter()
        for x,r in product(bit,repeat=2):
            for (e,f,d),w in probs.items():
                tab[2*(rule[2*x+r]^e)+(r^f^d),x^f]+=w/4
        score=max(sum(tab[i,y] for i,y in enumerate(reader)) for reader in codes)
        s=[(-1)**out for out in rule]
        u=Q(s[0]+s[1]-s[2]-s[3],4)
        v=Q(s[0]-s[1]-s[2]+s[3],4)
        assert score==(1+max(abs(ef*u),abs(ed*v)))/2
        if score>best:winning=[]
        if score>=best:winning.append(rule);best=score
    assert best==(1+max(abs(ef),abs(ed)))/2
    return (best,len(winning))
n=0
for e,p,d in product([Q(0),Q(1,10),Q(2,5)], [Q(j,20) for j in range(11)], [Q(j,20) for j in range(10)]):
    best,count=compare(independent(e,p,d))
    assert best==1-e-(1-2*e)*min(p,d)
    assert count==(4 if p==d else 2)
    n+=1
print(n,'independent settings,',256*n,'code pairs checked')
for p in [Q(j,100) for j in (0,2,5,8,50)]:
    print('flip risk',float(p),'accuracy, optimal writer tables',compare(independent(Q(1,10),p,Q(1,20))))
# e=0.10, p=0.10, d=0.05. Make copying and orientation errors identical.
joint={(e,e,d):x*y for e,x in enumerate([Q(9,10),Q(1,10)]) for d,y in enumerate([Q(19,20),Q(1,20)])}
assert compare(joint)==(1,2)
print('correlated copying and reversal, same marginal errors: literal accuracy 1')
