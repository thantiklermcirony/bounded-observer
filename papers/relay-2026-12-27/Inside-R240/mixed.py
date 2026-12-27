"""R240 transverse tests of additive mixed gradient corrections."""
import sympy as s
import numpy as np
from cones import principal
from itertools import product
e0,e1=s.eye(2).columnspace()
basis=s.eye(4)
idx={(i,j):basis[:,2*i+j] for i,j in product(range(2),repeat=2)}
m=s.symbols('m0:10')
a=iter(m)
H=s.zeros(4)
for i in range(4):
    for j in range(i,4):
        H[i,j]=H[j,i]=next(a)
tests=[]
for p in (e0,e1,e0+e1):
    for v in (e0,e1,e0+e1):
        u=s.kronecker_product(p,v)
        tests.append((u.T*H*u)[0])
A=s.linear_eq_to_matrix(tests,m)[0]
assert A.rank()==9
print("Zero Gamma with two axes and their sum leaves one Hessian coefficient.")
for i,j,r in product(range(2),repeat=3):
    tests.append((idx[i,1-r].T*H*idx[j,r])[0])
assert s.linear_eq_to_matrix(tests,m)[0].rank()==10
print("Nonzero Gamma and null positivity fix all ten independent Hessian entries.")
def mixed(omega,vec,Y,eps):
    J=-Y[:,1:3].T
    gam=Y[:,0]*omega-Y[:,1:]@vec
    ell=omega**2-vec@vec
    H=principal(omega,vec,np.ones(2),1.,1.,Y)
    u=np.eye(4)
    # Columns of the linearized mixed matrix entries.
    D=np.stack([(np.outer(r[:2],gam)-np.outer(vec[:2],r[2:])).flatten() for r in u]).T
    grad=4*eps*np.sum(J**2)*J
    d2=eps*(4*np.sum(J**2)*u+8*np.outer(J.flatten(),J.flatten()))
    block=np.zeros((4,4))
    block[:2,2:]=grad
    return H+D.T@d2@D+ell*(block+block.T)
print("Tilt   predicted squared speed  full symbol squared speed")
rng=np.random.default_rng(834)
for delta in [0.,.02,.05,.10,.15]:
    Y=np.zeros((2,4));Y[0,1]=delta
    vec=np.array([0.,1.,0.])
    pred=1-.4*delta**2*np.sqrt(1+delta**2)
    A0,A1=[mixed(w,vec,Y,.1) for w in (0.,1.)]
    actual=A0[-1,-1]/(A0[-1,-1]-A1[-1,-1])
    np.testing.assert_allclose(mixed(np.sqrt(pred),vec,Y,.1)[:,-1],0,atol=1e-12)
    assert abs(pred-actual)<1.e-12
    for _ in range(64):
        v=rng.normal(size=3)
        v/=np.linalg.norm(v)
        assert np.linalg.eigvalsh(mixed(0.,v,Y,.1))[-1]<-.2
        assert np.linalg.eigvalsh(mixed(1.,v,Y,.1))[0]>=-2e-14
        assert np.linalg.eigvalsh(mixed(1.,v,Y,0.))[1]<=2e-14
        if delta>0: assert np.linalg.eigvalsh(mixed(1.,v,Y,.1))[1]>1e-12
    print('%.2f       %.9f               %.9f'%(delta,pred,actual))
print("320 sampled directions passed the sign and kernel-dimension tests.")
