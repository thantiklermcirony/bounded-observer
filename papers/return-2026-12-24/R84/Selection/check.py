"""Exact angular reduction for six nonnegative exchange coefficients."""
import sympy as s
from itertools import combinations

I=s.eye(16)
rt=s.sqrt
Q=s.Rational
def P(a,b):
    stride=(1<<(4-a))+(1<<(4-b))
    return I[:,[i^stride if ((i>>(4-a))^(i>>(4-b)))&1 else i for i in range(16)]]
def equal(x,y):
    assert (x-y).applyfunc(s.expand)==s.zeros(x.rows,x.cols)
def block(frame):
    return (frame.T*M*frame).applyfunc(s.expand)

e,f,d,x,y,z=s.symbols('e f d x y z', real=True)
# Hadamard coordinates. x mixes A,B. y mixes A,Z. z mixes B,Z.
coeff={(1,2):e,(3,4):f,(1,3):d+x+y+z,(1,4):d-x+y-z,
       (2,3):d-x-y+z,(2,4):d+x-y-z}
M=sum((w*(I+P(*edge)) for edge,w in coeff.items()),s.zeros(16))
A,B,Z=s.Matrix([1,-1,0,0])/rt(2),s.Matrix([0,0,1,-1])/rt(2),s.Matrix([1,1,-1,-1])/2
E=I[:,[8,4,2,1]]
one=E*s.Matrix.hstack(A,B,Z)
two=I[:,0]
S=(s.eye(4)[:,1]-s.eye(4)[:,2])/rt(2)
T=(s.eye(4)[:,1]+s.eye(4)[:,2])/rt(2)
SS=s.kronecker_product(S,S)
R0=(I[:,3]+I[:,12]-s.kronecker_product(T,T))/rt(3)
zero=s.Matrix.hstack(SS,R0)
for V in (zero,one,two):
    equal(M*V,V*block(V))
    equal(V.T*V,s.eye(V.cols))
    print(block(V))

# Check completeness by magnetic lowering, not by a sampled time evolution.
lower=s.zeros(16)
for j in range(16):
    for bit in (1,2,4,8):
        if not j&bit:
            lower[j+bit,j]=1
equal(M*lower,lower*M)
bases=[]
for spin,frame in enumerate([zero,one,two]):
    v=frame
    for n in range(2*spin+1):
        bases.append(v)
        equal(M*v,v*block(frame))
        if n<2*spin:
            v=lower*v/rt((n+1)*(2*spin-n))
whole=s.Matrix.hstack(*bases)
equal(whole.T*whole,I)
equal(whole*whole.T,I)
print("All 16 states accounted for, including lowered multiplets.")

def at(fra):
    return {f:fra,d:fra,e:0,x:0,y:0,z:fra/2 if fra==3 else fra}
bal=block(one).subs(f,d)
assert s.expand((bal**2)[1,1]-(bal**2)[2,2]) == 4*x**2-8*y**2
tot=5*d+e
# Stronger endpoint exclusion: the J=0 matrix lies strictly below the top.
# det(2M I-B0) = (4d+2e)6d-12x², positive since |x| ≤ d and d>0.
assert s.expand((2*tot*s.eye(2)-block(zero).subs(f,d)).det())==24*d**2+12*d*e-12*x**2
assert s.expand(block(zero).subs(f,d).trace()) == 2*tot
assert s.expand((3*d/2-1)**2-(4*d+2*e+Q(1,4)))==s.expand((9*d-1)*(d-3)/4-2*e)
print("Moment, trace, strict top determinant and threshold identities passed.")

# Verify both attaining designs. In both the two populated J=1 eigenmodes
# accumulate a relative minus sign, independent of incoming radial shape.
for delta in (Q(3,4),s.Integer(3)):
    plug=at(delta)
    table=[coeff[p].subs(plug)*2 for p in combinations(range(1,5),2)]
    J=block(one).subs(plug)
    J0=block(zero).subs(plug)
    J2=block(two).subs(plug)[0]
    m=6*delta
    g=rt(m)
    assert all(w>=0 for w in table)
    assert J[1:3,1:3]==s.Matrix([[m,g],[g,m]])
    assert J[0,1]==J[0,2]==J0[0,1]==0
    for sign in (-1,1):
        v=s.Matrix([0,1,sign])/rt(2)
        equal(J*v,(m+sign*g)*v)
        assert s.expand((g+sign*Q(1,2))**2-Q(1,4))==m+sign*g
    assert min(m-g,J[0,0],J0[0,0],J0[1,1],J2)>=Q(3,4)
    gap=rt(J2+Q(1,4))-rt(J0[1,1]+Q(1,4))
    print("Triplet weights 12,13,14,23,24,34", table, "total",sum(table))
    print("J=1 active eigenvalues",m-g,m+g,"spectator index difference",gap)
    if delta==3:
        assert gap==2 and sum(table)==30
    else:
        assert 0<gap<2 and sum(table)==Q(15,2)
