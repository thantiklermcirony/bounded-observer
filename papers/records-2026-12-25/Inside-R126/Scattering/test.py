"""Direct second-order comparison at a deliberately smaller carrier.
No reliance on resolving 2^40 oscillations by numerical integration."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.linalg import expm
I=np.eye(2,dtype=complex)
Z=np.diag([1.,-1.])
X=I[::-1].copy()
Y=np.array([[0,-1j],[1j,0]])
axes=[Z,X,Y,-Z]
def profile(t):return 64*t**3*(1-t)**3
def channel(k0,eps):
    # Integrate psi,psi' in fixed coordinates, independent of rotating-frame proof.
    mass=np.eye(4,dtype=complex)
    U=I.copy()
    for A in axes:
        def rhs(t,V):
            V=V.reshape(4,4)
            return np.vstack((V[2:],-k0**2*(I+eps*profile(t)*A)@V[:2])).ravel()
        s=solve_ivp(rhs,(0,1),mass.ravel(),method='DOP853',rtol=2e-13,atol=2e-14)
        assert s.success
        mass=s.y[:,-1].reshape(4,4)
        pos=quad(lambda t:np.sqrt(1+eps*profile(t)),0,1,epsabs=1e-13,epsrel=1e-13)[0]
        neg=quad(lambda t:np.sqrt(1-eps*profile(t)),0,1,epsabs=1e-13,epsrel=1e-13)[0]
        U=expm(-.5j*k0*((pos+neg)*I+(pos-neg)*A))@U
    bases=np.block([[I,I],[-1j*k0*I,1j*k0*I]])
    transfer=np.linalg.solve(bases,mass@bases)
    R=-np.linalg.solve(transfer[2:,2:],transfer[2:,:2])
    T=transfer[:2,:2]+transfer[:2,2:]@R
    assert np.linalg.norm(T.conj().T@T+R.conj().T@R-I)<1e-10
    eta=2*eps/(1-eps)
    reflection=np.linalg.norm(R,2)
    defect=np.linalg.norm(T-U,2)
    if eta<1:
        r=eta/(1-eta)
        assert reflection<=r+1e-10 and defect<=eta*r+r*r+1e-10
    return reflection,defect
print('Carrier  Amplitude  Reflection norm   Forward defect')
for eps in [.005,.05,.3,.8]:
    for k in [1.5,8,22]:
        r,t=channel(k,eps)
        print(f'{k:5.1f}     {eps:.3f}       {r:.7f}         {t:.7f}')
        if eps==.8 and k==1.5: assert r>.25
print('Twelve independent two-channel tests passed, including outside the smallness regime.')
