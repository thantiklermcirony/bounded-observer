"""Direct surface construction. Face order fixes orientation, not a planar drawing."""
from collections import defaultdict,deque
from itertools import product

def tube(n,w):
    """Oriented sphere with n+1 rings, w sites per ring and two caps."""
    assert w>=4 and n>=1
    r=lambda i,j:i*w+(j%w)
    north,south=(n+1)*w,(n+1)*w+1
    T=[]
    for j in range(w):
        for i in range(n):
            a,b,c,d=r(i,j),r(i,j+1),r(i+1,j+1),r(i+1,j)
            T.extend([(a,b,c),(a,c,d)])
        T.extend([(north,r(0,j+1),r(0,j)),(south,r(n,j),r(n,j+1))])
    return T

def arcs(T):
    R={}
    for i,t in enumerate(T):
        assert len(set(t))==3
        for j,x in enumerate(t):
            y=t[(j+1)%3]
            assert (x,y) not in R
            R[x,y]=(i,j)
    assert all((y,x) in R for x,y in R)
    return R

class Surface:
    def __init__(self,T):
        self.T=T; self.base=arcs(T)
        self.n=len(set(x for x,y in self.base))
        self.hubs=range(self.n,self.n+len(T))
        self.pairs=sorted((x,y) for x,y in self.base if x<y)
        self.cells=[]
        for ix,(u,v) in enumerate(self.pairs):
            a=self.n+self.base[u,v][0]
            b=self.n+self.base[v,u][0]
            self.cells.append((u,v,a,b,self.hubs.stop+ix))
        self.size=self.hubs.stop+len(self.pairs)
        self.markers={ (u,v):p for u,v,a,b,p in self.cells}
    def triangles(self,left):
        """Pairs in left point to the lower indexed tip."""
        faces=[]
        for u,v,a,b,p in self.cells:
            first=(u,b,a)
            second=(v,a,b)
            if (u,v) not in left:first,second=second,first
            x,y,z=first
            faces.extend([(x,y,p),(y,z,p),(z,x,p),second])
        return faces
    def cut(self,S,inside):
        U=set(S)
        for a,t in zip(self.hubs,self.T):
            if len(S.intersection(t))>=2:U.add(a)
        for u,v,a,b,p in self.cells:
            if (u in S and v in S) or (inside and (u in S or v in S)):U.add(p)
        return U
def graph(T):
    A=arcs(T)
    G=defaultdict(set)
    for x,y in A:G[x].add(y)
    assert len(G)-len(A)//2+len(T)==2
    assert sum(6-len(G[v]) for v in G)==12
    return G,A

def distances(G,x):
    D={x:0}; q=deque([x])
    while q:
        v=q.popleft()
        for w in G[v]:
            if w not in D:
                D[w]=D[v]+1
                q.append(w)
    assert len(D)==len(G)
    return D

def circumference(T,R,S):
    # Directed crossings with the selected region on the left.
    edges={(x,y) for x,y in R if y in S and x not in S}
    start=min(edges); step=start; count=theta=0
    while True:
        a,b=step
        edges.remove(step)
        i,j=R[step]
        f,g=R[b,a]
        theta+=2*(g-j)+3
        count+=1
        c=T[f][(g+2)%3]
        step=(a,c) if c in S else (c,b)
        if step==start:break
    assert not edges, "boundary must be one loop"
    return count,theta%6

def trial(n,w,sets,all_dist=False):
    surface=Surface(tube(n,w))
    first=surface.triangles(set())
    G,A=graph(first)
    assert len(G)==6*(n+1)*w+2
    ref={}
    old=range(surface.hubs.stop)
    sites=old if all_dist else [0,n*w]
    ds={x:distances(G,x) for x in sites}
    for j in range(n):
        S=set(range((j+1)*w))|{(n+1)*w}
        for inside in [False,True]:
            U=surface.cut(S,inside)
            length,turn=circumference(first,A,U)
            assert length==w*(8 if inside else 6)
            assert turn==sum(6-len(G[x]) for x in U)%6
            ref[j,inside]=U,length,turn
    checks=loops=0
    for chosen in sets:
        edge_set={(i*w,(i+1)*w) for i in chosen}
        second=surface.triangles(edge_set)
        F,B=graph(second)
        for x in G:
            change=sum((v==x)-(u==x) for u,v in edge_set)
            assert len(G[x])-len(F[x])==change
        for j in range(n):
            shift=int(j in chosen)
            for inside in (False,True):
                U,length,turn=ref[j,inside]
                l,t=circumference(second,B,U)
                assert (l,t)==(length+(-shift if inside else shift),(turn-shift)%6)
                assert sum(len(G[x])-len(F[x]) for x in U)==-shift
                loops+=1
        for x in sites:
            d=distances(F,x)
            assert all(d[y]==ds[x][y] for y in old)
            checks+=len(old)
    print(f"rings {n+1}, width {w}, vertices {len(G)}, loops {loops}, distances {checks}, changes (+1,-1), both turns -1")
    return loops,checks

if __name__=="__main__":
    loops=pairs=0
    for n,w in ((1,4),(3,5),(5,7),(12,12),(36,18)):
        sets=([j for j,b in enumerate(bits) if b] for bits in product([0,1],repeat=n)) if n<8 else [range(n),range(0,n,2)]
        a,b=trial(n,w,sets,n<=5)
        loops+=a; pairs+=b
    print(loops,"oriented dual loops and",pairs,"unchanged base distance comparisons passed.")
