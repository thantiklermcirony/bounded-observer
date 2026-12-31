"""Three commuting families. Python 3.11 with NumPy and assertions."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod, sqrt
from functools import reduce
import numpy as np

# Triples encode a + b*u + c*v with u=sqrt(3)/2, v=sin(2*pi/5).
# Store twice the unnormalized score and compare by certified intervals.
M=10**12
U=866025403784
V=951056516295
assert 4*U*U < 3*M*M < 4*(U+1)**2
assert 0 < 16*V*V-10*M*M
assert (16*V*V-10*M*M)**2 < 20*M**4 < (16*(V+1)**2-10*M*M)**2
def cmp(x,y):
    a,b,c=(i-j for i,j in zip(x,y))
    if a==b==c==0: return 0
    t=a*M+b*U+c*V
    assert abs(t)>abs(b)+abs(c), (x,y)
    return 1 if t>0 else -1
def scale(x,k): return tuple(a*k for a in x)
def add(*xs): return tuple(sum(t) for t in zip(*xs))
def dec(x,n):
    a,b,c=x
    return (a+b*sqrt(3)/2+c*sqrt(10+2*sqrt(5))/4)/(2*n)
def local(d,axis):
    if axis=='S':
        if d<=2: return (0,0,0)
        if d in (3,6): return (0,2,0)
        if d==5: return (0,0,2)
    else:
        if d==1: return (-1,0,0)
        if d==2: return (1,0,0)
        if d==4: return (0,2,0)
    return (2,0,0)
def solve(axis):
    opts=[]
    for u in product(range(1,28),repeat=3):
        n=prod(u)
        if n>27 or min(u)>=3: continue
        mask=sum(1<<i for i,d in enumerate(u) if d>=2)
        score=scale(add(*(local(d,axis) for d in u)),n)
        opts.append((u,n,mask,score))
    assert len(opts)==227
    dp={(0,0):((0,0,0),0,[])}
    for d in range(28):
        for m in range(8):
            if (d,m) not in dp: continue
            prev,maxd,path=dp[d,m]
            for u,n,mask,score in opts:
                if d+n>27: continue
                k=(d+n,m|mask)
                val=add(prev,score)
                w=max(maxd,*u)
                better=1 if k not in dp else cmp(val,dp[k][0])
                if better>0 or (better==0 and w<dp[k][1]):
                    dp[k]=(val,w,path+[u])
    result={}
    assert all((n,7) not in dp for n in range(6))
    for n in range(6,28):
        v,w,p=dp[n,7]
        # Every relaxed upper bound has an attaining small-factor solution.
        assert w <= (5 if axis=='S' else 4)
        assert sum(map(prod,p))==n and all(min(b)<3 for b in p)
        result[n]=(v,p)
    return result
def envelope():
    s,j=solve('S'),solve('J')
    print('D   max S        max J        twice D*S   twice D*J   attaining blocks S / J')
    for n in s:
        x,p=s[n]
        y,q=j[n]
        def path(w): return '+'.join(''.join(map(str,b)) for b in w)
        assert cmp(scale(x,25),scale((64,36,0),n))==(0 if n==25 else -1)
        assert cmp(y,(5*n,0,0))==(0 if n==18 else -1)
        print(f'{n:2}  {dec(x,n):.9f}  {dec(y,n):.9f}  {str(x):11} {str(y):11} {path(p)} / {path(q)}')
    assert s[27][0]==(24,54,30) and j[27][0]==(117,0,0)

def pair(e):
    e=np.asarray(e)
    assert abs(e.prod()-1)<1e-12
    return np.diag(e.cumprod()),np.roll(np.eye(len(e)),1,axis=0)
def block(es):
    return [reduce(np.kron,[g if j==i else np.eye(len(es[j])) for j in range(3)])
            for i,e in enumerate(es) for g in pair(e)]
def direct(blocks):
    n=sum(len(b[0]) for b in blocks)
    g=np.zeros((6,n,n),complex)
    i=0
    for b in blocks:
        k=i+len(b[0])
        g[:,i:k,i:k]=b
        i=k
    return g
def tau(x): return np.trace(x)/len(x)
def comm(u,v): return u@v@u.conj().T@v.conj().T
omega=np.exp(2j*np.pi/3)
def run(g):
    eye=np.eye(len(g[0]))
    for a in g: assert np.linalg.norm(a.conj().T@a-eye)<1e-10
    for i,j in combinations(range(6),2):
        if i//2!=j//2: assert np.linalg.norm(g[i]@g[j]-g[j]@g[i])<1e-10
    c=[comm(g[i],g[i+1]) for i in (0,2,4)]
    z=np.array([tau(m) for m in c])
    assert max(z.real)<1-1e-9
    t=tau(reduce(np.matmul,[(a-a.conj().T)/(2j) for a in c]))
    t2=-sum(x*y*tau(c[0]@(c[1] if x==1 else c[1].conj().T)@
                       (c[2] if y==1 else c[2].conj().T)).imag
            for x,y in product((1,-1),repeat=2))/4
    assert abs(t-t2)<1e-11
    f=reduce(np.matmul,[(eye+omega**2*a+omega*(a@a))/3 for a in c])
    return z,t.real,tau(f.conj().T@f).real
def demo():
    a=[-1,1j*np.exp(1j*np.pi/3),1j*np.exp(-1j*np.pi/3)]
    beta=np.arccos(1/(3*sqrt(2)))
    b=[1j,np.exp(1j*(beta-np.pi/4)),np.exp(1j*(-beta-np.pi/4))]
    true,t,_=run(block([b,b,b]))
    fake,u,_=run(direct([block([a if j!=i else [1] for j in range(3)]) for i in range(3)]))
    assert max(abs(true-fake))<1e-12 and max(abs(true-(1+2j)/9))<1e-12
    assert abs(t-8/729)<1e-12 and abs(u)<1e-12
    print(f'Same 15 returns at D=27. T values {t:.9f} and {abs(u):.9f}')
    xyz=[omega]*3
    _,t,h=run(block([xyz]*3))
    assert abs(t-3*sqrt(3)/8)<1e-12 and abs(h-1)<1e-12
    _,t,h=run(block([xyz,xyz,[omega,omega**2]]))
    assert abs(t)<1e-12 and abs(h-.5)<1e-12
    print('Ternary pass probabilities. Ideal 1, saturating alternative 1/2')
    for r in (0,1):
        bits=[b for b in product((0,1),repeat=3) if sum(b)%2==r]
        for i,j in combinations(range(3),2):
            assert len({(b[i],b[j]) for b in bits})==4
        g=direct([block([xyz if f else [1]*3 for f in b]) for b in bits])
        z,t,h=run(g)
        assert abs(t-r*3*sqrt(3)/32)<1e-12 and abs(h-r/4)<1e-12
        print(f'Parity {r}, D=108. T {abs(t):.9f}, ternary pass {h:.9f}')
def tails():
    assert F(3,4)**31>F(1,20)**3
    q=F(3,4)**10*F(11,12)**2
    assert q<F(1,20) and F(31,36)**21<F(1,20)
    print(f'32-test bound {float(q):.9f}')
    def tail(n,k,p): return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
    for n,k,e in [(23,16,0),(29,20,2),(5,5,0),(8,7,2)]:
        tol=F(e,100)
        p=F(1,2)+tol
        h=F(1,2)+F(3*U,8*M) if n>8 else F(1)
        a,b=tail(n,k,p),1-tail(n,k,h-tol)
        assert max(a,b)<F(1,20)
        print(f'n={n} k={k} allowance={e}% false alarm {float(a):.9f} miss bound {float(b):.9f}')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    envelope()
    demo()
    tails()
