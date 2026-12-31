"""Exact comparison histories over the Gaussian rationals. Python 3.10+, stdlib."""
from fractions import Fraction as F
from itertools import product
if not __debug__:
    raise SystemExit("Use assertions.")


def plus(x,y):
    return x[0]+y[0],x[1]+y[1]


def times(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def sumc(z):
    a = (F(0),F(0))
    for v in z:
        a = plus(a,v)
    return a


def table(n,fun):
    return [[fun(i,j) for j in range(n)] for i in range(n)]


def matrix(a):
    return [[(F(int(z.real)),F(int(z.imag))) for z in row] for row in a]


def scale(c,a):
    return table(len(a),lambda i,j:times((F(c),0),a[i][j]))


def add(a,b):
    return table(len(a),lambda i,j:plus(a[i][j],b[i][j]))


def mul(a,b):
    return table(len(a),lambda i,j:sumc(times(a[i][k],b[k][j]) for k in range(len(a))))


def tensor(a,b):
    n = len(b)
    return table(len(a)*n,lambda i,j:times(a[i//n][j//n],b[i%n][j%n]))


def tr(a):
    r,s = sumc(a[i][i] for i in range(len(a)))
    assert not s
    return r


def g(a,b):
    return tr(mul(a,b))


def fork(a,b,s):
    return scale(F(1,4),add(add(scale(tr(b),a),scale(tr(a),b)),
                             scale(s,add(mul(a,b),mul(b,a)))))


def sign(a,b):
    return add(fork(a,b,1),scale(-1,fork(a,b,-1)))


def tree(a,b,c,d):
    # Enumerate the eight joint histories, without normalizing intermediate outputs.
    data = {(s,t,u):tr(fork(fork(a,b,s),fork(c,d,t),u))
            for s,t,u in product((1,-1),repeat=3)}
    assert min(data.values())>=0 and sum(data.values())==1
    return sum(s*t*u*p for (s,t,u),p in data.items()),data


def fit(B,T):
    # Solve Gram times coefficients = observed triple means by exact row reduction.
    n = len(B)
    rows = [[g(p,q) for q in B]+[g(p,T)] for p in B]
    for k in range(n):
        diag=rows[k][k]
        assert diag>0
        rows[k]=[x/diag for x in rows[k]]
        for i in range(n):
            if i!=k:
                rows[i]=[x-rows[i][k]*y for x,y in zip(rows[i],rows[k])]
    P = scale(0,T)
    for b,row in zip(B,rows):
        P = add(P,scale(row[-1],b))
    R=add(T,scale(-1,P))
    assert all(g(R,b)==0 for b in B)
    assert g(T,T)==g(P,P)+g(R,R)
    return g(P,P),g(R,R),R

z = matrix([[1,0],[0,0]])
o = matrix([[0,0],[0,1]])
p = scale(F(1,2),matrix([[1,1],[1,1]]))
i = scale(F(1,2),matrix([[1,-1j],[1j,1]]))
r = matrix([[0,-1],[1,0]])
a,b = tensor(z,z),tensor(p,p)
T=sign(a,b)
value,data=tree(a,b,a,b)
assert g(T,T)==value==F(5,32)
print('Four inputs 00, ++, 00, ++. Three signs in order left, right, root.')
for k,v in data.items():
    print(''.join('+' if s==1 else '-' for s in k),v)
print('Signed four-input mean',value)
for name,L,visible,gap in [('real or restricted complex',[z,o,p],F(9,64),F(1,64)),
                           ('full complex',[z,o,p,i],F(5,32),F(0))]:
    B=[tensor(x,y) for x,y in product(L,repeat=2)]
    # Positive pivots in fit certify an independent list.
    seen,missing,D=fit(B,T)
    assert (seen,missing)==(visible,gap)
    assert D==scale(F(1,16) if gap else 0,tensor(r,r))
    print(name,'basis',len(B),'visible',seen,'residual',missing)
    if gap:
        # One new direction, orthogonal to all nine. A positive normalized
        # returned branch already makes ten independent input states.
        W=fork(a,b,-1)
        assert tr(W)==F(3,8)
        W=scale(1/tr(W),W)
        assert fit(B,W)[1]==F(1,36)
        assert fit(B+[W],T)[1]==0
        print('First minus probability 3/8. Normalized survivor residual 1/36.')
        print('After including this state in the basis, signed residual 0.')
    W0=scale(F(1,4),matrix([[int(i==j) for i in range(4)] for j in range(4)]))
    assert g(W0,W0)==F(1,4) and all(g(W0,h)==F(1,4) for h in B)
    assert g(W0,W0)==g(scale(F(1,2),add(z,o)),scale(F(1,2),add(z,o)))**2
print('Neutral self-mean 1/4 in both models. The neutral test alone misses the extra direction.')
