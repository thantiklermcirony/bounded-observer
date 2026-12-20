"""Exact local echo calculations. Standard library only. No inputs, network or randomness.
Vertices 0..7 are X, 8..11 are Y, 12 and 13 are A and B. Doors are ordered
by increasing neighbour, followed by walls. Dormant edges retain their slots.
"""
from itertools import combinations
from collections import defaultdict
from fractions import Fraction as F

A,B=12,13
ROWS=((0,1,2,3),(0,1,4,5),(4,5,6,7),(2,3,6,7))
MATCH=((0,1),(2,6),(3,7),(4,5))
def graph(rows=ROWS,matching=MATCH):
    return tuple(sorted(tuple(sorted(e)) for e in (
        list(matching)+[(x,y) for y,row in enumerate(rows,8) for x in row]+
        [(8,A),(9,A),(10,B),(11,B)])))

def distances(edges,root):
    dist={root:0}
    pending=[root]
    for x in pending:
        for u,v in edges:
            if u!=x and v!=x:continue
            y=u+v-x
            if y not in dist:
                pending.append(y)
                dist[y]=dist[x]+1
    return dist

def cut(edges,root,h=2):
    ball=set(v for v,d in distances(edges,root).items() if d<=h)
    return tuple(e for e in edges if (e[0] in ball)!=(e[1] in ball))

class Walk:
    def __init__(self,edges,off=(),d=5,n=14):
        adj=[[] for _ in range(n)]
        for x,y in edges:
            adj[x].append(y);adj[y].append(x)
        for row in adj:
            row.sort()
            assert len(row)<=d and len(row)==len(set(row))
        assert set(off)<=set(edges)
        self.edges,self.d=edges,d
        S=list(range(n*d))
        for x,y in edges:
            if (x,y) in off:continue
            i=x*d+adj[x].index(y)
            j=y*d+adj[y].index(x)
            S[i],S[j]=j,i
        assert all(S[S[i]]==i for i in range(n*d))
        self.S=S
        # Each one-door input maps to a list of destination doors and integer weights / d.
        self.moves=[tuple((S[k],2-d*int(k==i)) for k in range(i//d*d,i//d*d+d))
                    for i in range(n*d)]
    def single(self,root,last,door=None):
        """Uniform amplitude or all entries of a local column. Each output is exact."""
        d=self.d
        src=root*d
        w=[0]*len(self.S)
        for i in range(d):w[src+i]=int(door is None or i==door)
        for t in range(last+1):
            r=w[src:src+d]
            yield F(sum(r),d**(t+1)) if door is None else tuple(F(v,d**t) for v in r)
            if t==last:break
            u=[0]*len(w)
            for i,value in enumerate(w):
                if value:
                    for j,z in self.moves[i]:u[j]+=value*z
            w=u
    def pair(self,root,last=5,start=(0,1),prune=True):
        """Full two-bit propagation, returned as ten amplitudes for each tick.
        A basis state is an unordered pair of distinct occupied door bits. Each
        time step has denominator d^2. Dropping paths too far away to return
        by 'last' is optional. The bound uses the all-live distances.
        """
        d=self.d
        assert 0<=start[0]<start[1]<d
        src=d*root
        pairs=list(combinations(range(src,src+d),2))
        w={(src+start[0],src+start[1]):1}
        dist=distances(self.edges,root)
        dd=[dist.get(i//d,last+1) for i in range(len(self.S))]
        for t in range(last+1):
            yield tuple(F(w.get(e,0),d**(2*t)) for e in pairs)
            if t==last:break
            u=defaultdict(int)
            remaining=last-t-1
            for (i,j),value in w.items():
                if not value:continue
                if i//d==j//d: # Both occupied at one site. Its meeting is identity.
                    x,y=self.S[i],self.S[j]
                    if prune and max(dd[x],dd[y])>remaining:continue
                    u[(x,y) if x<y else (y,x)]+=value*d*d
                else:
                    for x,px in self.moves[i]:
                        if prune and dd[x]>remaining:continue
                        for y,py in self.moves[j]:
                            if prune and dd[y]>remaining:continue
                            u[(x,y) if x<y else (y,x)]+=value*px*py
            w=u

def closed_form(rows,matching,root,off=()):
    """Independent midpoint calculation, specialised to the 14-site family.
    Returns overlap, numerator of b4 (denominator 15625) and b5 (390625).
    """
    edges=graph(rows,matching)
    assert set(off)<=set(cut(edges,root))
    assert sorted(x for e in matching for x in e)==list(range(8))
    assert all(len(set(row))==len(row)==4 for row in rows)
    assert all(sum(x in row for row in rows)==2 for x in range(8))
    L,R=map(set,rows[:2] if root==A else rows[2:])
    h=len(L&R)
    def a(i):return int(i in L)
    def b(i):return int(i in R)
    n=[a(i)+b(i) for i in range(8)]
    D=[[a(i)*b(j)+a(j)*b(i) if i!=j else 0 for j in range(8)] for i in range(8)]
    T=[[2*int(i==j) for j in range(8)] for i in range(8)]
    for i,j in matching:
        if (min(i,j),max(i,j)) not in off:
            T[i][j]=T[j][i]=1
    for edge in off:
        for x in edge:
            if x<8:T[x][x]+=1
    V=[[sum(D[i][k]*T[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    u=sum(n[i]*T[i][j]*n[j] for i in range(8) for j in range(8))
    v=sum(V[i][j]*V[j][i] for i in range(8) for j in range(8))
    return h,6921+480*h+64*h*h,1728*u+128*v

def matchings(values=tuple(range(8))):
    if not values:
        yield ()
        return
    for j in range(1,len(values)):
        for more in matchings(values[1:j]+values[j+1:]):
            yield ((values[0],values[j]),)+more

def example_rows(h):
    """One representative for each overlap of the two near Y sets."""
    l=tuple(range(4));r=tuple(range(4-h,8-h))
    return (l,r,tuple(i for i in range(8) if i not in l),tuple(i for i in range(8) if i not in r))

def identify(single_amplitude,pair_probability):
    """Population rule for the ORIGINAL graph with arbitrary frozen cut switches.
    Inputs are exact expectations. This is not a decision rule for noisy samples.
    """
    dormant=(3125*single_amplitude+509)*F(1,16)
    statistic=F(390625,64)**2*pair_probability-244000*dormant
    if statistic<=1779556: name,m='A',6
    elif statistic>=1908304: name,m='B',4
    else: raise ValueError('Incompatible with the two calibrated classes')
    if not 0<=dormant<=m: raise ValueError('Incompatible dormant count')
    return name,m-dormant
