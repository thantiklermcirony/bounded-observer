"""R121 autonomous amplification. Conditional calculations, no experimental data."""
from math import comb, exp, sqrt, sin, cos, asinh, sinh, pi, asin, factorial
from fractions import Fraction as F
from itertools import product
import numpy as np

def exact():
    # The elementary bounds used for the 605-target example.
    def atan(n,k):
        return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(k))
    pl=16*atan(5,12)-4*atan(239,11)
    pu=16*atan(5,11)-4*atan(239,12)
    assert F('3.14159')<pl<pu<F('3.1416')
    assert F('1.4142')**2<2<F('1.4143')**2 and F('1.733')**2>3
    upper_s=sum(F(1,factorial(2*j+1))for j in range(6))+F(2,factorial(13))
    lower_e=sum(F(4**j,factorial(j))for j in range(12))
    assert upper_s/lower_e<F('.022')
    l=F('.99')*F('.978')*5*pl/4
    h=F('1.01')*5*pu/4
    assert l>pu+F('.65') and h<3*pl/2-F('.65')
    assert l*F('1.4142')>3*pu/2+F('.65') and h*F('1.4143')<2*pl-F('.65')
    assert F('.65')-F('.65')**3/6>F('.60')
    E=F('1.733')*h*F('1.4143')*F('.01')/(4*F('.99'))
    assert E<F('.0246')
    # beta=sqrt(2 kappa/3), Omega=(5 pi/4)*beta(0.8)*605/(2*.01)*sqrt(2)
    assert F('.730')**2<F(8,15)<F('.731')**2
    D=F('.99')*5*pl/4*F('.730')*605/F('.02')*2/upper_s
    assert D>146000
    eps=9*F('.731')/(4*D)
    assert eps/(1-eps)<F('.000012')
    z=sum(comb(121,i)*13**i*7**(121-i) for i in range(61))
    q=F(z,20**121)
    assert q<F('.000356') and 10*q<F('.05967')**2
    assert (F('.05967')+E+F('1.4143')*F('.000012'))**2<F('.00711')
    print('Rational checks for both couplings, 1 percent common scale error and all u >= 6.')
    print('One angular majority tail at p=.65: %.10f. Full error bound < .00711.'%float(q))

def finite():
    # Verify the charge form, positivity, and the m-independent input cost.
    rng=np.random.default_rng(121992)
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]],complex)
    Z=np.diag([1,-1]).astype(complex)
    def at(i,A,n):
        return np.kron(np.kron(np.eye(2**i),A),np.eye(2**(n-1-i)))
    for m in (1,2):
        n=2*(1+m)
        dim=3*n
        ops=[at(i,p,n)/2 for i in range(n) for p in (X,Y,Z)]
        a,d=.08,.07
        c=np.zeros(dim)
        c[2]=1.
        for i in range(1,m+1):c[3*i+2]=a/sqrt(m)
        K=4*(np.outer(c,c)+d*np.eye(dim)/dim)
        assert np.linalg.eigvalsh(K).min()>0
        H=sum(K[i,j]*ops[i]@ops[j] for i,j in zip(*np.nonzero(K)))
        for k in range(2**n):
            signs=1-2*np.array(list(map(int,format(k,'0%db'%n))))
            assert abs(H[k,k]-((signs[0]+a*sum(signs[1:m+1])/sqrt(m))**2+d))<1e-12
        assert np.max(abs(H-np.diag(np.diag(H))))<1e-12
        assert abs(H.trace()/len(H)-(1+a*a+d))<1e-12
    # Projected angular quadrant effects are jointly measurable, including both marginals.
    E=np.array([(np.eye(2)+(u*X+v*Y)/2)/4 for u,v in product((1,-1),repeat=2)])
    assert np.linalg.eigvalsh(E).min()>0 and np.max(abs(sum(E)-np.eye(2)))<1e-13
    for _ in range(50):
        angle=rng.uniform(0,2*pi)
        ket=np.array([1,np.exp(1j*angle)])/sqrt(2)
        p=np.real(ket.conj()@E@ket)
        assert abs(sum(p[:2])-.5-.25*cos(angle))<1e-13
        assert abs(p[0]+p[2]-.5-.25*sin(angle))<1e-13
    print('Two complete spin/reference sector matrices and 50 angular bin laws verified.')

def integrated(h,D,beta,x=None):
    # Shifted phase subtracts the common winding term. Vectorized.
    def tail(z):
        return (h*np.arcsinh(h/z)-h*h/(np.hypot(h,z)+z))/beta
    return tail(D) if x is None else tail(D)-tail(D*exp(beta*x))
def age(H,D,beta,x=None):
    return (asinh(H/D)-(0. if x is None else asinh(H/(D*exp(beta*x)))))/beta
def budget():
    rng=np.random.default_rng(121120)
    cases=0
    for m in range(2,8):
        t=np.array(list(product((1.,-1.),repeat=m)))
        for _ in range(15):
            weights=rng.normal(size=(m+1,4))
            beta,D=np.exp(rng.uniform(-1.,1.,2))
            x=rng.uniform(.1,3.5)
            B=np.sum(weights**2)
            H=np.array([np.linalg.norm(t@weights[1:]+z*weights[0],axis=1) for z in (1,-1)])
            assert np.max(abs(np.mean(H**2,axis=1)-B))<1e-13
            h=integrated(H,D,beta,x)
            a=np.exp(-1j*h)/sqrt(len(t))
            delta=h[0]-h[1]
            T=age(sqrt(B),D,beta,x)
            # All pairs of complementary fragments defined by a cut.
            for k in range(1,m):
                risk=0.
                vectors=a.reshape(2,2**k,-1)
                for W,V in [(weights[1:k+1],vectors),(weights[k+1:],vectors.transpose(0,2,1))]:
                    rho=V@V.conj().transpose(0,2,1)
                    dist=min(1.,sum(abs(np.linalg.eigvalsh(rho[0]-rho[1])))/2)
                    assert asin(dist)**2<=4*np.sum(W**2)*T*T+1e-9
                    risk+=asin(dist)**2
                assert risk<=4*np.sum(weights[1:]**2)*T*T+1e-9
                var=np.mean(np.var(delta.reshape(2**k,-1),axis=0))
                assert var<=4*np.sum(weights[1:k+1]**2)*T*T+1e-9
                cases+=1
    print('%d full trace-distance fragment splits and conditional variance bounds.'%cases)
    # Check the integral without using its closed form.
    nodes,ws=np.polynomial.legendre.leggauss(128)
    for _ in range(20):
        h,D,beta,x=np.exp(rng.uniform(-1,1,4))
        d=D*np.exp(beta*(nodes+1)*x/2)
        assert abs(ws@(np.hypot(d,h)-d)*x/2-integrated(np.array(h),D,beta,x))<1e-11
    print('20 independent integrations of the accumulated phase.')

def weights(n):
    return np.array([comb(n,k)/2**n for k in range(n+1)])
def exact_copies():
    # A rank-one energy on one representation need not mean a singular metric.
    for m in range(1,16):
        for b in (.02,.25,.68,.91):
            q=b*b
            t=(1-q)/(2*m)
            w=(1-q)**2/(4*(1+q))
            u=m*t+w
            c=np.r_[1,np.full(m,b/m)]
            A=np.outer(c,c)+np.diag(np.r_[-u,np.full(m,t)])
            assert np.linalg.eigvalsh(A).min()>0 and w>0
            assert abs(A.trace()+w-(1+q/m))<1e-12
            z=np.arange(-m,m+1,2)
            x=pi*m/(4*b)
            for s in (1,-1):
                h=np.sqrt((s+b*z/m)**2-u+m*t+w)
                assert np.max(abs(np.exp(-1j*x*(h-1))-np.exp(-1j*s*pi*z/4)))<1e-11
    print('60 positive metrics with exact all-target copying at zero winding.')
    print('Positive winding, fixed Omega=beta=1 and b=.25. Error of whole ket vs perfect copies.')
    for m in (2,8,32,128,512):
        b=.25
        L=pi*m/(4*b)
        logD=np.log(2)-L-np.log1p(-exp(-2*L))
        t=m-2*np.arange(m+1)
        h=1+b*t/m
        def phi(h,z):
            # Safe even when D underflows.
            return h*(np.log(h+np.hypot(h,exp(z)))-z)-h*h/(np.hypot(h,exp(z))+exp(z))
        def loss(x):
            f=phi(h,logD)-phi(1.,logD)-b*L*t/m
            if x is not None:
                f-=phi(h,logD+x)-phi(1.,logD+x)
            return np.sqrt(4*weights(m)@np.sin(f/2)**2)
        e=sqrt(3)*b*b/(2*(1-b)*m)
        assert loss(None)<=e and loss(L)<=e+b*asinh(.5)/sqrt(m)
        print('m=%3d   x=L %.8f   late %.8f   late bound %.8f'%(m,loss(L),loss(None),e))
def examples():
    # Calibrate for one common Hamiltonian. No per-hypothesis parameter tuning.
    m=605
    g=121
    a=.01/sqrt(m)
    d=1.
    beta0=sqrt(2*.8/3)
    omega=(5*pi/4)*beta0*sqrt(m)*sqrt(1+d)/(2*a)
    D=omega*sqrt(1+d)/sinh(1.)
    print('Design m=%d  Omega=%.6f  D=%.6f  inverse metric condition number=%.6f'%
          (m,omega,D,1+6*(m+1)*(1+a*a)/d))
    # Angular sign is an unsharp Pauli reading, equivalent marginally to
    # a projective read with an independent 1/4 flip. Work in symmetric subspaces.
    def biased(n,p):
        return np.array([comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)])
    miss=np.array([sum(np.convolve(biased(l,.75),biased(g-l,.25))[:g//2+1]) for l in range(g+1)])
    j=np.arange(1,g+1)
    off=np.sqrt(j*(g+1-j))
    eig,U=np.linalg.eigh(np.diag(off,1)+np.diag(off,-1))
    assert np.max(abs(eig-(2*np.arange(g+1)-g)))<1e-10
    V=(1j**np.arange(g+1))[:,None]*U
    # In the component indexed by l the first g spins contain l minuses.
    t=(m-2*(np.arange(g+1)[:,None]+np.arange(m-g+1)[None,:]))/sqrt(m)
    weight=np.sqrt(np.outer(weights(g),weights(m-g)))
    print('kappa  exposure   ideal angle   actual norm error   X majority miss   Y majority miss')
    for k in (.8,.4):
        beta=sqrt(2*k/3)
        for u in (6.,9.,None):
            x=2*u/(3*beta) if u is not None else None
            for scale in (.99,1.,1.01):
                w,D0=scale*omega,scale*D
                S=w*age(w*sqrt(2),D0,beta,x)/sqrt(2)
                theta=2*S*a/sqrt(m)
                assert sin(theta)<-.6 and (1 if k==.4 else -1)*cos(theta)>.6
                for z in (1,-1):
                    h=w*np.hypot(z+a*t,sqrt(d))
                    p=integrated(h,D0,beta,x)
                    p0=integrated(np.array(w*sqrt(2)),D0,beta,x)
                    P=weight*np.exp(-1j*(p-p0))
                    ideal=weight*np.exp(-1j*z*a*t*S)
                    error=np.linalg.norm(P-ideal)
                    assert error<.0246
                    def marginal(M,correct):
                        z=np.sum(abs(M.conj().T@P)**2,axis=1)
                        assert abs(sum(z)-1)<1e-12
                        return (z if correct==1 else z[::-1])@miss
                    ex,ey=marginal(U,1 if k==.4 else -1),marginal(V,-z)
                    assert 5*(ex+ey)<.00711
                    if scale==1 and z==1:
                        print(' %.1f   %5s       %.7f       %.7f          %.9f       %.9f'%
                              (k,'late' if u is None else 'u=%d'%u,theta,error,ex,ey))
    print('36 full symmetric-state tests of coupling, source, exposure and scale uncertainty.')
    print('Bounded angular energy. Late single-target contrasts for m growing at fixed Omega.')
    for m in (4,16,64,256,1024):
        omega=1.;a=.05;d=1.;beta=1.
        T=pi*sqrt(m)*sqrt(1+d)/(4*a*omega)
        # log D is more stable than D in the very late limit.
        L=beta*T
        logD=np.log(2*omega*sqrt(1+d))-L-np.log1p(-exp(-2*L))
        z=(m-1-2*np.arange(m))/sqrt(m)
        def f(a0):
            h=omega*np.hypot(1+a*a0,sqrt(d))
            return (h*(np.log(2*h)-logD)-h)/beta
        val=weights(m-1)@np.sin(f(z+1/sqrt(m))-f(z-1/sqrt(m)))
        assert (1-val)/2<pi*pi*a*a/8
        print('m=%4d   log D=%10.4f   spin error %.8f'%(m,logD,(1-val)/2))

if __name__=='__main__':
    exact()
    finite()
    budget()
    exact_copies()
    examples()
