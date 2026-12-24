"""A factorizing two-step trace with noncommuting local actions."""
import numpy as np
import itertools
if not __debug__: raise RuntimeError('Enable assertions')

I=np.eye(2,dtype=int)
U=np.diag([1,1,1,-1])
X=I[::-1]
def A(a):return np.kron(a,I)
def B(b):return U@np.kron(I,b)@U

for a,b in itertools.product(np.eye(4,dtype=int).reshape(4,2,2),repeat=2):
    assert (A(a)@B(b)).trace()==a.trace()*b.trace()
C=A(X)@B(X)
D=B(X)@A(X)
assert np.array_equal(C,-D)
assert ((C-D).T@(C-D)).trace()==16
print('16 exact matrix-unit comparisons factorize, yet the order defect is 16.')
rng=np.random.default_rng(968)
for d in [2,3,4]:
    def random_matrix():
        return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    for i in range(100):
        s=random_matrix()
        g=np.linalg.qr(random_matrix())[0]
        pair=np.linalg.qr(np.vstack([random_matrix(),random_matrix()]))[0].reshape(2,d,d)
        den=(s.conj().T@s).trace()
        rho=s@s.conj().T/den
        probs=[]
        for m in pair:
            w=m@g@s
            t=(w.conj().T@w).trace()/den
            assert abs(t-(m.conj().T@m@g@rho@g.conj().T).trace())<1.e-12
            probs.append(t.real)
        assert min(probs)>=0 and abs(sum(probs)-1)<1.e-12
print('300 normalized two-outcome tests passed in dimensions 2, 3 and 4.')
