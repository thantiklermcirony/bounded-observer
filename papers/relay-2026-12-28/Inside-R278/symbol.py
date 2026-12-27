"""Small exact check of the partial traces, with unnormalized integer Pauli columns."""
from sympy import Matrix, eye, I, zeros, kronecker_product as kron, Rational
def tr(M):return M[:8,:8]+M[8:,8:]
P=[eye(2),Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),Matrix.diag(1,-1)]
def act(i,j):return kron(P[i].conjugate(),P[j],eye(4))
def add(ts):return sum(ts,zeros(16,16))
v=Matrix([1,0,0,1])
# Below e,f,t have squared norms 2,6,12 respectively.
e=kron(v,eye(4)[:,0])
f=sum((act(0,i)@kron(v,eye(4)[:,i]) for i in range(1,4)),zeros(16,1))
S=Matrix.hstack(e,f)
T=[]
for i,j,k in [(2,3,1),(3,1,2),(1,2,3)]:
    B=act(k,0)
    t=(3*I*(act(i,j)-act(j,i))/2+B)@f
    T.append(Matrix.hstack(B@S,t))
V=Matrix.hstack(S,*T)
assert V.H@V==Matrix.diag(2,6,2,6,12,2,6,12,2,6,12)
def block(i,j):return add(t[:,i]@t[:,j].H for t in T)
for i in range(2):
    assert tr(block(i,2))==zeros(8)
    for j in range(2):
        assert tr(block(i,j))==3*tr(S[:,i]@S[:,j].H)
P0=e@e.H/2+f@f.H/6
Pi=eye(8)-2*tr(P0)
assert Pi@Pi==Pi and Pi.trace()==4
P2=eye(16)-P0-block(0,0)/2-block(1,1)/6-block(2,2)/12
assert tr(block(2,2)/12)==Rational(3,4)*Pi
assert tr(P2)==Rational(5,4)*Pi
assert P2@P2==P2 and P2.trace()==5
print('Exact complex arithmetic. Eleven orthogonal columns, all partial traces and ranks passed.')
