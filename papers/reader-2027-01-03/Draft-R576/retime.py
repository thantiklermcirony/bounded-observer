"""Static clock inversion from exact survival probabilities. Standard library only."""
from fractions import Fraction as F
from math import isqrt
from random import Random
from switching import chain, dot, eye, lin, mul, mv, tr, solve, make_arms

def table(a,K):
    b=[F(1)]*len(a)
    out=[]
    for _ in range(2*len(a)):
        out.append(dot(a,b))
        b=mv(K,b)
    return out

def response(s):
    n=len(s)//2
    H=[s[k:k+n] for k in range(n)]
    coeff=tr(solve(H,[[-v] for v in s[n:]]))[0]+[F(1)]
    # Sum over j<k of s_j z^(k-1-j), then combine using the recurrence.
    num=[sum(coeff[k]*s[k-1-i] for k in range(i+1,n+1)) for i in range(n)]
    def evaluate(x):
        z=1+x
        def val(p):
            v,d=F(0),F(0)
            for c in reversed(p):
                v,d=v*z+c,d*z+v
            return v,d
        p,dp=val(num)
        q,dq=val(coeff)
        return 1-x*p/q, p/q+x*(dp*q-p*dq)/q**2, q
    return evaluate

def root(v):
    assert v>0
    x=F(isqrt(v.numerator),isqrt(v.denominator))
    assert x*x==v
    return x

def restore(tables,gamma):
    n=len(tables)
    base,*modified=map(response,tables)
    total=base(F(0))[1]
    mass=[f(F(0))[1]-total for f in modified]
    mass.append(total-sum(mass))
    assert min(mass)>0
    cols=[]
    for k in range(1,n+1):
        s=F(k,n)
        v,d,q=base(s)
        h=[]
        for m,f in zip(mass,modified):
            u,_,r=f(s)
            h.append(root(2*(v-u)*r/(q*s*m)))
        remaining=d-dot(mass[:-1],[x*x for x in h])
        h.append(root(remaining/mass[-1]))
        cols.append(h)
    columns=[[1-y for y in c] for c in cols]
    rhs=[[F(i,n)*y for y in c] for i,c in enumerate(cols,1)]
    Q=tr(solve(columns,rhs))
    b=[sum(t)*m for t,m in zip(Q,mass)]
    K=lin(1,eye(n),-1,[[x/g for x in r] for r,g in zip(Q,gamma)])
    return b,K

def run(name,a,K,seed=576):
    n=len(K)
    rng=Random(seed)
    width=1<<max(3,(n*n*(n-1)).bit_length())
    gamma=[F(1+2*rng.randrange(width),2*width) for i in range(n-1)]+[F(1)]
    masks=[gamma]+[[v/(1+(i==j)) for j,v in enumerate(gamma)] for i in range(n-1)]
    tables=[table(a,X) for X in make_arms(K,masks)[1:]]
    assert restore(tables,gamma)==(a,K)
    print(name,"static configurations",n,"ticks",2*n,"exact",flush=True)

def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    for name,W in [
        ("R574 holding", [[0,1],[1,2]]),
        ("R574 equal leaves",[[0,1,1],[1,0,0],[1,0,0]]),
        ("R574 cross links",[[0,1,1,2],[1,3,1,1],[1,1,4,2],[2,1,2,1]]),
        ("R574 two branches",[[2,3,1,4,0],[3,1,2,0,0],[1,2,5,0,0],[4,0,0,2,3],[0,0,0,3,4]])]:
        run(name,*chain(W))
    e=[F(1,4)]*2
    K=[[F(1,2),F(1,4)],[F(1,4),F(1,2)]]
    try:
        response(table(e,K))
    except ValueError:
        print("Unretimed equal return rates correctly fail the rank test")
    else:
        raise AssertionError("Missing rank defect")
    run("Broken symmetry",e,K)
    for n in range(2,10):
        W=[[0]*(n+1) for _ in range(n+1)]
        for i in range(n):
            W[i][i+1]=W[i+1][i]=1
        W[n][n]=3
        run("Endpoint path",*chain(W),seed=n)
    # Opposite directed cycles have identical static laws, even under local retiming.
    forward=chain([[0,1,0],[0,0,1],[1,0,0]])
    reverse=chain([[0,0,1],[1,0,0],[0,1,0]])
    for i in range(1,9):
        for j in range(1,9):
            masks=[[F(i,8),F(j,8)]]
            assert table(forward[0],make_arms(forward[1],masks)[1])==table(reverse[0],make_arms(reverse[1],masks)[1])
    def switched(a,K):
        _,X,Y=make_arms(K,[[F(1,2),F(1)],[F(1),F(1,2)]])
        return dot(a,mv(X,mv(Y,[1,1])))
    assert switched(*forward)==F(3,4) and switched(*reverse)==0
    print("Opposite cycles agree under 64 static patterns. Switched third-tick survival 3/4 and 0.")
    # The unretimed interior clique is symmetric and its hidden spectrum is degenerate.
    run("Uniform 16",*chain([[1]*17 for _ in range(17)]))

if __name__=="__main__":
    main()
