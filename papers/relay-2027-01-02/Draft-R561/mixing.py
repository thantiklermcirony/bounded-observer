"""Tests of the scaled return law. Conditional radial integral, no claims of equilibrium sampling."""
from coherent import walk, dag
from carried import np, wave
from scipy.integrate import quad
from scipy.special import gammaln
from itertools import combinations
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(563)
def random_h(q):
    z=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    h=(z+dag(z))/2
    return h-np.trace(h)/q*np.eye(q)
def quartic(y):
    return sum(.5*np.linalg.norm((y[i]-y[j])@(y[k]-y[j])-(y[k]-y[j])@(y[i]-y[j]))**2
             for i,j,k in combinations(range(5),3))
def eig(y):
    q=len(y[0])
    G=np.array([np.kron(t,np.eye(q))-np.kron(np.eye(q),t.conj()) for t in y])
    a=G-G.mean(0)
    V=(a@a).mean(0)
    return np.linalg.eigvalsh(V)
def links(y,e):
    return np.array([np.kron(u,u.conj()) for u in [wave(h,e) for h in y]])
def test():
    for q in (3,4,6,8):
        a=q*q-1
        y=np.array([random_h(q) for _ in range(4)]+[np.zeros((q,q))])
        y=y/quartic(y)**.25
        assert abs(quartic(y)-1)<1e-10
        v=eig(y)
        assert abs(v[0])<1e-12 and v[1]>1e-7
        prediction=np.sin(2*np.sqrt(v[1:]))@np.sin(2*np.sqrt(v[1:]))/a
        errors=[]
        for n in (16,64,256,1024):
            Q=links(y,1/n)
            X=Q.mean(0)
            w=np.linalg.eigvalsh(np.eye(q*q)-X@dag(X))
            got=np.mean(np.sin(2*n*np.arcsin(np.sqrt(w[1:])))**2)
            errors.append(abs(got-prediction))
            if n==16:
                C,E=walk(Q)
                T=dag(E)@np.linalg.matrix_power(C,n)@E
                check=(q*q-np.linalg.norm(T)**2)/a
                assert abs(got-check)<1e-10
        assert errors[-1]<1e-5
        print('q',q,'scaled limit %.7f'%prediction,'errors for n=16,64,256,1024',*['%.3g'%x for x in errors])
        # Integrate over r^4 ~ Gamma(a,1) exactly in law, conditional on this fixed ray.
        def density(r):
            return 4*np.exp((4*a-1)*np.log(r)-r**4-gammaln(a)) if r>0 else 0.
        def average(t):
            return quad(lambda r:density(r)*np.mean(np.sin(2*t*r*np.sqrt(v[1:]))**2),
                        0,7,epsabs=1e-10,limit=1000)[0]
        assert abs(quad(density,0,7)[0]-1)<1e-10
        values=[average(t) for t in (0,1,5,25,100)]
        print('single fixed ray with Gamma radius at T=0,1,5,25,100:',*['%.7f'%x for x in values])
        assert abs(values[-1]-.5)<.01
if __name__=='__main__':test()
