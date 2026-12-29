"""Finite control checks for Pulse.md, Python 3.10+, standard library only."""
from fractions import Fraction as F
from itertools import product
from random import Random


def mat(n, fn):
    return [[F(fn(x, y)) for y in range(n)] for x in range(n)]


def identity(n):
    return mat(n, lambda x, y: x == y)


def mix(a, b, t):
    return mat(len(a), lambda x, y: (1-t)*a[x][y]+t*b[x][y])


def apply(mu, a):
    return [sum(x*y for x, y in zip(mu, col)) for col in zip(*a)]


def times(a, b):
    return [apply(row, b) for row in a]


def adj(a, mu):
    return mat(len(a), lambda x, y: mu[y]*a[y][x]/mu[x])


def markov(a, mu):
    assert min(mu)>0 and sum(mu)==1
    assert all(min(row)>=0 and sum(row)==1 for row in a)
    assert apply(mu, a)==mu


def paired(k, l, j, mu):
    n=len(k)
    markov(j, mu)
    assert times(j, j)==identity(n)
    assert min(min(row) for row in k+l)>=0
    markov(mat(n, lambda x, y: k[x][y]+l[x][y]), mu)
    assert adj(k, mu)==times(times(j, l), j)
    assert sum(apply(mu, k))==F(1, 2)


def run(mu, a, m):
    out=mu
    for _ in range(m):
        out=apply(out, a)
    return sum(out)


def path_check(mu, a, m):
    """Direct enumeration validates squared path identity, including zeros."""
    n=len(mu)
    b=adj(a, mu)
    p=list(map(sum, a))
    q=list(map(sum, b))
    assert all(r+s==1 for r,s in zip(p,q))
    f=mat(n, lambda x,y: a[x][y]/p[x] if p[x] else mu[y])
    g=mat(n, lambda y,x: b[y][x]/q[y] if q[y] else mu[x])
    lhs=left=right=F(0)
    for path in product(range(n), repeat=m+1):
        z=fw=mu[path[0]]
        bw=mu[path[-1]]
        for x,y in zip(path,path[1:]):
            z*=a[x][y]
            fw*=f[x][y]*p[x]
            bw*=g[y][x]*q[y]
        assert z==fw==bw
        z1=mu[path[0]]*p[path[0]]
        z2=mu[path[-1]]*q[path[-1]]
        for x,y in zip(path,path[1:]):
            z1*=f[x][y]
            z2*=g[y][x]
        assert z*z<=z1*z2*F(1,4)**(m-1)
        lhs+=z
        left+=z1
        right+=z2
    assert left==right==F(1,2)
    assert lhs==run(mu, a, m)<=F(1,2)**m
    return n**(m+1)


def random_paired(n, rng):
    """Symmetric stationary flux split into a directed part and its transpose."""
    masses=[rng.randrange(65,200) for _ in range(n//2)]
    masses=masses+masses[::-1]
    mu=[F(w,sum(masses)) for w in masses]
    j=identity(n)[::-1]
    s=mat(n,lambda x,y: 0)
    for x in range(n):
        for y in range(x):
            total=rng.randrange(11)
            s[x][y]=F(rng.randrange(total+1))
            s[y][x]=total-s[x][y]
    for x in range(n):
        s[x][x]=(masses[x]-sum(s[x][y]+s[y][x] for y in range(n)))*F(1,2)
    a=mat(n, lambda x,y: s[x][y]/masses[x])
    return mu,j,times(a,j),times(adj(a,mu),j)


def rotor():
    """Each block is 26 steps. Reverse copy reports the old site's signs."""
    def ideal(x, mask):
        return 1 if (x-mask)%4<2 else -1
    mu=[F(1,8)]*8
    j=mat(8,lambda x,y: y==(x+4)%8)
    k=mat(8,lambda x,y: 0)
    l=mat(8,lambda x,y: 0)
    for start,coin in product(range(8),(0,1)):
        direction=1 if start<4 else -1
        x=start%4
        obs=[]
        for t in range(26):
            dest=(x+direction)%4
            mask=(coin+t)%2
            obs.append((mask,ideal(dest if direction==1 else x,mask)))
            x=dest
        score=sum((1-2*r)*a*b for (r,a),(_,b) in zip(obs,obs[1:]))
        assert score==direction*25
        (k if score>0 else l)[start][x+4*(start//4)]+=F(1,2)
    return mu,j,k,l


def cap(u, m):
    return F(1,2)*max(F(1,2),1-u)**(m-1)


def partitions(n):
    if n==0:
        yield []
        return
    for blocks in partitions(n-1):
        yield blocks+[[n-1]]
        for h,block in enumerate(blocks):
            yield blocks[:h]+[block+[n-1]]+blocks[h+1:]


def orbit_check():
    mu=[F(1,4)]*4
    j=identity(4)[::-1]
    ok=bad=0
    for blocks in partitions(4):
        cell={x:b for b in blocks for x in b}
        r=mat(4, lambda x,y: F(y in cell[x],len(cell[x])))
        markov(r,mu)
        assert times(r,r)==adj(r,mu)==r
        covered=all(3-x in cell[x] for x in range(4))
        assert covered==(times(r,j)==r)
        ok+=covered
        bad+=not covered
        hits=[]
        for h in product((0,1), repeat=4):
            p=[F(1+h[x]-h[3-x],2) for x in range(4)]
            k=mat(4,lambda x,y: p[x] if x==y else 0)
            l=mat(4,lambda x,y: 1-p[x] if x==y else 0)
            paired(k,l,j,mu)
            pk=run(mu,times(k,r),5)
            observed=sum(sum(p[x] for x in b)**5/F(4*len(b)**4) for b in blocks)
            assert pk==observed
            hits.append(pk)
        assert (max(hits)==F(1,32))==covered
        assert min(hits)==F(1,32)
    return ok,bad


def ring_vote(n):
    w={(1,0):9,(-1,0):1}
    for step in range(1,n):
        out={}
        for (e,s),v in w.items():
            for b,d in product((-1,1),repeat=2):
                index=b,s+e*b*d
                out[index]=out.get(index,0)+v*(9 if b==1 else 1)*(9 if d==1 else 1)
        w=out
    assert sum(w.values())==10**(2*n-1)
    return F(sum(v for (e,s),v in w.items() if s>0),sum(w.values()))


def main():
    assert __debug__
    rates=[F(x,1000) for x in (0,100,250,437,438,500,625,750,900,1000)]
    rng=Random(37804)
    count=chains=0
    for n in (2,4,6,8):
        for rep in range(12):
            mu,j,k,l=random_paired(n,rng)
            paired(k,l,j,mu)
            if rep==0 and n<=4:
                chains+=path_check(mu,times(k,j),4)
            for u in rates:
                c=mix(identity(n),j,u)
                v=mu
                a=times(k,c)
                for m in range(1,8):
                    v=apply(v,a)
                    assert sum(v)<=cap(u,m)
                    count+=1
    print("Seed 37804. Exact random-kernel comparisons:",count)
    mu,j,k,l=rotor()
    paired(k,l,j,mu)
    chains+=path_check(mu,times(k,j),3)
    print("Paths checked individually, including zero rows:",chains)
    fair=mat(8,lambda x,y:F(x==y,2))
    paired(fair,fair,j,mu)
    for u in rates:
        c=mix(identity(8),j,u)
        a=run(mu,times(k,c),5)
        b=run(mu,times(fair,c),5)
        assert a==F(1,2)*(1-u)**4 and b==F(1,32)
        assert max(a,b)==cap(u,5)
        if u in (0,F(437,1000),F(438,1000),F(1,2),1):
            print("Pulse",u,"rotor",a,"fair",b,"worst",max(a,b))
    assert cap(F(437,1000),5)>F(1,20)>cap(F(438,1000),5)
    ok,bad=orbit_check()
    print("Four-state partitions passing universal orbit test:",ok)
    print("Four-state partitions with explicit defeating vote kernel:",bad)
    v=ring_vote(26)
    print("Ring one-block success:",v)
    print("Five-block miss (decimal display): %.12f"%float(1-v**5))
    assert v**5>F(19,20)
    print("All comparisons used rational arithmetic. No physical data.")


if __name__=="__main__":
    main()
