"""Compare a stationary ternary record under separate local energy rules."""
from itertools import permutations,product
from fractions import Fraction as Q
from math import factorial,pi,sin,cos,sqrt
from collections import defaultdict
import numpy as np

g=(-3,1,2) # simultaneous cyclic relabelling of the three modes
D=[g[t:]+g[:t] for t in range(3)]
def add(v,w): return tuple(a+b for a,b in zip(v,w))
def sub(v,w): return tuple(a-b for a,b in zip(v,w))
moves={sub(v,w) for v,w in permutations(D,2)}
def counts(n):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(n+1-a)]
def charge(k): return tuple(sum(t*d for t,d in zip(k,row)) for row in zip(*D))
def graph(V): return {v:{add(v,r) for r in moves}&V for v in V}
def apply(A,b): return {v:sum(b[w] for w in row) for v,row in A.items()}
def dot(a,b):return sum(x*b[v] for v,x in a.items())
def component(A,v):
    seen={v}
    stack=[v]
    while stack:
        h=A[stack.pop()]-seen
        stack.extend(h)
        seen.update(h)
    return seen
def score(n):return (5+4*cos(2*pi/(n+3)))/9
def interval(n):
    # Rational bounds via pi enclosure and alternating cosine series.
    def poly(t,m):return 2+4*sum((-1)**k*t**(2*k)/factorial(2*k) for k in range(m+1))
    def atanpartial(x,m):return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(m+1))
    # Machin's formula with alternating brackets
    lower=16*atanpartial(Q(1,5),13)-4*atanpartial(Q(1,239),4)
    upper=16*atanpartial(Q(1,5),14)-4*atanpartial(Q(1,239),5)
    return poly(2*upper/(n+3),11),poly(2*lower/(n+3),12)

def check():
    V={(0,0,0)}
    seeds={9:(15,-11,-4),10:(18,2,-20),11:(22,11,-33)}
    for n in range(13):
        if n:V={add(v,w) for v in V for w in permutations(g)}
        rows=counts(n)
        C={charge(k) for k in rows}
        assert len(C)==len(rows) and C<=V
        low,high=interval(n)
        assert float(high-low)<1.e-13
        x={charge(k):np.prod([sin((t+1)*pi/(n+3)) for t in k]) for k in rows}
        A=graph(C)
        assert max(abs(b-x[v]*(9*score(n)-3)) for v,b in apply(A,x).items())<1.e-12
        # Independent construction of incidence matrix, small n.
        T=sorted({add(v,r) for v in C for r in D})
        M=np.array([[int(sub(t,v) in D) for v in sorted(C)] for t in T])
        assert np.max(abs(M.T@M-3*np.eye(len(C))-np.array(
            [[w in A[v] for w in sorted(C)] for v in sorted(C)])))==0
        assert abs(np.linalg.eigvalsh(M.T@M)[-1]/9-score(n))<1.e-12
        if n==0:
            print('No reference, P = 1/3')
            continue
        S={-3*n+4*a+5*b for a,b,_ in rows}
        U={(a,b,-a-b) for a in S for b in S if -a-b in S}
        assert V<=U
        if n<=8:
            assert component(graph(U),next(iter(C)))==C
            B=graph(U-C)
            u=dict.fromkeys(B,1)
            for i in range(12):
                y=apply(B,u)
                u={v:u[v]+y[v] for v in B}
            Bu=apply(B,u)
            top=max(Q(Bu[v],u[v]) for v in B)
            assert top<low
            print('n=%2d  cyclic %.9f   all other components at most %.9f'%
                  (n,score(n),float((3+top)/9)+1.e-9))
        elif n<=11:
            H=component(graph(V),seeds[n])
            B=graph(H)
            b=dict.fromkeys(B,1)
            for i in range(6):b=apply(B,b)
            p,q=dot(b,apply(B,b)),dot(b,b)
            assert Q(p,q)>high
            print('n=%2d  cyclic %.9f   wider family reaches %.9f  eigenvalue witness %d/%d'%
                  (n,score(n),float((3+Q(p,q))/9),p,q))
        else:
            v=(-1,-16,17)
            w=(0,-21,21)
            assert v in C and w in V-C and w in graph(V)[v] and w==charge((5,-1,8))
            print('n=12 extra neighbour',w,'beside',v,'outside cyclic support')
    for n in [1,2,3,5,10,20,50,100,200]:
        N=n+1
        p=sum(Q(factorial(N),3**N*factorial(a)*factorial(b)*factorial(c))*
              (sqrt(a)+sqrt(b)+sqrt(c))**2/(3*N) for a,b,c in counts(N))
        assert p<=score(n)+1.e-12
        print('%3d copies %.8f   designed cyclic %.8f'%(n,p,score(n)))

def local_test(n):
    # Explicit product reference copies. Resolve local total energies,
    # erase both first parties' strings by Fourier reads, then read party 3.
    omega=np.exp(2j*pi/3)
    sectors=defaultdict(list)
    for word in product(range(3),repeat=n+1):
        sectors[charge(tuple(word.count(i) for i in range(3)))].append(word)
    P=0
    for t,words in sectors.items():
        l=len(words)
        assert all((sum(w)-t[0])%3==0 for w in words)
        i=np.array([w[0] for w in words])
        F=np.exp(2j*pi*np.outer(np.arange(l),np.arange(l))/l)/sqrt(l)
        assert np.max(abs(F.conj().T@F-np.eye(l)))<1.e-11
        W=np.zeros((l,3),complex)
        for j in set(i):
            W[i==j,j]=1/sqrt(sum(i==j))
        E=W@(omega**np.outer(np.arange(3),np.arange(3)))/sqrt(3)
        assert np.max(abs(E@E.conj().T-W@W.conj().T))<1.e-11
        ideal=sum(sqrt(sum(i==j)) for j in range(3))**2/(3*l)
        for q,d in product(range(3),repeat=2):
            state=omega**((q+d)*i+q*np.array([sum(w[1:]) for w in words]))/sqrt(l)
            for h in range(l): # l equally likely pairs for each combined outcome h
                out=state*F[:,h].conj()*sqrt(l)
                corrected=out*F[:,h]*sqrt(l)
                assert abs(abs(np.vdot(E[:,d],corrected))**2-ideal)<1.e-10
        P+=l*ideal/3**(n+1)
    print('Local protocol with %d product references %.9f'%(n,P))
    if n<=1: assert abs(P-score(n))<1.e-12

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check()
    for n in range(5):local_test(n)
