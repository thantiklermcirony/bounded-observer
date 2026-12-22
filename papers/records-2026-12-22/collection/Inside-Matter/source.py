"""Source representations, order of Pauli blocking and a neutral readout.

Only the Python standard library is needed. Keep assertions enabled.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod, sqrt
import cmath

def fields(n):
    # Torus characters modulo a common shift (det(U)det(V)=1).
    def mod(v):
        return tuple(x-v[-1] for x in v)
    def add(v,w):
        return mod([x+y for x,y in zip(v,w)])
    def neg(v):
        return mod([-x for x in v])
    axes=[mod([int(i==j) for j in range(n+2)]) for i in range(n+2)]
    U,V=axes[:n],axes[n:]
    t=add(*V)
    zero=mod([0]*(n+2))
    A=[neg(v) if n==3 else v for v in U]
    B=[neg(v) for v in V]
    C=[neg(add(a,b)) for a in A for b in B]
    E=[add(neg(t),a) for a in A]
    expected=A+B+C+E+[t,zero]
    if n==2:
        expected += [t,add(t,t)]+[add(neg(t),b) for b in B]
    out=[]
    cubic=linear=weak=colour=0
    for v in product([0,1],repeat=n+2):
        i,j=sum(v[:n]),sum(v[n:])
        if n==3 and (i+j)%2:
            continue
        twist=0 if n==3 else (-1)**(i+j)
        w=tuple(v[:n])+tuple(x+twist for x in v[n:])
        q=-2*i+3*j if n==3 else i-j-2*twist
        linear+=q
        cubic+=q**3
        colour+=q*(v[0]-v[1])**2
        weak+=q*(v[-2]-v[-1])**2
        out.append(mod(w))
    assert Counter(out)==Counter(expected)
    assert (linear,cubic,weak,colour)==(0,0,0,0)
    # Restrict V to diag(t,1). Last weak coordinate is the vacuum.
    def H(w):
        return tuple(x-w[-2] for x in w[:n])
    assert Counter(map(H,out))==Counter(H(neg(w)) for w in out)
    assert Counter(map(H,C))==Counter(H(neg(w)) for w in A+E)
    qa=[-Q(sum(H(w)),n) for w in A]
    assert len(set(qa))==1 and qa[0]==(Q(1,3) if n==3 else Q(-1,2))
    print('n',n,'Weyl components incl neutral',len(out),'A charge',qa[0],
          'D multiplicity',out.count(t),'anomaly sums',linear,cubic,colour,weak)

def apply_op(bits,ops):
    sign=1
    for k,create in ops:
        if bool(bits & (1<<k))==create:
            return 0,0
        if (bits & ((1<<k)-1)).bit_count()%2:
            sign=-sign
        bits^=1<<k
    return bits,sign

def convert(state,n,m,reverse=False):
    # Work in the full fermionic occupation basis. No colour degeneracy
    # prefactors or reduced spin-chain matrix elements are supplied.
    result=Counter()
    for bits,z in state.items():
        for i,j in product(range(n), range(n,n+m)):
            if reverse:
                i,j=j,i
            ops=[(2*j,False),(2*j+1,False),(2*i+1,True),(2*i,True)]
            b,s=apply_op(bits,ops)
            if s:
                result[b]+=s*z
    return result

def ladder(n,m):
    start=((1<<(2*m))-1)<<(2*n)
    state=Counter({start:1})
    coefficients=[Q(1)]
    k=0
    while state:
        nxt=convert(state,n,m)
        if not nxt:
            break
        assert convert(nxt,n,m,True)==Counter(
            {b:v*(k+1)**2*(n-k)*(m-k) for b,v in state.items()})
        k+=1
        assert len(nxt)==comb(n,k)*comb(m,k)
        assert set(nxt.values())=={factorial(k)**2}
        coefficients.append(Q(sum(abs(v)**2 for v in nxt.values()),factorial(k)**2))
        state=nxt
    assert k==min(n,m)
    return coefficients

def pulse(n,m,t):
    # Independent short-time Taylor evolution in the full occupation basis.
    start=((1<<(2*m))-1)<<(2*n)
    state=Counter({start:1.0})
    total=Counter(state)
    for j in range(1,51):
        w=convert(state,n,m)
        w.update(convert(state,n,m,True))
        state=Counter({b:v*(-1j*t/j) for b,v in w.items()})
        total.update(state)
    p=[0.]*(m+1)
    for bits,v in total.items():
        k=(bits&((1<<(2*n))-1)).bit_count()//2
        p[k]+=abs(v)**2
    assert abs(sum(p)-1)<2.e-12
    return p

def route(n):
    # Compare nontrivial transport with an equal-hop identity reference.
    # A diagonal matrix of unequal spectator weights cannot change the ratio.
    wt=[1,2,4]
    norm=n*sum(x*x for x in wt)
    ratio=0.
    for u,v in product(range(n), repeat=2):
        trace=sum(cmath.exp(2j*cmath.pi*j*v/n)
                  for j in range(n) if (j+u)%n==j)
        ratio+=abs(trace*sum(x*x for x in wt)/norm)**2/n**2
    assert abs(ratio-1/n**2)<1.e-14
    print('n',n,'twisted route / reference %.9f'%ratio)

if __name__=='__main__':
    for n in (2,3):
        fields(n)
        c=ladder(n,3)
        print('n',n,'pair coefficients',list(map(int,c)),
              'weak-pulse ratio',c[2]/c[1]**2)
        for t in (.01,.1,.3):
            p=pulse(n,3,t)
            print('n',n,'time %.2f ratio %.8f triple %.9g'%(t,p[2]/p[1]**2,p[3]))
        route(n)
    for n in (2,3):
        print('n',n,'maximum with 5 slots, spectator ranks 1 and 2',
              [len(ladder(n*d,5))-1 for d in (1,2)])
    assert ladder(2*3,5)==ladder(3*2,5)
    print('Common six-mode counterexample checked')
