"""R277. Exact worst case for the specified pooled diagnostic, finite replay."""
import numpy as np
from calibrate import B,certificate,fork,unit,norm,ket
def Z(q):
    return 20+2*(1+np.sqrt(1-q))**2+2*(1+np.sqrt(q/2))**2
def cost(q,x):
    if q==0:return 0.
    return (q*(x-1)/(np.sqrt(x)+np.sqrt((1-q)*x+q)))**2
def least(q,t):return (cost(q,1+t)+cost(q,1-t))/(2*Z(q))
def untuned(q,t):return q*((np.sqrt(1+t)-1)**2+(np.sqrt(1-t)-1)**2)/(2*Z(q))
def best(q,t):
    T=fork(q,t)
    for i,x in enumerate([1+t,1-t],1):
        v=(1-q)*x+q
        r=q/v if v else 0
        T[0][1+i]=np.sqrt(1-r)*ket(3,i,i)
        T[0][3+i]=np.sqrt(r)*ket(3,0,i)
    return T
def shots(p,alpha=.05):return int(np.ceil(np.log(alpha)/np.log1p(-p))) if p else None
def run():
    print('First output 80 percent versus 50 percent. Zero clicks, 95 percent one-sided exclusion.')
    print('  q         fixed reset      least p(click)      trials at least p')
    for q in (1.,.2,.01,.001,.00001,0.):
        p=least(q,.6)
        print(f'{q:7g}     {untuned(q,.6):13.6g}    {p:13.6g}    {shots(p)}')
    rng=np.random.default_rng(2772)
    tests=0
    for q in [0,1.e-5,.01,.2,.8,1.]:
        K=fork(q,0.)
        grid=[least(q,t) for t in np.linspace(0,1,1001)]
        assert all(np.diff(grid)>0) if q else all(x==0 for x in grid)
        for t in [-1.,-.99,-.6,-.2,0.,.001,.5,.6,.9,1.]:
            T=best(q,t)
            p,z,*_=certificate(K,T,unit(3),B)
            assert abs(z-Z(q))<1.e-10 and abs(p-least(q,t))<1.e-13
            assert abs(norm(T[0][0]@unit(3))**2-(1+t)/2)<1.e-12
            assert p<=untuned(q,t)+1.e-12
            tests+=1
    print(f'{tests} exact-form constructions replayed numerically, including zero branch probabilities.')
    n=0
    for m in (1,2,3,6,9):
        for q in (.0001,.03,.4,1.):
            for rep in range(10):
                R=rng.normal(size=(6*m,m))+1j*rng.normal(size=(6*m,m))
                T=[list(np.linalg.qr(R)[0].reshape(6,m,m))]
                p,z,*_=certificate(fork(q,0.),T,unit(m),B)
                t=2*norm(T[0][0]@unit(m))**2-1
                assert p+1.e-12>=least(q,t)
                n+=1
    print(f'{n} alternate instruments checked, hidden dimensions 1, 2, 3, 6, 9.')
    # Non-orthogonal rival outputs and extra first outcomes allowed in this relaxation.
    for q in (0.,.01,.8,1.):
        for x,y in rng.dirichlet([1,1,1],size=1000)[:,:2]:
            assert 1-x-y+(cost(q,2*x)+cost(q,2*y))/2>=Z(q)*least(q,2*x-1)-1.e-12
    print('4,000 subnormalized split inequalities passed.')
if __name__=='__main__':run()
