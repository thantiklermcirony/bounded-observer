"""Small signal, fixed reference. Then a ladder with unbounded span."""
from math import sqrt,sin,cos,pi
import numpy as np

def trial(A,B,m,planes):
    X=np.zeros((len(A),m,2,2))
    X[:,:,0,0]=np.array(A)[:,None]/sqrt(m)
    X[:,:,0,1]=np.array(B)[:,None]/sqrt(m)
    for i,j,k,l,s in planes:
        assert X[k,l,1].sum()==0
        X[k,l,1]=s*X[i,j,0]
        X[i,j,0]*=sqrt(1-s*s)
    assert np.allclose(X.reshape(-1,2).T@X.reshape(-1,2),np.eye(2))
    plus=(X[:,:,:,0]+X[:,:,:,1])/sqrt(2)
    minus=(X[:,:,:,0]-X[:,:,:,1])/sqrt(2)
    prob=lambda y:((y[:,:,0]+y[:,:,1])**2).sum()/2
    fail=lambda y:((y-y.mean(axis=1,keepdims=True))**2).sum()
    return prob(plus)-prob(minus),fail(plus),fail(minus)

a=(5-sqrt(5))/20
b=.5-a
for t in [.0001,.001,.01,.1,.5,1,pi/2]:
    u=1/sqrt(2)
    D,f,g=trial([u,0,u],[0,1,0],2,[(0,1,1,0,sin(t)),(2,0,1,1,sin(t))])
    assert abs(D-sin(t)*u)<1e-12 and abs(f-g)<1e-12
    assert abs(f-(1-cos(t))**2/8)<1e-12
    assert abs(D*D+4*f-sqrt(8*f))<1e-12
    A=np.sqrt([2*a,0,2*b,0]);B=np.sqrt([0,2*b,0,2*a])
    D,f,g=trial(A,B,2,[(0,1,1,0,sin(t))])
    assert abs(D-sqrt(a*b)*sin(t))<1e-12
    e=(f+g)/2
    assert abs(e-a*(1-cos(t))/2)<1e-12
    assert D<=sqrt(8*e)+1e-12
print("Seven rotations each. Three levels give fourth-root behavior, four sites give square-root behavior at fixed weights.")
for m in range(1,101):
    D,f,g=trial([1,0],[0,1],m,[(1,j,0,j+1,1.) for j in range(m-1)])
    assert abs(D-(1-1/m))<1e-12
    assert abs((f+g)/2-(1/m-1/m**2))<1e-12
print("Unbounded span control through 100 levels. At 100, contrast %.6f and return loss %.6f"%(D,(f+g)/2))
