"""R552 synthetic examples. Exact arithmetic, Python 3.11. No experiments."""
from fractions import Fraction as F
from itertools import product


def witnesses():
    a,b = F(1),F(0)
    scores = []
    for _ in range(3):
        a,b = (4*a-3*b)/5,(3*a+4*b)/5
        scores.append(a)
    x,y,z = scores
    assert (x,y,z)==(F(4,5),F(7,25),-F(44,125)) and 0<y<x*x
    print("Repeated real scores:",*scores)


def entry(u,v,W):
    # Two travellers in C2 x C2. Two singles or one swapped cycle.
    s,a,b = u
    t,c,d = v
    return W[a^c]*W[b^d] if s==t else W[a^b^c^d]


def matrix(e):
    W = [F(3),F(-1),1+2*e,1-2*e]
    assert W[2].denominator>1
    journeys = list(product(range(2),range(4),range(4)))
    A = [[entry(u,v,W) for v in journeys] for u in journeys]
    signs = [(-1)**(s+a.bit_count()+b.bit_count()) for s,a,b in journeys]
    return A,signs


def evaluate(A,c):
    return sum(a*x*y for row,x in zip(A,c) for a,y in zip(row,c))


def parity_check(A,signs,n):
    # Compute both actual unsigned scores by multiplying along each new bit.
    m = 1<<n
    def raw(bit):
        inputs = [[int(s*(-1)**u.bit_count()==bit) for u in range(m)] for s in signs]
        transformed = [row[:] for row in inputs]
        for j in range(n):
            for row in transformed:
                for k in range(m):
                    if k & (1<<j): continue
                    l = k+(1<<j)
                    row[k],row[l] = 3*row[k]-row[l],3*row[l]-row[k]
        return sum(a*sum(x*y for x,y in zip(tx,uy)) for row,tx in zip(A,transformed)
                   for a,uy in zip(row,inputs))
    return raw(1),raw(-1)


def lower(k,e):
    return 1-e*2**k


def false_tables():
    print("K   epsilon   last certified k   first negative parity sum at n   total slots")
    for k in [2,3,4,5,8,12,20,50,100]:
        e = F(1,2**k)
        assert e*2**k==1
        A,s = matrix(e)
        r = 1-e
        x = evaluate(A,[1]*len(s))/256
        y = evaluate(A,s)/256
        assert x==4 and y==2*r*(r-1)
        n=0
        while 2**n * (-y)<=x: n+=1
        assert 2**(n-1)<=2/(e*(1-e))<2**n
        last = next(j for j in range(1,n+3) if lower(j,e)<0)-1
        assert last==k and n+2==k+4
        # The 16-entry sublist has the same ratio.
        keep=[i for i,(_,a,b) in enumerate(product(range(2),range(4),range(4)))
              if (a%2)==(b//2)]
        sub=[[A[i][j] for j in keep] for i in keep]
        assert len(keep)==16 and evaluate(sub,[s[i] for i in keep])==64*y
        assert evaluate(sub,[1]*16)==64*x
        if k<=5:
            for level in (n-1,n):
                plus,minus = parity_check(A,s,level)
                assert 2*(plus+minus)==256*(x*4**level+y*8**level)
                assert (min(plus,minus)<0)==(level==n)
        print(k,e,last,n,n+2)
    print("Verified 8 full parity-list pairs by direct multiplication.")


def sharpness():
    trials=0
    for eta in (F(1,4),F(1,2),F(3,4),F(1)):
        for n in (1,2,3):
            N=2**n
            h=((1-eta)/(1+eta))**n
            c=(1+h)/(1-h)
            assert (1-c)/(1+c)==-h
            R=[[(-eta)**((i^j).bit_count()) for j in range(N)] for i in range(N)]
            denom=eta.denominator**n
            B=[[int(t*denom) for t in row] for row in R]
            masks=range(1<<N)
            def sums(z):
                val=[0]
                for v in z: val += [s+v for s in val]
                return val
            rows=[sums(row) for row in B]
            table=[sums([row[i] for row in rows]) for i in masks]
            for i in masks:
                for j in masks:
                    assert c.denominator*(table[i][i]+table[j][j])+2*c.numerator*table[i][j]>=0
                    trials+=1
            i=sum(1<<k for k in range(N) if k.bit_count()%2==0)
            j=(1<<N)-1-i
            assert table[i][i]+table[j][j]+2*c*table[i][j]==0
    print("Sharp tensor examples, exact mask pairs:",trials)



def delay_checks():
    # Independent cycle traversal with random permutations and counts.
    from random import Random
    rng = Random(552)
    total=0
    for k in range(1,9):
        # For all words of feasible cycle counts check the pointwise bound.
        for e in (F(1,4),F(1,2**(k+1)),F(1,23)):
            for a in range(k+1):
                for b in range(k+1-a):
                    assert abs((1+2*e)**a*(1-2*e)**b-1)<=e*(3**a+3**b)/2
        for _ in range(8):
            e=F(1,2**max(k,2))
            d=e.denominator
            tables=[[3*d,-d,d+2,d-2],[3,-1,1,1],[3,1,3,1],[3,1,1,3],
                    [2,0,2,0],[2,0,0,2]]
            trials=[(rng.sample(range(k),k),[rng.randrange(4) for i in range(k)],rng.randrange(4))
                    for j in range(13)]
            scores=[0]*6
            for si,a,ci in trials:
                for sj,b,cj in trials:
                    tau={si[t]:sj[t] for t in range(k)}
                    word={si[t]:a[t]^b[t] for t in range(k)}
                    arr=[ci*cj]*6
                    remaining=set(range(k))
                    cycles=0
                    while remaining:
                        v=min(remaining)
                        z=0
                        cycles+=1
                        while v in remaining:
                            z ^= word[v]
                            remaining.remove(v)
                            v=tau[v]
                        for j,tbl in enumerate(tables): arr[j]*=tbl[z]
                    arr[0]*=d**(k-cycles)
                    scores=[x+y for x,y in zip(scores,arr)]
            pt,p0,lu,lv,pu,pv=scores
            assert lu<=2**k*pu<=2**k*p0 and lv<=2**k*pv<=2**k*p0
            assert abs(F(pt,d**k)-p0)<=e*(lu+lv)/2
            assert F(pt,d**k)>=(1-e*2**k)*p0
            total+=1
    print("Delay bound, direct cycle checks:",total)

if __name__ == "__main__":
    witnesses()
    false_tables()
    sharpness()
    delay_checks()
