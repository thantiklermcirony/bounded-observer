"""Grid.md. Checks of the eight mean scores and the rotating state count."""
import numpy as np
from fractions import Fraction as Q
from math import gcd

def run(p,q):
    assert gcd(p,q)==1 and q>=4
    n=np.arange(q)
    z=np.exp(2j*np.pi*n*p/q)
    # Each step increments a phase. Period sums give exact H-step means.
    b=np.zeros((4,q,4))
    for x in range(4):
        b[x,:,x]=np.cos(np.pi*p*n/q)**2
        for side in (-1,1):
            b[x,:,(x+side)%4]=np.sin(np.pi*p*n/q)**2/2
    np.testing.assert_allclose(b.sum(axis=2),1.,atol=1e-12)
    M=np.repeat(b.mean(axis=1),q,axis=0)
    F=(b*z[None,:,None].conj()).mean(axis=1)
    F=(F[:,None,:]*z[None,:,None]).reshape(-1,4)
    assert np.max(np.abs(F))<.354
    used=np.zeros(4*q,dtype=int)
    for x in range(4):
        for side in (-1,1):
            y=(x+side)%4
            op=(x+2)%4
            a=F[:,x]-F[:,y]
            penalty=25*M[:,op]
            assert abs(a[x*q].real-penalty[x*q]-.375)<1e-11
            r=(np.abs(a)-penalty).argmax()
            direction=a[r]/abs(a[r])
            scores=(z.conj()[:,None]*direction.conjugate()*a).real-penalty
            maxima=scores.argmax(axis=1)
            assert len(set(maxima.tolist()))==q
            assert np.min(scores.max(axis=1))>.368
            assert np.all(M[maxima,x]>.014) and np.all(M[maxima,y]>.014)
            assert np.all(M[maxima,op]<.0136)
            used[maxima]+=1
    assert np.all(used==2)

def finite_window():
    rng=np.random.default_rng(4031)
    H=64000
    P=rng.dirichlet(np.ones(11),size=11)
    b=rng.dirichlet(np.ones(4),size=11)
    M=np.zeros(11)
    F=np.zeros(11,dtype=complex)
    for j in range(H):
        M+=b[:,2]
        F+=1j**(-j%4)*(b[:,0]-b[:,1])
        b=P@b
    assert np.max(np.abs(P@M-M))<=1.00001
    assert np.max(np.abs(P@F-1j*F))<=2.00001

if __name__=='__main__':
    assert Q(354,1000)**2>Q(1,8)
    assert Q(370,1000)-Q(27,16000)>Q(368,1000)
    assert Q(27,1000)<2*Q(368,1000)
    assert Q(708-368,25000)<Q(368-354,1000)
    assert Q(3,8)-26*Q(1,5200)==Q(37,100)
    trials=[(p,q) for q in range(4,41) for p in range(1,q) if gcd(p,q)==1]
    for p,q in trials:
        run(p,q)
    finite_window()
    print("Rational constants and single-state capacity checks passed.")
    print(f"{len(trials)} settings, periods 4..40. Each of the eight means equals 3/8.")
    print("All rotating directions distinct per pair. Each state used exactly twice.")
    print("Nonperiodic 11-state control: endpoint bounds passed for 64000 steps.")
