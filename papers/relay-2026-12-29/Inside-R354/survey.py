"""R354. Ball volumes on the stellar construction. Standard library, uses belt.py."""
from collections import Counter
from itertools import product
from belt import Surface, tube, distances, graph


def core(s):
    adj={x:set() for x in range(s.hubs.stop)}
    for u,v,a,b,_ in s.cells:
        for x,y in ((u,a),(u,b),(v,a),(v,b),(a,b)):
            adj[x].add(y)
            adj[y].add(x)
    return adj


def left_for(path):
    return {(y,x) for x,y in zip(path,path[1:]) if y<x}


def labels(path):
    return [tuple(sorted((x,y))) for x,y in zip(path,path[1:])]


def compare(s,path,roots):
    assert len(set(path))==len(path)
    route=labels(path)
    before=left_for(path)
    g,_=graph(s.triangles(before))
    h,_=graph(s.triangles(before.symmetric_difference(route)))
    K=core(s)
    centers={(u,v):(a,b) for u,v,a,b,_ in s.cells}
    count=0
    answers={}
    for root in roots:
        d=distances(K,root)
        f=distances(g,root)
        j=distances(h,root)
        pred=Counter()
        for i,e in enumerate(route):
            a,b=centers[e]
            r=min(d[a],d[b])
            x,y=path[i:i+2]
            pred[r]+=int(d[x]==r-1)-int(d[y]==r-1)
        adds=Counter(j.values())
        adds.subtract(f.values())
        mass=Counter()
        for x in g:
            mass[j[x]]+=len(h[x])
            mass[f[x]]-=len(g[x])
        diff=area=0
        reached={}
        for r in range(max(max(f.values()),max(j.values()))+1):
            diff+=adds[r]
            area+=mass[r]
            assert pred[r]==diff
            assert area==3*diff+int(d[path[0]]<=r)-int(d[path[-1]]<=r)
            assert abs(diff)<=len(path)//2
            if diff: reached[r]=diff
            count+=1
        assert sum(abs(x) for x in reached.values())<=len(route)
        answers[root]=reached
    return answers,count


def wedge(w):
    """Two boundary rings, with every other lower wedge split into three."""
    def low(i):return i%(2*w)
    def high(i):return 2*w+i%w
    north,south=4*w,4*w+1
    faces=[(north,low(i+1),low(i)) for i in range(2*w)]
    faces.extend((south,high(j),high(j+1)) for j in range(w))
    for j in range(w):
        l,b,c=low(2*j),low(2*j+1),low(2*j+2)
        h,z=high(j),3*w+j
        faces.extend([(l,b,z),(b,h,z),(h,l,z),(b,c,h),(l,h,high(j-1))])
    path=[i for j in range(w) for i in (low(2*j),high(j))]
    return Surface(faces),north,path


def extremal():
    tested=prefixes=0
    for w in (3,4,7,12,21):
        s,N,path=wedge(w)
        for k in range(1,len(path)):
            a=path[:k+1]
            gd,c=compare(s,a,range(s.hubs.stop) if w<=4 else (N,))
            rev,d=compare(s,a[::-1],(N,))
            assert gd[N]=={3:(k+1)//2}
            assert rev[N]=={3:-((k+1)//2)}
            prefixes+=1
            tested+=c+d
    print(prefixes,"path prefixes and reversals attain ceil(k/2).",tested,"root-radius comparisons.")


def heights(s,n,w):
    """Twice the graph lower bound, in place of fractions."""
    N,S=(n+1)*w,(n+1)*w+1
    H={i:3*(i//w)+3 for i in range(N)}
    H[N]=0
    H[S]=3*n+6
    for x,t in zip(s.hubs,s.T):
        if N in t:H[x]=2
        elif S in t:H[x]=3*n+4
        else:
            rings=[i//w for i in t]
            lo=min(rings)
            H[x]=3*lo+(4 if rings.count(lo)==2 else 5)
    assert {x:(h+1)//2 for x,h in H.items()}==distances(core(s),N)
    H[N]+=1
    H[S]-=1
    return H

def bands(s,n,w):
    # Heights in sixths after averaging at a marker.
    N,S=(n+1)*w,(n+1)*w+1
    H=heights(s,n,w)
    examined=0
    for left in (set(),set(s.pairs)):
        z={x:3*h for x,h in H.items()}
        for u,v,a,b,m in s.cells:
            z[m]=H[a]+H[b]+H[u if (u,v) in left else v]
        counts=Counter()
        faces=s.triangles(left)
        for k,t in enumerate(faces):
            x,y,h=(z[i] for i in t)
            assert 2*((x-y)**2+(x-h)**2+(y-h)**2)<=3*36
            examined+=1
            u,v,a,b,_=s.cells[k//4]
            if v>=N or u//w==n:continue
            i=u//w
            assert min(x,y,h)-z[N]>=9*i+3
            assert min((H[r]+1)//2 for r in t if r in H)*6+6<=9*i+27
            counts[i]+=1
        assert all(counts[i]==12*w for i in range(n))
    # Radius in sixths, including all discontinuities of the band bounds.
    for R in range(9*n+40):
        low=sum(9*i+27<=R for i in range(n))
        high=sum(9*i+3<=R for i in range(n))+1
        t=min(9*n,R)
        assert 9*low>=t-27 and 9*high<=t+18 and high-low<=4
    return examined


def run_tubes():
    examined=checks=0
    for n,w in ((1,4),(2,5),(6,7),(12,11),(35,19),(80,31)):
        s=Surface(tube(n,w))
        N=(n+1)*w
        examined+=bands(s,n,w)
        path=[i*w for i in range(n+1)]
        out,c=compare(s,path,(N,))
        assert out[N]=={3*j+4:1 for j in range(n//2)}
        checks+=c
        if n<=6:
            for directions in product([0,1],repeat=n):
                path=[0]
                for i,dx in enumerate(directions):
                    path.append((i+1)*w+(path[-1]%w+dx)%w)
                out,c=compare(s,path,(N,0,s.hubs.start))
                assert out[N]=={3*j+4:1 for j in range(n//2)}
                checks+=c
    print("Tube ball laws:",checks,"root-radius comparisons.")
    print("Intrinsic height gradients and band bounds:",examined,"triangles in both local choices.")
    print("The area check certifies analytic bounds. It does not approximate geodesic balls by sampling.")


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions required")
    extremal()
    run_tubes()
