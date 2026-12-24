"""Independent two-channel lattice experiment. Exact finite Hamiltonian,
numerical diagonalization. This does not simulate the large continuum carrier."""
import numpy as np
from scipy.linalg import eig_banded
from scipy.sparse import diags
if not __debug__:raise RuntimeError('Enable assertions')
def test(L,alpha):
    n=L-1
    x=np.arange(1,L)
    def bump(a,b):
        z=np.clip((x-a)/(b-a),0,1)
        g=(z*(1-z))**3
        return g/g.sum()
    f=bump(52,80)
    g=bump(100,140)
    # i=2*(x-1) + lane. Free hopping has energy 2 cos p,
    # v=2 at p=-pi/2. Ready gives +i on the blank if alpha=1/2.
    h=np.zeros((3,2*n))
    h[0,::2]=-2*alpha*np.pi*f+np.pi*g
    h[0,1::2]=np.pi*g
    h[1,::2]=-np.pi*g
    h[2,:-2]=1
    E,U=eig_banded(h,lower=True)
    H=diags([h[2,:-2],h[1,:-1],h[0],h[1,:-1],h[2,:-2]],[-2,-1,0,1,2])
    residual=np.max(np.linalg.norm(H@U-U*E,axis=0))
    assert residual<1.e-11
    assert np.min(np.diff(E))>1.e-11
    init=np.zeros(2*n,complex)
    init[::2]=bump(1,49)*np.exp(-1j*np.pi*x/2)
    init/=np.linalg.norm(init)
    c=U.T@init
    assert abs(np.vdot(c,c)-1)<1e-11
    prob=abs(c)**2
    avg=prob@np.sum(U[1::2,:]**2,axis=0)
    if alpha==0:
        assert abs(avg-.5)<1e-8
    else:
        assert abs(avg-(1-120/L))<.005
    t=(np.array([25,180,2*L-180,2*L-25])-25)/2
    z=U@(c[:,None]*np.exp(-1j*E[:,None]*t))
    clicks=np.sum(abs(z[1::2])**2,axis=0)
    assert clicks[0]<1e-15 and clicks[1]>.995 and clicks[2]>.98 and clicks[3]<.025
    if L==512:
        # Exact integrals of every finite-dimensional phase for the
        # continuous mean from launch to T. Pair i<j with its conjugate.
        i,j=np.triu_indices(len(E),k=1)
        gap=E[j]-E[i]
        O=U[1::2,:].T@U[1::2,:]
        f=np.conj(c[i])*c[j]*O[i,j]
        times=L*np.array([1.,10.,100.,1000.,10000.,100000.])
        C=4*np.sum(abs(f)/gap)
        curve=[]
        for T in times:
            x=T*gap/2
            val=avg+2*np.real(np.sum(f*np.exp(-1j*x)*np.sinc(x/np.pi)))
            assert abs(val-avg)<=C/T+1e-11 and 0<=val<=1
            curve.append(val)
        summary.append([alpha,curve,C/L])
    return avg,clicks
summary=[]
print('Box   Tag/pi  Stationary   First pass    Return      After reset    1-120/L')
for L in [256,512,1024]:
    for alpha in [0,.5]:
        avg,c=test(L,alpha)
        print('%4d   %4.1f    %.7f    %.7f     %.7f    %.7f      %.7f'%(L,alpha,avg,*c[1:],1-120/L))
print('Six lattice Hamiltonians passed eigenpair, probability and transit checks.')
print('Continuous mean from launch to m nominal round trips, L=512')
print('Tag/pi     m=1         10        100       1000       10000     100000   error coefficient')
for alpha,values,limit in summary:
    print('  %.1f    '%alpha+' '.join('%.6f'%u for u in values)+'    %.4f'%limit)
