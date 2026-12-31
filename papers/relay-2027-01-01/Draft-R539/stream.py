"""Finite tests of a stationary parity source and a streaming reader.
The updates themselves are permutations on a finite closed extension.
All inputs are synthetic. Every assignment of the hidden sign is tested.
"""
from itertools import product
from math import comb, cos, pi, sqrt
from fractions import Fraction
from collections import Counter, defaultdict
import numpy as np


def near(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=2e-11)


def words(n):
    return list(product((0, 1), repeat=n))


def complement(z):
    return tuple(1-bit for bit in z)


def ok(z, w):
    d = 0
    for bit in z:
        d += 2*bit-1
        if abs(d)>w:
            return False
    return d == 0


def walk(n, w):
    counts = Counter({0: 1})
    for _ in range(n):
        out = Counter()
        for d, weight in counts.items():
            for x in [-1, 1]:
                if abs(d+x)<=w:
                    out[d+x] += weight
        counts = out
    return counts[0]


def width(mem):
    return max(0,mem[0]) if mem else 0


def memories(w):
    return [(),(0,),(w,)]+[(d,b) for d in range(-w,w+1) for b in (0,1)]


def gate(mem, x, w):
    if mem == ():
        return ((2*x-1,x),0,0)
    if len(mem) == 1:
        return (mem,x,1)
    d,b = mem
    j = d+2*x-1
    if abs(j)>w:
        return ((width(mem),),x,4+2*int(d>0)+b)
    return ((j,b),width(mem)+x-max(0,j),2+(x^b))


def perm(w):
    assert w>=1
    states = list(product(memories(w),range(2),range(8)))
    forward = {(m,x,0):gate(m,x,w) for m,x,z in states if z==0}
    used = set(forward.values())
    assert len(used)==len(forward) and used.issubset(states)
    energy = lambda s: width(s[0])+s[1]
    for q in range(w+2):
        ins = [s for s in states if s not in forward and energy(s)==q]
        outs = [s for s in states if s not in used and energy(s)==q]
        assert len(ins)==len(outs)
        forward.update(zip(ins,outs))
    assert len(forward)==len(states)==len(set(forward.values()))
    assert all(energy(s)==energy(t) for s,t in forward.items())
    return forward, {t:s for s,t in forward.items()}


def stream(z,w):
    m=()
    coins=[]
    for bit in z:
        m,x,g=gate(m,bit,w)
        coins.append((x,g))
    return m,tuple(coins)


def source(n, sign):
    # Independently average the parity mixture over n+1 equally spaced phases.
    N=2**n
    z=np.array(words(n))
    bits=z[z.sum(axis=1)%2==(sign==-1)]
    amplitudes=np.where((z@bits.T)%2,-1.,1.)/sqrt(N)
    raw=amplitudes@amplitudes.T/len(bits)
    charge=z.sum(axis=1)
    t=np.exp(2j*pi*np.outer(charge,np.arange(n+1))/(n+1))
    rho=raw*((t@t.conj().T)/(n+1))
    near(rho, (np.eye(N)+sign*np.fliplr(np.eye(N))*
               (charge[:,None]==charge[None,:]))/N)
    for i in range(n):
        red=np.trace(rho.reshape([2]*(2*n)),axis1=i,axis2=i+n)
        near(red.reshape(N//2,N//2),np.eye(N//2)*2/N)
    rotate=[int("".join(map(str,w[1:]+w[:1])),2) for w in z.tolist()]
    near(rho[np.ix_(rotate,rotate)],rho)

    # Explicit fixed-energy Schmidt amplitudes. The rotated columns are a
    # signed permutation of the original ones, giving a joint stationary state.
    columns=[]
    for j in range(N):
        if 2*charge[j]==n and j>N-1-j:
            continue
        col=np.zeros(N)
        col[j]=1
        if 2*charge[j]==n:
            col[N-1-j]=sign
        columns.append(col)
    C=np.array(columns).T/sqrt(N)
    assert C.shape[1]==N-(comb(n,n//2)//2 if n%2==0 else 0)
    near(C@C.T,rho)
    weights=np.diag(C.T@C)
    assert min(weights)>0
    near(C.T@C,np.diag(weights))
    Q=C.T@C[rotate,:]/weights[:,None]
    near(Q@Q.T,np.eye(len(weights)))
    near(C[rotate,:]@Q.T,C)
    charges=np.array([charge[np.flatnonzero(col)[0]] for col in columns])
    near((charge[:,None]+(n-charges))*C,n*C)
    near(charges[:,None]*Q,Q*charges)
    return rho


def copy_flag(vec):
    # A coherent controlled flip on tag |+> at d=0.
    dst=defaultdict(float)
    for (m,tape,z),a in vec.items():
        if len(m)==2 and m[0]==0:
            for b in (0,1):
                dst[((0,b),tape,1-z)] += a/2
                dst[((0,b),tape,z)] += (1 if b==m[1] else -1)*a/2
        else:
            dst[(m,tape,z)] += a
    return {k:a for k,a in dst.items() if abs(a)>1e-14}


def closed(n,w,hold,sign):
    fw,bw=perm(w)
    out=0.
    N=2**n
    def update(v,i,permutation):
        dst={}
        for (m,tape,z),a in v.items():
            t=tuple(tape)
            m2,b,c=permutation[(m,*t[i])]
            key=(m2,t[:i]+((b,c),)+t[i+1:],z)
            assert key not in dst
            dst[key]=a
        return dst
    for bits in words(n):
        if bits>complement(bits) and 2*sum(bits)==n:
            continue
        def start(s):
            return ((),tuple((x,0) for x in s),0)
        psi={start(bits):1/sqrt(N)}
        if 2*sum(bits)==n:
            psi[start(complement(bits))]=sign/sqrt(N)
        v=psi
        for i in range(n):
            v=update(v,i,fw)
        v=copy_flag(v)
        out+=hold*sum(a*a for (m,t,z),a in v.items() if z)
        v=copy_flag(v)
        for i in reversed(range(n)):
            v=update(v,i,bw)
        assert set(v)==set(psi)
        for key in v:
            near(v[key],psi[key])
    period=2*n+1+hold
    rate=out/period
    near(rate, (sign==1)*walk(n,w)/N*hold/period)
    return rate


for w in range(1,13):
    perm(w)
print("12 complete local permutations verified in both directions, conserving every energy sector.")

mchecks=0
for n in range(1,9):
    N=2**n
    rho=[source(n,s) for s in (1,-1)]
    for w in range(1,n//2+2):
        outputs=[stream(s,w) for s in words(n)]
        effects=np.zeros((N,N))
        for i,(m,t) in enumerate(outputs):
            if len(m)==2 and m[0]==0:
                for j,(other,v) in enumerate(outputs):
                    if t==v and len(other)==2 and other[0]==0:
                        effects[i,j]=.5
        near(effects@effects,effects)
        near([np.trace(r@effects) for r in rho],[walk(n,w)/N,0])
        mchecks+=1
print("16 stationary sources, proper marginals, minimal purifications and",mchecks,"induced effects checked by matrices.")

for n in range(1,13):
    for w in range(1,n//2+2):
        for s in words(n):
            m,t=stream(s,w)
            l,v=stream(complement(s),w)
            assert (t==v and len(m)==2 and m[0]==0 and l==(0,1-m[1]))==ok(s,w)
        assert sum(ok(s,w) for s in words(n))==walk(n,w)
print("Every path through length 12 checked against the finite reader.")
for n in range(1,51):
    for w in range(n//2+1):
        bound=sum(cos(pi*j/(2*w+2))**n for j in range(1,2*w+2,2))/(w+1)
        near(bound,walk(n,w)/2**n)
        if 2*w>=n:
            assert walk(n,w)==comb(n,n//2)
print("Spectral formula checked through length 50.")
for n in [2,4,6,8]:
    for w in range(1,n//2+1):
        for s in (1,-1):
            closed(n,w,5,s)
print("20 controlled launches reversed exactly to numerical tolerance with a five-position mark.")
print("Length | width | central paths retained | correct with equal priors | positive-sign yes | negative-sign yes")
for n in [2,4,6,10,20]:
    for w in sorted({1,2,n//2}):
        num=walk(n,w)
        u=Fraction(num,2**n)
        print(n,w,str(num)+"/"+str(comb(n,n//2)),str((1+u)/2),str(u),0,sep=" | ")
print("At length 4, width 1, five marked stages out of 14. Census yes probabilities:",
      "%.10f"%closed(4,1,5,1),"%.10f"%closed(4,1,5,-1))

# Unequal gaps. Spent carriers have all integer charge levels from 0 through c.
from itertools import permutations
from functools import lru_cache


@lru_cache(None)
def best(S,h,w):
    if h>w:
        return 0
    if not S:
        return int(h==0)
    return max(best(S[:i]+S[i+1:], h+c, w)+best(S[:i]+S[i+1:], abs(h-c),w)
               for i,c in enumerate(S))


def path(gaps,z,w):
    d=0
    for c,x in zip(gaps,z):
        d+=c*(2*x-1)
        if abs(d)>w:
            return False
    return d==0


def by_route(z,w=3):
    order=[1,0]
    d=0
    m=None
    out=[]
    for i in range(5):
        j=order[i]
        c=(1,2,2,2,3)[j]
        x=z[j]
        prior=d
        d+=c*(2*x-1)
        drop=max(0,prior)+c*x-max(0,d)
        assert 0<=drop<=c
        if abs(d)>w:
            return (False,tuple(z),None)
        if m is None:
            m=x
        out.append((j,drop,x^m))
        if i==1:
            order.extend([4,2,3] if abs(d)==3 else [2,4,3])
    return d==0,tuple(out),m


gaps=(1,2,2,2,3)
w=3
schedules=set(permutations(gaps))
fixed=Counter(sum(path(g,z,w) for z in words(5)) for g in schedules)
assert max(fixed)==4 and len(schedules)==20
assert best(gaps,0,w)==6
assert sum(path(gaps,z,10) for z in words(5))==6
A=[by_route(z) for z in words(5)]
assert sum(okay for okay,e,b in A)==6
F=np.zeros((32,32))
for i,(good,out,b) in enumerate(A):
    if good:
        assert A[31-i]==(True,out,1-b)
        for j,(other,t,a) in enumerate(A):
            if other and t==out:
                F[i,j]=.5
near(F@F,F)
E=np.array([sum(c*x for c,x in zip(gaps,z)) for z in words(5)])
X=np.fliplr(np.eye(32))*(E[:,None]==E[None,:])
near([np.trace(F@(np.eye(32)+s*X))/32 for s in (1,-1)],[3/16,0])
print("Five gaps 1,2,2,2,3 with width 3. Fixed-order histogram (survivors, orders):",sorted(fixed.items()))
print("Best fixed 4/32 vs 0. Adaptive 6/32 vs 0. Equal-prior success 9/16 vs 19/32.")

for c in range(1,8):
    for w in range(1,7):
        cases=[]
        for d,b,x in product(range(-w,w+1),[0,1],[0,1]):
            j=d+c*(2*x-1)
            g=max(0,d)+c*x-max(0,j)
            assert g==max(0,-d)+c*(1-x)-max(0,-j)
            assert 0<=g<=c
            if abs(j)<=w:
                cases.append((j,b,x^b,g))
        assert len(cases)==len(set(cases))
print("Variable-charge gates checked at gaps 1 through 7 and widths 1 through 6.")
