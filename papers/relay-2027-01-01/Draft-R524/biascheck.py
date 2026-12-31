"""Cross-check the rate formulas against direct first-event linear systems."""
from math import exp, isclose, log
from itertools import product
from random import Random


def direct(u, A, a, C, edge):
    # nu = 1. Solve tridiagonal first-event equations independently.
    B = len(u)
    forward = [x**a for x in u]
    reverse = [0.] + [exp(-A[i])*forward[i if edge else i+1] for i in range(B-1)]
    diagonal = [forward[i]*(1+C*u[i])+reverse[i] for i in range(B)]
    probability = [0.]*(B-1)+[forward[-1]]
    elapsed = [1.]*B
    for i in range(1,B):
        r = reverse[i]/diagonal[i-1]
        diagonal[i] -= r*forward[i-1]
        probability[i] += r*probability[i-1]
        elapsed[i] += r*elapsed[i-1]
    P = T = 0.
    for i in reversed(range(B)):
        P = (probability[i]+forward[i]*P)/diagonal[i]
        T = (elapsed[i]+forward[i]*T)/diagonal[i]
    return P,T


def seed(y0, A, a, C):
    y = y0
    z = 1.
    dy = dz = 0.
    u = []
    for r in [0.] + [exp(-v) for v in A]:
        x = C if y<=a*C**(-a-1) else (a/y)**(1/(a+1))
        u.append(x/C)
        dy = r*dy + x**(-a) + x*y
        dz = r*dz + x*z
        y += dy
        z += dz
    return 1/z, C**a*(y/z-y0), u, y


def optimum(p,A,a,C):
    lo = -C**(-a-1)
    hi = 1.
    while seed(hi,A,a,C)[0]<p:
        hi *= 2
    for _ in range(95):
        mid = (hi+lo)/2
        P,T,u,y = seed(mid,A,a,C)
        if P<p:
            lo=mid
        else:
            hi=mid
    return seed(hi,A,a,C)


def fixed_ratios(u,A,a,C):
    h, f, cost = 0.,1.,0.
    for i in reversed(range(len(u))):
        h = f*u[i]**(-a) + (0. if i==len(A) else exp(-A[i])*h)
        f += C*u[i]**(a+1)*h
        cost += h
    return f, cost


def close(x,y):
    assert isclose(x,y,rel_tol=1e-7,abs_tol=1e-9),(x,y)


def check():
    cases = 0
    arbitrary = 0
    random = Random(524)
    for B,a,C,p in product([1,2,5,12],[.25,1,3],[.2,1,2],[.6,.95,.99]):
        A = [random.random() for _ in range(B-1)]
        p = max(p, direct([1.]*B,A,a,C,False)[0]+.0001)
        P,T,u,y=optimum(p,A,a,C)
        pp,tt=direct(u,A,a,C,False)
        close(P,pp)
        close(T,tt)
        close(P,p)
        assert y>0.
        cases+=1
        for _ in range(8):
            v = [random.uniform(.1,1) for _ in range(B)]
            F,V = fixed_ratios(v,A,a,C)
            p2,t2 = direct(v,A,a,C,True)
            close(1/F,p2)
            close(V/F,t2)
            F1,V1 = fixed_ratios(u,A,a,C)
            w = [(s*t)**.5 for s,t in zip(u,v)]
            Fm,Vm = fixed_ratios(w,A,a,C)
            assert Fm <= (F+F1)/2*(1+1e-10)
            assert Vm <= (V+V1)/2*(1+1e-10)
            pp,tt = direct(v,A,a,C,False)
            assert tt+1e-7 >= T+C**a*y*(pp-P)
            arbitrary+=1
    print(cases,"site optima verified against tridiagonal systems")
    print(arbitrary,"arbitrary policies checked against the site bound, edge recursion and convexity")
    print("B=8 a=C=nu=1 p=.95 r_i=1")
    P,T,u,y=optimum(.95,[0.]*7,1.,1.)
    print("site mean %.6f, log edge ratio summed %.6f" % (T,log(u[0]/u[-1])))
    print("same settings preserving unit ratios give success %.6f, mean %.6f"
          % direct(u,[0.]*7,1.,1.,True))


if __name__ == "__main__":
    check()
