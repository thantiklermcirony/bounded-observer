"""Return phases, energy gaps and finite counter checks. NumPy, Python 3.11."""
from math import sin,cos,pi,tan,atan,sqrt,comb
from fractions import Fraction as F
import numpy as np
from transport import ring

def optimum(m):
    u=pi/(2*m)
    v=atan(tan(u)/3)
    return v*m, 4*sin(2*u)*sin(v)

def bands(m,d):
    return np.sort(2*np.cos((2*pi*np.arange(m)+pi-d)/m))

def check(m):
    A,g=optimum(m)
    good=bands(m,A)
    bad=bands(m,pi-A)
    both=np.sort(np.r_[good,bad])
    assert np.max(abs(good+bad[::-1]))<1.e-12
    assert abs(bad[0]-good[0]-g)<1.e-12
    for a in [good,bad,both]: assert abs(np.diff(a).min()-g)<1.e-12
    # Check a mesh of competing two-phase designs against the analytic ceiling.
    grid=np.linspace(0,pi,151)
    ground=-2*np.cos(grid/m)
    gaps=4*sin(pi/m)*np.sin(np.minimum(grid,pi-grid)/m)
    competition=np.minimum(ground[None,:]-ground[:,None],np.minimum(gaps[:,None],gaps[None,:]))
    assert competition.max()<=g+1.e-12
    if m<=13:
        for d in [A,pi-A]:
            turn=np.exp(1j*(pi-d))
            H=ring(m,np.array([[turn]]))
            assert np.max(abs(np.linalg.eigvalsh(H)-bands(m,d)))<1.e-12
        # A diagonal penalty at one list. It does raise the ground energy
        # but no longer leaves a uniform lowest state in the wrong sector.
        wrong=ring(m,np.array([[np.exp(1j*(pi-A))]]))
        wrong[0,0]+=1
        ev,U=np.linalg.eigh(wrong)
        assert ev[0]>good[0] and abs(abs(U[0,0])**2-1/m)>1.e-4
    # Inverse temperature threshold for Pr(wrong)<1%, with one wrong sector.
    def badfraction(beta):
        z0=np.exp(-beta*(good-good[0])).sum()
        z1=np.exp(-beta*(bad-good[0])).sum()
        return z1/(z0+z1)
    lo,hi=0,25/g
    assert badfraction(lo)>.01>badfraction(hi)
    for _ in range(60):
        mid=(lo+hi)/2
        if badfraction(mid)>.01:lo=mid
        else:hi=mid
    print(m,f'angle={A:.9f}, gap={g:.12f}, example inverse temperature at 1%={hi:.2f}')

def triangle():
    # Three lists are the three pairs of a triple. Count modulo three.
    a,g=optimum(3)
    assert abs(g-sqrt(3/7))<1.e-12
    assert np.allclose(bands(3,a)/g,[-3,1,2])
    assert np.allclose(bands(3,pi-a)/g,[-2,-1,3])
    T=[3,5,6]
    turn=np.diag(np.exp(1j*np.array([pi-a,a,a])))
    H=ring(3,turn)
    for x in range(8):
        counts=[(x&t).bit_count() for t in T]
        V=np.zeros((9,9))
        for j,c in enumerate(counts):
            for b in range(3):V[3*j+(c+b)%3,3*j+b]=1
        K=V@H@V.T
        e,U=np.linalg.eigh(K)
        assert np.allclose(e/g,[-3,-2,-2,-1,-1,1,2,3,3])
        assert np.allclose(np.abs(V.T@U[:,0])**2,np.tile([1/3,0,0],3))
        # Three equally weighted times dephase what is needed for a
        # list/offset reading on any state, even with offset coherences.
        step=U@np.diag(np.exp(-2j*pi*e/(3*g)))@U.conj().T
        for b in range(3):
            Q=V[:,b::3]
            for j in range(3):
                P=np.outer(Q[:,j],Q[:,j])
                avg=sum(np.linalg.matrix_power(step,t).conj().T@P@np.linalg.matrix_power(step,t)
                        for t in range(3))/3
                assert np.allclose(avg,Q@Q.T/3)
    # Exact scaled eigenvalues from the two cubics in z=E/g.
    for z in [-3,1,2]:assert z**3-7*z+6==0
    for z in [-2,-1,3]:assert z**3-7*z-6==0
    print('Triangle x 8 patterns: spectrum, ground record and 72 averaged effects passed.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    for m in (3,5,7,9,11,13,715,1287):check(m)
    triangle()
