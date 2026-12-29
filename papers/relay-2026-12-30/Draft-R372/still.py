"""Exact fixed-filling checks for hard-core qubits. Python standard library.

The Hermitian column basis is I, n_i, the edge densities n_i n_j, and
T_ij+T_ji, i(T_ij-T_ji) on each edge. T_ij moves an occupation j to i,
with no fermion sign. Its complex span includes both oriented hops.
Every coefficient is an integer pair (real,imaginary). No modular test.
"""
from itertools import combinations
from math import gcd

def rank(rows):
    """Sparse elimination over Q by integer operations and exact cancellation."""
    basis={}
    for row in rows:
        a={j:x for j,x in row.items() if x}
        while a:
            i=min(a)
            if i not in basis:
                g=gcd(*a.values())
                if a[i]<0:g=-g
                basis[i]={j:x//g for j,x in a.items()}
                break
            b=basis[i]
            g=gcd(a[i],b[i])
            p,q=b[i]//g,a[i]//g
            a={j:p*x for j,x in a.items()}
            for j,x in b.items():
                y=a.get(j,0)-q*x
                if y:a[j]=y
                elif j in a:del a[j]
    return len(basis)

def components(adj):
    seen=set()
    bip=0
    count=0
    for v in range(len(adj)):
        if v in seen:continue
        count+=1
        colour={v:0}
        todo=[v]
        ok=True
        while todo:
            i=todo.pop()
            seen.add(i)
            for j in adj[i]:
                if j not in colour:
                    colour[j]=1-colour[i]
                    todo.append(j)
                elif colour[j]==colour[i]:
                    ok=False
        bip+=ok
    return count,bip

def graph(n,edges):
    a=[set() for _ in range(n)]
    for i,j in edges:
        assert i!=j and j not in a[i]
        a[i].add(j)
        a[j].add(i)
    assert components(a)[0]==1
    assert all(not a[i]&a[j] for i,j in edges)
    comp=[set(range(n))-a[i]-{i} for i in range(n)]
    return components(comp)[1], all(len(row)==2 for row in a)

def product_add(out,col,sign,h,b):
    # Add sign*h*b with h and b Gaussian integers.
    c=sign*(h[0]*b[0]-h[1]*b[1])
    d=sign*(h[0]*b[1]+h[1]*b[0])
    if c:out[0][col]=out[0].get(col,0)+c
    if d:out[1][col]=out[1].get(col,0)+d

def check(n,edges,k,kind,bip,ring):
    m=len(edges)
    width=1+n+3*m
    diag=1+n+m
    states=[sum(1<<v for v in C) for C in combinations(range(n),k)]
    index={s:j for j,s in enumerate(states)}
    if kind=='mixed':
        fields=[(3*i*i+2*i+1)%11-5 for i in range(n)]
        density=[(5*j+1)%7-3 for j in range(m)]
        hops=[(1+j%3,(j+1)%3-1) for j in range(m)]
    else:
        fields=[1]*n
        density=[0]*m
        hops=[(1,0)]*m
        if kind=='bond':hops[0]=(2,0)
        if kind=='site':fields[0]+=1
        if kind=='density':density[0]=1
        if kind=='flux':hops[-1]=(0,1)
    assert all(x or y for x,y in hops)
    one=(1,0)
    # H and the symbolic candidate B by matrix rows.
    H=[{} for _ in states]
    B=[{} for _ in states]
    diagonals=[]
    for row,s in enumerate(states):
        pop=[s>>i&1 for i in range(n)]
        occ=[pop[i]*pop[j] for i,j in edges]
        D={i:1 for i,x in enumerate([1]+pop+occ) if x}
        diagonals.append(D)
        energy=sum(x*y for x,y in zip(fields+density,pop+occ))
        H[row][row]=(energy,0)
        B[row][row]=[(i,one) for i in D]
        for j,(u,v) in enumerate(edges):
            if pop[u]==pop[v]:continue
            col=index[s^(1<<u)^(1<<v)]
            direction=pop[u]-pop[v]
            x,y=hops[j]
            H[row][col]=(x,direction*y)
            B[row][col]=[(diag+2*j,one),(diag+2*j+1,(0,direction))]
    constant=len(set(H[i][i] for i in range(len(states))))==1
    equal=len(set(x*x+y*y for x,y in hops))==1
    exceptional=ring and equal and constant
    null_diag=diag-rank(diagonals)
    assert null_diag==1+bip
    equations=[]
    for i in range(len(states)):
        # Anti-Hermitian commutator. Its upper triangle suffices.
        line={}
        for l,h in H[i].items():
            for j,terms in B[l].items():
                if j<i:continue
                target=line.setdefault(j,({},{}))
                for col,b in terms:product_add(target,col,1,h,b)
        for l,terms in B[i].items():
            for j,h in H[l].items():
                if j<i:continue
                target=line.setdefault(j,({},{}))
                for col,b in terms:product_add(target,col,-1,h,b)
        for j,(re,im) in line.items():
            if i==j:assert not any(re.values())
            if re:equations.append(re)
            if im:equations.append(im)
    # Check one explicit Hermitian circulating current on oriented rings.
    if ring:
        flow={diag+2*j+offset:x for j,(a,b) in enumerate(hops)
              for offset,x in enumerate((-b,a))}
        still=not any(sum(flow.get(i,0)*x for i,x in row.items()) for row in equations)
        assert still==exceptional
    if n==6 and m==8 and all(i<2 and j>=2 for i,j in edges) and kind=='flat':
        # Partial hopping on hub 0. The cross-hub commutator is
        # (T_01-T_10) sum_{j>=2}(1-2n_j), up to its overall sign.
        # Half filling makes that term vanish whenever a hub hop is allowed.
        hub=[diag+2*j for j,(u,v) in enumerate(edges) if u==0]
        assert (not any(sum(row.get(i,0) for i in hub) for row in equations))==(k==3)
    r=rank(equations)
    nullity=width-r
    if bip:assert nullity>=3+bip
    else:assert nullity==3+int(exceptional)
    return r,nullity,null_diag

def path(n):
    return [(i,i+1) for i in range(n-1)]

def cases():
    for n in (5,6,7):
        yield 'path'+str(n),n,path(n),('flat','mixed')
    yield 'branch6',6,path(4)+[(1,4),(2,5)],('flat','mixed')
    yield 'square+tail',7,path(4)+[(3,0),(3,4),(4,5),(5,6)],('flat','mixed')
    for n in (5,6,7):
        yield 'C'+str(n),n,path(n)+[(n-1,0)],('flat','flux','bond','site','density','mixed')
    for a,b in ((3,3),(2,4),(1,4),(1,5),(1,6)):
        name='K%d,%d'%(a,b)
        yield name,a+b,[(i,j) for i in range(a) for j in range(a,a+b)],('flat','mixed')

if __name__=='__main__':
    print('Hermitian columns over Q. Each pair is rank:nullity on k=2,...,n-2.')
    print('b = number of bipartite complement components including singletons.')
    print('Dnull = diagonal coefficient kernel after restriction to k.')
    print('flat: unit hopping and D=Q. flux: closing hopping i. bond: first hopping 2.')
    print('site or density: add n_0 or n_0 n_1. mixed: complex hops, fields and densities.')
    print('graph         kind     n  columns b Dnull   rank:nullity')
    total=0
    for label,n,edges,kinds in cases():
        b,ring=graph(n,edges)
        for kind in kinds:
            results=[check(n,edges,k,kind,b,ring) for k in range(2,n-1)]
            total+=len(results)
            assert len({z[2] for z in results})==1
            print('%-13s %-8s %d  %4d    %d   %d    '%(
                label,kind,n,1+n+3*len(edges),b,results[0][2]),
                ' '.join('%d:%d'%(r,z) for r,z,_ in results))
    print(total,'exact sector ranks passed, including all ring current controls.')
    print('Flat K2,4: hopping on hub 0 alone commutes at k=3 but fails at k=2,4.')
