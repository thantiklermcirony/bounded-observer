"""Two hidden preparations. Direct commuting pointers and an independent spin reduction."""
from math import sqrt,pi,comb
from fractions import Fraction as F
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(569043)
adj=lambda M:M.conj().T
norm2=lambda v:float(np.vdot(v,v).real)
def close(a,b,atol=2.e-8):
    assert np.allclose(a,b,rtol=0,atol=atol), (a,b)

def trial(A,B,label):
    d=len(A)
    I=np.eye(d)
    X=np.kron(A,I);Y=np.kron(B,I)
    C=1j*(A@B-B@A)
    eig,U=np.linalg.eigh(C)
    H=(U*np.where(eig < -1.e-11,-1.,1.))@adj(U)
    omega=I.ravel()/sqrt(d)
    chi=H.ravel()/sqrt(d)
    sectors=[]
    for j in (1,-1):
        E=(I+j*H)/2
        p=np.trace(E).real/d
        if p<1.e-10: continue
        xi=E.ravel()/sqrt(d*p)
        mu=np.vdot(xi,X@xi).real;nu=np.vdot(xi,Y@xi).real
        a=X@xi-mu*xi;b=Y@xi-nu*xi
        s=norm2(a);t=norm2(b);c=abs(np.vdot(a,b).imag)
        close(c,np.mean(abs(eig))/(4*p))
        sectors.append((p,xi,a,b,mu,nu,s,t,c))
    close(sum(z[0] for z in sectors),1)
    def loss(lam):
        total=0.
        for p,_,_,_,_,_,s,t,c in sectors:
            S=lam*s+(1-lam)*t
            if not S:continue
            z=lam*(1-lam)*c*c
            total+=p*2*z/(S+sqrt(max(0,S*S-4*z)))
        return total
    def deriv(lam):
        val=0.
        for p,_,_,_,_,_,s,t,c in sectors:
            S=lam*s+(1-lam)*t
            disc=S*S-4*lam*(1-lam)*c*c
            assert disc>1.e-13
            val+=p*.5*((s-t)-(S*(s-t)-2*(1-2*lam)*c*c)/sqrt(disc))
        return val
    if all(abs(z[-3]-z[-2])<1.e-11 for z in sectors):
        lam=.5
    else:
        lo=0.;hi=1.
        for _ in range(70):
            mid=(lo+hi)/2
            if deriv(mid)>0: lo=mid
            else:hi=mid
        lam=(lo+hi)/2
    f=loss(lam)
    assert f+1.e-10>=max(map(loss,np.linspace(0,1,401)))
    errors=[]
    for branch in [0,1]:
        P=np.zeros_like(X,dtype=complex)
        Q=np.zeros_like(P)
        for p,xi,a,b,mu,nu,s,t,c in sectors:
            u=sqrt(lam)*a
            v=sqrt(1-lam)*b
            z=u+1j*v
            y=u-1j*v
            if min(norm2(z),norm2(y))<1.e-20:
                # The kink in the equal-variance spin trials.
                left,right=(a,0*b) if branch==0 else (0*a,b)
            else:
                r=(np.linalg.norm(z)+np.linalg.norm(y))/2
                z=r*z/np.linalg.norm(z)
                y=r*y/np.linalg.norm(y)
                left=(z+y)/(2*sqrt(lam))
                right=(z-y)/(2j*sqrt(1-lam))
            close(np.vdot(left,right).imag,0)
            frame=[xi]
            for target in (left,right):
                w=target.copy()
                for basis in frame:
                    dot=np.vdot(basis,w)
                    close(dot.imag,0)
                    w-=dot.real*basis
                if np.linalg.norm(w)>1.e-9:
                    frame.append(w/np.linalg.norm(w))
            L=np.stack(frame,axis=1)
            k=L.shape[1]
            r0=np.eye(k)[0]-np.ones(k)/sqrt(k)
            O=np.eye(k) if k==1 else np.eye(k)-2*np.outer(r0,r0)/norm2(r0)
            L=L@O
            close(adj(L)@xi,np.ones(k)/sqrt(k))
            PP=(L*(mu+sqrt(k)*(adj(L)@left).real))@adj(L)
            QQ=(L*(nu+sqrt(k)*(adj(L)@right).real))@adj(L)
            close(PP@xi,left+mu*xi)
            close(QQ@xi,right+nu*xi)
            P+=PP;Q+=QQ
        close(adj(P),P);close(adj(Q),Q)
        close(P@Q,Q@P)
        errors.append([[norm2((P-X)@psi),norm2((Q-Y)@psi)] for psi in (omega,chi)])
    avg=np.mean(errors,axis=0)
    close(avg[0],avg[1])
    close(lam*avg[0,0]+(1-lam)*avg[0,1],f)
    close(avg.max(),f)
    print(f'{label:14s} {d:3d} {sectors[0][0]:10.6f} {lam:10.6f} {sqrt(f):12.8f}')
    return sqrt(f)
def random_target(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    z=z+adj(z)
    z-=np.trace(z)*np.eye(d)/d
    return z*sqrt(d)/np.linalg.norm(z)
def slot(x,j,n):
    return np.kron(np.eye(2**j),np.kron(x,np.eye(2**(n-j-1))))
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
def spins(weights):
    n=len(weights)
    return (sum(w*slot(v,i,n) for i,w in enumerate(weights)) for v in [X,Y])
def spin_formula(n):
    z=F(0) if n%2 else F(comb(n,n//2),2**n)
    alpha=F(comb(n-1,(n-1)//2),2**(n-1))
    total=0.
    for sign in (1,-1):
        p=(1+sign*z)/2
        c2=float((alpha/(2*p))**2)
        total+=float(p)*c2/(2*(1+sqrt(1-c2)))
    return sqrt(total)
print('Direct commuting projectors and two input vectors')
print('type              d         p+     lambda          RMS')
for n in range(1,5):
    v=trial(*spins(np.ones(n)/sqrt(n)),f'spin {n}')
    close(v,spin_formula(n))
    if n==1:close(v,1/sqrt(2))
    if n==2:close(v,np.sin(pi/8))
trial(*spins(np.sqrt(np.array([.72,.14,.14]))),'unequal spin')
for d in [3,4,5,6,7,8]:
    trial(random_target(d),1.7*random_target(d),'complex')
trial(np.diag([0.,2.,3.]),np.diag([1.,0.,4.]),'commuting')
print('Exact spin count, RMS scaled by sqrt(n)')
for n in (1,2,3,4,8,31,32,127,128,1023,1024,4095,4096,16383,16384):
    scaled=spin_formula(n)*sqrt(n)
    print(f'{n:6d}  {scaled:.8f}')
    if n>=4095:assert abs(scaled-1/sqrt(2*pi))<.0001
print('Pauli limit',f'{1/sqrt(2*pi):.8f}')
print('Unit free-pair limit',f'{1/(2*sqrt(pi)):.8f}')
# A sequence where one slot dominates the commutator but contributes
# asymptotically zero variance of A or B. Sum exactly over the sign count.
print('Heavy squared weight 1/(m+1), followed by m^3 equal small weights')
print('m        p+       RMS / h^2')
for m in [2,4,8,16,24,32]:
    n=m**3
    k=m**2
    z=F(comb(n,(n+k)//2),2**n)
    S=0;count=1
    for j in range(n+1):
        S+=count*max(k,abs(2*j-n))
        count=count*(n-j)//(j+1)
    alpha=F(S,2**n*(k+n))
    total=0.
    for sign in (1,-1):
        p=(1+sign*z)/2
        c2=float((alpha/(2*p))**2)
        total+=float(p)*c2/(2*(1+sqrt(1-c2)))
    h2=sqrt(k*k+n)/(k+n)
    scaled=sqrt(total)/h2
    print(f'{m:2d} {float((1+z)/2):10.6f} {scaled:12.8f}')
    if m==32:assert abs(scaled-.5)<.01
print('Heavy-weight limit 0.50000000')
print('Checks are finite matrix identities and numerical evaluations of exact counts.')
