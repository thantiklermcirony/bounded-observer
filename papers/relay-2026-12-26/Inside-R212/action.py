"""Algebraic controls on the four directional tests."""
import sympy as s
from itertools import combinations
G=s.diag(1,-1,-1,-1)
tau=s.eye(4)[:,0]
U=s.Matrix([[1,1,1,1],[1,-1,0,0],[0,0,1,0],[0,0,0,1]])
L=U.T*G
assert U.det()!=0
D=U*L
assert D.trace()==0
print('contact table', (L*U).tolist())
print('dilation characteristic polynomial', D.charpoly().as_expr())
# The induced infinitesimal map on all exterior powers.
def wedge_map(k):
    basis=list(combinations(range(4),k))
    t=s.symbols('t')
    T=s.eye(4)+t*D
    return s.Matrix([[T.extract(I,J).det().expand().coeff(t) for J in basis] for I in basis])
assert [wedge_map(k).nullspace()!=[] for k in range(1,5)]==[False]*3+[True]
print('ranks on degrees 1 to 4', [wedge_map(k).rank() for k in range(1,5)])
A=s.Matrix(5,4,lambda i,j:((i+2)**(j+1)+i*j)%17-8)
H=s.eye(5)+s.ones(5)
def kinetic(a):return (a.T*H*a*G).trace()/2
def top(a):return a[:4,:].det()
def degree2(a):return a[:2,:2].det()
def flux(l,a,u):
    h=s.symbols('h')
    return s.expand(l(a+h*a*u*tau.T)).coeff(h)-tau.dot(u)*l(a)
assert top(A)!=0
z=s.symbols('z')
miss=[]
for j in range(4):
    u=U[:,j]
    a=A+z*A*u*L[j,:]
    assert s.expand(flux(kinetic,a,u)-flux(kinetic,A,u))==0
    assert s.expand(flux(top,a,u))==0
    miss.append(s.expand(flux(degree2,a,u)).coeff(z))
assert any(miss)
print('flux slopes for an added 2x2 minor',miss)
print('all kinetic slopes zero, full alternating flux zero')
# A direction without a contact. Exact c=2 calculation.
for j in range(4):
    p=L[j,:].T
    assert p.dot(G*p)==0
    assert p.dot(s.diag(1,-1,-1,-4)*p)==(0 if j<3 else -3)
print('three common fronts pass, fourth gives 0 versus -3')
