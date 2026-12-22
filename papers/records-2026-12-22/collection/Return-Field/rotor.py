"""Checks for Rotor.md. Python 3, NumPy. No data or random inputs."""
from fractions import Fraction as F
from math import pi, sqrt, exp
from cmath import exp as cexp
import numpy as np


def haar_checks():
    # Quaternions, phases and Haar integration for class functions.
    # Gauss-Chebyshev of the second kind on x0, uniform roots on S1.
    theta = (2*pi/48)*np.arange(48)[None, :]
    a = (pi/48)*np.arange(1,48)[:, None]
    wt = 2/48**2 * np.sin(a)**2
    phase = np.exp(1j*theta)
    trace = phase * 2*np.cos(a)
    det = phase**2
    R = trace.real/2
    def measure(q):
        density = wt * abs(q)**2
        assert abs(np.sum(density)-1) < 3e-13
        return np.sum(density * R)
    for sign in [-1,1]:
        for lam in [0.5,1,1.01,3/7,5]:
            for u in [0,.1,.6,2,17,294]:
                q = (cexp(-1j*(3+lam)*u)*trace+sign*cexp(-4j*lam*u)*det)/sqrt(2)
                assert abs(measure(q)-sign*np.cos(3*(lam-1)*u)/4) < 1e-12
        centre = np.sin(3*a)/np.sin(a)
        q = centre/sqrt(2) + sign*(trace+trace.conj())/2
        assert abs(measure(q)-sign*sqrt(2)/4) < 1e-12
        product = 2*np.cos(a)/sqrt(2)+sign*(phase+phase.conj())/2
        assert abs(measure(product)-sign*sqrt(2)/4)<1e-12
        assert abs(measure((trace+sign*trace.conj())/sqrt(2))) < 1e-12
    # Equal mixture over a finite unitary 1-design. Only balanced
    # moments of bidegree (1,1) survive the independent phase averages.
    pauli=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],np.diag([1,-1])])
    design=np.concatenate([z*pauli for z in [1,1j,-1,-1j]])
    rel=np.einsum('aij,bij->ab', design.conj(), design).real/2
    for sign in [-1,1]:
        dens=abs(design[:,None,0,0]+sign*design[None,:,0,0])**2
        assert abs(np.mean(dens)-1)<1e-13
        assert abs(np.mean(dens*rel)-sign/8)<1e-13
    print('Haar comparisons: trace +/-1/4, second optimum +/-sqrt(2)/4, nonsinglet +/-1/8.')


def extremal():
    # All outgoing resonances in the (|n|,ell) box, counted by component.
    best,second,neighbours=[],[],0
    for n in range(81):
        for l in range(1,81):
            if (n-l)%2: continue
            lam=F(2*l+1,2*n+1)
            e=lam*n*n+l*(l+2)
            assert e==lam*(n+1)**2+(l-1)*(l+1)
            # Squared cost per mean in units En.
            cost2=(e/8)**2*F(16,2 if n==0 else 1)
            (best if lam==1 else second).append((cost2,lam,n,l))
            neighbours += 1
    assert min(best)==(4,1,1,1) and min(second)==(8,5,0,2)
    print(neighbours,'exact resonance components. Best costs 2 at lambda 1 and 2 sqrt(2) at lambda 5.')


def finite():
    # Matrix inequality after triangular averaging in the class subspace.
    pairs=np.array([(n,l) for n in range(-14,15) for l in range(15) if (n-l)%2==0])
    n,l=pairs.T
    near=np.abs(pairs[None,:,:]-pairs[:,None,:])
    graph=np.all(near==1,axis=2)/4
    count=0
    for lam in [0.003,.1,1/3,3/7,.85,.95,1.05,1.5,7/3,3,5,7,9,9.5]:
        e=lam*n*n+l*(l+2)
        for duration in [110,200,419]:
            diff=e[:,None]-e[None,:]
            weighted=graph*np.sinc(diff*duration/(4*pi))**2
            # Suppressed phase is a unitary conjugation commuting with energy.
            bound=16/(.1*duration)**2
            diagonal=np.diag(e/((8-.1)*2*sqrt(2)))
            for sign in [-1,1]:
                assert np.linalg.eigvalsh(sign*weighted-diagonal)[-1]<=bound+1e-11
                count+=1
    upper=4/(2*sqrt(2)*7.9)+16/20**2
    assert upper<.22
    p=2*exp(-33000*.015**2/2)
    assert p<.05
    print(count,'finite-window matrix comparisons. Alternative upper bound %.7f.'%upper)
    print('33000 independent readings, classification error bound %.7f.'%p)


def exchange():
    # Construct swaps directly in the tensor product, then compare
    # the Casimir formula against explicit tensor generators.
    count=0
    for d in [2,3,4,5]:
        hs=[]
        for i in range(d):
            for j in range(i,d):
                a=np.zeros((d,d),complex)
                if i==j:
                    a[i,i]=sqrt(d)
                    hs.append(a)
                else:
                    a[i,j]=a[j,i]=sqrt(d/2)
                    hs.append(a.copy())
                    a[i,j]*=1j
                    a[j,i]*=-1j
                    hs.append(a)
        for r in range(1,7):
            size=d**r
            if size>250: break
            base=np.arange(size).reshape((d,)*r)
            swaps=np.zeros((size,size),int)
            for i in range(r):
                for j in range(i):
                    swaps[np.arange(size),base.swapaxes(i,j).ravel()] += 1
            s=np.linalg.eigvalsh(swaps)
            assert np.max(abs(s-np.rint(s)))<1e-10
            if size<=65:
                casimir=np.zeros_like(swaps,dtype=complex)
                for h in hs:
                    rep=sum(np.kron(np.kron(np.eye(d**j),h),np.eye(d**(r-j-1))) for j in range(r))
                    casimir+=rep@rep
                assert np.max(abs(casimir-(r*d*d*np.eye(size)+2*d*swaps)))<1e-10
            for m in set(map(round,s)):
                for k in range(4):
                    q=r-d*k
                    val=r*d*d+2*d*m+q*q-r*r
                    for b in [F(0),F(1,2),F(3,7),F(-1,3)]:
                        actual=F(val,d)+2*b*q+d*b*b
                        predicted=d*q+2*b*q+d*b*b
                        assert (actual-predicted)%2==0
                        count+=1
    print(count,'integer exchange and twisted revival phase checks passed.')


if __name__=='__main__':
    haar_checks()
    extremal()
    finite()
    exchange()
