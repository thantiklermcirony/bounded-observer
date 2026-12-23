"""Stress tests in a calibrated reader rest frame. No empirical data."""
import numpy as np
from numpy.linalg import eigvalsh
rng=np.random.default_rng(1863)
def source(r,w):
    return r*np.diag([(1+3*w)/2]+[(1-w)/2]*3)
def mid(A,w):
    root=np.diag(np.diag(source(1,w))**(-.5))
    return eigvalsh(root@A@root)[0]
def norm(A):
    return np.max(np.abs(eigvalsh(A)))
n=0
for w in (-0.25,0,1/3,0.75):
    m=min((1+3*w)/2,(1-w)/2)
    L=max((1+3*w)/2,(1-w)/2)
    for rank in (1,2,3):
        for i in range(64):
            rho=rng.uniform(.01,2.)
            x=rng.normal(size=(rank,4))
            q=x.T@x
            A=source(rho,w)+q
            assert abs(mid(A,w)-rho)<2e-12
            d=1e-5
            err=rng.normal(size=(4,4))
            err=(err+err.T)
            err*=d/norm(err)
            est=mid(A+err,w)
            assert abs(est-rho)<d/m+1e-12
            assert norm(A+err-source(est,w)-q)<d*(1+L/m)+1e-12
            n+=1
print(n,'random singular residuals at ranks 1-3 passed with perturbations.')
# Dust velocity miscalibration. h_frame = g+2 u_flat tensor u_flat.
# In the true frame the sign convention for off-diagonal entries is immaterial.
g=np.diag([-1.,1.,1.,1.])
for y in [-1.2,-0.3,0.12,1.5]:
    v=np.array([-np.cosh(y),np.sinh(y),0.,0.])
    h=g+2*np.outer(v,v)
    assert np.allclose(eigvalsh(h),[np.exp(-2*abs(y)),1,1,np.exp(2*abs(y))],rtol=1e-12,atol=1e-13)
    # Sharp lower and upper ratios, with q null on a chosen boost eigenvector.
    for sign in [-1,1]:
        l,O=np.linalg.eigh(h)
        vals=np.full(4,1000.)
        vals[0 if sign==1 else 3]=0.
        A=O@np.diag(vals+.5)@O.T
        inv=O@np.diag(l**(-.5))@O.T
        assert abs(2*eigvalsh(inv@A@inv)[0]-np.exp(sign*2*abs(y)))<1e-9
print('Both rapidity endpoints attained for all four boost cases.')
# Rank-four slack and relative-versus-absolute ambiguity.
A=np.diag([1.,2.,3.,4.])
assert abs(mid(A,0)-2)<1e-14
for rho in (0,0.25,0.5,1.,1.99):
    assert eigvalsh(A-source(rho,0))[0]>0
assert eigvalsh(A-source(2,0))[0]==0
print('Rank-four densities remain ambiguous below the singular boundary.')
