"""Exact breadth-first history selection and two observers. No NumPy required."""
from fractions import Fraction as F
from itertools import product
from functools import reduce
from collections import deque
if not __debug__:raise RuntimeError('Assertions required.')

def matrix(rows):return tuple(tuple(map(F,w)) for w in rows)
def eye(n):return matrix([[i==j for j in range(n)] for i in range(n)])
def tp(A):return tuple(zip(*A))
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def mul(A,B):return tuple(tuple(dot(r,c) for c in tp(B)) for r in A)
def kron(A,B):return tuple(tuple(x*y for x in u for y in v) for u in A for v in B)
def add(A,B,t=1):
    return tuple(tuple(x+t*y for x,y in zip(u,v)) for u,v in zip(A,B))
def scale(c,A):return tuple(tuple(c*x for x in u) for u in A)
def tr(A):return sum(A[j][j] for j in range(len(A)))
def mv(A,v):return tuple(dot(row,v) for row in A)
def lab(U,C,w):
    X=eye(len(U))
    for a in w:X=mul(U,mul(C[a],X))
    return X
def oracle(U,C):
    cache={}
    def ask(v,w):
        assert len(v)==len(w)
        if v not in cache:cache[v]=sum(lab(U,C,v),())
        if w not in cache:cache[w]=sum(lab(U,C,w),())
        return dot(cache[v],cache[w])
    return ask

def sparse(p,ask):
    # All fixtures are real. For complex data use conjugate transposes.
    seen=[]
    def compare(v,w):
        n=max(len(v),len(w))
        seen.append(n)
        return ask(v+(0,)*(n-len(v)),w+(0,)*(n-len(w)))
    d=compare((),())
    basis=[()]
    G=((d,),)
    inv=((1/d,),)
    q=deque([()])
    actions=[]
    while q:
        v=q.popleft()
        for a in range(p):
            w=(a,)+v
            b=tuple(compare(x,w) for x in basis)
            c=mv(inv,b)
            y=compare(w,w)
            residual=y-dot(b,c)
            assert residual>=0
            if residual:
                # One Schur step. Existing coordinates gain a trailing zero.
                G=tuple(row+(z,) for row,z in zip(G,b))+(b+(y,),)
                old=tuple(row+(F(0),) for row in inv)+((F(0),)*(len(c)+1),)
                v0=c+(F(-1),)
                inv=add(old,tuple(tuple(x*z for x in v0) for z in v0),F(1)/residual)
                basis.append(w)
                q.append(w)
                c=(F(0),)*len(c)+(F(1),)
            actions.append(c)
    r=len(basis)
    assert len(seen)<=1+p*r*(r+1)
    assert mul(G,inv)==eye(r)
    maps=[tp([c+(F(0),)*(r-len(c)) for c in actions[a::p]]) for a in range(p)]
    def word(w):
        x=eye(r)[0]
        for a in reversed(w):x=mv(maps[a],x)
        return x
    def prediction(v,w):return dot(word(v),mv(G,word(w)))
    return r,max(seen),len(seen),prediction

I=eye(2)
X=matrix([[0,1],[1,0]])
Z=matrix([[1,0],[0,-1]])
A=kron(X,I)
A2=kron(Z,I)
# Real rotation of the second lab by a conditional Y turn.
P=kron(I,Z)
Q=kron(Z,X)
B2=kron(I,X)
Id=eye(4)
def setting(c,s):
    # Second generator B = c I.Z + s Z.X. Its companion
    # B' = c I.X - s Z.Z is the other rotated axis.
    return add(scale(c,P),Q,s),add(scale(c,B2),kron(Z,Z),-s)
def check(U,C,expected=None):
    ask=oracle(U,C)
    r,h,k,predict=sparse(len(C),ask)
    if expected is not None:assert r==expected
    print('p=%d r=%d depth=%d entries=%d full-last=%d'%(len(C),r,h,k,len(C)**(2*h)))
    for t in range(25):
        w=tuple((t*j+3*j*j+t*t)%len(C) for j in range(h+1+t%6))
        v=tuple((2*t+j*j+j+1)%len(C) for j in range(len(w)))
        assert predict(w,v)==ask(w,v)
    return predict
if __name__=='__main__':
    check(eye(2),[I,Z],2)
    check(X,[I,Z],2)
    check(matrix([[F(3,5),F(4,5)],[-F(4,5),F(3,5)]]),[I,Z],4)
    check(Id,[Id,A,A2],4)
    base=[Id,P,B2]
    g=oracle(Id,base)
    cases=[(F(1),F(0)),(F(4,5),F(3,5)),(F(3,5),F(4,5)),(F(0),F(1))]
    for c,s in cases:
        B,D=setting(c,s)
        assert mul(B,B)==mul(D,D)==Id
        assert mul(B,D)==scale(-1,mul(D,B))
        C=[Id,A,A2,B,D]
        for i,j in product(range(5),repeat=2):
            assert tr(mul(tp(C[i]),C[j]))==4*(i==j)
        single=oracle(Id,[Id,B,D])
        for n in range(3):
            for w,v in product(product(range(3),repeat=n),repeat=2):
                assert single(w,v)==g(w,v)
        pred=check(Id,C,16)
        cross=pred((1,3),(3,1))/4
        assert cross==c*c-s*s
        comm=add(mul(A,B),mul(B,A),-1)
        assert tr(mul(tp(comm),comm))/4==2*(1-cross)
        print('c=%s s=%s order=%s commutator-square=%s'%(c,s,cross,2*(1-cross)))
    print('Exact real arithmetic. Eight reconstructions and 200 held-out comparisons matched.')
