"""Exact clock graph. Python 3.11, standard library only."""
from itertools import combinations
from collections import Counter
if not __debug__:raise RuntimeError('Run with assertions enabled.')
E=list(combinations(range(4),2))
N=2040
def node(j,a,s,r):return 120*j+4*a+2*s+r
def terms(t,e,f,g):
    for a in range(30):
        m,i=divmod(a,10)
        x=[int(k==i) for k in range(6)]
        y=[int(6+k==i) for k in range(4)]
        d=[sum(v*((k==p)-(k==q)) for v,(p,q) in zip(x,E)) for k in range(4)]
        out=[4*v-d[p]+d[q]-2*(y[p]-y[q]) for v,(p,q) in zip(x,E)]
        out.extend(2*v+sum(y) for v in d)
        for k,w in enumerate(out):
            if not w:continue
            if t in {2,4,8,9,13,14} and k in (f,g):w=-w
            r=m
            if k==e and t in (6,11):
                h=int(t==11)
                if h<=m<=h+1:r=2*h+1-m
            yield a,10*r+k,w

def generate(e,f,g,block=True):
    adj=[set() for _ in range(N)]
    def edge(a,b):
        assert a!=b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    for t in range(1,17):
        for a,b,w in terms(t,e,f,g):
            assert abs(w) in (1,2)
            parity=0
            if t<=2 and block:
                parity=(w<0)^(t==2 and a%10 in (3,4,5,8,9))
            for s in (0,1):
                for r in (0,1):
                    for k in ([r^parity] if abs(w)==1 else [0,1]):
                        edge(node(t-1,a,s,r),node(t,b,s^(w<0),k))
    for t in (0,16):
        for a in range(30):
            for s in range(2):
                edge(node(t,a,s,0),node(t,a,s,1))
                edge(node(t,a,0,s),node(t,a,1,s))
            for b in range(a+10,30,10):
                for p in range(4):
                    for q in range(4):edge(node(t,a,0,0)+p,node(t,b,0,0)+q)
    assert len(adj)==2040 and all(len(row)==20 for row in adj)
    return adj

def L(adj,x):
    y=Counter()
    for a,w in x.items():
        y[a]+=len(adj[a])*w
        for b in adj[a]:y[b]-=w
    return {i:z for i,z in y.items() if z}
def add(*terms):
    x=Counter()
    for k,y in terms:
        for a,v in y.items():x[a]+=k*v
    return {i:z for i,z in x.items() if z}
def col(j,x,odd=False):
    return {node(j,a,s,r):v*(-1)**(s+r*odd) for a,v in x.items() if v for s in range(2) for r in range(2)}
def classes(e,f,g):
    deg=sorted(sum(v in E[k] for k in (e,f,g)) for v in range(4))
    return 2 if min(deg)==0 else int(max(deg)==3)

def check(e,f,g):
    adj=generate(e,f,g)
    seen={0}
    q=[0]
    for i in q:
        for b in adj[i]:
            if b not in seen:seen.add(b);q.append(b)
    assert len(seen)==N
    # u_j are scaled by 2*4^j to keep all calculations integral.
    x={e:1}
    u=[col(0,x)]
    for t in range(1,17):
        y=Counter()
        for a,b,k in terms(t,e,f,g):y[b]+=k*x.get(a,0)
        x={i:w for i,w in y.items() if w}
        assert sum(k*k for k in x.values())==16**t
        u.append(col(t,x))
    assert x=={10*classes(e,f,g)+e:4**16}
    for j,c in enumerate(u):
        assert L(adj,c)==add((20,c),(-16,u[j-1] if j else {}),(-1,u[j+1] if j<16 else {}))
    # Entire orthogonal copy channel launched by the physical input bond.
    # All 30 signed copy differences at 0 and the pair-constant subspace at 1.
    for a in range(30):
        v=col(0,{a:1},True)
        m,i=divmod(a,10)
        js=range(6,10) if i>=6 else [k for k in range(6) if k not in (i,5-i)]
        z=col(1,{10*m+k:1 for k in js},True)
        assert L(adj,v)==add((22,v),(-1,z))
        w=L(adj,z)
        assert {i:k for i,k in w.items() if i>=120}==add((20,z))
        back={i:k for i,k in w.items() if i<120}
        assert back==col(0,{a:back.get(4*a,0) for a in range(30)},True)
    for r in (0,1):
        edge={node(0,e,s,r):(-1)**s for s in range(2)}
        assert node(0,e,1,r) in adj[node(0,e,0,r)]
        assert add((2,edge))==add((1,u[0]),((-1)**r,col(0,{e:1},True)))

def damaged():
    # One missing edge between layers 0 and 1 in the star case.
    adj=generate(0,1,2)
    a=0
    b=min(j for j in adj[a] if j>=120)
    adj[a].remove(b); adj[b].remove(a)
    v={0:1,2:-1}
    for j in range(1,30):
        v=L(adj,v)
        out={i:w for i,w in v.items() if i>=1920 and ((i-1920)//40)!=1}
        if out:
            first=min(out)
            print("Missing link",a,b,"| star | first wrong trit at L power",j,"| site",first,"| signed coefficient",out[first])
            return
    raise AssertionError('No failure found')

if __name__=='__main__':
    for e in range(6):
        for f,g in combinations([k for k in range(6) if k!=e],2):
            check(e,f,g)
    print("60 connected simple graphs | 2040 sites | 20400 edges | degree 20")
    print("1020 path columns | 1800 unwanted inputs blocked | both launch bonds | integer checks passed")
    damaged()
