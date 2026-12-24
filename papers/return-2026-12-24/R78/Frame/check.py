"""R78 Frame. Scalar returns, ordered products, invariant form and calibration.
All values below are synthetic. No external input or network access.
"""
from math import acos, acosh, asinh, hypot, cosh, sinh, cos, sin, pi, log, sqrt
from itertools import product

import numpy as np
from scipy.linalg import expm
from flint import arb, arb_mat, ctx
import sympy as sy

ctx.prec = 200
xx = np.array([1.,0.,0.])
yy = np.array([0.,1.,0.])
zz = np.array([0.,0.,1.])
I = np.eye(2,dtype=complex)
X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.]).astype(complex)
S = np.stack([X,Y,Z])
eta = np.diag([1.,-1.,-1.,-1.])
rng = np.random.default_rng(7819)

def dot(p):
    return sum(v*A for v,A in zip(p,S))

def jump(axis,s,gain):
    assert abs(axis@axis-1)<2e-12
    return expm(((1-1j*gain)*s/2)*dot(axis))

def gen(v,g):
    x,y,z = v
    return np.array([[0,x,y,z],[x,0,-g*z,g*y],[y,g*z,0,-g*x],[z,-g*y,g*x,0]])

def coords(m):
    v=np.array([np.trace(a@m)/2 for a in [I,X,Y,Z]])
    assert max(abs(v.imag))<1e-10
    return v.real

def read(g):
    return coords(g@g.conj().T)[0]

def axis():
    r=rng.normal(size=3)
    return r/np.linalg.norm(r)

# Exact noncommuting bracket in arbitrary directions.
def exact(v,g):
    x,y,z=v
    return sy.Matrix([[0,x,y,z],[x,0,-g*z,g*y],[y,g*z,0,-g*x],[z,-g*y,g*x,0]])
x = sy.Matrix(sy.symbols('x:3'))
y = sy.Matrix(sy.symbols('y:3'))
g = sy.Symbol('g')
z = x.cross(y)
A = exact(x,g)
B = exact(y,g)
C = exact(z,g)
J = exact(z,1)-exact(z,0)
assert (A*B-B*A-2*g*C+(1+g**2)*J).expand()==sy.zeros(4)
assert A.T*sy.diag(1,-1,-1,-1)+sy.diag(1,-1,-1,-1)*A==sy.zeros(4)
print("Exact symbolic bracket and invariant form passed for arbitrary axes.")

count=0
for g in (-2.,-1.,-.4,0.,.5,1.,1.3):
    for _ in range(30):
        a,b,c=axis(),axis(),axis()
        s,t,u=rng.uniform(-1,1,3)
        F=jump(a,s,g)
        G=jump(b,t,g)
        H=jump(c,u,g)
        M=expm(gen(a,g)*s)
        assert np.max(abs(M.T@eta@M-eta))<1e-11
        assert np.max(abs(F@jump(a,-s,g)-I))<1e-12
        assert np.max(abs(F@jump(a,t,g)-jump(a,s+t,g)))<1e-12
        assert abs(read(F@G)-cosh(s)*cosh(t)-sinh(s)*sinh(t)*(a@b))<1e-11
        P=F@G@H
        v=coords(P@P.conj().T)
        assert np.max(abs(v-(M@expm(gen(b,g)*t)@expm(gen(c,g)*u))[:,0]))<1e-11
        count+=1
print(count,"independent Pauli and four-coordinate products, two-leg blindness and inversions passed.")

# Four scalar readings of a return attempted at four azimuths.
angles=[0,pi,pi/2,-pi/2]
def returns(a,b,r,k,psi,offset,eps,g,dark,slope):
    A=np.array([sin(a)*cos(psi),cos(a),sin(a)*sin(psi)])
    P=jump(A,k[0],g)@jump(yy,eps*b,g)
    def arm(phi):
        C=np.array([sin(k[1])*cos(phi+offset), eps*cos(k[1]), sin(k[1])*sin(phi+offset)])
        return dark+slope*read(P@jump(C,-r,g))
    return np.array([arm(phi) for phi in angles])

def quadrature(samples):
    z,w,p,m=samples
    return (w-z)+1j*(m-p)

def infer(samples,controls):
    h0,h1,h2=controls
    b=acosh((h2-h0)/(2*(h1-h0))-1)
    rise,fall=map(quadrature,samples)
    return b,np.angle(rise*fall.conjugate())/(2*b)

n=0
for b,g in product([.22,.4,log(2),.75],[-1.,-.75,-.1,0.,.5,1.]):
    for _ in range(8):
        a,psi,offset=rng.uniform([.3,-pi,-pi],[pi-.3,pi,pi])
        k=rng.uniform(.32,1.2,2)
        dark,slope=rng.uniform(-2,2),rng.uniform(.2,1.5)
        controls=[dark+slope*read(jump(yy,j*b,g)) for j in (0,1,2)]
        pair=[]
        for eps in (1,-1):
            r=rng.uniform(.25,1.)
            base,mult=rng.uniform(-2,2),rng.uniform(.2,1.5)
            raw=returns(a,b,r,k,psi,offset,eps,g,base,mult)
            expected=2*mult*sinh(k[0])*sinh(r)*sin(a)*sin(k[1])*np.exp(1j*(psi-offset+eps*g*b))
            assert abs(quadrature(raw)-expected)<1e-11
            # A reference drift by eps*h*b and gain g exactly imitate g-h.
            h=.47
            drift=returns(a,b,r,k,psi,offset+eps*h*b,eps,g,base,mult)
            twin=returns(a,b,r,k,psi,offset,eps,g-h,base,mult)
            assert max(abs(drift-twin))<1e-11
            pair.append(raw)
        br,found=infer(pair,controls)
        assert abs(found-g)<1e-10 and abs(br-b)<1e-10
        n+=1
print(n,"skew-frame gain recoveries, including separate affine readouts and drift rivals.")

# Exact nominal return formula, checked against direct matrices.
b=log(2)
r=acosh(25/16)
nominal=(b,acos(5/sqrt(41)))
for g in (-1,0,1):
    for eps in (1,-1):
        vals=returns(pi/2,b,r,nominal,0,0,eps,g,0,1)
        for phi,v in zip(angles,vals):
            assert abs(v-(1+(9/16)*(1-cos(phi-eps*b*g))))<1e-12
    vals=returns(pi/2,b,r,nominal,0,0,1,g,0,1)
    print('Gain %2d positive arm'%g,' '.join('%.8f'%v for v in vals))

def close(a,b,g):
    r=asinh(hypot(sinh(a),cosh(a)*sinh(b)))
    axis=np.array([sinh(a)*cos(g*b),cosh(a)*sinh(b),sinh(a)*sin(g*b)])/sinh(r)
    return jump(xx,a,g)@jump(yy,b,g)@jump(axis,-r,g)

for g in (-1.,0.,1.):
    L=close(b,b,g)
    assert np.max(abs(L@L.conj().T-I))<1e-12
    R=np.column_stack([coords(L@Q@L.conj().T)[1:] for Q in S])
    assert np.max(abs(R.T@R-np.eye(3)))<1e-12 and np.linalg.det(R)>.999999999
    for i,u in enumerate(np.eye(3)):
        for j,v in enumerate(np.eye(3)):
            w=read(jump(u,b,g)@L@jump(v,b,g))
            assert abs((w-cosh(b)**2)/sinh(b)**2-R[i,j])<1e-12
    print("Closed gain %2d rest %.8f R_yx %.8f R_zx %.8f"%(g,read(L),R[1,0],R[2,0]))
    if not g:
        assert abs(R[1,0]+9/41)<1e-11
    for a in (.02,.01,.005):
        G=close(a,a,g)
        RYX=coords(G@X@G.conj().T)[2]
        assert abs(-2*RYX/a**2-(1+g*g))<6*a*a

# Abelian azimuth drift ambiguity fails a closed-loop check if ONLY
# the return command is rotated. A rotation acting on every step survives.
for g,h in [(1.,.55),(-1.,-.47),(.2,-.36)]:
    guess=g-h
    n=np.array([4*cos(guess*b),5,4*sin(guess*b)])/sqrt(41)
    axis0=np.array([4*cos(g*b),5,4*sin(g*b)])/sqrt(41)
    L=jump(xx,b,g)@jump(yy,b,g)@jump(axis0,-r,g)
    F=jump(xx,b,guess)@jump(yy,b,guess)@jump(n,-r,guess)
    assert abs(read(L)-1)<1e-12 and abs(read(F)-1)<1e-12
    assert np.linalg.norm(coords(L@X@L.conj().T)-coords(F@X@F.conj().T))>.01
    for _ in range(12):
        u=axis()
        t=rng.uniform(-1,1)
        extra=expm(.5j*h*t*dot(u))
        assert np.max(abs(jump(u,t,g)@extra-jump(u,t,guess)))<1e-12
print("27 closed orientation readings, 9 small triangles and exact drift equivalences checked.")

# Deterministic scalar error around nominal unscaled readings.
eps=arb(1)/10000
b0=arb(2).log()
ratio=(arb(9)/8+arb(0,2*eps))/(arb(1)/4+arb(0,2*eps))
best=(ratio/2-1).acosh()
turn=2*(2*arb(2).sqrt()*eps/(arb(9)/8)).asin()
err=(turn+2*abs(best-b0))/(2*best)
assert best>arb('.690') and best<arb('.697')
assert 2*b0+turn<arb.pi()/2
assert turn<arb('.000503') and err<arb('.0047')
print("Absolute error 0.0001 per nominal scalar. Recovered length in (0.690,0.697).")
print("Combined phase error below 0.000503. Gain error below 0.0047 for |gain| <= 1.")

# Proper two-coordinate half-turns already eliminate every angular
# coefficient in d != 3. Count the unrestricted pairs for one fixed axis.
for d in range(2,13):
    def keep(i,j):
        for p in range(d):
            for q in range(p):
                flip=lambda a: -1 if a in (p,q) else 1
                if flip(0)!=flip(i)*flip(j):
                    return False
        return True
    allowed=[(i,j) for i in range(d) for j in range(i+1,d) if keep(i,j)]
    assert allowed==([(1,2)] if d==3 else [])
print("Half-turn test in dimensions 2 to 12. Only d=3 retains one skew coefficient.")

# Verify the two-way effect bound including the excess witness.
for g in [sy.Rational(i,10) for i in range(-30,31)]:
    if g**2>1:
        e=(g**2-1)/(2*(g**2+1))
        assert 0<e<sy.Rational(1,2)
        assert (1/ sy.Integer(2)+e)**2<sy.Rational(1,4)+g*g*e*(1-e)
    else:
        for i in range(41):
            e=sy.Rational(i,80)
            assert (1/sy.Integer(2)+e)**2>=sy.Rational(1,4)+g*g*e*(1-e)
    if g!=0:
        assert (g**2<=1 and (1/g)**2<=1)==(abs(g)==1)
print("61 exact signed gains. Inverse joint range and excess witness passed.")

# Independent interval computation of the three exact frame products.
def ball_jump(axis,s,g):
    q=(g*s).cos()
    h=(g*s).sin()
    c=s.cosh()
    u=s.sinh()
    x,y,z=axis
    J=[[0,-z,y],[z,0,-x],[-y,x,0]]
    W=[c]+[u*t for t in axis]
    for i in range(3):
        W.append(u*axis[i])
        for j in range(3):
            W.append(q*int(i==j)+(c-q)*axis[i]*axis[j]+h*J[i][j])
    return arb_mat(4,4,W)

for g in (-1,0,1):
    p=arb(41).sqrt()
    r0=(arb(25)/16).acosh()
    n=[4*(b0*g).cos()/p,5/p,4*(b0*g).sin()/p]
    F=ball_jump([1,0,0],b0,g)*ball_jump([0,1,0],b0,g)*ball_jump(n,-r0,g)
    for i in range(4):
        assert abs(F[i,0]-int(i==0))<arb('1e-50')
    target_y=-arb('0.39671434') if g else -arb(9)/41
    target_z=-g*arb('0.10295051')
    assert abs(F[2,1]-target_y)<arb('0.00000001')
    assert abs(F[3,1]-target_z)<arb('0.00000001')
    print('Arb gain %2d R_yx'%g,F[2,1].str(12),'R_zx',F[3,1].str(12))

# Exact seven-dimensional cross-product countermodel.
dim=7
basis=[sy.eye(dim)[:,i] for i in range(dim)]
K=[sy.zeros(dim) for _ in basis]
for k in range(dim):
    i,j,l=k,(k+1)%dim,(k+3)%dim
    for m,n,p in ((i,j,l),(j,l,i),(l,i,j)):
        K[m][p,n]=1
        K[m][n,p]=-1

def op(v):
    return sum([k*a for k,a in zip(K,v)],sy.zeros(dim))

for a,A in zip(basis,K):
    assert A.T==-A and A*a==sy.zeros(dim,1)
    for b,B in zip(basis,K):
        assert A*b==-B*a
        assert A*B+B*A==a*b.T+b*a.T-2*(a.dot(b))*sy.eye(dim)

count=0
for a,A in zip(basis,K):
    for b,B in zip(basis,K):
        if a==b:
            continue
        c=A*b
        C=op(c)
        D=a*b.T-b*a.T+A*B-B*A-2*C
        assert D*a==-2*b and D*b==2*a
        for u in basis:
            if a.dot(u) or b.dot(u) or c.dot(u):
                continue
            assert D*u==-4*C*u and C*A*u==-B*u and A*C*u==B*u
            assert D*A*u-op(D*a)*u-A*D*u==10*B*u and B*u!=sy.zeros(dim,1)
            count+=1
print("Dimension 7. All 49 polarized identities passed. Defect exactly 10 in",count,"closed-motion tests.")


