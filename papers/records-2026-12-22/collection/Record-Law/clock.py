"""Matrix tests of Clock.md using Frechet derivatives and numerical transport."""
import numpy as np
from scipy.linalg import expm,expm_frechet
from scipy.integrate import solve_ivp
k=np.kron
X0=np.array([[0,1],[1,0]],complex)
Y0=np.array([[0,-1j],[1j,0]])
Z0=np.diag([1.,-1.])
X,Y,Z,G=k(X0,X0),k(Y0,X0),k(Z0,np.eye(2)),k(Z0,Z0)
def comm(A,B):
    return A@B-B@A
assert np.allclose(comm(X,Y),2j*Z)
assert np.allclose(comm(G,X),0) and np.allclose(comm(G,Y),0)
def W(T):
    s,a,b=T
    return expm(-1j*(a*X+b*Y))@expm(-1j*s*G)
def apply(U,A):
    return U@A@U.conj().T
def H(T,f,law):
    s,a,b=T
    u,v,w=f
    if law==1:return u*G+v*X+w*Y
    A,B=expm_frechet(-1j*(a*X+b*Y),-1j*(v*X+w*Y))
    ans=1j*B@A.conj().T+u*G
    if law==2:ans+=u*(a*a+b*b)*apply(A,Z)
    assert np.allclose(ans,ans.conj().T)
    return ans
def K(T,f,g,law):
    e=1e-5
    return ((H(T+e*f,g,law)-H(T-e*f,g,law)-H(T+e*g,f,law)+H(T-e*g,f,law))/(2*e)
         +1j*comm(H(T,f,law),H(T,g,law)))
def symmetry(t,T):
    s,a,b=T
    return np.array([s,a*np.cos(t)-b*np.sin(t),a*np.sin(t)+b*np.cos(t)])
def Q(T,c,law):
    s,a,b=T
    return H(T,np.array([0,-b,a]),law)-Z/2 if c else H(T,np.array([1,0,0]),law)
def rate(T,f,c,law):
    e=1e-5
    return (Q(T+e*f,c,law)-Q(T-e*f,c,law))/(2*e)+1j*comm(H(T,f,law),Q(T,c,law))
rng=np.random.default_rng(21431)
for law in (0,1,2):
    checks=[]
    for _ in range(12):
        T,f=rng.uniform(-1,1,size=(2,3))
        t=.32
        assert np.max(abs(H(symmetry(t,T),symmetry(t,f),law)-apply(expm(-1j*t*Z/2),H(T,f,law))))<1e-10
        row=[]
        for c,g in enumerate([np.array([1.,0,0]),np.array([0,-T[2],T[1]])]):
            d=rate(T,f,c,law)
            assert np.max(abs(K(T,f,g,law)-d))<1e-7
            row.append(np.linalg.norm(d))
        checks.append(row)
    failed=tuple(bool(i) for i in (np.max(checks,axis=0)>1e-7))
    assert failed==[(False,False),(False,True),(True,False)][law]
    print('Law',law,'time and pattern charge failures',failed)
for f in np.eye(3):
    for law in (1,2):assert np.allclose(H(np.zeros(3),f,law),H(np.zeros(3),f,0))
print('All three initial generators agree on all three coordinate velocities.')
ket=np.array([1.,0.,1.,0.],complex)/np.sqrt(2)
A,S=np.pi/4,4/np.pi
ramp=np.array([A,A,0.])
uniform=np.array([S,0.,0.])
def run(law,steps):
    pos=np.zeros(3)
    psi=ket.copy()
    for f in steps:
        sol=solve_ivp(lambda t,x:-1j*H(pos+t*f,f,law)@x,(0,1),psi,
           rtol=1e-11,atol=1e-13,method='DOP853')
        assert sol.success
        pos+=f
        psi=sol.y[:,-1]
    return psi
output=W(ramp+uniform)@expm(-1j*A**3/3*Z)@ket
for law in (0,2):
    vals=[abs(output.conj()@run(law,steps))**2 for steps in [(uniform,ramp),(ramp,uniform)]]
    assert np.max(abs(np.array(vals)-([np.cos(A**3/3)**2]*2 if law==0 else [1.,.5])))<1e-9
    print('Law %d same final binary test, uniform first %.8f, ramp first %.8f'%(law,*vals))
# Two harmonics, a and c grow in opposite orders with nonnegative profiles.
def two(T,f):
    s,a,b,c,d=T
    return G*f[0]+(np.pi/4)*2*(a*a+b*b)*(c*f[3]+d*f[4])*Z
p1=np.array([1.,1.,0.,0.,0.])
p2=np.array([1.,0.,0.,1.,0.])
def two_run(order):
    T=np.zeros(5)
    psi=ket.copy()
    for f in order:
        ans=solve_ivp(lambda t,x:-1j*two(T+t*f,f)@x,(0,1),psi,rtol=1e-11,atol=1e-13)
        assert ans.success
        psi=ans.y[:,-1]
        T+=f
    return psi
for _ in range(16):
    T,f=rng.normal(size=(2,5))
    s,a,b,c,d=T
    assert np.allclose(two(T,np.array([0,-b,a,-2*d,2*c])),0)
    assert np.allclose(two(T,np.eye(5)[0]),G)
    assert np.allclose(comm(G,two(T,f)),0) and np.allclose(comm(Z,two(T,f)),0)
ov=abs(two_run((p1,p2)).conj()@two_run((p2,p1)))**2
assert abs(ov-.5)<1e-9
print('Two harmonics, both charges preserved, squared overlap %.8f'%ov)
