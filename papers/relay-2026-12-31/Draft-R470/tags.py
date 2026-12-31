"""Grid reconstruction of the Bloch score, with failures scored as zero."""
from tables import three,np,pi,X,Y,Z
from itertools import product
S=np.array([(*p,j) for p in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1))
            for j in range(-1,2)])
assert len({((x+3*y)%7,z%3) for x,y,z in S})==21
grid=2*pi*np.array([[j/7,3*j/7,l/3] for j,l in product(range(7),range(3))])
A=np.exp(1j*grid@S.T)
assert np.linalg.norm(A.conj().T@A-21*np.eye(21))<1e-12
def read(k):
    f=three(*k)[:2,0]
    b=np.real([np.vdot(f,T@f) for T in (X,Y,Z)])
    assert abs(np.linalg.norm(b)-np.vdot(f,f).real)<1e-13
    return b
coef=A.conj().T@np.array([read(k) for k in grid])/21
for k in np.random.default_rng(374).uniform(-pi,pi,(1200,3)):
    assert np.linalg.norm(read(k)-np.exp(1j*S@k)@coef)<1.e-12
assert 21*81<42**2
print("21 distinct characters, 1200 independent settings, error below 1e-12")
print("margin from grid allowance 1/42  %.9f"%(1/9-np.sqrt(21)/42))
