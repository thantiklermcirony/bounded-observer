"""Finite comparison-to-dynamics checks. No experimental data."""
from frame import *
def expectation(gates,op,state):
    h=dagger(op)@gates@op
    pairs=[(i,j) for i in range(6) for j in range(6) if i//2!=j//2]
    c=np.array([(h[i]@gates[j]-gates[j]@h[i])/2 for i,j in pairs])
    return np.trace(((adj(c)@c).mean(axis=0))@state).real
def additive(h,sites):
    return np.trace(h)/q*np.eye(q)+sum(np.vdot(b,h)/q*b for site in sites for b in site)
def loss(gates,u,sites):
    A=dagger(u)@gates@u
    return sum(rms(a-sum(np.vdot(b,a)/q*b for b in sites[i//2]))**2 for i,a in enumerate(A))
def basis(v):
    return [[v@local(np.linalg.matrix_power(Z,a)@np.linalg.matrix_power(X,b),i)@dagger(v)
            for a,b in product(range(3),repeat=2) if a+b] for i in range(3)]
def check_case(gates,prep,rho,H,t):
    p,beta,e,(_,v)=calibration(gates,prep,rho)
    assert 0<=p<.00232
    true=v@R@dagger(v)
    sites=basis(v)
    state=(prep@rho@adj(prep)).mean(axis=0)
    u=unit(H,t)
    f=expectation(gates,u,state)
    fs=expectation(true,u,np.eye(q)/q)
    assert abs(sqrt(f)-sqrt(fs))<=beta+2*e+1e-10
    L=loss(true,u,sites)
    assert 8*fs-1e-10<=L<=32*fs+1e-10
    norm=rms(H-additive(H,sites))
    diam=np.ptp(np.linalg.eigvalsh(H))
    assert 0<t*diam<np.pi
    factor=np.sinc(t*diam/np.pi)
    assert 6*(factor*t*norm)**2-1e-10<=L<=18*(t*norm)**2+1e-10
    low=2*max(0,sqrt(f)-beta-2*e)/(3*t)
    high=min(diam/2,4*(sqrt(f)+beta+2*e)/(sqrt(3)*t*factor))
    assert low-1e-10<=norm<=high+1e-10
    return low,norm,high
def limits(n,m):
    p,f=[-np.expm1(log(.025)/a) for a in (n,m)]
    assert 16*p*(1-p)<1/27
    beta,e=mixed_bound(p)
    return min(.5,4/sqrt(3)*(sqrt(f)+beta+2*e))
def main():
    rng=np.random.default_rng(5448)
    count=0
    for eta in [.0001,.001,.005,.012]:
        G,P,rho,h=device(rng,eta)
        A=haar(q,rng)
        H=A+dagger(A)
        H/=np.ptp(np.linalg.eigvalsh(H))
        for t in [.01,.3,np.pi/2,2.9]:
            v=check_case(G,P,rho,H,t)
            count+=1
            if t==np.pi/2:
                print('Noise %.4f interval endpoints around computed interaction: %.5f %.5f %.5f'%(eta,*v))
    print('Joint noisy examples',count)
    r=np.diag([1.,1.,-1.])
    h=local(r,0)@local(r,1)
    u=unit(h,np.pi/2)
    assert rms(u+1j*h)<1e-12
    assert abs(expectation(R,u,np.eye(q)/q))<1e-12
    A=basis(np.eye(q))
    gamma=rms(h-additive(h,A))
    assert gamma>.8
    t=.0001
    assert abs(loss(R,unit(h,t),A)/(t*gamma)**2-6)<1e-6
    print('Cutoff input gamma %.8f, zero cross-digit failure at diameter times wait = pi'%gamma)
    sig=np.diag([1.,-1.])
    coupled=np.kron(local(r,0),sig)
    extended=np.array([np.kron(b,np.eye(2)) for b in R])
    for t in (.03,.1,.4,1.,2.):
        assert expectation(extended,unit(coupled,t),np.eye(54)/54)<1e-14
    print('Spectator escape checked at five waits')
    for n,m in [(2000,2000),(100000,20000),(1000000,5000)]:
        print('Ideal zero-failure plan %d and %d: upper bound / diameter %.6f'%(n,m,limits(n,m)))
if __name__=='__main__':
    main()
