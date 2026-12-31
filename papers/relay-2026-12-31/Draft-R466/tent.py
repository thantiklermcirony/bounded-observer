"""R466. Product tent quadrature on digital settings and matrix inequalities."""
import numpy as np
from wave import prob,V,A,tensor

def norm(x):
    return np.linalg.norm(x,2)

def reading(h,n):
    # weights integrate the linear tent and its signed derivatives on each cell
    grid=(np.arange(-n,n)+.5)/n
    u=[(grid,(1-np.abs(grid))/n),(grid,-np.sign(grid)/n),
       (np.array([-1.,0.,1.]),np.array([1.,-2.,1.]))]
    T=np.empty((3,2,3,2))
    for i in range(3):
        for j in range(i,3):
            pts,wt=zip(*(u[int(i==k)+int(j==k)] for k in range(3)))
            X=np.stack(np.meshgrid(*pts,indexing='ij'),-1)
            P=prob(h*X)
            y=np.einsum("p,q,r,pqrab->ab",*wt,P)/(2*h**2)
            T[i,:,j,:]=T[j,:,i,:]=y
    return T.reshape(6,6)

T=tensor()
B=np.trace(T)
last=np.zeros_like(T)
print("L",round(B,6))
print("n   tent loss (trace)   operator error   certified bound")
for n in range(2,10):
    h=2*np.pi/2**n
    q=np.sinc(h*V/(2*np.pi))**2
    Th=tensor(a=A*np.prod(q,axis=1)[:,None,None])
    for m in [Th-last,T-Th]:
        assert np.linalg.eigvalsh(m).min()>-1.e-11
    last=Th
    P=reading(h,16)
    eta=np.sqrt(3)/32
    rho=3*(6*B**2*h*h+4*np.sqrt(3)*B*eta)
    diff=norm(Th-P)
    assert diff<=rho
    print(n,"%17.8f %16.8f %17.5f"%(B-np.trace(Th),diff,rho))
    for slack in [0.,.15,2.]:
        # Use actual synthetic operator errors to stress the trace enclosure.
        D=B+slack-np.trace(P)+6*diff
        assert D>=-1.e-10
        assert norm(T-(P+D*np.eye(6)/2))<=diff+D/2+1.e-9
assert norm(T-P)<.005
print("8 positive increments and 24 midpoint tests passed. Population probabilities.")
