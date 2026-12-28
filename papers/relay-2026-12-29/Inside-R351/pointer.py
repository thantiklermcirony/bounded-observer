"""R351. Exact reduced pointer and random stopping checks. Python 3.11, stdlib."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Assertions required.")

EDGES = list(combinations(range(4), 2))
D = (1, -1, 1, 1, -1, 1)

def block(edges, start_bond=True):
    # First six coordinates are bonds. Amplitudes on the opposite sort of address
    # carry -i sqrt(3). The common denominator per tick is eight.
    incidence = [[int(j == a)-int(j == b) for j in range(4)] for a,b in edges]
    trans = list(zip(*incidence))
    def diag(rows):
        return [[8*int(i == j) - sum(x*y for x,y in zip(a,b))
                 for j,b in enumerate(rows)] for i,a in enumerate(rows)]
    gain = -6 if start_bond else 2
    other = 2 if start_bond else -6
    return ([r+[gain*x for x in a] for r,a in zip(diag(incidence),incidence)] +
            [[other*x for x in a]+r for a,r in zip(trans,diag(trans))])

def move(A, x):
    return [[sum(v*b for v,b in zip(row,col)) for col in zip(*x)] for row in A]

def norm(x,bond):
    return sum((1 if (i<6)==bond else 3)*sum(v*v for v in row) for i,row in enumerate(x))

def signs(rng,w):
    # Conditional pointer routing, quarter phases and a coherent pointer rotation.
    # All controls share a denominator two in this toy test. Re,Im are adjacent.
    ops = []
    for _ in range(10):
        r = list(range(w))
        rng.shuffle(r)
        ops.append((r,rng.randrange(4),rng.randrange(2)))
    def gate(x):
        result=[]
        for row,(perm,quarter,mix) in zip(x,ops):
            a=[]
            for k in perm:
                u,v=row[2*k:2*k+2]
                for _ in range(quarter):
                    u,v=-v,u
                a.extend((2*u,2*v))
            if w>1 and mix:
                u,v,r,s=row[2*perm[0]:2*perm[0]+2]+row[2*perm[1]:2*perm[1]+2]
                for _ in range(quarter):
                    u,v,r,s=-v,u,-s,r
                # (1+i) times the two by two unnormalized sign matrix.
                a[:4]=[u+r-v-s,u+r+v+s,u-r-v+s,u-r+v-s]
            result.append(a)
        return result
    return gate

def pointer_tree(rng,w,launch,depth):
    # Full tree traversal, no conditioning on successful branches.
    bond=launch<6
    edges=EDGES.copy()
    edges[2],edges[3]=edges[3],edges[2]
    A,B=block(EDGES,bond),block(edges,bond)
    v=[[int(i==launch and j==0) for j in range(2*w)] for i in range(10)]
    def sign(i,t):
        return ((-1)**t)*D[launch]*D[i] if bond else 1
    def visit(x,y,t):
        if t>=depth or (t>1 and rng.randrange(5)==0):
            m=norm(x,bond)
            n=norm(y,bond)
            assert (m-n)%3==0
            # Real part of the signed cross overlap, restricting to primary addresses.
            z=sum(sign(i,t)*sum(u*v for u,v in zip(r,s))
                  for i,(r,s) in enumerate(zip(x,y)) if (i<6)==bond)
            assert (z-m)%3==0 and z*z<=m*n
            return [(t,m,n,z)]
        gate=signs(rng,w)
        u,v=gate(move(A,x)),gate(move(B,y))
        assert norm(u,bond)==256*norm(x,bond)
        assert norm(v,bond)==256*norm(y,bond)
        for i,(r,s) in enumerate(zip(u,v)):
            if (i<6)==bond:
                assert all((b-sign(i,t+1)*a)%3==0 for a,b in zip(r,s))
        if rng.randrange(4)==0:
            return visit(u,v,t+1)
        k=rng.randrange(10)
        j=rng.randrange(w)
        def project(a,choice):
            return [[b if (((i==k) != (h//2==j)) == choice) else 0
                    for h,b in enumerate(row)] for i,row in enumerate(a)]
        return [leaf for c in (False,True) for leaf in visit(project(u,c),project(v,c),t+1)]
    leaves=visit(v,v,0)
    L=256**depth
    totals=[sum(row[i]*256**(depth-row[0]) for row in leaves) for i in (1,2,3)]
    assert totals[:2]==[L,L] and totals[2]%3==1
    # Optimal classical assignment of the terminal history to either device.
    err=sum(min(a,b)*256**(depth-t) for t,a,b,_ in leaves)
    assert err>=1 and err%3==1 and 2*L*err>=totals[2]**2
    return len(leaves)

A=block(EDGES)
def word(x,waits,flips):
    for j,k in enumerate(waits):
        for _ in range(k):
            x=move(A,x)
        if j<len(waits)-1:
            for i in flips:
                x[i][0]*=-1
    return x

def proj(x,e,yes):
    return [[a if (i==e)==yes else 0] for i,(a,) in enumerate(x)]

def pair(x,e,waits,flips):
    den=norm(x,True)*64**24
    f=word(x,waits,flips)
    back=[6-k for k in reversed(waits)]
    for q in (False,True):
        r=word(proj(f,e,q),back,flips)
        for p in (False,True):
            state=proj(r,e,p)
            yield q,p,F(norm(state,True),den),state

def check_stops():
    total=dict(star=0,triangle=0,path=0)
    pairs=0
    for marks in combinations(range(6),3):
        deg=[sum(v in EDGES[m] for m in marks) for v in range(4)]
        kind='star' if max(deg)==3 else 'triangle' if min(deg)==0 else 'path'
        for e in marks:
            x=[[int(i==e)] for i in range(10)]
            z=word(x,(3,3,3),marks)
            c=F(z[e][0],8**9)
            assert c==dict(star=-1,triangle=1,path=0)[kind]
            collapsed=proj(z,e,c!=0)
            assert collapsed==z
            assert word(collapsed,(3,3,3),marks)==[[8**18*a] for (a,) in x]
            total[kind]+=1
            if kind=='path':
                continue
            flips=[j for j in marks if j!=e]
            for last,active in ((1,'star'),(5,'triangle')):
                waits=(1,3,3,last)
                p=F(9,16) if active==kind else F(0)
                a=F(word(x,waits,flips)[e][0],8**sum(waits))
                assert a==(-F(3,4) if last==1 else F(3,4))*(kind==active)
                for q,r,prob,state in pair(x,e,waits,flips):
                    assert prob==(p if q else 1-p)*(p if q==r else 1-p)
                    if prob and not r:
                        restored=sum(pr for _,ok,pr,_ in pair(state,e,waits,flips) if ok)
                        assert restored==2*p*(1-p)==F(126,256)
                pairs+=1
    print('Path test and reversal at all 60 launches:',total)
    print(pairs,'stopping pairs. Both orientations, both tests, exact branch and repair weights.')

def costs():
    p=F(9,16)
    q=(1-p)**2
    a=1-q
    b=2*p*(1-p)
    assert (q,a,b)==(F(49,256),F(207,256),F(126,256))
    r=1/b
    active=(2+q)/a
    inactive=1+active
    assert r==1+(1-b)*r and active==1+q*inactive+b*r
    print('Expected ticks with restoration, star test first. Star',18+24*active,
          'triangle',18+24*inactive,'path',18)
    for N,M in ((5,10),(10,20)):
        timeout=q**N+(1-b)**M
        print('Deadline',18+24*(2*N+M),'ticks, timeout upper bound %.10f'%float(timeout))

if __name__=='__main__':
    rng=Random(351203)
    leaves=sum(pointer_tree(rng,w,l,6) for w in (1,2,3,5,8) for l in range(10))
    print('50 adaptive trees, seed 351203, all 10 launch addresses,',leaves,'leaves including zeros.')
    print('Pointer dimensions 1, 2, 3, 5, 8. Primary congruence, signed overlap and error floors checked.')
    check_stops()
    costs()
