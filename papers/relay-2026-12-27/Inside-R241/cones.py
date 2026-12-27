"""Independent pointwise and spectral checks for Determinant.md."""
import sympy as s
import numpy as np
x,y,h,j,A,B,D,c=s.symbols('x y h j A B D c')
R=s.Matrix([[(A-c)*x*x+B*y*y,-c*x*y],[-c*x*y,B*x*x+(D-c)*y*y]])
assert s.expand(R.det()-((A-c)*B*x**4+(D-c)*B*y**4+
    ((A-c)*(D-c)+B**2-c**2)*x*x*y*y))==0
p,r,t=s.symbols('p r t')
P=s.Matrix([[p,r],[r,t]])
v=s.Matrix([h,j])
g=s.Matrix([x,y])
H=g*v.T+v*g.T
assert s.expand(s.trace(P*H)**2-4*P.det()*H.det()-4*g.dot(P*g)*v.dot(P*v))==0
print('Rank polynomial and polarized Hessian identity verified symbolically.')
rng=np.random.default_rng(241)
dot=lambda a,b:a[0]*b[0]-a[1:]@b[1:]
def quad(k,U,v):
    l=dot(k,k)
    p=k[1:3]
    g=np.array([dot(row,k) for row in signals])
    return (l*((a*L*L+K)@(U*U)+K*v@G@v)+K*((p@p)*(U@U)
        +2*(p@U)*(g@G@v)+(g@G@g)*(v@G@v)))
def block(k):
    cols=np.eye(4)
    def q(w):return quad(k,w[:2],w[2:])
    return np.array([[(q(i+j)-q(i-j))/4 for i in cols] for j in cols])
def exact(k,U,v):
    t=s.Symbol('t')
    def mat(rows):return s.Matrix([[s.Rational(int(z*16),16) for z in row] for row in rows])
    rods=mat([[0,L[0],0,0],[0,0,L[1],0]])+t*mat([L*U]).T*mat([k])
    sig=mat(signals)+t*mat([v]).T*mat([k])
    m=s.diag(1,-1,-1,-1)
    M=-rods*m*rods.T
    C=sig*m*sig.T
    W=s.eye(2)*s.Rational(T)-C
    arg=s.expand(M.det()*W.det())
    y0=arg.coeff(t,0)
    y1=arg.coeff(t,1)
    y2=arg.coeff(t,2)
    return float(-s.Rational(a)*s.expand(M.trace()).coeff(t,2)
        -y2/s.sqrt(y0)+y1**2/(4*y0**s.Rational(3,2)))
for _ in range(32):
    L=rng.integers(1,6,2)/4
    a,T=1.,3.
    signals=rng.integers(-3,4,(2,4))/4
    W=T*np.eye(2)-signals@np.diag([1,-1,-1,-1])@signals.T
    G=np.linalg.inv(W)
    K=L.prod()*np.sqrt(np.linalg.det(W))
    k,U,v=[rng.integers(-4,5,n)/4 for n in [4,2,2]]
    assert abs(quad(k,U,v)-exact(k,U,v))<1e-11
print('32 independent off-axis action Hessians agree with the principal form.')
for _ in range(600):
    L=np.exp(rng.uniform(-1.5,1.5,2))
    a,T=np.exp(rng.uniform(-1.5,1.5,2))
    E,Z=T*rng.uniform(.01,.97),T*np.exp(rng.uniform(-3,3))
    signals=np.array([[np.sqrt(E),0,0,0],[0,0,0,np.sqrt(Z)]])
    W=np.diag([T-E,T+Z])
    G=np.linalg.inv(W)
    K=L.prod()*np.sqrt(np.linalg.det(W))
    for axial in [False,True]:
        n=np.array([0.,0.,1.]) if axial else rng.normal(size=3)
        n/=np.linalg.norm(n)
        H0=block(np.r_[0,n])
        H1=block(np.r_[1,n])
        H2=block(np.r_[-1,n])
        A=(H1+H2)/2-H0
        D=(H1-H2)/2
        assert np.linalg.eigvalsh(A).min()>0 and np.linalg.eigvalsh(-H0).min()>0
        vals=np.linalg.eigvalsh(H1)
        assert abs(vals[0])<1e-10
        if not axial: assert vals[1]>1e-10
        m=np.block([[np.linalg.solve(A,-D),np.linalg.solve(A,-H0)],
                    [np.eye(4),np.zeros((4,4))]])
        vals=np.linalg.eigvals(m)
        assert max(abs(vals))<1+1e-9 and max(abs(vals.imag))<1e-8
        if axial:
            u=np.sqrt((T-E)/(T+Z))
            assert np.max(abs(np.sort(vals.real)-[-1,-1,-u,-u,u,u,1,1]))<1e-9
print('1200 full spectra checked. One oblique light mode and paired axial signal speeds.')
