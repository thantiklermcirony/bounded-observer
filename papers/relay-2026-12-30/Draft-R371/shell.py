"""R371. Source transfer, dynamic calibration and a silent interval.
Use python -B shell.py with NumPy and SciPy. All numbers are synthetic.
"""
import math
import numpy as np
from scipy.linalg import expm, eigh, eigvalsh, solve
from fractions import Fraction as F

def path(n):
    B = np.eye(n+1)[:,:-1] - np.eye(n+1)[:,1:]  # columns tail minus head
    D = np.eye(n)[:-1]-np.eye(n)[1:]
    return B, D.T@D

def solve_drop(G, u):
    # Woodbury form, y=1+U z, (G-U²)z=U 1.
    z=solve(G-np.diag(u*u),u,assume_a='pos')
    y=1+u*z
    assert np.max(abs(G@z-u*y))<2e-10
    return y,z

def blind(n,p=0.25,scale=8.0):
    _,L=path(n)
    r=round(p*n)
    p=r/n
    a=math.sqrt(p)/(1-math.sqrt(p))
    outside=np.ones(n)
    outside[(n-r)//2:(n-r)//2+r]=0
    b=scale*n
    u=np.where(outside,a,-1.)/b
    G=L+np.diag(outside)*a*(1+a)/b**2
    y,z=solve_drop(G,u)
    exact=(1+a)*outside
    # Check the equations directly independently of conditioning.
    assert np.max(abs(G@np.full(n,b)-u*exact))<2e-10
    assert np.max(abs(1+u*b-exact))<1e-12
    assert np.max(abs(y-exact))<3e-6
    alpha=eigvalsh(np.diag(u*u),G)[-1]
    limit=2*math.sqrt(p)/(1+math.sqrt(p))
    assert limit-2e-7<=alpha<1
    if p==.25 and scale>=8:
        assert alpha<.9
    print(f"{n:4d}  {p:.3f}  {b/n:4.0f}    {eigvalsh(G)[0]:.5e}     {alpha:.7f}    {limit:.7f}     {exact[0]:.6f}     0")
print("Stable chain. Values below are derivatives at zero applied load.")
print("   n     p   b/n    matter gap      alpha        limit       outside  middle")
for n in [8,32,128,512]:
    blind(n)
for p in [1/16,1/4,9/16]:
    for scale in (2.,8.,32.):
        blind(64,p,scale)

def full_test(n):
    # Check the reduction to a one-excitation inverse against ALL eigenstates.
    B,L=path(n)
    delta=1.
    h=1/3
    G=delta*np.eye(n)+h*L
    u=np.linspace(.18,.53,n)
    lower=np.array([[0.,1.],[0.,0.]])
    d=2**n
    R=[np.kron(np.kron(np.eye(2**j),lower),np.eye(2**(n-j-1))) for j in range(n)]
    N=[np.zeros((d,d)) for _ in range(n+1)]
    for j in range(n):
        N[j]+=R[j].T@R[j]*delta
        if j>0:
            Q=R[j]-R[j-1]
            N[j]+=h*(Q.T@Q)
        V=(R[j]+R[j].T)*(u[j]/math.sqrt(2))
        N[j]+=V
        N[j+1]-=V
    E,W=eigh(sum(N))
    assert abs(E[0])<1e-12 and abs(E[1]-delta)<1e-11
    M=np.array([W[:,0]@A@W[:,1:] for A in N])
    chi=2*(M/E[1:])@M.T
    F=B*u
    expected=F@solve(G,F.T,assume_a="pos")
    assert np.max(abs(chi-expected))<1e-11
    t=.43
    U=(W*np.exp(-1j*t*E))@W.T
    c=np.zeros_like(chi)
    for i,A in enumerate(N):
        At=U.conj().T@A@U
        for j,D in enumerate(N):
            c[i,j]=(1j*(W[:,0]@(At@D-D@At)@W[:,0])).real
    assert np.max(abs(c-2*(M*np.sin(t*E[1:]))@M.T))<1e-11
    print("Full Hilbert dimension",d,"gap, static susceptibility and forward commutator agree.")
for n in [3,4,5,6]:
    full_test(n)

def calibrated(n,k,width):
    B,L=path(n)
    G=np.eye(n)+L/3
    E,W=eigh(G)
    cut=n//2
    # B has n edges, χ = B (2G)^(-1) B^T.
    f=(np.arange(n+1)<=cut).astype(float)
    x=n/2-np.arange(n+1,dtype=float)
    char=np.exp(2j*E)*np.sinc(2*E/np.pi)
    A=(W*((1-np.real(char**k))/(2*E)))@W.T
    P=B@A@B.T
    # Restrict to measured pairs at most width apart, re-center diagonal.
    i,j=np.indices(P.shape)
    R=np.where(abs(i-j)<=width,P,0.)
    R-=np.diag(R.sum(axis=1))
    K=B@B.T
    est=f@(K-R)@x
    assert np.allclose(B.T@x,1)
    assert np.allclose(f@(K-B@solve(2*G,B.T))@x,.5)
    # Tree drop coordinates y=B^T x.  Cumulate from the right.
    S=np.triu(np.ones((n+1,n)))
    assert np.allclose(B.T@S,np.eye(n))
    # Spectral filter bound + independently checked discarded-pair penalty.
    tail=max(abs(eigvalsh(S.T@(P-R)@S)))
    bound=(.5*2**(-k)+tail)*math.sqrt(n)
    assert abs(est-.5)<=bound+1e-11
    assert np.max(abs(R@np.ones(n+1)))<1e-12
    print(f"{n} edges, {k} draws, width {width}: raw 1.000000, calibrated {est:.8f}, model bound {bound:.8f}")
print("Same static drops. A has source 1 and no signed term. B has source 1/2.")
for k,width in [(2,2),(4,4),(6,8),(10,16),(14,24)]:
    calibrated(128,k,width)

def kick(u):
    # N_j for an interior site, acting on left and right edge qubits.
    lowering=np.array([[0.,1.],[0.,0.]])
    I=np.eye(2)
    R=np.kron(I,lowering)
    L=np.kron(lowering,I)
    D=R-L
    H=R.T@R+D.T@D/3+u*(D+D.T)/math.sqrt(2)
    if u:
        assert np.allclose((H@H)[:,0],[.5,5/6,-1/3,-.5])
    return 1-abs(expm(-1j*H)[0,0])**2
a,b=kick(0.),kick(1/math.sqrt(2))
assert abs(a)<1e-12 and b>.25
print(f"Local unit kick, chance of any excitation: A {a:.9f}, B {b:.9f}.")
m2=F(1,2)
m4=F(1,4)+F(25,36)+F(1,9)+F(1,4)
pmin=m2-(m4+3*m2*m2)/12
assert pmin==F(71,216) and pmin-F(1,100)>F(31,100)
print("Exact lower bound on B:",pmin)
def masses(n,p):
    return [math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
for runs in range(1,100):
    low=masses(runs,F(1,100))
    high=masses(runs,F(31,100))
    vals=[]
    for t in range(1,runs+1):
        false=sum(low[t:])
        miss=sum(high[:t])
        if max(false,miss)<F(1,100): vals.append((t,false,miss))
    if vals:
        t,false,miss=vals[0]
        print(f"Conditional bounds .01/.31, choose B at >= {t} hits in {runs} trials: false {float(false):.8f}, miss {float(miss):.8f}")
        break
print("The kick is an additional local operation. No hardware data.")
