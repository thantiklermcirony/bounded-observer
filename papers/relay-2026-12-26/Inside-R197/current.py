"""R197. Moving current, transverse charge, pair thresholds, and aligned speeds."""
from math import hypot, sqrt, log
import numpy as np

rng=np.random.default_rng(197197)
I=np.eye(3)
def unit(x):
    return x/np.linalg.norm(x)
def frame():
    return np.linalg.qr(rng.normal(size=(3,3)))[0]
def emitroot(p,r,a,m=1.):
    # E(p) - E(p-k) = r for k of length r, radiation speed 1
    E=hypot(m,a*p)
    return (2*E+(a*a-1)*r)/(2*a*a*p)
def project(n,v):
    return v-n*(n@v)
for i in range(200):
    a=rng.uniform(1.05,3.5)
    p=2/(a*sqrt(a*a-1))
    E=hypot(1,a*p)
    r=1.e-3*p
    u=emitroot(p,r,a)
    assert 0<u<1
    n=np.array([sqrt(1-u*u),0.,u])
    P=p*I[2]
    L=P-r*n
    H=hypot(1,a*np.linalg.norm(L))
    assert abs(E-H-r)<3.e-14
    J=a*a*(P+L)/(E+H)
    assert abs(n@J-1)<3.e-13
    assert np.linalg.norm(project(n,J))>0.01
    # TT projection of a symmetrized dyad in three spatial dimensions.
    n=unit(rng.normal(size=3))
    v=project(n,rng.normal(size=3))
    w=project(n,rng.normal(size=3))
    tt=.5*(np.outer(v,w)+np.outer(w,v)-(v@w)*(I-np.outer(n,n)))
    assert abs((tt*tt).sum()-.5*(v@v)*(w@w))<1.e-12
print("200 soft angular roots and 200 transverse traceless source identities passed.")

# Isotropic speed 2, unit rest energy, longitudinal momentum 1.
a=2.
p=1.
r=.1
u=emitroot(p,r,a)
def den(c):
    return hypot(1,a*p)-sqrt(1+a*a*(p*p+r*r-2*r*p*c))-r
def inverse_integral(h):
    # On [u+h,u+2h], inverse-square integral scales as 1/h.
    xs,weights=np.polynomial.legendre.leggauss(32)
    return sum(wt*.5*h/den(u+(1.5+.5*x)*h)**2 for x,wt in zip(xs,weights))
vals=[inverse_integral(h) for h in (1.e-3,1.e-4,1.e-5,1.e-6)]
assert all(abs(v2/v1-10)<.01 for v1,v2 in zip(vals,vals[1:]))
print("At P=1 and r=0.1 the resonant angle has cosine %.8f."%u)
print("Inverse-square angular integral ratio for the last tenfold refinement %.6f."%
      (vals[-1]/vals[-2]))
# Exact scalar current and the simultaneous on-shell test.
Q=.75
m=1.
def vertex(A,d,x,y,ep,em):
    # ep,em are signed energies after subtracting the matter drift
    return Q*(ep+em),Q*((ep+em)*d+A@(x+y))
def improve(J,k,n,U,roots):
    # Each pair of designated single-polarization zeros adds four degrees.
    out=J.copy()
    for e,(h,l) in zip(U.T,roots):
        t=k@n
        D=t*e-(k@e)*n
        out+=D*(D@J)*(-1/h**2-1/l**2+t*t/(h*l)**2)
    return out

def sample(A,d,n,U,t,roots):
    h2=n@A@n
    L=1-d@n
    G=L*L-h2
    assert G>0 and L>0
    cols=[]
    for e in U.T:
        w=np.linalg.solve(A,e)
        s=np.emath.sqrt((G*t*t/4-m*m)/(w@A@w))
        col=[]
        for sign in (1,-1):
            x=t*n/2+sign*s*w
            y=x-t*n
            ep,em=L*t/2,-L*t/2
            assert abs(ep*ep-m*m-x@A@x)<1.e-9
            assert abs(em*em-m*m-y@A@y)<1.e-9
            rho,J=vertex(A,d,x,y,ep,em)
            J=improve(J,x-y,n,U,roots)
            assert abs(t*rho-(x-y)@J)<1.e-8
            col.append(U.T@J)
        cols.append((col[0]-col[1])/(2*s))
    return np.column_stack(cols)

for i in range(80):
    V=frame()
    A=V@np.diag(rng.uniform(.16,.49,size=3))@V.T
    W=frame()
    n,U=W[:,0],W[:,1:]
    d=.09*unit(rng.normal(size=3))
    assert d@np.linalg.solve(A,d)<1
    G=(1-d@n)**2-n@A@n
    threshold=2*m/sqrt(G)
    roots=threshold*np.array([[1.1,1.5],[1.3,1.7]])
    for t in (0.,*roots.ravel(),1.2*threshold,2*threshold,-2*threshold):
        B=sample(A,d,n,U,t,roots)
        expected=2*Q*np.prod(1-(t/roots)**2,axis=1)
        assert np.linalg.norm(B-np.diag(expected))<1.e-10
        assert (np.linalg.svd(B,compute_uv=False)[-1]<1.e-9)==(t in roots.ravel())
    # Check off-axis conservation of the improved vertex and charge law.
    for _ in range(3):
        x,y=rng.normal(size=(2,3))
        ep,em=sqrt(m*m+x@A@x),sqrt(m*m+y@A@y)
        rho,J=vertex(A,d,x,y,ep,em)
        JJ=improve(J,x-y,n,U,roots)
        assert abs(rho*((x-y)@d+ep-em)-(x-y)@JJ)<1.e-11
        rho,J=vertex(A,d,x,x,ep,ep)
        assert np.linalg.norm(improve(J,0*x,n,U,roots)/rho-d-A@x/ep)<1.e-12
print("80 anisotropic models with drift. A degree-five conserved current hides four")
print("positive pair momenta, while the continued matrix at zero is 2Q times identity.")
# Determinant and finite speed inequalities, independent random instances.
passed=0
for _ in range(12000):
    h=rng.uniform(.1,2.)
    d=rng.uniform(-.75,.75)
    P,T=rng.uniform(.2,5.,size=2)
    if not all(sign*d+h*h*P/hypot(m,h*P)<=1 and
               (1-sign*d)**2-h*h<=(2*m/T)**2 for sign in (1,-1)):
        continue
    high=m*m/(P*P)
    low=4*m*m/(T*T)
    assert abs(d)<=(high+low)/4+1.e-13
    assert -low-1.e-13<=h*h-1-d*d<=high+1.e-13
    passed+=1
assert passed>400
print("%d finite two-direction bounds passed."%passed)
print("At P=100 and T=200 in rest units, |drift| <= %.8f, |squared speed - 1 - drift^2| <= %.8f."%(
    (.0001+.0001)/4,.0001))
# Radial kernels with all angles bounded away from collinear.
for reg in (False,True):
    power=-1 if not reg else 1
    vals=[]
    for z in (1/10,1/100,1/1000):
        # Integrals of r^2 |f(r)|^2 / r^2.
        vals.append(-log(z) if power==-1 else .5*(1-z*z))
    if reg: assert vals[-1]<.5
    else: assert abs(vals[-1]-3*vals[0])<1.e-12
    print(("Regular" if reg else "Singular")+" radial integrals "+", ".join("%.6f"%v for v in vals))

# Finite resolution. Exact COM Jacobian, angular evaluation, and matrix score.
def shell(t,n,As,d,m,delta):
    a=t*As@n
    H=t*(1-d@n)+delta
    S=sqrt(H*H-a@a)
    r=sqrt(S*S/4-m*m)
    return a,H,S,r
def patch_coefficient(A,As,n,U,d,m,t,N,L):
    a,H,s0,r0=shell(t,n,As,d,m,-L)
    a,H,s1,r1=shell(t,n,As,d,m,L)
    b=np.trace(U.T@np.linalg.solve(A,U))
    return np.pi*r0**3/(s1*np.linalg.det(As)*(N+1)**2*b)
for rep in range(60):
    W=frame()
    n,U=W[:,0],W[:,1:]
    V=frame()
    As=V@np.diag(rng.uniform(.4,.68,size=3))@V.T
    A=As@As
    d=.08*unit(rng.normal(size=3))
    m=1.
    delta=rng.uniform(-.2,.2)
    t=5.
    a,H,S,r=shell(t,n,As,d,m,delta)
    gamma=H/S
    Z=np.outer(a,a)/(a@a)
    B=I+(gamma-1)*Z
    T=frame()
    v=T[:,0]
    z=a/2+r*B@v
    p=np.linalg.solve(As,z)
    E1=hypot(m,np.linalg.norm(z))
    E2=hypot(m,np.linalg.norm(a-z))
    assert abs(E1+E2-H)<1.e-12
    assert abs(E1-H/2-r/S*(a@v))<1.e-12
    F=np.column_stack([(H/(4*r)*B-r*(a@a)/S**3*Z)@v,r*B@T[:,1:]])
    jac=abs(np.linalg.det(np.linalg.solve(As,F)))
    assert abs(jac-r*E1*E2/(S*np.linalg.det(As)))<1.e-11
    # Random noncommuting real and dissipative parts of inverse port matrix.
    G1=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    Y=G1+G1.conj().T
    G2=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    M=np.eye(2)+G2.conj().T@G2
    G=np.linalg.inv(Y+1j*M)
    score=(G.conj().T-G)/(2j)
    assert np.linalg.norm(np.linalg.inv(score)-M-Y@np.linalg.inv(M)@Y)<1.e-10
print("60 anisotropic changes of variables and noncommuting port identities passed.")

# Check integrated lower bound with an anisotropic laboratory and four hidden
# settings. Uniform g=1 on the integration patch. No normalization factor
# other than the specified 1/(2*sqrt(W1 W2)).
s,c=np.polynomial.legendre.leggauss(20)
az=2*np.pi*np.arange(24)/24
nx=np.sqrt(1-s*s)[:,None]*np.cos(az)
ny=np.sqrt(1-s*s)[:,None]*np.sin(az)
sphere=np.stack((nx,ny,np.broadcast_to(s[:,None],nx.shape)),axis=2).reshape(-1,3)
wt=np.repeat(c,24)*2*np.pi/24
n,U=W[:,0],W[:,1:]
roots=np.array([[4.5,5.5],[5.,6.]])
N=5
ts=np.array([4.5,5.,5.5,6.,7.])
L=eta=.05
cert=0.
for t in ts:
    C=patch_coefficient(A,As,n,U,d,m,t,N,L)
    X=np.zeros((2,2))
    h=np.prod(1-(t/roots)**2,axis=1)
    D0=2*Q*np.diag(h)
    for delta,w in zip(s*L,c*L):
        a,H,S,r=shell(t,n,As,d,m,delta)
        B=I+(H/S-1)*np.outer(a,a)/(a@a)
        # Current projected onto the two transverse polarizations.
        rho=2*Q*r/S*(sphere@a)
        J=rho[:,None]*d+2*Q*r*sphere@B@As
        F=(J@U)*h
        gram=r/(4*S*np.linalg.det(As))*(F.T*wt)@F
        X+=w*gram/(delta*delta+eta*eta)
        assert np.linalg.eigvalsh(gram-C*D0@D0.T)[0]>-1.e-11
    Btest=2*L*C/(N**2*(L*L+eta*eta))
    assert np.linalg.eigvalsh(X-Btest*D0@D0.T)[0]>-1.e-11
    lag=np.prod([u*u/(u*u-t*t) for u in ts if u!=t])
    cert+=lag*np.linalg.det(D0)
assert abs(cert-4*Q*Q)<1.e-9
print("Five radiation settings. Angular quadrature, integrated bound and interpolation passed.")
# Analytic density and width test for the unit-charge, unit-mass, degree-one case.
A=I/4
As=I/2
d=np.zeros(3)
n=I[2]
U=I[:,:2]
L=eta=.01
t=4.
C=patch_coefficient(A,As,n,U,d,1.,t,1,L)
ceiling=1/(1+4*C/eta)
Xpatch=0.
for delta,w in zip(s*L,c*L):
    _,H,S,r=shell(t,n,As,d,1.,delta)
    rho=4*np.pi*.25*r**3/(3*S*np.linalg.det(As))
    Xpatch+=w*rho/(delta*delta+eta*eta)
assert 1/(1+Xpatch)<ceiling<.0041
print("Linear test. C >= %.8f (display rounded down). Both-polarization ceiling %.8f."%
      (np.floor(C*1.e8)/1.e8,ceiling))
print("Direct integration of the same energy patch gives estimated ceiling %.8f."%(1/(1+Xpatch)))
