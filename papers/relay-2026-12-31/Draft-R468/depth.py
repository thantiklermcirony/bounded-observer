"""R468. Explicit extra-depth implementation and exact rational bounds."""
from fractions import Fraction as Q
from selection import W
from tick import np,phase,S,g,adj,I
from scipy.linalg import block_diag

Pi=np.diag([1.,1.,0,0,0,0,0,0])
r=np.exp(1j*np.pi/3)
C=np.eye(8)+(r-1)*Pi
assert np.isclose((r-1)**2,-r)
rng=np.random.default_rng(4687)
for k in [np.zeros(3),np.full(3,np.pi),*rng.uniform(-np.pi,np.pi,(50,3))]:
    U=W@block_diag(-I,*(phase(t,s) for t,s in zip(k,S)))@W
    p=np.linalg.norm(U[:2,0])**2
    for j in range(6):
        block=U[:2,:2]
        scalar=np.trace(adj(g(k))@block)/2
        assert np.max(abs(block-scalar*g(k)))<2.e-11
        assert abs(abs(scalar)**2-(1-(1-p)**(3**j)))<2.e-11
        assert np.max(abs(adj(U)@U-np.eye(8)))<2.e-11
        U=U@C@adj(U)@C@U
print("52 settings times six depths preserve the target after selection.")
print("shift ceiling    guaranteed minimum success    lower bound on worst loss")
for R in (1,3,9,27,81,243):
    n=2*R-1
    T=(2**n+Q(1,2**n))/2
    gap=2/(1+T)
    failure=Q(24,25)**R
    assert gap<=failure
    print("%13d    %.10f                 %.3g"%(R,float(1-failure),float(gap)))
assert Q(24,25)**243 < Q(1,20000)
print("Minimum at 243 exceeds 99.995%. No finite depth gives certainty everywhere.")
