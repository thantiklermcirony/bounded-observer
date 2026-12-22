"""Stress the sufficient, nonsharp three-site endpoint calibration on general pair terms."""
from shared import np,pi,s,words,score,evolve
from itertools import product
from math import sqrt
def run():
    ps=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    basis=np.array([np.kron(ps[i],np.kron(ps[j],ps[k])) for i,j,k in product(range(4),repeat=3)
                    if 0<sum(t!=0 for t in [i,j,k])<=2])
    assert len(basis)==36
    rng=np.random.default_rng(4010)
    yes=no=0
    for i in range(1200):
        j=np.array([0,0,0,-1,0,-1,0,0])
        if i%2:
            j=rng.integers(-3,4,8);j[0]+=-2-s@j
        F=np.diag(s/4+j)+10**rng.uniform(-5,-.8)*np.einsum('i,ijk->jk',rng.normal(size=36),basis)/6
        assert abs(s@F.diagonal())<1e-10
        end=evolve(F,1)
        err=max(0.,2-2*abs(np.vdot(1j*s,end.diagonal())/8))
        w=np.ptp(np.linalg.eigvalsh(F))/2
        if 4*err>=1 or 2*sqrt(2*err)+8*w*err>=1:
            no+=1;continue
        v=score(evolve(F,.5),.75,.5)
        cap=21/32+(3/(2*(2+sqrt(2)))+21/8)*err
        assert v<=cap+1e-11
        yes+=1
    assert yes>500 and no>0
    print(yes,"inside the sufficient calibration. All obey the bound.")
    print(no,"outside. No inference from this calibration.")
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
