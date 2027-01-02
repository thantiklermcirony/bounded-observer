"""Check all equal, unmarked phases including complex ones on noncommuting paired links."""
from carried import np,five,wave
from coherent import dag
if not __debug__:raise RuntimeError('Enable assertions')

def web(e):
    q=3
    H=five()
    V=np.array([wave(h,e) for h in H])
    Q=np.array([np.kron(v,v.conj()) for v in V])
    s=np.ones(5)/np.sqrt(5)
    S=np.einsum('ij,iab->iajb',np.eye(5),Q).reshape(45,45)
    E=np.kron(s[:,None],np.eye(q*q))
    P=E@dag(E)
    p=S@P@dag(S)
    X=Q.mean(0)
    w,h=np.linalg.eigh(np.eye(q*q)-X@dag(X))
    return E,P,p,w,h

def evolution(P,p,alpha,beta):
    I=np.eye(len(P))
    return (I+(np.exp(1j*beta)-1)*p)@(I+(np.exp(1j*alpha)-1)*P)

def compare(e,alpha,beta,n):
    E,P,p,w,h=web(e)
    M=evolution(P,p,alpha,beta)
    init=E@h
    arrived=np.linalg.matrix_power(M,n)@init
    observed=np.linalg.norm(arrived-P@arrived,axis=0)**2
    x=np.clip(1-w,0,1)
    ca=np.cos((alpha+beta)/2)
    cb=np.cos((alpha-beta)/2)
    cg=np.clip(x*ca+(1-x)*cb,-1,1)
    # sin(n gamma)/sin gamma by recurrence also at repeated eigenvalues
    previous=np.zeros_like(x)
    current=np.ones_like(x)
    for _ in range(n-1):previous,current=current,2*cg*current-previous
    predicted=4*np.sin(beta/2)**2*x*(1-x)*current**2
    assert np.max(abs(predicted-observed))<1e-8
    return w[-1],observed[-1]

if __name__=='__main__':
    rng=np.random.default_rng(564)
    for _ in range(40):
        compare(rng.uniform(.001,1),rng.uniform(0,7),rng.uniform(0,7),rng.integers(1,50))
    print('360 noncommuting angle, size and singular-mode comparisons passed.')
    pi=np.pi
    print('R epsilon=1. Largest width mode. Columns R, R^2 w, reflections, matched with detuning 2/R, both i, opposite i and -i')
    for n in (16,64,256,1024):
        configs=[(pi,pi),(pi+2/n,pi+2/n),(pi/2,pi/2),(pi/2,-pi/2)]
        checks=[compare(1/n,a,b,n) for a,b in configs]
        print(n,'%.8f'%(checks[0][0]*n*n),*['%.8f'%p for w,p in checks])
    assert checks[0][1]>.1 and checks[2][1]<1e-4 and checks[3][1]>.1
