"""Single-root scheduled Ising observability. Standard Python 3, no downloads."""
from itertools import combinations, product
from collections import Counter
from math import isqrt

p = 1000003
assert all(p % i for i in range(2, isqrt(p)+1))


def rules(n,edges,odds):
    """R_ij=exp(2J_ij). All transforms in the finite field at the displayed prime."""
    adjacency = [[] for _ in range(n)]
    seen = set()
    for (i,j),R in zip(edges,odds):
        assert 0<=i<n and 0<=j<n and i!=j
        assert tuple(sorted((i,j))) not in seen
        seen.add(tuple(sorted((i,j))))
        adjacency[i].append((j,R))
        adjacency[j].append((i,R))
    assert len(seen)==len(odds)==len(edges)
    output = []
    for nb in adjacency:
        q = 1<<len(nb)
        vals = []
        for sig in product((-1,1),repeat=len(nb)):
            val = 1
            for (_,R),spin in zip(nb,sig):
                val = val*pow(R,spin,p)%p
            vals.append((sig,(val-1)*pow(val+1,-1,p)%p))
        coefficients = {}
        for mask in range(q):
            value = 0
            key = sum(1<<j for t,(j,_) in enumerate(nb) if mask>>t&1)
            for sig,m in vals:
                sign = 1
                for t,x in enumerate(sig):
                    if mask>>t&1:
                        sign *= x
                value += m*sign
            value = value*pow(q,-1,p)%p
            if value:
                assert bin(mask).count("1")%2==1
                coefficients[key] = value
        output.append(coefficients)
    return output


def rank(table,root):
    """Close the initial Walsh row under P_i - I using modular elimination."""
    n = len(table)
    order = [(bin(m).count("1")<<n)+m for m in range(1<<n)]
    basis = {}
    queue = []
    def reduce_row(row,length):
        row = {m:v%p for m,v in row.items() if v%p}
        while row:
            lead = max(row,key=order.__getitem__)
            c = row[lead]
            if lead not in basis:
                scale = pow(c,-1,p)
                basis[lead] = {m:v*scale%p for m,v in row.items()}
                queue.append((basis[lead],length))
                return
            for m,v in basis[lead].items():
                t = (row.get(m,0)-c*v)%p
                if t:
                    row[m]=t
                else:
                    row.pop(m,None)
    reduce_row({1<<root:1},0)
    for f,length in queue:
        for i,coeff in enumerate(table):
            bit = 1<<i
            row = {}
            for m,c in f.items():
                if m&bit:
                    row[m] = row.get(m,0)-c
                    for a,v in coeff.items():
                        z = m^bit^a
                        row[z] = row.get(z,0)+c*v
            reduce_row(row,length+1)
            if len(basis)==(1<<(n-1))-(n%2) and n>1:
                break
        if len(basis)==(1<<(n-1))-(n%2) and n>1:
            break
    return len(basis),queue[-1][1],Counter(bin(m).count("1") for m in basis)


def path(n):
    return [(i,i+1) for i in range(n-1)]


def cycle(n):
    return path(n)+[(n-1,0)]


def cat(k):
    edges = path(k)
    n = k
    for i in range(k):
        while sum(i in e for e in edges)<3:
            edges.append((i,n))
            n+=1
    return edges


def run(name,n,edges,root=0,varied=False):
    R = [2+i%5 if varied else 3 for i in range(len(edges))]
    table = rules(n,edges,R)
    d,l,profile = rank(table,root)
    degree = max(sum(i in e for e in edges) for i in range(n))
    analytic_upper = n if degree<=2 else (1<<(n-1))-(n%2)
    assert d==analytic_upper
    print(f"{name:21s} {n:2d} {degree:3d} {root:4d} {d:6d} {analytic_upper:6d} {l:5d}  "+
          " ".join(f"{j}:{profile[j]}" for j in sorted(profile)))


def main():
    print(f"Prime {p}. exp(2J)=3, except * cycles through 2,3,4,5,6 by edge.")
    print("Root only. Length = sufficient schedule length at this prime.")
    print("graph                  n deg root   rank  upper   len  pivot degrees")
    run("isolated",1,[])
    run("path",8,path(8))
    run("cycle*",8,cycle(8),3,True)
    run("star, centre",4,cat(1))
    run("star, leaf",4,cat(1),1)
    run("one long arm",8,cat(1)+[(3,4),(4,5),(5,6),(6,7)],7)
    run("Y, three inserts*",7,cat(1)+[(1,4),(2,5),(3,6)],4,True)
    run("two forks",6,cat(2),3)
    run("two forks, inserts",8,cat(2)[1:]+[(0,6),(6,7),(7,1)],5)
    run("three-fork caterpillar",8,cat(3),7)
    run("loop with tail",7,cycle(6)+[(0,6)],6)
    run("two triangles*",6,cycle(3)+[(3,4),(4,5),(5,3),(2,3)],1,True)
    run("clique K4",4,list(combinations(range(4),2)))
    run("K3,3",6,list(product(range(3),range(3,6))))
    run("cube",8,[(i,i^(1<<j)) for i in range(8) for j in range(3) if not (i>>j&1)])
    run("star of degree seven",8,[(0,i) for i in range(1,8)],4)
    run("clique K5",5,list(combinations(range(5),2)))
    print("PASS exact modular lower bounds meet the analytic upper bounds.")


if __name__=="__main__":
    main()
