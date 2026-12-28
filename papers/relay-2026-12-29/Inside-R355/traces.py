"""A chain of triangulated sphere cells with localized routing changes. Standard library."""
from collections import defaultdict, Counter, deque
from itertools import product


def rings(j,i,k):
    return (j,i,k%3)


def ring(j,i):
    return tuple(rings(j,i,k) for k in range(3))


def source(j):
    return rings(j,1,1)


def mid(j):
    return rings(j,3,2)


def far(j):
    return rings(j,5,0)


def short(j):
    return source(j),rings(j,2,1),rings(j,1,0)


def long(j):
    return far(j),rings(j,5,1),rings(j,6,1)


def collar(lo,hi):
    for k in range(3):
        a,b=lo[k],lo[(k+1)%3]
        c,d=hi[(k+1)%3],hi[k]
        yield a,b,c
        yield a,c,d


def cap(rim,pole):
    for k in range(3):
        yield pole,rim[k],rim[(k+1)%3]


def marker(triangles,face,tag):
    a,b,c=triangles.pop(frozenset(face))
    assert face in ((a,b,c),(b,c,a),(c,a,b))
    for t in ((a,b,tag),(b,c,tag),(c,a,tag)):
        triangles[frozenset(t)]=t


def surface(pattern):
    """0 unused, 1 and 2 en route, 3 long completed, 4 short completed."""
    m=len(pattern)
    T=[('N',b,a) for _,a,b in cap(ring(0,0),'N')]
    for j in range(m+1):
        f=[t for i in range(6) for t in collar(ring(j,i),ring(j,i+1))]
        f.extend(cap(ring(j,6),'S' if j==m else ('c',j)))
        if j==m:
            T.extend(f)
            break
        state=pattern[j]
        switched=state!=4
        small,big=short(j),long(j)
        f=[t for t in f if set(t) not in (set(small),set(big))]
        active,idle=(big,small) if switched else (small,big)
        park=tuple(('p',j,k) for k in range(3))
        T.extend(f)
        T.extend(collar(active,ring(j+1,0)))
        T.extend(collar(idle,park))
        T.extend(cap(park,('d',j)))
    faces={frozenset(t):t for t in T}
    assert len(faces)==len(T)
    for j,state in enumerate(pattern):
        for offset,k,changed in ((2,1,state>=1),(4,2,state>=2)):
            x,y=rings(j,offset,k),rings(j,offset,k+1)
            p,q=rings(j,offset-1,k),rings(j,offset+1,k+1)
            marker(faces,(p,y,x) if changed else (x,y,q),('w',j,offset))
        a,b=ring(j+1,0)[:2]
        p,q=(far(j),source(j)) if state!=4 else (source(j),far(j))
        marker(faces,(p,b,a) if state in (3,4) else (a,b,source(j+1)),('w',j,0))
        marker(faces,(q,('p',j,1),('p',j,0)),('w',j,'park'))
    return list(faces.values())


def validate(T):
    links=defaultdict(dict)
    seen=set()
    for tri in T:
        assert len(set(tri))==3 and frozenset(tri) not in seen
        seen.add(frozenset(tri))
        for i,u in enumerate(tri):
            v,w=tri[(i+1)%3],tri[(i+2)%3]
            assert v not in links[u]
            links[u][v]=w
    for u,link in links.items():
        seen=set()
        v=next(iter(link))
        while v not in seen:
            seen.add(v)
            assert u in links[v]
            v=link[v]
        assert len(seen)==len(link)
    assert len(links)-len(T)//2==2
    assert sum(6-len(v) for v in links.values())==12
    return links


def distances(G,v):
    q=deque([v])
    d={v:0}
    while q:
        v=q.popleft()
        for u in G[v]:
            if u not in d:
                q.append(u)
                d[u]=d[v]+1
    assert len(d)==len(G)
    return d


def read(pattern):
    T=surface(pattern)
    G=validate(T)
    d=distances(G,'N')
    assert len(G)==23+30*len(pattern)
    assert d['S']==8+2*len(pattern)+4*sum(s!=4 for s in pattern)
    F=set(frozenset(t) for t in T)
    return F,G,d



def lane(j,is_long):
    # Successive pairs of face altitudes. Each midpoint sits on an edge.
    k=int(is_long)
    here=rings(j,0,k)
    for row in range(1,6 if is_long else 2,2):
        a,b=rings(j,row,k),rings(j,row,k+1)
        if row==(5 if is_long else 1):
            nxt=rings(j+1,0,int(is_long))
        else:
            k=(k+1)%3
            nxt=rings(j,row+1,k)
        yield here,a,b
        yield a,b,nxt
        here=nxt


def check(pattern):
    F,G,d=read(pattern)
    height=1
    for j,step in enumerate(pattern):
        for i in range(7):
            assert all(d[v]==height+i for v in ring(j,i))
        switched=step!=4
        e=list(lane(j,switched))
        assert len(e)==2+4*switched
        assert all(frozenset(t) in F for t in e)
        height+=len(e)
    for i in range(7):
        assert all(d[v]==height+i for v in ring(len(pattern),i))
    assert len(F)==42+60*len(pattern)
    return F,G,d


def pulse(old,new,u,v,swap):
    F,G,_=old
    H,Q,_=new
    assert G.keys()==Q.keys()
    for x in G:
        assert len(Q[x])-len(G[x])==(x==u)-(x==v)
    assert len(F-H)==len(H-F)==3+11*swap
    region=set().union(*(F^H))
    radius=0
    for graph in (G,Q):
        for center,peer in ((u,v),(v,u)):
            d=distances(graph,center)
            assert d[peer]==2*int(u!=v)
            radius=max(radius,max(d[x] for x in region))
    assert radius<=(7 if swap else 2)
    return len(F-H),radius


def exhaustive():
    totals=Counter()
    for m in (1,2,3):
        cases={p:check(p) for p in product(range(5),repeat=m)}
        for p,data in cases.items():
            for j,s in enumerate(p):
                for a,b,u,v in [(0,1,source(j),mid(j)),(1,2,mid(j),far(j)),
                                (2,3,far(j),source(j+1)),(3,4,source(j+1),source(j+1))]:
                    if s==a:
                        q=p[:j]+(b,)+p[j+1:]
                        totals[pulse(data,cases[q],u,v,a==3)]+=1
    print("155 surfaces (all switch settings for m=1,2,3), with oriented links, heights and altitude lanes")
    print("Local moves by (faces replaced per direction, max radius)",sorted(totals.items()))


def tick(z):
    # A source location is (cell, row, column). Cell indices denote local
    # adjacency, except for flags on the initial and terminal cells.
    p,u,b,phase,h=z
    j=u[0]
    if phase==3 or (h<0 and phase==0):
        j-=1
    k=phase if h>0 else (phase-1)%4
    path=[(0,source(j)),(1,mid(j)),(2,far(j)),(3,source(j+1)),
          (3 if b else 4,source(j+1))]
    x=k+int(h<0)
    assert 0<=j<len(p) and (p[j],u)==path[x]
    s,v=path[x+h]
    p=p[:j]+(s,)+p[j+1:]
    phase=(phase+h)%4
    if phase==0 and v in (source(0),source(len(p))):
        h=-h
    return p,v,b,phase,h


def cycle(m):
    initial=[((0,)*m,source(0),b,0,1) for b in range(2)]
    zz=initial
    seen=set()
    for t in range(8*m):
        assert all(z not in seen for z in zz)
        seen.update(zz)
        assert zz[0][1]==zz[1][1] and zz[0][3:]==zz[1][3:]
        a,c=(check(z[0])[1] for z in zz)
        assert a.keys()==c.keys() and all(len(a[v])==len(c[v]) for v in a)
        if t%4==0:
            j=min(t,8*m-t)//4
            for p,u,b,phase,h in zz:
                assert u==source(j) and phase==0
                assert p==((3 if b else 4),)*j+(0,)*(m-j)
        zz=[tick(z) for z in zz]
    assert zz==initial and len(seen)==16*m


def with_lobe(p):
    """Glue a triangularly subdivided tetrahedron to the central tube cap."""
    m=len(p)
    j=m//2
    T=surface(p)
    tip=('c',j)
    a,b=ring(j,6)[:2]
    T.remove((tip,a,b))
    tags={(m,0,0,0):tip,(m-1,1,0,0):b,(m-1,0,1,0):a}
    for side in ((0,1,2),(0,2,3),(0,3,1),(1,3,2)):
        def v(x,y):
            w=[0]*4
            w[side[0]],w[side[1]],w[side[2]]=m-x-y,x,y
            return tags.get(tuple(w),tuple(w))
        for x in range(m):
            for y in range(m-x):
                f=(v(x,y),v(x+1,y),v(x,y+1))
                if f!=(tip,b,a):
                    T.append(f)
                if x+y+1<m:
                    T.append((v(x+1,y),v(x+1,y+1),v(x,y+1)))
    G=validate(T)
    d=distances(G,'N')
    assert len(T)==4*m*m+60*m+40
    assert all(d[v]==k for v,k in read(p)[2].items())
    return G,d['S'],min(d[t] for t in (tip,a,b))


def lobe_test(m):
    j=m//2
    G,D,L=with_lobe((4,)*j+(0,)*j)
    Q,E,M=with_lobe((3,)*j+(0,)*j)
    assert G.keys()==Q.keys() and all(len(G[x])==len(Q[x]) for x in G)
    assert (D,L,E,M)==(4*m+8,m+7,6*m+8,3*m+7)
    print(f"m={m}, (graph N to S, N to port) exchanged {(D,L)}, fixed {(E,M)}")


def survey(m,bit):
    j=m//2
    F,G,d=check(((3 if bit else 4),)*j+(0,)*(m-j))
    D=d['S']
    bottom=[min(d[v] for v in f) for f in F]
    inside=sum(2*x+28<=D for x in bottom)
    possible=sum(2*x<=D+3 for x in bottom)
    num,den=(1,2) if bit else (2,3)
    # The next inequality is only a finite-sample check.
    assert den*inside<=num*len(F)<=den*possible
    print(f"{m:4d} {bit:3d} {D:6d} {inside:6d} {possible:8d} {len(F):7d}"
          f"  [{inside/len(F):.5f}, {possible/len(F):.5f}]")
    return inside,possible


if __name__=='__main__':
    exhaustive()
    for size in range(1,7):
        cycle(size)
    print("Two reversible cycles of length 8m, same locations and degrees every tick for m=1..6")
    print("Intrinsic half-distance ball. Exact lower and upper face counts and rounded ratios")
    print("   m bit    D_G inside possible   total  ratio bounds")
    for size in (8,32,128,512):
        xmin,_=survey(size,0)
        _,ymax=survey(size,1)
        if size>=128:
            assert ymax<xmin
    print("Tetrahedral lobe, halfway comparisons with the same labelled degrees")
    for size in (8,32,96):
        lobe_test(size)
    print("PASS")
