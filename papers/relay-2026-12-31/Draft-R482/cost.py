"""R482. Integer contraction identities for two protocols, plus finite simulations.
Run with python -B cost.py. A word on the right is in backward effect order.
"""
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import permutations, product
import numpy as np

short = [('25 36 15 26 14', '23 13 36 15'),
         ('35 13 16 24', '35 34 23 15 36'),
         ('12 23 14 25 26', '16 36 45 24 34')]
fast = [('12 45 14', '12 14 35 15'),
        ('12 45 14', '12 45 14'),
        ('12 34 56 15', '12 34 13 56 16'),
        ('12 34 13 56 45 15', '12 34 56 15 35 36')]

I = tuple(range(6))
S = list(permutations(range(3)))
def sign(a):
    return 1 if a in ((0,1,2),(1,2,0),(2,0,1)) else -1

def expansion(w):
    terms = Counter({I:1})
    for step in w.split():
        i,j = (int(t)-1 for t in step)
        t = tuple(j if k==i else i if k==j else k for k in I)
        new = Counter()
        for x,n in terms.items():
            new[tuple(x[r] for r in t)] += n
            new[tuple(t[r] for r in x)] += n
        terms = new
    assert sum(terms.values())==2**len(w.split())
    return terms

def connect(x,y):
    # Output port k of one side routes into port k of the other for k >= 3.
    inside={(h,k) for h in range(2) for k in range(3,6)}
    def hop(h,k):
        j=(x,y)[h][k]
        return (1-h if j>=3 else h,j)
    wires=[]
    for h,k in product(range(2),range(3)):
        p=hop(h,k)
        while p[1]>=3:
            inside.remove(p)
            p=hop(*p)
        wires.append(3*p[0]+p[1])
    assert tuple(sorted(wires))==I
    loops=0
    while inside:
        loops+=1
        p=next(iter(inside))
        while p in inside:
            inside.remove(p)
            p=hop(*p)
    return tuple(wires),loops

def prove(rows,coeff,target):
    # Multiply the alternating average by 36 and clear all powers of two.
    out = Counter()
    for (a,b),(m,power) in zip(rows,coeff):
        for x,n in expansion(a).items():
            for y,r in expansion(b).items():
                w,d=connect(x,y)
                for g,h in product(S,repeat=2):
                    t=g+tuple(k+3 for k in h)
                    v=tuple(t[w[t.index(i)]] for i in I)
                    out[v,d+power]+=n*r*m*sign(g)*sign(h)
    rhs=Counter()
    for power,scale in target.items():
        for i,j in product([1,-1],repeat=2):
            c=tuple((k+i)%3 for k in range(3))+tuple(3+(k+j)%3 for k in range(3))
            rhs[c,power]=36*scale*i*j
    assert out==rhs
    print(len(rows), 'rows verified as polynomials in D, nonzero terms', len(rhs))

def matrixcheck():
    rng=np.random.default_rng(7540)
    for d in [2,2,2,3]:
        mats=[np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0] for _ in range(3)]
        a,b,c=mats
        x,y,z=a.conj().T@b,b.conj().T@c,c.conj().T@a
        target=(np.trace(x)*np.trace(y)*np.trace(z)-np.trace(x@z@y)).real
        n=d**6
        V=reduce(np.kron,mats+[np.eye(d**3)])
        def effect(word):
            out=np.zeros((n,n))
            for a in S:
                labels=a+(3,4,5)
                state=np.eye(n)
                for t in word.split():
                    i,j=(labels[int(k)-1] for k in t)
                    q=np.arange(n).reshape((d,)*6).swapaxes(i,j).ravel()
                    state=(state[q,:]+state[:,q])/2
                out += sign(a)*state/6
            return out
        obs=[np.vdot(effect(v),V@effect(u)@V.conj().T).real/n for u,v in fast]
        pred=d**3/(d*d+1)*np.dot([8*d,-4,8*d,64*d*d],obs)
        assert abs(target-pred)<1e-10
        print('D', d,'T-K and reconstructed',format(target,'.8f'),format(pred,'.8f'))

def paircheck(d):
    r=d//2
    if r==1:phases=[1]
    elif r==2:phases=np.exp(1j*np.array([1,-1])*np.pi/3)
    else:phases=np.r_[1,np.exp(2j*np.pi*np.arange(r-1)/(r-1))]
    assert abs(sum(phases)-1)<1e-12
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    b=(np.eye(2)+1j*np.sqrt(3)*Z)/2
    c=(np.eye(2)+1j*np.sqrt(3)*(Z+2*np.sqrt(2)*X)/3)/2
    def lift(a,k):
        U=np.exp(1j*k*np.pi/4)*np.eye(d)
        U[:2*r,:2*r]=np.kron(np.diag(phases),a)
        return U
    B=lift(b,1)
    values=[]
    for C in [lift(c,3),lift(b.conj().T,3)]:
        x,y,z=B,B.conj().T@C,C.conj().T
        t=(np.trace(x)*np.trace(y)*np.trace(z)).real
        k=np.trace(x@z@y).real
        values.append([abs(np.trace(u))**2 for u in (x,y,z)]+[k+t,k,t])
    diff=np.array(values[0])-values[1]
    assert np.max(abs(diff-np.array([0,0,0,0,-2*r,2*r])))<1e-10
    # Evaluate the compressed channel difference on the full 6x6 permutation table.
    # Replace each alternative by its equal mixture with its entrywise conjugate.
    perms=[np.eye(d**3).reshape((d,d,d,-1)).transpose(*w,3).reshape((d**3,d**3)) for w in S]
    def table(C):
        V=np.kron(np.eye(d),np.kron(B,C))
        # Transform columns by permuting them. The Gram entries are real parts.
        lhs=np.array([(P@V).reshape(-1) for P in perms])
        rhs=np.array([(V@P).reshape(-1) for P in perms])
        return (lhs.conj()@rhs.T).real
    a=table(lift(c,3))-table(lift(b.conj().T,3))
    alt=np.array([0,0,0,1,-1,0])
    assert np.max(abs(a-2*r*np.outer(alt,alt)))<1e-9

if __name__=='__main__':
    prove(short,[(1,0),(-2,0),(2,1)],{2:-8})
    # Multiply 8D, -4, 8D, 64D² by 64 and divide by 2^7,2^6,2^9,2^12.
    prove(fast,[(4,1),(-4,0),(1,1),(1,2)],{3:-32,5:-32})
    matrixcheck()
    for d in range(2,8):
        paircheck(d)
    print('Scaled lower pair and full conjugate-averaged tables verified D=2..7')
    for d in [2,3,6,10,100]:
        old=32*d**4*(3+4*d)
        new=Fraction(d**3*(16*d+4+64*d**2),d*d+1)
        print('D',d,'bounds',old,new,'squared ratio',format(float((old/new)**2),'.2f'))

