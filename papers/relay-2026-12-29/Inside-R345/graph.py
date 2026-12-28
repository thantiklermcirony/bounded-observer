"""Fixed-pulse graph theorem. Exact finite permutation and phase checks."""
import itertools
from fractions import Fraction as F
if not __debug__:raise RuntimeError("Use assertions.")
# A full exchange is two identical pulses. Store phases by their power of i.
def route(state,path):
    power=0
    for x,y in zip(path,path[1:]):
        if ((state>>x)^(state>>y))&1:
            state^=(1<<x)|(1<<y)
            power+=1
    return state,power%4

def loop(n,d,b):
    # p=0 q=n-1. Direct half exchange then alternate half through n-2.
    p=1
    q=1<<(n-1)
    common=b<<d
    path=range(n-1)
    v,k=route(p|common,path)
    w,l=route(q|common,path)
    assert v^w==(1<<(n-2))|q
    assert (k-l)%4==(n-2-2*b)%4
    # Final probability q from the two paths adding at q.
    return F(1+(1,0,-1,0)[(k-l)%4],2)

checks=0
for n in range(3,121):
    for d in range(1,n-1):
        targets=[loop(n,d,b) for b in (0,1)]
        if n%2: assert targets==[F(1,2)]*2
        else: assert sorted(targets)==[0,1]
        checks+=1
print("Alternate path through a bit.",checks,"placements, all cycle sizes 3 through 120.")

# Direct time-ordered simulation of the fixed pulse using Z[i,sqrt(2)].
# Each gate adds a global denominator sqrt(2). Complex entries have four
# coefficients, real 1,sqrt(2) then imaginary 1,sqrt(2).
ONE=(1,0,0,0)
Z=(0,0,0,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def timesi(v):
    a,b,c,d=v
    return -c,-d,a,b
def timesroot(v):
    a,b,c,d=v
    return 2*b,a,2*d,c
def mag(v):
    a,b,c,d=v
    assert a*b+c*d==0
    return a*a+2*b*b+c*c+2*d*d
def word(x,edges):
    u={x:ONE}
    for a,b in edges:
        nxt={}
        for k,z in u.items():
            if ((k>>a)^(k>>b))&1:
                t=k^(1<<a)^(1<<b)
                nxt[t]=add(nxt.get(t,Z),timesi(z))
                nxt[k]=add(nxt.get(k,Z),z)
            else:nxt[k]=timesroot(z)
        u={k:z for k,z in nxt.items() if z!=Z}
    return {k:F(mag(v),2**len(edges)) for k,v in u.items()}

for n in range(3,19):
    path=[(i,i+1) for i in range(n-2) for _ in range(2)]
    edges=[(0,n-1)]+path+[(n-2,n-1)]
    edges.extend(edge for edge in reversed(path) for _ in range(3))
    assert len(edges)==8*(n-2)+2
    for d,b in itertools.product(range(1,n-1),[0,1]):
        prob=word(1|(b<<d),edges)
        v=loop(n,d,b)
        assert prob.get(1|(b<<d),0)==1-v
        assert prob.get((1<<(n-1))|(b<<d),0)==v
        assert sum(prob.values())==1
print("Integer full-word propagation, 272 inputs on rings 3 through 18.")

def tick_power(n):
    return [(0,1),(2,3),(1,2),(3,0)]*n
for x in range(16):
    assert word(x,tick_power(12))=={x:F(1)}
for n in range(13):
    u=word(1,tick_power(n))
    v=word(3,tick_power(n))
    assert u.get(4,0)==(0,F(1,4),1,F(1,4))[n%4]
    assert v.get(3,0)==(1,F(1,4),F(1,4))[n%3]
    if n==6:assert u=={4:1} and v=={3:1}
print("Square occupation revival on all 16 basis inputs. Read on tick 6 and erase on tick 12.")
