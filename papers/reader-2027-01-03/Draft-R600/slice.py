"""R600. Exact pressure budgets, common syndrome moments and alphabet interpolation."""
from fractions import Fraction as Q
from math import prod, comb
from pathlib import Path
import heapq
import sys

base=Path(__file__).resolve().parent
prev=base.parent/'Draft-R595'
if not prev.is_dir():prev=base.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prev))
from spectrum import NODES,HIGH,witness
S=sorted(set(NODES+[-n for n in NODES]))
h=HIGH/3200000
B=6622**2
assert len(S)==31 and NODES[1]==1220 and NODES[-1]==10000

def cheapest():
    # Vertices are integer totals. A cell m adds m to the total and m**2 to the cost.
    best={0:(0,())}
    queue=[(0,0)]
    need=set(NODES)
    while need:
        cost,x=heapq.heappop(queue)
        if best[x][0]!=cost:continue
        if x in need:
            need.remove(x)
            if not need:break
        for m in S:
            d=cost+m*m
            if d<best.get(x+m,(10**9,()))[0]:
                best[x+m]=(d,best[x][1]+(m,))
                heapq.heappush(queue,(d,x+m))
    print('Absolute total, minimum squared cost, optimal witness')
    for n in NODES:
        b,v=best[n]
        assert sum(v)==n and sum(m*m for m in v)==b
        assert len(v)<=14 and b<=B and 16*(B-b)>=B-n*n
        print(n,b,' '.join(map(str,v)) if v else 'blank')
        for A in (16,17,128,10**8):
            d=Q(A-1,A)*B
            t=(d+Q(n*n,A)-b)/(2*10000**2)
            assert 0<=t<=1 and b+2*10000**2*t-Q(n*n,A)==d
    assert best[6622][0]==B
    assert (Q('0.04543')**2 < (Q(5,4)*h)**2*B < Q('0.04544')**2)
    _,p=witness()
    nu=sum(t*n*n for n,t in zip(NODES,p))
    low=sum(t*best[n][0] for n,t in zip(NODES,p))
    print('Nominal mean lower cost at infinite area, floor',int(low))
    print('Nominal direct second moment, floor',int(nu))
    assert nu>20_000_000
    for A in (16,1024,10**6):
        cost=(Q(5,4)*h)**2*(low-nu/A)
        print('Area, nominal lower transverse pressure power in trillionths',A,int(cost*10**12))

# Second-degree error correction by matching moments through order four.
z=[-1229,-1229,2749,2749,2749,4211,-10000]
def row(y):
 x=[Q(i,10000) for i in y]
 return [1,sum(i*i for i in x),sum(i**3 for i in x),sum(i**4 for i in x),sum(i*i for i in x)**2]
def inverse(M):
 n=len(M)
 a=[[Q(z) for z in t]+[Q(i==j) for j in range(n)] for i,t in enumerate(M)]
 for i in range(n):
  j=next(k for k in range(i,n) if a[k][i]);a[i],a[j]=a[j],a[i]
  a[i]=[v/a[i][i] for v in a[i]]
  for j in range(n):
   if i!=j:a[j]=[v-w*a[j][i] for v,w in zip(a[j],a[i])]
 return [r[n:] for r in a]
W=[[],z*2,[-r for r in z]*2,[6622,-6622]*5,[10000,-10000]*2]
K,L,F=Q('3.48'),Q('2.75'),Q('13.86')
M=inverse(list(zip(*(row(w) for w in W))))
def mult(A,x):return [sum(t*r for t,r in zip(q,x)) for q in A]
def target(n):
 return [
 [1,K-n*n,-n**3,L-n**4,F-2*n*n*K+n**4],
 [0,n*n,3*n*K,0,2*n*n*K-2*n**4],
 [0,0,n**3,6*n*n*K,n**4],[0,0,0,n**4,0]]
def weights(m):
 c=target(Q(m,10000))
 return [mult(M,r) for r in c]
def bern(m):
 p=weights(m)
 return [[sum(p[k][i]*Q(comb(t,k),comb(3,k)*15**k) for k in range(t+1)) for i in range(5)] for t in range(4)]

def quadratic():
    assert all(len(w)<=14 and sum(w)==0 and set(w)<=set(S) for w in W)
    assert 10000+max(sum(abs(n) for n in w) for w in W)==76220
    lo=min(x for m in S for b in bern(m) for x in b)
    assert lo>Q('.04138') and lo<Q('.04139')
    print('Cubic Bernstein coefficients checked',31*4*5,'minimum above .04138')
    for A in (15,16,20,100):
        for m in S:
            p=weights(m)
            f=[sum(p[j][i]*Q(1,A)**j for j in range(4)) for i in range(5)]
            assert min(f)>0 and sum(f)==1
            total=[0]*5
            for w,t in zip(W,f):
                x=w+[m]+[0]*(A-1-len(w))
                y=[Q(a)-Q(m,A) for a in x]
                assert len(x)==A and sum(y)==0
                total=[r+t*v for r,v in zip(total,row(y))]
            assert total==[1,K,0,L,F]
    print('31 totals x four areas agree in centered power sums through degree four')
    print('K,L,F',K,L,F)
    # Upper bound on Taylor remainder squared at worst site ripple 1e-10.
    eps=320000000*h*76220*Q('1e-10')
    assert eps<Q('.0134') and eps**6/36<Q('1.61e-13')
    print('Worst input residual bound at max action ripple 1e-10 in 1e-16',int(eps**6/36*10**16)+1)
    for T,b in ((B,9),(348000000,70)):
        A=10**6
        a=A-b
        floor=Q(20000000*b*(A-1),4*a*A*T+400000000*b*(A-1))
        assert floor>Q(1,10**6)
        print('At A=1000000, loss at most 1 ppm needs at least',a+1,'sites for T <=',T)
    from itertools import combinations
    for m in (1220,6622,-10000):
        for w in W:
            x=w+[m]+[0]*(14-len(w))
            cost=sum(v*v for v in x)-Q(m*m,15)
            for b in (1,3,12,14):
                vals=[sum(t) for t in combinations(x,b)]
                assert Q(sum(vals),len(vals))==Q(m*b,15)
                assert Q(sum(v*v for v in vals),len(vals))-Q(m*b,15)**2==Q((15-b)*b,15*14)*cost
    print('60 exact omitted-sum tests passed')

def high_order():
    # Label interpolation grid. Constants and integer charge-preserving generators.
    sep=min(t-s for s,t in zip(S,S[1:]))
    D={s:prod(s-t for t in S if t!=s) for s in S}
    bound=max(abs(Q(D[t],D[s]*(t-s))) for t in S for s in S if s!=t)
    assert sep>=2 and bound<8200000000
    barrier=31*Q(1220,10000)**2/sum(Q(10000**30,abs(d)) for d in D.values())
    assert barrier>Q('3.09e-17')
    print('Degree 16 moment gap multiplier above 3.09e-17')
    H=10**15
    A=2*10**23
    free=[s for s in S if s not in (0,1220)]
    assert len(free)==29
    cap=6*10**6
    assert A>=31*cap*H+1
    assert 15*sum(abs(s) for s in free)<cap
    assert 15*sum(abs(s-1220) for s in free)<cap
    for s in free:
        assert 1220*s-s*1220==0 and 1220-s+(s-1220)==0
    delta=Q(10000,A)
    assert (1+delta)**30 < 2
    assert (2*8200000000*10000+1)*6000 < H*1220
    eps=Q(1,6000)
    assert (1+eps)**15<1+16*eps
    assert (1+eps)**14<Q('1.01') and 16+15*Q('1.01')<32
    assert (1+32*eps)**29<Q('1.167')
    print('Absolute cross derivative bound floor',int(bound))
    print('Threshold for degree 15',A)
    print('Distinct count templates per total',16**29)
    # Explicit inverse count shifts for a full 31-level degree 30 test.
    for n in (-10000,1229,6622):
        alpha={m:(m+n)%16 for m in free}
        counts={s:cap*H for s in S}
        counts[0]+=A-sum(counts.values())
        for m,j in alpha.items():
            counts[m]+=1220*H*j
            counts[1220]-=m*H*j
            counts[0]+=(m-1220)*H*j
        assert min(counts.values())>=1 and sum(counts.values())==A
        assert sum(m*t for m,t in counts.items())==0
        c={s:sum(counts[m]*prod(Q((m-r)*A+n,A) for r in S if r!=s)/D[s]
                   for m in S) for s in S}
        a={s:Q(c[s]-counts[s]-(s==n),1220*H)+alpha[s] for s in free}
        assert max(abs(a[s]-alpha[s]) for s in free)<eps
        assert all(sum(c[s]*Q(s*A-n,A)**k for s in S)==sum(counts[s]*s**k for s in S)
                   for k in range(31))
    print('Three 31-letter inverse shifts matched 93 raw power checks')
    # Product interpolation checks for a shifted node.
    def lag(i,t):
        return prod((t-k)/(i-k) for k in range(16) if i!=k)
    for sg in (-1,1):
        for i in range(16):
            p=Q(comb(15,i),2**15)
            e=sum(Q(comb(15,j),2**15)*abs(lag(i,j+sg*eps)-int(i==j)) for j in range(16))
            assert e<32*eps*p
    print('Binomial grid positivity margin, scaled upper factor',float((1+32*eps)**29))

if __name__=='__main__':
    cheapest()
    quadratic()
    high_order()
