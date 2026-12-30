"""R418 fixed bias. Standard library only. Exact certificates and a numerical cross-check."""
from fractions import Fraction as Q
from math import cos, factorial, sin

A = (0, 1, 4, 10, 12, 17)
B = (0, 1, 8, 11, 13, 17)
cases = {"A":A, "B":B, "17-B":tuple(17-x for x in B[::-1]),
         "17-A":tuple(17-x for x in A[::-1])}
wide = [(338,353), (394,409), (442,457), (511,526)]
short = [(150,261), (461,504), (686,701), (884,972)]


def moment_numerators(E, g, degree):
    # X starts as J=6P. One step is [6H,X], preserving integer entries.
    X = [[1]*6 for i in range(6)]
    out = []
    for step in range(degree+1):
        out.append(sum(v*v for row in X for v in row))
        r, c = list(map(sum,X)), list(map(sum,zip(*X)))
        X = [[6*(E[i]-E[j])*X[i][j]+g*(c[j]-r[i]) for j in range(6)]
             for i in range(6)]
    assert out[:2] == [36, 36*36*682//9]
    return out


def solve(rows):
    # Rational augmented matrix, Gauss-Jordan. Each pivot is checked.
    mat = [list(map(Q,row)) for row in rows]
    for j,row in enumerate(mat):
        assert row[j] != 0
        row = [x/row[j] for x in row]
        mat[j] = row
        for i,other in enumerate(mat):
            if i != j:
                mat[i] = [x-other[j]*y for x,y in zip(other,row)]
    ans = [row[-1] for row in mat]
    assert all(sum(x*y for x,y in zip(row,ans)) == row[-1] for row in rows)
    return ans


def dephased(E):
    s = moment_numerators(E,7,30)
    # q vanishes at each positive squared gap in units of (6H)^2.
    q = solve([s[j+1:j+16]+[-s[j]] for j in range(1,16)])
    F = (s[0]+sum(c*v for c,v in zip(q,s[1:])))/36
    D = 36*q[0]*F-sum(c*v for c,v in zip(q,s))
    assert 0 < F < 1 and 0 < D < Q(16,1000)
    assert (1-F)*D < Q(1,100)
    return F,D


def roots(E,g):
    # 1 + (g/6) sum_i 1/(E_i-x) increases from negative to positive.
    roots = []
    for lo,hi in zip(E,E[1:]+(E[-1]+g,)):
        l,h = Q(lo),Q(hi)
        for _ in range(46):
            m = (l+h)/2
            s = 6+g*sum(1/(e-m) for e in E)
            if not s:
                l=h=m
                break
            if s<0:
                l=m
            else:
                h=m
        roots.append((l,h))
    if g==7:
        assert all(b[0]-a[1] > Q(11,10) for a,b in zip(roots,roots[1:]))
    # Only this secondary check uses floating trigonometry and approximate roots.
    vals = []
    for lo,hi in roots:
        v = float((lo+hi)/2)
        w = 6/(g*g*sum(1/(e-v)**2 for e in E))
        vals.append((v,w))
    assert abs(sum(w for _,w in vals)-1)<1e-11
    return vals


def compare(E,g,func):
    spec = roots(E,g)
    return sum(a*b*func(x-y) for x,a in spec for y,b in spec)


def grid(E):
    m = 120
    s = moment_numerators(E,9,m)
    fac = factorial(2*m)
    coef = [(-1)**k*v*(fac//factorial(2*k)) for k,v in enumerate(s)]
    # cos Taylor polynomial through order 241; all odd terms vanish.
    remainder = Q(26*12,5)**(2*m+2)/factorial(2*m+2)
    assert remainder < Q(1,10**30)
    err = remainder + Q(682,9)/(8*200**2)
    vals = []
    for i in range(462,481):
        # t=i/200. The integer factors 6 in the moments give i/1200.
        a,b = i*i,1200**2
        v, scale = coef[-1],1
        for c in reversed(coef[:-1]):
            scale *= b
            v = v*a+c*scale
        vals.append(Q(v,36*fac*scale))
    mid = compare(E,9,lambda gap:cos(gap*2.355))
    assert abs(float(vals[9])-mid) < 1e-10
    return min(vals)-err,max(vals)+err


def tail(n,k,p,upper):
    # Exact probability of count >= k when upper, otherwise count < k.
    a,b = p,1000-p
    term = b**n
    total = term
    for j in range(1,k):
        term, rem = divmod(term*(n+1-j)*a,j*b)
        assert rem == 0
        total += term
    v = Q(total,1000**n)
    return 1-v if upper else v


def decisions(n,cuts,bands):
    risks = []
    for j,(lo,hi) in enumerate(bands):
        risk = Q()
        if j:
            risk += tail(n,cuts[j-1],lo,False)
        if j+1 < len(bands):
            risk += tail(n,cuts[j],hi,True)
        risks.append(risk)
    assert max(risks)<Q({220:87,6000:74}[n],10000)
    print("n",n,"cut counts",*cuts,"| upper error by case",
          *[f"{float(v):.7f}" for v in risks])


def main():
    # exp(0.03) <= 1/(1-0.03) bounds both perturbation factors.
    c = Q(100,97)
    broad_limit = Q(1,5)*Q(1,200)*c + max(Q(1,5)*c/40, Q(16,1000)*c/4) + Q(1,2000)
    assert broad_limit<Q(7,1000)
    print("Case order",*cases)
    print("g=7 | long mean, inverse-square sum, uniform [0,40], exponential rate 1/2")
    for name,(lo,hi) in zip(cases,wide):
        E=cases[name]
        F,D=dephased(E)
        assert Q(lo+7,1000) < F < Q(hi-7,1000)
        flat = compare(E,7,lambda x:float(x==0))
        assert abs(flat-float(F))<1e-10
        uniform = compare(E,7,lambda x:sin(40*x)/(40*x) if x else 1)
        exponential = compare(E,7,lambda x:1/(1+4*x*x))
        assert max(abs(flat-uniform),abs(flat-exponential))<.005
        print(name,*[f"{float(v):.8f}" for v in (F,D,uniform,exponential)])
    print("g=9 | enclosed min and max on [2.31,2.40] (outward display to .001)")
    for name,(lo,hi) in zip(cases,short):
        x,y=grid(cases[name])
        assert Q(lo,1000) < x < y < Q(hi,1000)
        print(name, f"{lo/1000:.3f}", f"{hi/1000:.3f}")
    decisions(220,(79,132,177),[(lo-10,hi+10) for lo,hi in short])
    decisions(6000,(2250,2550,2910),wide)


if __name__=="__main__":
    main()
