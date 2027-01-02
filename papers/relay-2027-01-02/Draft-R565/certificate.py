"""Exact certificate for the sign of every nonconstant bulk coefficient.
Python 3 standard library. No floating-point or symbolic-algebra dependencies.
All entries are coefficients at ONE monomial, not sums over an orbit.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb, factorial
from hashlib import sha256

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
O = (0,0,0,0,0)
X = tuple(sorted(set(permutations((-1,1,0,0,0)))))
Y = tuple(sorted(set(permutations((-1,-1,1,1,0)))))
assert (len(X),len(Y)) == (20,30)

def rep(x):
    y = tuple(sorted(x))
    return min(y,tuple(-a for a in reversed(y)))

@lru_cache(None)
def shifts(k,kind):
    # Coefficients at k after multiplication use the coefficients at k-step.
    return tuple(Counter(rep(tuple(a-b for a,b in zip(k,step)))
                         for step in (X if kind==1 else Y)).items())

@lru_cache(None)
def ball(n):
    # Every balanced integer vector of positive mass <= n is a sum of <= n
    # roots, by repeatedly pairing a positive and a negative coordinate.
    if n==0:return (O,)
    prev=ball(n-1)
    fringe={j for k in prev if sum(abs(x) for x in k)==2*(n-1)
            for j,_ in shifts(k,1) if sum(abs(x) for x in j)==2*n}
    return prev+tuple(sorted(fringe))

def read(poly,k,kind):
    return sum(weight*poly.get(j,0) for j,weight in shifts(k,kind))

def prod(poly,n,o=0,x=0,y=0):
    # Laurent multiplication by o+xX+yY, known output radius at most n.
    return {k:o*poly.get(k,0)+(x*read(poly,k,1) if x else 0)
                             +(y*read(poly,k,2) if y else 0) for k in ball(n)}

def minus(a,b):
    return {k:v-b.get(k,0) for k,v in a.items()}

def nonnegative(a):
    assert min(a.values())>=0, min((v,k) for k,v in a.items())

def fingerprint(rows):
    h=sha256()
    for j,row in enumerate(rows):
        for k,x in sorted(row.items()):
            if x:h.update((str((j,k,x))+'\n').encode('ascii'))
    return h.hexdigest()

def endpoint():
    # The recurrence uses 2A=24+2X and 4*(2B)=38X+8Y.
    rows=[{O:2},prod({O:1},1,24,2)]
    for n in range(2,39):
        rows.append(minus(prod(rows[-1],n,24,2),prod(rows[-2],n,0,38,8)))
    bad={k for row in rows[:13] for k,v in row.items() if v<0}
    assert bad=={(-1,-1,0,1,1),(-2,-1,1,1,1),(-2,-2,1,1,2)}
    for row in rows[13:]:nonnegative(row)
    H=[{O:1},rows[1]]
    for n in range(2,13):
        H.append(minus(prod(H[-1],n,24,2),prod(H[-2],n,0,38,8)))
        nonnegative(H[-1])
    print("T[13..38], H[0..12] nonnegative. Orbits at radius 38:",len(ball(38)))
    print("Nonzero endpoint coefficient digest:",fingerprint(rows))
    print("Only negative orbits at degrees 1 through 12:",sorted(bad))
    for j in range(26,39):
        k=13
        lower=rows[j-2*k]
        for h in range(k):
            lower=prod(lower,j-2*k+2*(h+1),0,38,8)
        nonnegative(minus(rows[j],lower))
    print("13 stride comparisons passed, including T[26] >= 2*(8B)^13")
    return sorted(bad)

# Dense univariate polynomials in c, ascending order.
def add(p,q):
    out=[0]*max(len(p),len(q))
    for a in (p,q):
        for j,x in enumerate(a):out[j]+=x
    return out

def times(k,p):return [k*x for x in p]
def mul(p,q):
    v=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):v[i+j]+=x*y
    return v

def power(p,n):
    r=[1]
    for i in range(n):r=mul(r,p)
    return r

def flip(p):return [(-1)**j*x for j,x in enumerate(p)]
def one_minus(p):
    r=[0]
    for x in reversed(p):
        r=add(mul(r,[1,-1]),[x])
    return r[:-1]

P=[1361,-440,64]
R=[33277,-16280,2384]
def paired(bad):
    # Check 0<P/R<1/16 and 0<100R/P^2<2 on c in [-1,1].
    for name,poly in (("P",P),("R-16P",add(R,times(-16,P))),
                      ("2P^2-100R",add(times(2,mul(P,P)),times(-100,R)))):
        coeff=one_minus(poly)
        print(name,"in 1-c:",coeff)
        assert min(coeff)>0
    # Formula for 12! R^12 [monomial] sum_{n=1..12} T_n(r) (P/R)^n/n.
    # The coefficient of z^n in -log(1-Az+rBz^2) equals
    # sum_i binom(n-i,i) A^(n-2i) (-rB)^i / (n-i).
    coeff={k:[0] for k in bad}
    for i in range(7):
        poly={O:1}
        for h in range(i):poly=prod(poly,2*(h+1),0,19,4) # 4B
        for n in range(2*i,13):
            if n>2*i:poly=prod(poly,n,12,1)
            if n==0:continue
            f=factorial(12)//(n-i)*comb(n-i,i)*(-25)**i
            wt=times(f,mul(power(P,n-2*i),power(R,12-n+i)))
            for k in bad:coeff[k]=add(coeff[k],times(poly.get(k,0),wt))
    for k,H in sorted(coeff.items()):
        q=mul(H,power(flip(R),12))
        both=add(q,flip(q))
        assert not any(both[1::2])
        # c^2=1-w. Nonnegative polynomial on the whole interval.
        W=one_minus(both[::2])
        print(k,"degree",len(W)-1,"minimum coefficient in 1-c^2",min(W))
        assert min(W)>0 and len(W)==25
        print("  SHA256 of ascending comma-separated integers",sha256(",".join(map(str,W)).encode("ascii")).hexdigest())
    print("PASS exact endpoint, initial degrees and paired numerators")

if __name__=="__main__":
    paired(endpoint())
