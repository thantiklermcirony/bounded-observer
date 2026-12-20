"""Many-clock study. Run python -B SlowClock.py. No data downloads or hardware."""
import itertools
from fractions import Fraction as F
import numpy as np
from numpy.linalg import norm
from scipy.integrate import solve_ivp, quad

assert __debug__
def graph(n,kind):
    assert n>=2
    edges=[(k,k+1,1.) for k in range(n-1)]
    if kind=='ring':
        assert n>=3
        edges.append((n-1,0,1.))
    if kind=='star':
        edges=[(0,i,1.) for i in range(1,n)]
    if kind=='uneven':
        edges=[(k,k+1,[.28,1.2,2.4,.7][k%4]) for k in range(n-1)]
        if n>=4:
            edges.extend([(0,n//2,.6),(1,n-1,.4)])
    D=np.zeros((len(edges),n))
    for i,(l,r,c) in enumerate(edges):
        D[i,l],D[i,r]=-np.sqrt(c),np.sqrt(c)
    return D

def modes(D):
    d,v=np.linalg.eigh(D.T@D)
    return np.sqrt(d[1:]),v[:,1:]

def nuclear(A):
    return np.linalg.svd(A,compute_uv=False).sum()

def block(g):
    # One shear per site, three species ordered by species first.
    n=len(g)
    M=np.eye(3*n)
    for j in range(2):
        M[:n,(j+1)*n:(j+2)*n]=-np.diag(g[:,j])
    return M

def frozen(D,g):
    n=D.shape[1]
    ave=(abs(D)@g)/abs(D).sum(axis=1)[:,None]
    M=block(g)
    X=block(ave)@np.kron(np.eye(3),D)
    # Construct inverse without using the analytical commutator formula.
    B=X@np.linalg.inv(M)
    strain=((D@g)**2).sum()
    a=nuclear(B)-3*nuclear(D)
    assert a/2+1e-10>=strain/(32*norm(D,2))
    assert abs(norm(B[:len(D),n:],'fro')**2-strain/2)<1e-10
    assert norm(B,2)<=2*norm(D,2)+1e-10
    # Independent normal mode calculation in mean-free coordinates.
    _,R=modes(D)
    W=np.kron(np.eye(3),R)
    K=W.T@np.linalg.inv(M.T@M)@W
    eig=np.linalg.eigvalsh(np.linalg.cholesky(K).T@W.T@X.T@X@W@np.linalg.cholesky(K))
    assert eig[0]>0
    assert abs(np.sqrt(eig).sum()-nuclear(B))<1e-9
    # Minimum kinetic energy with fixed total momenta from a constrained solve.
    J=np.kron(np.eye(3),np.ones((n,1)))
    p=np.array([1.3,.25,-.125])
    T=np.linalg.inv(M.T@M)
    L=np.block([[T,J],[J.T,np.zeros((3,3))]])
    minim=np.linalg.solve(L,np.r_[np.zeros(3*n),p])[:3*n]
    mu=g.mean(axis=0)
    sig=(g-mu).T@(g-mu)/n
    out=p[1:]+mu*p[0]
    assert abs(minim@T@minim-(p[0]**2+out@np.linalg.inv(np.eye(2)+sig)@out)/n)<1e-10
    return a/2

def test_graphs():
    rng=np.random.default_rng(25177)
    count=0
    print('Fixed network energy and clock lower bounds. Last column is minimum time')
    print('for p=0.99 and energy 17 in clock and signal units, with arbitrary positive masses.')
    print('graph   n    common gate   alternating gates   mass factor     time')
    for kind,n in itertools.product(['path','ring','star','uneven'],[4,8,16,32]):
        D=graph(n,kind)
        freq,R=modes(D)
        h=(R**2)@freq
        assert np.min(h+1e-12-(D**2).sum(axis=0)/freq[-1])>=0
        factor=.5*(h**(2/3)).sum()**1.5
        time=np.sqrt(27/8)*.99*factor/17**1.5
        same=frozen(D,np.tile([.4,.7],(n,1)))
        assert abs(same)<1e-10
        alt=frozen(D,np.tile((np.arange(n)%2)[:,None],(1,2)))
        assert alt>0
        print('%-6s %2d    %.6f    %10.6f        %10.5f   %.5f'%(kind,n,abs(same),alt,factor,time))
        for _ in range(12):
            masses=np.exp(rng.normal(0,1.6,n))
            z=nuclear(D/np.sqrt(masses)[None,:])/2
            assert z+1e-10>=(h/np.sqrt(masses)).sum()/2
            assert z*np.sqrt(masses.sum())+1e-10>=factor
            assert frozen(D,rng.random((n,2)))>=-1e-10
            count+=1
    print(count,'unequal-mass and irregular gate tests passed.')
    D=graph(2,'path')
    var=frozen(D,np.array([[.25,.25],[.75,.75]]))
    assert abs(var-(.75-1/np.sqrt(2)))<1e-12
    margin=1/32+var
    assert F(7,10)**2<F(1,2)<F(71,100)**2
    assert margin-1/36>0 and margin-4/36<0
    print('Two-site fixed-clock difference, q=1 and q=2: %+.8f %+.8f'%(margin-1/36,margin-4/36))

# C^3 degree-seven change. Physical loading occupies the first half of the ramp.
def rise(u):
    x=np.clip(u,0.,1.)
    return x**4*(35+x*(-84+x*(70-20*x))),140*x**3*(1-x)**3

def gates(x):
    h,dh=rise(2*x)
    g,dg=rise(2*x-1)
    return h,g,2*dh,2*dg

def controlled(n,q,p,j,x):
    h,g,_,_=gates(x)
    a=q+j*h
    b=p+g*a
    return (a*a+2*b*b)/(2*n),b/n

def ray(n,q,p,j):
    # Exact one-dimensional classical clock ray by quadrature in position.
    V0=controlled(n,q,p,j,-1)[0]
    def speed(x):
        return np.sqrt(1+(V0-controlled(n,q,p,j,x)[0])/16)
    def integral(f):
        return quad(f,0,1,points=[.5],epsabs=1e-11,epsrel=1e-11)[0]
    end=1+integral(lambda x:1/speed(x))
    f=p/n+integral(lambda x:controlled(n,q,p,j,x)[1]/speed(x))
    return end,1+(4-end)*speed(1),f+(4-end)*controlled(n,q,p,j,1)[1]

def classical(n,kind,T,j,q=0.,p=0.,active=True,tol=3e-9):
    # Full classical equations with equal-gain readers, initially identical.
    # Clock coordinate z=r/v has inertia 32/n. w and P denote each reader.
    D=graph(n,kind)
    k=abs(D).sum(axis=1)/2
    B=D/k[:,None]
    A=abs(B)/2
    L=B.T@(k[:,None]**2*B)
    mass=(1+2*nuclear(D))**2
    v2=32/(mass*n)
    src=np.eye(n)[0]*j*active
    init=np.stack([np.full(n,-T),np.ones(n),np.zeros(n),np.zeros(n),
                   np.full(n,q/n),np.full(n,p/n)])
    def rhs(t,y,energy=False):
        z,vel,u,w,Q,P=y.reshape(6,n)
        h,g,h1,g1=gates(z/T)
        X=Q+h*src
        Y=P+g*X
        U=X+2*g*Y
        dw=B@w
        avg=A@g
        b=B@u-2*avg*dw
        stress=k*k*b
        if energy:
            return ((32/n)*(vel@vel)+v2*(z@L@z)+X@X+2*Y@Y+
                    b@stress+2*(w@L@w))/2
        force=-(src*h1*U+2*g1*(Y*X-A.T@(stress*dw)))/T
        return np.stack([vel,(force-v2*(L@z))*n/32,U,Y,
                         -B.T@stress,B.T@(stress*avg)-L@w]).ravel()
    ts=np.linspace(0,4*T,65)
    sol=solve_ivp(rhs,(0,4*T),init.ravel(),method='DOP853',t_eval=ts,
                  atol=tol/10,rtol=tol,max_step=T/36)
    assert sol.success
    E=np.array([rhs(t,y,True) for t,y in zip(ts,sol.y.T)])
    drift=max(abs(E-E[0]))
    assert drift<1e-5
    z,vel,u,w,Q,P=sol.y[:,-1].reshape(6,n)
    assert abs(Q.sum()-q)+abs(P.sum()-p)<1e-8
    assert z.min()>T
    # With the source disabled its sign does not enter the clock or the fields.
    if not active:
        assert np.max(np.abs(w))==0
    else:
        assert abs((P+Q+src).sum()-(p+q+j))<1e-8
    return z.min()/T,j*w*n/T,drift

def run_classical():
    print('Classical trajectories, both readers identical. Unit source at site 1.')
    print('Scaled clock minimum, last-site and smallest signed position times n/T at time 4T.')
    for kind in ['path','star','uneven']:
        n=5
        for T in [1,4,16,64]:
            z,w,_=classical(n,kind,T,1)
            print('%-6s %3d   %.5f   %+.6f   %+.6f'%(kind,T,z,w[-1],min(w)))
            if T==64:
                assert min(w)>.5
            if T==1 and kind=='path':
                assert w[-1]<.25
        _,wrev,_=classical(n,kind,64,-1,tol=3e-10)
        assert max(abs(w-wrev))<1e-5
    classical(5,'path',4,1,active=False)
    print('Classical energy drift below 1e-5. Reversal with tighter solver and source-off control passed.')
    vals=[ray(n,q,p,j) for n,q,p,j in itertools.product(
        [2,5,16],[-.125,0,.125],[-.125,0,.125],[-1,1])]
    print('54 symmetric-band ray checks. Latest arrival %.6f slow time.'%max(x[0] for x in vals))
    for n,q,p,j in itertools.product([2,5,16],[-.125,0,.125],[-.125,0,.125],[-1,1]):
        end,x,v=ray(n,q,p,j)
        assert end<20/7 and j*v*n>.5 and x>1
    print('Central ray at n=5, scaled signed reading %.6f'%(5*ray(5,0,0,1)[2]))

def ladder(count,mass,frequency):
    a=np.diag(np.sqrt(np.arange(1,count,dtype=float)),1)
    return ((a+a.T)/np.sqrt(2*mass*frequency),
            (1j*(a.T-a))*np.sqrt(mass*frequency/2))

def correction_test():
    # Two sites. Orthonormal difference and mean coordinates.
    # Test the first-order residual on the synchronized vacuum and its correction.
    # The dark reader is decoupled. Oscillator bases are local to each x.
    freq=np.sqrt(2.)
    m=(1+2*freq)**2
    om=freq/np.sqrt(m)
    v=np.sqrt(32/(2*m))
    d=4
    idd=np.eye(d)
    def product(i,a):
        return np.kron(np.kron(a if i==0 else idd,a if i==1 else idd),a if i==2 else idd)
    Y=product(0,ladder(d,m,om)[0])
    X,D=(product(1,u) for u in ladder(d,1,freq))
    W,R=(product(2,u) for u in ladder(d,1,freq))
    unit=np.eye(d**3)
    zero=unit[:,0]
    energy=np.array([om*i+freq*(j+k) for i,j,k in itertools.product(range(d),repeat=3)])
    inv=np.r_[0,1/energy[1:]]
    val,V=np.linalg.eigh(Y)
    dy=val/(np.sqrt(2)*v)
    def mat(f):
        return (V*f)@V.T
    print('Two-site quantum check. Frozen fast residual after the first correction,')
    print('four oscillator levels on each of three active axes. The slow speed is one.')
    for x in [.25,.75]:
        h,g,h1,g1=gates(x)
        b=np.sqrt(2)*g
        state_prime=-1j*(h1/np.sqrt(2)*(X+b*W)+np.sqrt(2)*g1*W@D)@zero
        assert abs(zero@state_prime)<1e-12
        def sq(A):
            return A@A
        def band(e):
            H,G1,*_=gates(x+e*dy)
            _,G2,*_=gates(x-e*dy)
            a=mat((G1+G2)/np.sqrt(2))
            delta=mat((G1-G2)/np.sqrt(2))
            Q=mat(H/np.sqrt(2))
            Z=D+Q-h/np.sqrt(2)*unit
            Z1=a@Q+delta@Z
            Z2=R-b*D+a@Z+delta@Q
            return .5*(sq(Q)+sq(Z)+sq(Z1)+sq(Z2)+2*sq(X+b*W-a@W))
        init=band(0)
        first=(band(1e-5)-band(-1e-5))/(2e-5)
        assert norm(first-first.conj().T)<1e-9
        assert abs(zero@first@zero)<1e-9
        correction=inv*(1j*state_prime-first@zero)
        assert norm(energy*correction-1j*state_prime+first@zero)<1e-9
        def residual(e):
            return norm((band(e)-init)@(zero+e*correction)+e*(energy*correction-1j*state_prime))
        series=np.array([residual(1/t) for t in [64,128,256,512]])
        assert np.all((series[:-1]/series[1:]>3.65)&(series[:-1]/series[1:]<4.35))
        print(' x=%.2f '%x+' '.join('%.5e'%z for z in series))

def scalar_packet(T,N,steps):
    # Direct propagation of the effective band only. Remove the mean carrier.
    # Spectral derivative, free half steps combined by sampling after a full shift.
    eps=1/T
    n=5
    x=np.arange(N)*(10/N)-4
    k=2*np.pi*np.fft.fftfreq(N,d=10/N)
    f=np.maximum(1-((x+1)/(.9*np.sqrt(eps)))**2,0)**5
    f=f/norm(f)
    V,b=controlled(n,0.,0.,1,x)
    dt=4/steps
    mult=np.exp(-1j*dt*(32+eps*k)**2/(64*eps))
    half=np.exp(-.5j*dt*V/eps)
    velocity=b*n
    pos=0.
    leak=0.
    for i in range(steps):
        pos+=.5*dt*(abs(f)**2@velocity)
        f=half*np.fft.ifft(mult*np.fft.fft(half*f))
        pos+=.5*dt*(abs(f)**2@velocity)
        leak=max(leak,np.sum(abs(f[(x<-3.75)|(x>5.75)])**2))
    assert abs(norm(f)-1)<1e-10 and leak<1e-7
    return np.array([np.sum(abs(f[x>=1])**2),pos])
def packet_check():
    print('Effective quantum clock packet only, n=5, s=4. T   crossing probability   scaled mean')
    edge=5*ray(5,0.,0.,1)[2]
    for T in [2,8,32,128]:
        coarse=scalar_packet(T,1024,512)
        fine=scalar_packet(T,2048,1024)
        assert np.max(abs(fine-coarse))<1e-6
        print(' %3d   %.8f   %.8f'%(T,*fine))
    assert abs(fine[1]-edge)<1e-4
if __name__=='__main__':
    test_graphs()
    run_classical()
    correction_test()
    packet_check()
