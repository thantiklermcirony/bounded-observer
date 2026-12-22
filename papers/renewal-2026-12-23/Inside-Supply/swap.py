"""Direct 18-dimensional test of an initially tracial two-body receiver."""
from itertools import combinations
import numpy as np

if not __debug__:raise RuntimeError('Keep assertions enabled.')
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
axes=[(1/np.sqrt(3),0),(-1/(2*np.sqrt(3)),.5),(-1/(2*np.sqrt(3)),-.5)]
def check(x,y=0):np.testing.assert_allclose(x,y,rtol=2e-12,atol=2e-12)
def p(v):return np.outer(v,v.conj())
def ket(i,j):return np.eye(9)[3*i+j]

def receiver(delta):
    field=np.sqrt(3)/2
    swap=np.zeros((9,9))
    D=np.zeros((18,18),complex)
    for i in range(3):
        for j in range(3):
            if i!=j:swap[3*i+j,3*j+i]=1
            dx,dy=np.subtract(axes[i],axes[j])
            D+=np.kron(p(ket(i,j)),dx*X+dy*Y)
    G=field*(delta*np.kron(swap,I)+np.kron(np.eye(9),Z))+D
    charge=np.diag([i+j for i in range(3) for j in range(3) for _ in range(2)])
    check(G,G.conj().T)
    check(G@charge,charge@G)
    vals,V=np.linalg.eigh(G)
    def U(t):return (V*np.exp(-1j*t*vals))@V.conj().T
    return U

def state(sign):
    return sum(p(ket(i,j)+sign*ket(j,i))/6 for i,j in combinations(range(3),2))

def run():
    ref=(state(1)+state(-1))/2
    count=0
    for delta in (-1,1):
      U=receiver(delta)
      for sign in [-1,1]:
        for c in (0.,.1,.4,.8,1.):
            src=(1+c)/2*state(sign)+(1-c)/2*state(-sign)
            check(np.trace(src),1)
            check(np.trace(src.reshape(3,3,3,3),axis1=0,axis2=2),np.eye(3)/3)
            check(np.trace(src.reshape(3,3,3,3),axis1=1,axis2=3),np.eye(3)/3)
            check(np.diag(src),np.diag(ref))
            for t in np.linspace(0,2*np.pi,101):
                u=U(t)
                out=u@np.kron(src,I/2)@u.conj().T
                tag=np.trace(out.reshape(9,2,9,2),axis1=0,axis2=2)
                check(tag,(I+delta*sign*c*np.sin(t)**4*Z)/2)
                if abs(t-np.pi/2)<1e-10:check(out,np.kron(ref,(I+delta*sign*c*Z)/2))
                count+=1
    print('18 dimensions. Conserved charge, equal one-site states and identical input charge probabilities.')
    print('Reduced tag states for both contact signs checked:',count)
    print('At pi/2 the source is uniform on all six unequal words and independent of the tag.')
    print('c=1, t=pi/2 success 1. c=4/5 success 0.9.')
    print('c=1, t=pi/4 success 0.625. c=0 at every time success 0.5.')
if __name__=='__main__':run()
