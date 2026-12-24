"""Transit. Exact enclosures and independent propagation checks."""
from fractions import Fraction as Q
from math import comb, cos, pi, sin, exp, sqrt, sinh, log
import numpy as np

def dst(a):
    m=len(a)+1
    return 1j*np.fft.fft(np.concatenate(([0],a,[0],-a[::-1])))[1:m]/sqrt(2*m)

def ceiling(q,n):
    p=10**n
    i=-((-q*p)//1)
    return str(i//p)+'.'+str(i%p).zfill(n)

# Sampled pulse, carrier k=pi/2, J=1. Both the outward and reflected legs.
M=32767
w=2048
g=4096
links=[g+64*i for i in range(1,65)]
d=links[-1]
start=d//2
finish=(2*(M+1)-d-w)//2
returned=(2*(M+1)-w)//2
assert (start,finish,returned)==(4096,27648,31744)
# Exact squared norm bound 2*(J t D3/(3 w^3))^2, with pi upper endpoint.
def eps(t):
    return 2*Q(t,3*w**3)**2*Q(5120,35)*Q(22,7)**6
assert eps(finish)<Q('3.3e-7')
assert eps(returned)<Q('4.4e-7')
print('Uniform delivery miss <=',ceiling(eps(finish),12))
print('After reflection, residual occupied gate probability <=',ceiling(eps(returned),12))
# Mobile bond extension Duhamel error, norm of perturbation <= 4J*eta.
eta=Q(1,10**9)
assert eps(finish)<Q('.00058')**2 and eps(returned)<Q('.00067')**2
assert (Q('.00058')+4*finish*eta)**2<Q('4.8e-7')
assert (Q('.00067')+4*returned*eta)**2<Q('6.4e-7')
print('Moving bonds at eta=10^-9: delivery miss < 4.8e-7; return miss < 6.4e-7')
# Translation-invariant material support in units kappa=ell=J=1.
mass=10**12
spacing=1000
variance=Q(1,10**4)
U=2+M/(8*mass*variance)+(M-1)*variance
assert U<Q('5.28') and 8*U/spacing**2 < Q('4.3e-5')
required=(d-w)*(1-Q('4.8e-7'))
floor=2*eta/Q(22,7)*required**2/((1+eta)**2*4*start*(1+U))
assert floor>Q('2.3e-7')
print('Material energy %.9f; total direct bond impulse > 2.3e-7; close-spacing chance < 4.3e-5'%float(U))
def envelope(y):
    return np.sqrt(128/35)*np.sin(pi*np.clip(y,0.,1.))**4*((y>0)&(y<1))
x=np.arange(1,M+1)
cycle=np.array([1,1j,-1,-1j])
def trial(x,t):
    return cycle[x%4]*envelope((x-2*t)/w)/sqrt(w)
launch=trial(x,0)
assert abs(np.linalg.norm(launch)-1)<1e-14
evals=2-2*np.cos(pi*x/(M+1))
spec=dst(launch)
assert abs(np.vdot(spec,evals*spec)-2)<1e-12
print('One-head position preparation at beta=1, free-energy increment %.7f'%(2+log(np.exp(-evals).sum())))
print('t      P(m<last)    P(m>=gate)   wave distance  signed current (rounded to display precision)')
for t in (0,1024,2048,4096,6144,12000,15750,15872,16384,24000,27648,30000,31744):
    a=dst(np.exp(-1j*t*(evals-2))*spec)
    ref=trial(x,t)-trial(2*(M+1)-x,t)
    err=np.linalg.norm(a-ref)
    assert err<=sqrt(float(eps(t)))+1e-11
    q=np.sum(abs(a[x<d])**2)
    z=np.sum(abs(a[x>=g])**2)
    v=2*np.vdot(a[:-1],a[1:]).imag
    assert abs(np.linalg.norm(a)-1)<1e-12 and abs(v)<=2+1e-12
    if start<=t<=finish:assert q<=float(eps(finish))
    if t==returned:assert z<=float(eps(returned))
    print('%5d   %.8f   %.8f    %.8f     %+.6f'%(t,q,z,err,v))

# Coherent read of the orbital packet when every individual meter is maximally mixed.
snap=2560
ref=trial(x,snap)
prob=np.bincount(np.searchsorted(links,x,side='right'),weights=abs(ref)**2)
assert abs(prob.sum()-1)<1e-13 and prob.max()<4/35
assert eps(snap)<Q('.00006')**2 and 1-Q(4,35)-Q('.00012')>Q('.885')
contrast=np.outer(np.sqrt(prob),np.sqrt(prob))-np.diag(prob)
actual=sum(abs(np.linalg.eigvalsh(contrast)))/2
assert actual>=1-prob@prob-1e-12
print('Mixed-meter snapshot: trial projector %.8f; trial optimum %.8f; exact bound > 0.885'%
      (1-prob@prob,actual))

# Finite-chain arrival block operator norms. Direct sine basis, no asymptotic limit.
def near_front(m,w,d,x):
    lam=x**(-1/3)
    half=2*sqrt(pi*w/(8*x*sinh(lam)*(1-exp(-2*lam))))*exp(x*sinh(lam)-lam*(d-w))
    bound=half+x/2*exp(-(m+1-w)+x*sinh(1))
    i=np.arange(1,m+1)
    sine=lambda u:sqrt(2/(m+1))*np.sin(pi*np.outer(u,i)/(m+1))
    mat=(sine(i[d-1:])*np.exp(1j*x*np.cos(pi*i/(m+1))))@sine(i[:w]).T
    actual=np.linalg.svd(mat,compute_uv=False)[0]
    assert actual<=bound+1e-10
    return actual,bound
for a in (64,216,512):
    f1,b1=near_front(2*a+16,1,a+1,a)
    k=round(a**(1/3))
    f2,b2=near_front(2*a+16,k,a+k,a)
    print('Front x=%3d: optimal amplitudes W=1 %.7f <= %.7f, W=%d %.7f <= %.7f'%
          (a,f1,b1,k,f2,b2))
# Time-window mean bound with a reflection-symmetric chain.
for size in (6,17,35):
    cut=(size+1)//2+1
    z=np.arange(1,size+1)
    U=np.sin(np.outer(z,z)*pi/(size+1))*sqrt(2/(size+1))
    lam=2-2*np.cos(pi*z/(size+1))
    good=U[cut-1:].T@U[cut-1:]
    duration=20*(size+1)**2
    avg=good*np.sinc((lam[:,None]-lam)*duration/(2*pi))
    assert np.linalg.eigvalsh(avg)[-1] <= .5+2*(size+1)**2/duration
print('3 finite holding-window tests passed')

# Independent dense Hamiltonian with two unequal meters. Direct physical basis.
kron=np.kron
def basis(i,n):return np.eye(n,dtype=complex)[:,i]
def projector(a):return np.outer(a,a.conj())
def product(*args):
    z=args[0]
    for b in args[1:]:z=kron(z,b)
    return z
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
p0=(I+Z)/2
p1=(I-Z)/2
m=7
D=16  # logical pair, flavor and two meters
gates={2:product((I-Y)/2,I,I,I)+product((I+Y)/2,X,I,I),
       4:product(I,p0,I,I)+product(I,p1,X,I),
       6:product(I,p0,I,I)+product(I,p1,I,X)}
V=[np.eye(D)]
H=2*np.eye(m*D,dtype=complex)
sine=np.arange(1,m+1)
H0=2*np.eye(m)-np.eye(m,k=1)-np.eye(m,k=-1)
for i in range(2,m+1):
    v=gates.get(i,np.eye(D))
    V.append(v@V[-1])
    hop=kron(np.outer(basis(i-1,m),basis(i-2,m)),v)
    H-=hop+hop.conj().T
gauge=sum(kron(projector(basis(n,m)),a) for n,a in enumerate(V))
assert np.linalg.norm(H-gauge@kron(H0,np.eye(D))@gauge.conj().T)<1e-12
energies,W=np.linalg.eigh(H)
free,F=np.linalg.eigh(H0)
assert energies.min()>0 and energies.max()<4
r1=.91
r2=.52
# Both a product ready state and a classically correlated state with identical marginals.
for corr in (r1*r2,.57):
    rho=(kron(I,I)+r1*kron(Z,I)+r2*kron(I,Z)+corr*kron(Z,Z))/4
    assert np.linalg.eigvalsh(rho).min()>0
    for h in (0.,.72,1.):
        flavor=(I+h*Z)/2
        for t in (.5,1.5,3.,4.,6.):
            U=(W*np.exp(-1j*energies*t))@W.conj().T
            path=(F*np.exp(-1j*free*t))@F.conj().T
            a=path[:,0]
            p=abs(a)**2
            reduced=[]
            for sign in (1,-1):
                start=product(projector(basis(0,m)),(I-sign*Y)/2,flavor,rho)
                output=U@start@U.conj().T
                R=np.trace(output.reshape(4*m,4,4*m,4),axis1=0,axis2=2)
                miss=(1-sign*h)/2
                A=p[:3].sum()*rho+p[3:5].sum()*kron(X,I)@rho@kron(X,I)+p[5:].sum()*kron(X,X)@rho@kron(X,X)
                assert np.linalg.norm(R-((1-miss)*rho+miss*A))<1e-12
                reduced.append(R)
                # Reconstruct the mechanical position current and compare to the ungated one.
                pos=kron(np.diag(sine),np.eye(D))
                actual=np.trace(1j*(H@pos-pos@H)@output).real
                assert abs(actual-2*np.vdot(a[:-1],a[1:]).imag)<1e-12
                bare=1j*(H0@np.diag(sine)-np.diag(sine)@H0)
                observed=np.trace(kron(bare,np.eye(D))@output).real
                predicted=actual-2*sum((np.conj(a[i-2])*a[i-1]).imag*u
                                       for i,u in ((2,sign==-1),(4,miss),(6,miss)))
                assert abs(observed-predicted)<1e-12
            diff=reduced[0]-reduced[1]
            assert abs(np.trace(kron(Z,I)@diff)/2-h*r1*p[3:].sum())<1e-12
            assert abs(np.trace(kron(I,Z)@diff)/2-h*r2*p[5:].sum())<1e-12
            assert np.abs(np.linalg.eigvalsh(diff)).sum()/2<=h+1e-12
print('60 full density matrices: mixed flavor, independent/correlated meters, two different currents')

# Vary the comparing angle while keeping the local kinetic law fixed.
for theta in (0.,.45,pi/2):
    compare=product((I-Y)/2,I,I,I)+product((I+Y)/2,cos(theta)*I-1j*sin(theta)*X,I,I)
    end=gates[6]@gates[4]@compare
    bank=product((I+r1*Z)/2,(I+r2*Z)/2)
    state=end@product((I+Y)/2,p0,bank)@end.conj().T
    got=np.trace(state.reshape(4,4,4,4),axis1=0,axis2=2)
    assert np.linalg.norm(got-(cos(theta)**2*bank+sin(theta)**2*kron(X,X)@bank@kron(X,X)))<1e-12
print('Three comparator angles give the predicted two-product mixtures')

# Closing the path adds one edge with an identity gate and removes the two
# Dirichlet end penalties. Physical diagonal entries stay equal to two.
seam=np.outer(basis(m-1,m),basis(0,m))
ring=H-kron(seam+seam.conj().T,np.eye(D))
er,Wr=np.linalg.eigh(ring)
zero=Wr[:,abs(er)<1e-9]
Zer=zero@zero.conj().T
init=[product(projector(basis(0,m)),(I-sign*Y)/2,p0,np.eye(4)/4) for sign in (1,-1)]
assert max(abs(np.trace(x@Zer)-v) for x,v in zip(init,[1/m,1/(4*m)]))<1e-11
for l in range(m+1):
    diff=np.trace((init[0]-init[1])@np.linalg.matrix_power(ring,l))
    assert abs(diff-(2*(-1)**m if l==m else 0))<1e-9
print('Closing one edge: zero kinetic probabilities 1/7 and 1/28; first moment difference at order 7')

# Noncommuting finite substrate coupled to a reporting link.
site=4
edge=np.outer(basis(site-1,m),basis(site-2,m))
bond=kron(edge,gates[site])+kron(edge,gates[site]).conj().T
diag=projector(basis(site-1,m))+projector(basis(site-2,m))
dressed=kron(diag,np.eye(D))-bond
bare=diag-edge-edge.conj().T
assert np.linalg.norm(dressed-gauge@kron(bare,np.eye(D))@gauge.conj().T)<1e-12
epsBond=.22
A=kron(H,I)+epsBond*kron(dressed,Z)+kron(np.eye(D*m),.7*(I+X))
e,W=np.linalg.eigh(A)
assert e.min()>-1e-12
for t in (1.6,3.1,7.):
    U=(W*np.exp(-1j*e*t))@W.conj().T
    out=[]
    for sign in (1,-1):
        st=product(projector(basis(0,m)),(I-sign*Y)/2,p0,np.eye(4)/4,p0)
        state=U@st@U.conj().T
        out.append(np.trace(state.reshape(D*m,2,D*m,2),axis1=0,axis2=2))
    assert np.linalg.norm(out[0]-out[1])<1e-12
    freeSupport=np.cos(.7*t)**2
    assert abs(out[0][0,0]-freeSupport)>1e-5
print('A quantum bond reacts at three times and remains exactly sign-blind in the model')
