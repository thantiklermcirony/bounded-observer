"""Exact moments and binary response checks in the conditional limiting law."""
from fractions import Fraction as F
from itertools import product,combinations
from math import factorial
from functools import lru_cache
if not __debug__:raise RuntimeError("Enable assertions")

def pairings(pos):
    if not pos:
        yield ()
        return
    for j in range(1,len(pos)):
        for part in pairings(pos[1:j]+pos[j+1:]):
            yield ((pos[0],pos[j]),)+part
def conflict(e,d):
    i,j=e; k,l=d
    return i<k<j<l or k<i<l<j
def color_weight(pi,w):
    edge=[(i,j) for i,j in combinations(range(len(pi)),2) if conflict(pi[i],pi[j])]
    total=F(0)
    for colors in product(range(len(w)),repeat=len(pi)):
        if all(colors[i]!=colors[j] for i,j in edge):
            mass=F(1)
            for c in colors:mass*=w[c]
            total+=mass
    return total
def colored(word,w):
    return sum((color_weight(pi,w) for pi in pairings(tuple(range(len(word))))
                if all(word[i]==word[j] for i,j in pi)),F(0))
@lru_cache(maxsize=None)
def vacuum(word):
    # Count paths of left creations/removals that return to the empty state.
    states={'':1}
    for x in word:
        nxt={}
        for stack,mass in states.items():
            nxt[x+stack]=nxt.get(x+stack,0)+mass
            if stack.startswith(x):nxt[stack[1:]]=nxt.get(stack[1:],0)+mass
        states=nxt
    return states.get('',0)
def separate(word,w):
    score=F(0)
    for assigns in product(range(len(w)),repeat=len(word)):
        mass=F(1)
        for j,p in enumerate(w):
            seq=''.join(ch for ch,c in zip(word,assigns) if c==j)
            k=vacuum(seq)
            if not k:break
            assert len(seq)%2==0
            mass*=k*p**(len(seq)//2)
        else:score+=mass
    return score

weights=[(F(1),),(F(1,2),)*2,(F(2,3),F(1,6),F(1,6)),(F(1,3),)*3]
for w in weights:
    collision=sum(x*x for x in w)
    words=[''.join(t) for k in range(1,7) for t in product("AB",repeat=k)]
    words+=["ABCABC","ABCCBA","ABBCCA","ACBABC"]
    for v in words:assert colored(v,w)==separate(v,w), (v,w)
    assert colored('AAAA',w)==3-collision
    assert 2*(colored('AABB',w)-colored('ABAB',w))==2*collision
    print("Squared weights",','.join(map(str,w)),"m4",colored('AAAA',w),
          "commutator",2*collision,"ABCABC",colored('ABCABC',w))
assert colored("ABCABC",weights[1])==0 and colored("ABCABC",weights[2])==F(1,9)
print(len(weights)*len(words),"exact tensor assignments vs crossing formulas")

def fringe(n):
    # b(2/sqrt(n)); term ratios 4/[n(k+1)(k+2)] decrease.
    term=lambda k:F((-4)**k,n**k*factorial(k)*factorial(k+1))
    lo=sum(term(k) for k in range(18))
    hi=lo+term(18)
    assert hi-lo < F(1,10**20)
    assert lo*hi>0 and max(abs(lo),abs(hi))<1
    if n==1:assert -F(34,1000)<lo<hi<-F(32,1000)
    def c(z):return (1-(1-z*z)**2)**n
    c0,c1=sorted([c(lo),c(hi)])
    assert c1-c0<F(1,10**14)
    print(f"{n:4d}",*(f"{float(k):.10f}" for k in (lo,c0,(1-c0)/2,(1-c0*c0)/2)))
    return c0,c1
print("Copies  b           order fringe   minus prob.  paired minus prob.")
for n in (1,2,4,8,16,32,64,128,256,512,1024):fringe(n)
print("Alternating bounds certify entries within 1e-9. No equilibrium simulation.")
