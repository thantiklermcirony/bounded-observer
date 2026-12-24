"""A two-group, product-state certificate with no spectator-phase cost."""
import sympy as s
from itertools import product
I=s.eye(4)
P=I[:,[0,2,1,3]]
S,T=(I-P)/2,(I+P)/2
K=s.kronecker_product
X,Y,Z=s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)
A=sum(((I-K(i,i))/12 for i in [X,Y,Z]),s.zeros(4))
B=sum(((I+K(i,i))/12 for i in [X,Y,Z]),s.zeros(4))
assert A==S/2+T/6 and B==T/3 and 2*A-B==S
plus=(2*K(A,A)+K(B,B))/3
minus=(K(A,B)+2*K(B,A))/3
assert plus.trace()==minus.trace()==1
assert 6*(plus-minus)==K(S,S)-K(B,S)
effect=sum((K(I+K(i,i),I+K(j,j))/36 for i,j in product([X,Y,Z],repeat=2)),s.zeros(16))
assert effect==4*K(T,T)/9
print("PASS exact preparations, mixed groups and nine independent readout axes")
# On SS,BS,SB,BB input populations under independent pair twirls.
# Each column below is a mixture of those populations.
U=s.Matrix([[1,0],[1,2]])/2
transition=K(U,U)
assert transition.det()!=0
signed=transition.inv()*s.Matrix([1,0,-1,0])
assert signed==s.Matrix([4,-2,-4,2])
assert sum(abs(v) for v in signed)==12
print("Unique coefficients AA, AB, BA, BB",list(signed))
# For the integer design, verify both spin-sector actions and rates directly.
E=s.eye(16)
def sw(a,b):
    v,w=1<<(4-a),1<<(4-b)
    return E[:,[n^v^w if bool(n&v)!=bool(n&w) else n for n in range(16)]]
M=sum((z*(E+sw(a,b)) for z,a,b in [(1,1,2),(2,1,3),(2,2,3),(1,3,4)]),s.zeros(16))
vals=list(M.eigenvals())
modes={}
for v in vals:
    G=E
    for w in vals:
        if w!=v:
            G=(G*(M-w*E)).applyfunc(s.expand)
    G=G*s.radsimp(1/s.prod(v-w for w in vals if w!=v)).expand()
    modes[v]=G.applyfunc(s.expand)
assert sum(modes.values(),s.zeros(16))==E
# TT readout is insensitive to phases multiplying SS, R0, A or spin two.
# At this tuning the two active eigenmodes have opposite phases.
Q=s.zeros(16)
for v,G in modes.items():
    if v in [s.Integer(6),s.Integer(8),s.Integer(12)]:
        assert G*effect==effect*G
    Q+=(-1 if v==8+2*s.sqrt(2) else 1)*G
Q=Q.applyfunc(s.simplify)
assert (Q.T*Q).applyfunc(s.expand)==E
def read(rho):
    return s.simplify((effect*Q*rho*Q.T).trace())
h,j=read(plus),read(minus)
assert read(K(S,S))==0 and read(K(B,S))==s.Rational(4,9)
assert s.simplify(1+s.Rational(27,2)*(h-j))==0
print("Ideal six terms h+ =",h,"h- =",j,"error sum =",1+s.Rational(27,2)*(h-j))
print("Identity h+ =",s.simplify((effect*plus).trace()),"h- =",s.simplify((effect*minus).trace()))
