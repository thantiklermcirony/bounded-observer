"""R417. Hidden-delay calibration, necessity and stability in finite sectors."""
from itertools import combinations,product
import numpy as np

def waits(E):
    gaps=sorted({b-a for a,b in combinations(E,2)})
    return np.array([sum(b*np.pi/g for b,g in zip(bits,gaps))
                     for bits in product((0,1),repeat=len(gaps))])

def check(E):
    m=len(E)
    battery=sorted({a-b for a in E for b in E})
    t=waits(E)
    Z=np.exp(-1j*np.outer(t,E))
    assert abs(Z.conj().T@Z/len(t)-np.eye(m)).max()<1e-13
    phi=Z.mean(axis=1)
    assert abs(np.mean(abs(phi)**2)-1/m)<1e-13
    assert min(battery)==min(E)-max(E) and max(battery)==-min(battery)
    def support(B):
        return [sum(a-b in B for b in E) for a in E]
    assert support(battery)==[m]*m
    for lost in battery:
        assert min(support(set(battery)-{lost}))<m
    print(E, 'rungs',len(battery),'span',max(battery)-min(battery),
          'settings with multiplicity',len(t),'mean %.8f'%np.mean(abs(phi)**2))
    # Explicit Fourier encoding and immediate-repeat probability.
    F=np.exp(2j*np.pi*np.outer(range(m),range(m))/m)/np.sqrt(m)
    for row in F:
        assert abs((Z*row)@row.conj()-phi).max()<1e-13
    # Random matrices need not be physical. The residual lemma holds even here.
    rng=np.random.default_rng(sum(E))
    T=np.linspace(-2,2,47)
    W=np.exp(-1j*np.outer(T,E))
    for i in range(100):
        k=1+i%m
        X=np.zeros((m,7),complex)
        X[:k]=rng.normal(size=(k,7))+1j*rng.normal(size=(k,7))
        y=X.sum(axis=0)
        p0=np.vdot(y,y).real
        avg=np.mean(np.sum(abs(Z@X)**2,axis=1))
        assert p0<=k*avg+1e-10
        var=avg-p0/m
        r=W@X-np.outer(W.mean(axis=1),y)
        assert np.all(np.sum(abs(r)**2,axis=1)<=m*(1-abs(W.mean(axis=1))**2)*var+1e-10)
    # Projection agreeing on the first record acts as a scalar on its input.
    col=F[0]
    P=np.outer(col,col.conj())
    for w in W:
        R=np.eye(m)-2*P
        echoed=P@(w*(R@(w*col)))
        assert np.linalg.norm(echoed-((w**2).mean()-2*w.mean()**2)*col)<1e-13

if __name__=='__main__':
    for E in ([0,1],[0,1,2,3],[0,1,4,6],[0,2,3,7,11]):
        check(E)
    print('Each deleted rung loses a transition. 400 residual checks and 188 echoes passed.')
