"""A finite map, a calibration choice and a note. Exact arithmetic, no subject data."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
if not __debug__:
    raise SystemExit("Enable assertions.")
half=F(1,2)
def paths(T,c,p,r=0,weights=None):
    if weights is None:weights=[1]*T
    assert all(x>=y>=0 for x,y in zip(weights,weights[1:]))
    W=[0]
    for x in weights:W.append(W[-1]+x)
    assert len(W)==T+1
    a,b=half-p,half-r
    gains={}
    for k in range(T-c+1):
        # Direct enumeration of actions. The instrument is ready on
        # completion of the last check step. Previous entries are retained.
        gain=0
        for t in range(1,T+1):
            if t<=k:gain+=a*W[t]
            elif t<k+c:gain+=a*W[k]
            else:gain+=b*W[t-c]
        gains[k]=gain
        assert gain==a*(sum(W[1:k+1])+(c-1)*W[k])+b*sum(W[k:T-c+1])
        if k:
            assert gains[k]-gains[k-1]==c*a*weights[k-1]-(p-r)*W[k-1]
    gains['skip']=a*sum(W)
    return gains
def best(gains):return [k for k,v in gains.items() if v==max(gains.values())]
for n in range(1,8):
    world=list(product((0,1),repeat=n))
    for b in [0,1]:
        records=Counter(tuple(x^b for x in w) for w in world)
        assert len(records)==2**n and set(records.values())=={1}
print('Through 7 chart entries, both orientations generate every binary map exactly once.')
p=F(3,20)
for T in [6,10,11,12,20]:
    g=paths(T,2,p)
    print('Horizon',T,'best',best(g),'gain',max(g.values()),'against no check',g['skip'])
g=paths(20,2,p)
assert best(g)==[5]
print('20 steps. Gains at 0, 4, 5, 6 and never:',*(g[i] for i in [0,4,5,6,'skip']))
print('Full payoff by check time:',*[str(g[i]) for i in range(19)])
for title,w in [('equal',[1]*20),('first four matter more',[4]*4+[1]*16),
                ('only three entries retained',[1]*3+[0]*17)]:
    print('Weights:',title,'best',best(paths(20,2,p,weights=w)))
print('Extra error floor after calibration 10 percent:',best(paths(20,2,p,F(1,10))))
print('Perfect instrument and unknown fair orientation:',best(paths(20,2,F(0))),best(paths(20,2,half)))
count=0
for t in range(1,18):
    for c in range(1,t+1):
        for u in range(11):
            for v in range(u+1):
                g=paths(t,c,F(u,20),F(v,20))
                order=[g[i+1]-g[i] for i in range(t-c)]
                assert all(x>=y for x,y in zip(order,order[1:]))
                count+=1
print('Unweighted exact schedule checks:',count)
# Graph example. Left vertices are devices, right vertices are objects.
def assignments(E):
    worlds=list(product((0,1),repeat=6))
    sizes=Counter(tuple(w[i]^w[j] for i,j in E) for w in worlds)
    return len(sizes),set(sizes.values())
separate=[(0,3),(1,4),(2,5)]
tree=separate+[(0,4),(1,5)]
full=list(product(range(3),range(3,6)))
assert assignments(separate)==(8,{8})
assert assignments(tree)==(32,{2}) and assignments(full)==(32,{2})
print('Assignments for a feasible transcript: 3 separate pairs 8, tree 2, all links 2.')
# Sender X, landmark R and reader reversal F are independent fair bits.
# N is copy error and D is landmark error.
def trials(e,d):
    outcomes=Counter();raw=Counter()
    for x,r,f,n,z in product([0,1],repeat=5):
        w=F(1,8)*(e if n else 1-e)*(d if z else 1-d)
        marker=r^f^z
        target=x^f
        msg=x^n
        rel=x^r^n
        raw[msg,marker,target]+=w
        outcomes[(rel^marker)==target]+=w
    # Even given the reader's marker, the literal note leaves a fair choice.
    assert all(raw[a,b,0]==raw[a,b,1] for a,b in product([0,1],repeat=2))
    assert outcomes[True]==1-e-d+2*e*d
    return outcomes[True]
for e,d in [(0,0),(F(1,10),F(1,20)),(F(1,10),half),(half,0)]:
    print('Copy error',e,'landmark error',d,'literal accuracy 1/2, relational accuracy',trials(e,d))
e,d=F(1,10),F(1,20)
assert trials(e,d)==F(43,50)
# All deterministic sender tables for X,R and decoder tables for note,marker.
tables=list(product([0,1],repeat=4))
def value(enc,dec):
    out=F(0)
    for x,r,f,n,z in product([0,1],repeat=5):
        w=F(1,8)*(e if n else 1-e)*(d if z else 1-d)
        ans=dec[2*(enc[2*x+r]^n)+(r^f^z)]
        out+=w*(ans==(x^f))
    return out
scores={(a,b):value(a,b) for a,b in product(tables,repeat=2)}
wins=[a for a,s in scores.items() if s==max(scores.values())]
assert len(wins)==2 and max(scores.values())==F(43,50)
print('All 256 rule pairs. Only parity and its joint relabelling reach 43/50.')
s=F(1)
for n in range(1,11):
    s=(1-e)*s+e*(1-s)
    assert s==(1+(1-2*e)**n)/2
print('After ten uncorrected 10 percent copying errors: %.6f correct.'%float(s))
print('Models only. No claims about actual human behaviour, cultures or clinical outcomes.')
