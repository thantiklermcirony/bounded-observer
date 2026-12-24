"""Linearized mixed system and an invisible interaction, by exact arithmetic."""
from itertools import combinations
from sympy import Matrix, Rational, zeros, eye, diag, symbols, hessian, simplify
# On monomials of alternating field arguments rotations mix spatial
# columns, while the boost replaces v by b*u_i and u_i by v.
b = Rational(3,2)
for degree in range(5):
    basis = list(combinations(range(4),degree))
    ops = []
    for i,j in combinations(range(4),2):
        op = zeros(len(basis))
        for col,word in enumerate(basis):
            for pos,k in enumerate(word):
                if k not in (i,j):continue
                new = list(word)
                new[pos]=j if k==i else i
                if len(set(new))!=degree:continue
                factor = (b if k==i else 1) if i==0 else (1 if k==i else -1)
                inversions=sum(x>y for m,x in enumerate(new) for y in new[m+1:])
                op[basis.index(tuple(sorted(new))),col] += (-1)**inversions*factor
        ops.append(op)
    dim = len(basis)-Matrix.vstack(*ops).rank()
    assert dim==int(degree in (0,4))
    print("Number of columns",degree,"invariant dimension",dim)
# Evaluate a nonzero four-form and its first two derivatives at a test site.
cols = [Matrix(symbols(f'z{j}_:5')) for j in range(4)]
v,*u=cols
Z=Matrix.hstack(*cols)
w=symbols("w")    # value of the fifth field
S=diag(1,2,3,4,5)+Matrix.ones(5,5)
det=Z[:4,:].det()
A=w*det
Lagr=((v.T*S*v)[0]-b*sum((a.T*S*a)[0] for a in u))/2 + A
data=Matrix([[1,0,2,1],[0,2,1,0],[2,1,0,3],[1,2,3,0],[3,4,5,6]])
site={**dict(zip(Z,data)),w:2}
def at(expr):return expr.xreplace(site)
assert at(det)!=0
print("Force on field 5 with no potential =",at(Lagr.diff(w)))
assert at(Lagr.diff(w))==at(det)
def grad(x):return Matrix([Lagr.diff(z) for z in x])
for a in u:
    assert simplify(v.dot(grad(a))+b*a.dot(grad(v)))==0
K=S.inv()
hh=at(hessian(Lagr,Matrix.vstack(*cols)))
E=eye(5)
for n in (Matrix([1,0,0]),Matrix([0,1,0]),Matrix([0,0,1]),Matrix([2,3,-4])):
    proj=Matrix.vstack(*[i*E for i in n])
    D=hh[:5,5:]*proj
    U=proj.T*hh[5:,5:]*proj
    assert D!=zeros(5) and D+D.T==zeros(5)
    assert U==-b*n.dot(n)*S
    L=-K*D
    G=L.T*S*L-U
    B=Matrix.vstack(Matrix.hstack(L.T,G),Matrix.hstack(K,L))
    assert B**2==b*n.dot(n)*eye(10)
print("Boost currents exact. Four nonzero mixed blocks. All 10 x 10 wave squares exact.")
print("PASS")
