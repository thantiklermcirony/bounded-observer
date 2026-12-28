"""Exact recognition from simulated Taylor tables. All coefficients rational.
Gaussian integer arithmetic uses pairs of integers.
"""
from fractions import Fraction as F
from math import factorial, prod
from itertools import combinations
from collections import Counter
if not __debug__:raise RuntimeError("Run with assertions enabled.")

# Gaussian integers avoid floating point altogether.
def product(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def multiply(A,B):
    return [[(sum(a*c-b*d for (a,b),(c,d) in zip(x,y)),
              sum(b*c+a*d for (a,b),(c,d) in zip(x,y)))
              for y in zip(*B)] for x in A]
def gram(D):
    return multiply(D,[[(a,-b) for a,b in v] for v in zip(*D)])
def weighted(G,c):
    return [[(a*w,b*w) for (a,b),w in zip(row,c)] for row in G]
def tables(G,c,n):
    # G diag(c) is similar by diagonal conjugation to the loaded Gram.
    m=len(G)
    A=weighted(G,c)
    H=[[(int(i==j),0) for i in range(m)] for j in range(m)]
    series=[[F(1)] for i in range(m)]
    for j in range(1,n+1):
        H=multiply(H,A)
        for i in range(m):
            x,y=H[i][i]
            assert y==0
            series[i].append(F((-1)**j*x,factorial(2*j)))
    return [[sum(v[t]*v[k-t] for t in range(k+1)) for k in range(n+1)] for v in series]
def read(p):
    a=[F(1)]
    for k,v in enumerate(p[1:],1):
        a.append((v-sum(a[i]*a[k-i] for i in range(1,k)))/2)
    return [(-1)**k*factorial(2*k)*z for k,z in enumerate(a)]
def rank_from_traces(t):
    coef=[F(1)]
    for k in range(1,len(t)):
        coef.append(sum((-1)**(j-1)*coef[k-j]*t[j] for j in range(1,k+1))/k)
    return max(i for i,x in enumerate(coef) if x)
def recognize(sensor,m):
    # Receives no matrix, graph, phases, gains or number of sites.
    base=list(map(read,sensor((),max(m,3))))
    single=[list(map(read,sensor((i,),3))) for i in range(m)]
    w=[base[i][1]/2 for i in range(m)]
    if any(x<=0 for x in w):return 'zero row'
    h=[single[i][i][1]/base[i][1]-1 for i in range(m)]
    assert all(x>0 for x in h)
    near=[set() for _ in range(m)]
    for e,f in combinations(range(m),2):
        val=(single[f][e][2]-base[e][2])/(h[f]*w[e]*w[f])
        if val not in (0,1):return 'magnitude'
        if val:near[e].add(f);near[f].add(e)
    tri={}
    for f,g in combinations(range(m),2):
        both=list(map(read,sensor((f,g),3)))
        for e in near[f]&near[g]:
            v=(both[e][3]-single[f][e][3]-single[g][e][3]+base[e][3])/(2*h[f]*h[g]*w[e]*w[f]*w[g])
            if v not in ((1,-1) if g in near[f] else (0,)):return 'triple'
            tri[tuple(sorted((e,f,g)))]=v
    hubs=set()
    leaves=[]
    for e in range(m):
        if not near[e]:
            leaves.extend([(e,),(e,)])
            continue
        f=min(near[e])
        side=[{e,f},{e}]
        for g in near[e]-{f}:side[int(tri[tuple(sorted((e,f,g)))]!=1)].add(g)
        for p in side:
            if len(p)==1:leaves.append((e,))
            else:hubs.add(tuple(sorted(p)))
    vertices=sorted(leaves+list(hubs))
    ends=[{k for k,s in enumerate(vertices) if e in s} for e in range(m)]
    if any(len(p)!=2 for p in ends):return 'endpoints'
    for e,f in combinations(range(m),2):
        if len(ends[e]&ends[f])!=int(f in near[e]):return 'contacts'
    for (e,f,g),v in tri.items():
        expect=1 if ends[e]&ends[f]&ends[g] else -int(all((f in near[e],g in near[f],e in near[g])))
        if v!=expect:return 'consistency'
    components=0
    todo=set(range(m))
    while todo:
        stack=[todo.pop()];components+=1
        while stack:
            for j in near[stack.pop()]&todo:todo.remove(j);stack.append(j)
    rank=rank_from_traces([sum(row[k] for row in base) for k in range(m+1)])
    if rank!=len(vertices)-components:return 'rank'
    return vertices

def classify(D):
    G=gram(D)
    def sensor(marks,order):
        return tables(G,[1+(1+i%3)*(i in marks) for i in range(len(G))],order)
    return recognize(sensor,len(G))
def network(n,edges,gain=(1,0),alter=False):
    out=[]
    for k,(a,b) in enumerate(edges):
        phase=[(1,0),(0,1),(-1,0),(0,-1)][k%4] if alter else (1,0)
        size=1+k%3 if alter else 1
        x=product(phase,(size,0))
        row=[(0,0)]*n
        row[a]=x
        row[b]=product(product(x,(-1,0)),gain if k==len(edges)-1 else (1,0))
        out.append(row)
    return out

def trace_check():
    # Three internally disjoint two-edge paths between 0 and 1.
    # Their three simple four-cycles carry relative phases pi/2, pi and pi/2.
    E=[(0,2),(2,1),(0,3),(3,1),(0,4),(4,1)]
    R=network(5,E)
    T=[row.copy() for row in R]
    T[3][1]=(0,-1)
    T[5][1]=(1,0)
    assert classify(T)=='rank'
    for W in ([1]*6,[2,3,4,5,6,7]):
        X,Y=[list(map(read,tables(gram(D),W,4))) for D in (R,T)]
        assert all(x[:4]==y[:4] for x,y in zip(X,Y))
        a,b,c=[W[k]*W[k+1] for k in (0,2,4)]
        assert sum(y[4]-x[4] for x,y in zip(X,Y))==-8*(a*b+2*a*c+b*c)
    print("Three equal-length overlapping cycles | weighted trace identity passed")
def main():
    trace_check()
    count=0
    for n in range(2,5):
        E=list(combinations(range(n),2))
        for mask in range(1,2**len(E)):
            edges=[p for k,p in enumerate(E) if (mask>>k)&1]
            D=network(n,edges,alter=True)
            # Mix all columns by a real Householder scaled by n.
            D=multiply(D,[[(n*(i==j)-2,0) for j in range(n)] for i in range(n)])
            expect=sorted(tuple(i for i,p in enumerate(edges) if k in p)
                          for k in range(n) if any(k in p for p in edges))
            assert classify(D)==expect
            count+=1
    print(count,"nonempty simple graphs | weighted rows, complex phases and hidden orthogonal mixing passed")
    cases=Counter()
    for n in range(3,10):
        ed=[(i,(i+1)%n) for i in range(n)]
        D=network(n,ed)
        for phase in [(-1,0),(0,1)]:
            T=network(n,ed,gain=phase)
            status=classify(T)
            if n==3 and phase==(-1,0):
                # The sign-twisted three-cycle has the Gram of an ordinary star.
                assert status==[(0,),(0,1,2),(1,),(2,)]
                cases["accepted as star"]+=1
            else:
                assert status==("rank" if n>=4 else "triple")
                cases[status]+=1
            for c in ([1]*n,[i+1 for i in range(n)]):
                a=tables(gram(D),c,n)
                b=tables(gram(T),c,n)
                for x,y in zip(a,b):
                    assert x[:n]==y[:n]
                    assert y[n]-x[n]==F(4*(phase[0]-1)*prod(c),factorial(2*n))
    print("Cycles of size 3 through 9 | all coefficients verified to order 2m for two twists and two load vectors")
    print("Outcomes",dict(cases))
    R=network(3,[(0,1),(1,2)])
    R[1][1]=(2,0)
    assert classify(R)=='magnitude'
    print("Nonincident overlap ratio rejected")
if __name__=="__main__":main()
