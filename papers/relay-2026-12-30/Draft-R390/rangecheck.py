"""R390. Exact Pauli checks and a direct simulation of the endpoint readings."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
import numpy as np


# D = -i[H,.], Pauli labels 0=I, 1=X, 2=Y, 3=Z.
def bracket(a, b):
    d = 0
    for x, y in zip(a, b):
        if x and y and x != y:
            d += 1 if (x-y) % 3 == 2 else -1
    return 0 if d % 2 == 0 else (2 if d % 4 == 1 else -2)


def step(h, a):
    r = defaultdict(int)
    for p,v in a.items():
        for q,w in h.items():
            c = bracket(q,p)
            if c:
                r[tuple(x^y for x,y in zip(q,p))] += v*w*c
    return {k:v for k,v in r.items() if v}


def word(n,*xs):
    a = [0]*n
    for j,c in xs:
        a[j] = c
    return tuple(a)


def pair(n,a,b,g):
    return {word(n,(a,j),(b,j)):g for j in range(1,4)}


def heis(n,edges):
    return {p:v for a,b,g in edges for p,v in pair(n,a,b,g).items()}


def covariance(x):
    return sum(v*v for v in x.values())


def deriv(h,n,a,m):
    x = {word(n,(a,1)):1}
    for _ in range(m):
        x = step(h,x)
    return covariance(x)


def test(h,n,a,b,limit):
    h2 = {q:v for p,v in h.items() for q in [p+(0,)*n,(0,)*n+p]}
    # Double the swap to keep everything integral.
    f = {word(2*n,(a,j),(a+n,j)):1 for j in range(4)}
    p = [{word(n,(a,j)):1} for j in range(1,4)]
    for m in range(1,limit+1):
        f = step(h2,f)
        p = [step(h,v) for v in p]
        diff = defaultdict(int)
        for w,c in f.items():
            z = list(w)
            z[b],z[n+b] = z[n+b],z[b]
            diff[w] += c
            diff[tuple(z)] -= c
        mass = Q(covariance(diff),16)
        expected = Q(sum(c*c*(1+int(sum(x!=0 for x in w)==2))
                         for t in p for w,c in t.items() if w[b]),4)
        assert mass == expected
        if mass:
            return m,mass
    return None,0


def exact():
    # In a directed Pauli word the leading influence can be delayed.
    z = {(3,3,0):1,(0,3,3):1}
    assert test(z,3,0,2,12) == (None,0)
    z[(0,1,0)] = 1
    m,c = test(z,3,0,2,4)
    assert (m,c) == (3,32)
    print("Two ZZ links with transverse field, order and mass",m,c)
    # Distinct minimum paths through a square give independent weights.
    sq = heis(4,[(0,1,1),(1,2,2),(0,3,-2),(3,2,1)])
    assert test(sq,4,0,2,2) == (2,384)
    # Include genuine many-body terms, fields and conflicting paths.
    checks = 0
    for bits in product((0,1),repeat=6):
        terms = [(3,2,3,0),(0,3,1,1),(2,1,0,0),(0,2,0,2),
                 (3,0,2,0),(0,0,3,1)]
        h = {q:i-2 if i!=2 else 2 for i,q in enumerate(terms) if bits[i]}
        for a,b in combinations(range(4),2):
            assert test(h,4,a,b,4)==test(h,4,b,a,4)
            checks += 1
    print("Endpoint symmetries and mass formula checked",checks)
    # An unbranched chain. Recover each positive magnitude in order.
    chain = [(j,j+1,g) for j,g in enumerate((2,3,1,5,4))]
    h = heis(6,chain)
    known = []
    prev = 1
    for m,(i,j,g) in enumerate(chain,1):
        mu = deriv(h,6,0,m)
        base = deriv(heis(6,known),6,0,m)
        gsq = Q(mu-base,8**m*prev)
        assert gsq==g*g
        prev *= gsq
        known.append((i,j,g))
    print("Chain recovered squares", [g*g for i,j,g in known])
    # Coefficient of x^3 y^3 by exact finite differences.
    def third(fun):
        return (fun(3)-3*fun(2)+3*fun(1)-fun(0))
    # With total degree 6 every other term has one power less than 3.
    def moment(x,y):
        return deriv(heis(3,[(0,1,x),(1,2,y)]),3,0,3)
    assert Q(third(lambda x: third(lambda y: moment(x,y))),36)==-512
    # Four leaves, two trivalent hidden vertices and a signed bridge.
    links = [(0,4,1),(1,4,-2),(2,5,3),(3,5,-4),(4,5,-5)]
    h = heis(6,links)
    path = {}
    for a,b in combinations(range(4),2):
        d,k = test(h,6,a,b,3)
        assert d==2+(a//2!=b//2)
        path[a,b]=Q(4*k,3*8**d)
    assert path[0,1]==4 and path[2,3]==144
    # The two cross-path products cancel all leaf factors.
    assert path[0,2]*path[1,3]/(path[0,1]*path[2,3])==5**4
    assert [deriv(h,6,a,1)//8 for a in range(4)]==[1,4,9,16]
    target = tuple(deriv(h,6,a,3) for a in range(4))
    aliases=[]
    for signs in product((-1,1),repeat=5):
        k = heis(6,[(a,b,abs(g)*s) for (a,b,g),s in zip(links,signs)])
        if tuple(deriv(k,6,a,3) for a in range(4)) == target:
            aliases.append(signs)
    assert aliases==[(-1,1,-1,1,1),(1,-1,1,-1,-1)]
    print("Four-leaf products",list(path.values()))
    print("Signed alternatives of 32 matching leaf moments",aliases)

def direct():
    # Literal projectors on two three-site registers, no reverse evolution.
    eye = np.eye(64)
    def swap(k):
        return eye.reshape([2]*12).swapaxes(k,k+3).reshape(64,64)
    a,b = swap(0),swap(2)
    h = heis(3,[(0,1,1),(1,2,2)])
    assert test(h,3,0,2,2)==(2,192)
    s = [np.eye(2),np.array([[0,1],[1,0]]),
         np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    mat = sum(g*np.kron(np.kron(s[i],s[j]),s[k]) for (i,j,k),g in h.items())
    e,v = np.linalg.eigh(mat)
    def u(t):
        q=(v*np.exp(-1j*e*t))@v.conj().T
        return np.kron(q,q)
    def corr(outer,mid,t,w):
        value = 0
        l,r = u(t),u(w)
        for x,p,y in product((-1,1), ([-1,1] if mid is not None else [0]), (-1,1)):
            state = l@((eye+x*outer)/2)
            if p:
                state = (eye+p*mid)@state/2
            state = ((eye+y*outer)/2)@r@state
            value += x*y*np.vdot(state,state).real/64
        return value
    for t in (.02,.01,.005):
        w = 1.5*t
        estimates = []
        for i,j in ((a,b),(b,a)):
            delta = corr(i,None,t,w)-corr(i,j,t,w)
            fs = (1-corr(i,None,t,0))/2
            ft = (1-corr(i,None,w,0))/2
            estimates.append(delta/(fs*ft))
        print("Unequal waits %.3f, %.4f   local coefficients %.4f %.4f" %
              (t,w,*estimates))
    assert abs(estimates[0]-16/3)<0.005
    assert abs(estimates[1]-1/3)<0.001
    # Shared jitter. Overweight rare long trials if separate averages
    # are used. The joint moment cancels the distortion.
    for n in (10,100,1000):
        rare = Q(1,n)
        moment = lambda p: rare*Q(1,n)**p+(1-rare)*Q(1,n**2)**p
        correct = 48*moment(4)/(9*moment(4))
        naive = 48*moment(4)/(9*moment(2)**2)
        assert correct==Q(16,3) and naive/correct>n-3
    print("Joint leading coefficient",correct,"naive inflation at n=1000 exceeds 997")

if __name__=="__main__":
    exact()
    direct()
