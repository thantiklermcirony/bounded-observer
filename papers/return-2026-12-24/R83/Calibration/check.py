"""Calibration independent of entangled inputs. Exact 4D one-down algebra."""
import sympy as s
I = s.eye(4)
j, r, Q = s.I, s.sqrt(2), s.Rational
h = s.Symbol('h', real=True)
gates = [(1,4)]*6 + [(2,3)]*2 + [(1,3)] + [(2,4)]*7
p = (2-r)/4
Z = s.Matrix([1,1,-1,-1])/2
u = s.ones(4,1)/2
B = s.Matrix([0,0,1,-1])/r
A = s.Matrix([1,-1,0,0])/r
M = (u*u.T+Z*Z.T)/2
H = s.Matrix([[1,1],[1,-1]])/r
x = s.kronecker_product(H,H,H,H)
embed = s.eye(16)[:,[8,4,2,1]]
keep = x[[0,3,12,15],:]*embed
assert keep.T*keep == M
# Pull the measurement back through sixteen independent, identical channels.
def pull(E):
    for a,b in reversed(gates):
        P = s.eye(4)
        P.row_swap(a-1,b-1)
        E = ((1-p)*E+p*(P*E*P)+j*r*h*(P*E-E*P)/4).applyfunc(s.expand)
    return E

W = pull(Z*Z.T)
assert s.expand(W.trace())==1 and (W*u).applyfunc(s.expand)==s.zeros(4,1)
events = [s.expand((Q(1,4)+W[i,i])/2) for i in range(4)]
C = s.expand((events[2]+events[3]-events[0]-events[1])/2)
F = s.expand((B.T*W*B)[0])
assert s.expand(Q(1,4)-C - (1-F+(A.T*W*A)[0])/4) == 0
for sign in (-1,1):
    assert W.subs(h,sign).applyfunc(s.expand)==B*B.T
assert C.subs(h,0)==0
assert all(s.expand(v.subs(h,0))==Q(1,4) for v in events)
print("one-down inputs: ideal equal-pair events", [v.subs(h,1) for v in events])
print("contrast polynomial", C)
print("deficit quotient", s.div(Q(1,4)-C,1-h*h,h))
v = h**2
assert s.expand(256*C-(9*v**6-51*v**5+46*v**4+86*v**3-23*v**2-3*v))==0

# Full 16-state preparation, measurement and spin-block checks.
D = s.eye(16)
tensor = s.kronecker_product
def simp(m):
    return m.applyfunc(s.expand)
def same(m,n):
    assert simp(m-n)==s.zeros(m.rows,m.cols)
def ket(i):
    return D[:,i]
def project(v):
    return v*v.H
def mixture(indices):
    return sum((project(ket(i)) for i in indices),s.zeros(16))/len(indices)

S = (I[:,1]-I[:,2])/r
T = (I[:,1]+I[:,2])/r
up,down = I[:,0],I[:,3]
# Full input operators at m=1 and m=0.
L,R,Y = mixture([8,4]),mixture([2,1]),mixture([5,6,9,10])
Mx = x.T*4*mixture([0,3,12,15])*x
Mz = 4*mixture([0,3,12,15])
same(2*L,project(embed*A)+project(embed*(u+Z)/r))
same(2*R,project(embed*B)+project(embed*(u-Z)/r))
same(embed.T*Mx*embed,M)
SS,AS,BS = tensor(S,S),tensor(S,T),tensor(T,S)
tt=tensor(T,T)
z0=(ket(3)-ket(12))/r
u0=(ket(3)+ket(12)+2*tt)/s.sqrt(6)
r0=(ket(3)+ket(12)-tt)/s.sqrt(3)
basis = s.Matrix.hstack(SS,AS,BS,z0,u0,r0)
same(basis.T*basis,s.eye(6))
same(4*Y,project(SS)+project(AS)+project(BS)+project(tt))
same(tt,(r*u0-r0)/s.sqrt(3))
same(basis*basis.T*Mz*basis*basis.T,project(z0)+project((u0+r*r0)/s.sqrt(3)))
same(4*Y+project(z0)+project((u0+r*r0)/s.sqrt(3)),basis*basis.T)
# Verify that A,B,Z in the two magnetic subspaces have consistent lowering.
lower=s.zeros(16)
for i in range(16):
    for b in (1,2,4,8):
        if not i & b:
            lower[i+b,i]=1
for before,after in [(A,-AS),(B,-BS),(Z,-z0)]:
    same(lower*embed*before,r*after)
same(lower*embed*u,s.sqrt(6)*u0)
print("PASS full spin blocks, product inputs, local x and z effects and lowering")

def perm(a,b):
    return D[:,[i ^ ((1<<(4-a))|(1<<(4-b))) if ((i>>(4-a))^(i>>(4-b)))&1
                 else i for i in range(16)]]
def word(counts):
    U=D
    for pair,n in zip([(1,4),(2,3),(1,3),(2,4)],counts):
        U=simp((D+(((1+j)/r)**(n%8)-1)*(D-perm(*pair))/2)*U)
    same(U.H*U,D)
    return U
def event(U,src,meas):
    return s.expand((meas*U*src*U.H).trace())
def test(U):
    l,b,y = event(U,L,Mx),event(U,R,Mx),event(U,Y,Mz)
    f,k,a=[event(U,project(i),project(o)) for i,o in [(BS,z0),(SS,SS),(AS,z0)]]
    w = s.expand(s.Abs(1-(r0.T*U*r0)[0].expand())**2)
    assert s.simplify(1+6*y-10*(b-l) - ((1-f)+(1-k)+4*a+w/3))==0
    return l,b,y,f,k
good=word((6,2,1,7))
bad=word((6,2,-1,-3))
assert test(good)==(Q(1,8),Q(3,8),Q(1,4),1,1)
assert test(bad)==(Q(1,8),Q(3,8),Q(1,2),1,Q(1,4))
print("E12, E34, H, F, K")
print("ideal",test(good))
print("sign trap",test(bad))
# Random swaps with the same single-gate exchange probability.
dist={5:Q(1,4),6:Q(1,4),9:Q(1,4),10:Q(1,4)}
for a,b in gates:
    nxt={}
    for i,mass in dist.items():
        l=list(perm(a,b)[:,i]).index(1)
        for k,q in [(i,1-p),(l,p)]:
            nxt[k]=s.expand(nxt.get(k,0)+q*mass)
    dist=nxt
assert sum(dist.values())==1
print("random E12, E34, H, loss",Q(1,4),Q(1,4),dist[3]+dist[12],1+6*(dist[3]+dist[12]))

# Product decompositions and independent-axis measurement.
same_in,opp_in = s.zeros(4),s.zeros(4)
for pauli in [s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-j],[j,0]]),s.diag(1,-1)]:
    same_in+=(I+tensor(pauli,pauli))/12
    opp_in+=(I-tensor(pauli,pauli))/12
same(same_in,(I-project(S))/3)
same(2*opp_in-same_in,project(S))
same(3*same_in,I-project(S))
blank=I/4
for n in [project(S),same_in,opp_in,blank]:
    t=(project(S)*n).trace()
    observed=event(good,tensor(n,blank),tensor(s.diag(1,0,0,1),I))
    assert observed==Q(1,2)-(t-Q(1,4))/3
print("PASS product sources, local measurement, mixed blank calibration",Q(7,12),Q(5,12))
