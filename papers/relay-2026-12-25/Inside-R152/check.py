"""Exact arithmetic. No experimental records."""
import sympy as sy
from itertools import combinations
z=sy.symbols('z')
def grid(n,mode):
    x=[1+sy.Rational(i+1,2*n+1) for i in range(2*n)]
    y=[1/t if mode!='parabola' else (3-t)**2 for t in x]
    if mode=='one':
        y[1]+=sy.Rational(1,32*(2*n+1)**2)
    convex(x,y)
    return x,y
def convex(x,y):
    w=[(b-a)/(v-u) for u,v,a,b in zip(x,x[1:],y,y[1:])]
    assert all(a<b<0 for a,b in zip(w,w[1:]))
def table(x,y,k):
    return sy.Matrix(k,len(x)-k,lambda i,j:(y[i]-y[k+j])/(x[k+j]-x[i]))
def lift(x,y,cap):
    # Interpolate the whole graph even when some row coefficients vanish.
    k=cap+1
    A=table(x,y,k)
    assert A.rank()<=cap
    c=A.T.nullspace()[0]
    basis=[c[i]*sy.prod(z-x[j] for j in range(k) if j!=i) for i in range(k)]
    Q=sy.Poly(sum(basis),z)
    P=sy.Poly(sum(y[i]*basis[i] for i in range(k)),z)
    assert all(P.eval(a)==b*Q.eval(a) for a,b in zip(x,y))
    G=P.gcd(Q)
    P,Q=P.exquo(G),Q.exquo(G)
    m=max(P.degree(),Q.degree())
    bad={i for i,(a,b) in enumerate(zip(x,y)) if P.eval(a)!=b*Q.eval(a)}
    assert 1<=m<=cap-G.degree() and len(bad)<=G.degree()
    return P.as_expr()/Q.as_expr(),bad
def passes(x,y,r,s):
    assert len(x)>=r*s+2
    f,F=lift(x,y,r)
    g,G=lift(y,x,s)
    assert sy.cancel(g.subs(z,f)-z)==0
    assert F==G and len(F)<min(r,s)
    return F
def four(x,y,J):
    return sy.Matrix([[1,x[i],y[i],x[i]*y[i]] for i in J]).det()
def best(x,y):
    return max(sum(four(x,y,I+(j,))==0 for j in range(len(x)))
               for I in combinations(range(len(x)),3))
for n in range(3,11):
    ranks=[]
    for mode,expected in [('shell',(1,1)),('one',(2,2)),('parabola',(2,n))]:
        x,y=grid(n,mode)
        a,b=table(x,y,n),table(y,x,n)
        assert all(t>0 and t*u==1 for t,u in zip(a,b))
        v=a.rank(),b.rank()
        assert v==expected
        ranks.append(v)
        if mode!='parabola':
            assert passes(x,y,2,2)==({1} if mode=='one' else set())
        elif n==3:
            assert best(x[:5],y[:5])==3
            assert all(table(x[:5],y[:5],k).rank()<=2 and
                       table(y[:5],x[:5],k).rank()<=2 for k in range(1,5))
            f,exc=lift(x,y,2)
            assert not exc and sy.cancel(f-(3-z)**2)==0
    print('per side',n,'shell, one change, parabola',ranks)
for r,s in [(1,1),(1,4),(2,2),(2,3),(3,2),(3,3),(3,4),(4,4)]:
    N=r*s+2
    x=[sy.Integer(i+1) for i in range(N)]
    for off in [list(range(min(r,s)-1)),list(range(N-min(r,s)+1,N)),
                list(range(N//2,N//2+min(r,s)-1))]:
        y=[1/t+int(i in off)*sy.Rational(1,10*N**3) for i,t in enumerate(x)]
        convex(x,y)
        assert passes(x,y,r,s)==set(off)
        if (r,s)==(2,2):
            assert best(x,y)==5
        if (r,s)==(4,4):
            assert max(table(x,y,k).rank() for k in range(1,N))==4
            assert max(table(y,x,k).rank() for k in range(1,N))==4
    print('caps',r,s,'sites',N,'exceptions',len(off),'at front, back and middle')
print('PASS')
