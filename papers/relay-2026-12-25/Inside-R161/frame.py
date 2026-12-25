"""Matched-path algebra on two qubits. Exact Gaussian integers as pairs."""
from fractions import Fraction


def addg(a, b):
    return (a[0]+b[0], a[1]+b[1])


def mulg(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def total(it):
    s = (0, 0)
    for z in it:
        s = addg(s, z)
    return s


def mat(f):
    return tuple(tuple(f(i,j) for j in range(4)) for i in range(4))


def tensor(a,b):
    return mat(lambda i,j: mulg(a[i//2][j//2], b[i%2][j%2]))


def linear(*terms):
    return mat(lambda i,j: total(mulg((Fraction(x),0), a[i][j])
                                  for x,a in terms))


def product(a,b):
    return mat(lambda i,j: total(mulg(a[i][k],b[k][j]) for k in range(4)))


def star(a,b):
    c = linear((1,product(a,b)),(-1,product(b,a)))
    return mat(lambda i,j: mulg((0,-1),c[i][j]))


def jet(B, axes):
    return [star(c,B) for c in axes]


o, u, m = (0,0), (1,0), (-1,0)
I = ((u,o),(o,u))
X = ((o,u),(u,o))
Y = ((o,(0,-1)),((0,1),o))
Z = ((u,o),(o,m))
axes = [tensor(X,I), tensor(Z,I)]
N = tensor(I,Z)
zero = mat(lambda i,j: o)


def recover(B):
    y = jet(B,axes)
    z = jet(B,y)
    r = linear(*[(Fraction(1,2),star(h,c)) for h,c in zip(y,axes)])
    tr = linear((2,r), *[(Fraction(1,2),star(star(r,c),c)) for c in axes])
    assert tr == linear(*[(1,product(product(c,r),c)) for c in axes])
    p = linear((Fraction(1,4),tr), (Fraction(1,2),r))
    mass = linear((Fraction(1,4),r), (Fraction(-1,2),p))
    k = linear((1,p),(1,mass))
    assert all(star(star(mass,c),c)==linear((-4,mass)) for c in axes)
    assert jet(k,axes) == y
    return p, mass, y, z, [a==b for a,b in zip(jet(k,y),z)]


assert recover(N)[:2] == (zero,zero)
assert recover(N) == recover(zero)
print('Commuting two-level spectator. Both jets unchanged.')
P = linear((2,axes[0]),(-1,axes[1]))
M = linear((3,tensor(Y,I)))
K = linear((1,P),(1,M))
good = recover(linear((1,K),(1,N)))
assert good[:2] == (P,M) and good[-1] == [True,True]
assert good == recover(K)
print('Shift (2,-1) and mass 3Y recovered. Both second-jet checks pass.')
K = tensor(Y,X)
bare = recover(K)
bad = recover(linear((1,K),(1,N)))
assert bare[:3] == bad[:3] and bad[:2] == (zero,K)
assert bare[-1] == [True,True] and bad[-1] == [False,False]
print('Noncommuting extra motion. First jets equal, both second-jet checks fail.')
print('PASS')
