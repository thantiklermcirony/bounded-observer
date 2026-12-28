"""R330. Full two-site chains and 32 writable bits, in the invariant unary sector."""
import numpy as np
from math import sqrt,pi,comb
from full import chain,pair
from four import low
N=32
w=np.array([sqrt((i+1)*(N-i))/N for i in range(N)])
J=np.diag(w,1)+np.diag(w,-1)
m=N+1
e,V=np.linalg.eigh(J)
assert np.isclose(e[-1],1.) and np.isclose(e[0],-1.)
def exact(z):
    return np.array([comb(N,j)*np.sin(z)**(2*j)*np.cos(z)**(2*(N-j)) for j in range(m)])
for z in np.linspace(0,pi,121):
    assert np.allclose(abs(V@(np.exp(-1j*N*z*e)*V[0]))**2,exact(z))
A=pair(chain(0,0),chain(1,1))
B=pair(chain(0,1),chain(1,0))
d=len(A[0])
gap=A[1]-B[1]
g=min(low(2)/20,1/(100*N))
off_bound=((1+1/sqrt(N))*g/gap)**2
er=(1-abs(A[3]@B[3]))*(1+sqrt(pi/2))+pi*N*g
ready=sum(comb(N,j) for j in range(8))/2**N
yes=1-(sqrt(ready)+er)**2-(2*g)**2
uniform=1-(sqrt(ready)+.05*(1+sqrt(pi/2))+pi/100)**2-(2/(100*N))**2
print('Dimension',d*m,'coupling %.10f'%g)
print('Time window %.5f to %.5f'%(pi*N/(4*g),pi*N/(2*g)))
print('Uniform on floor %.7f, actual model floor %.7f, detuned ceiling %.9f'%(uniform,yes,off_bound))
assert uniform>.96 and ((1+1/sqrt(N))/20)**2<.0035
def run(aligned):
    # All 100 internal states included at each position.
    H=np.kron(g*J,np.eye(d))
    for j in range(m):
        sl=slice(j*d,(j+1)*d)
        H[sl,sl]+=((B if j else A)[0]-(A[1]-gap*int(aligned and j>0))*np.eye(d))
    start=np.zeros(d*m)
    start[:d]=A[3]
    assert np.allclose(np.linalg.norm(H@start),g/sqrt(N))
    ev,U=np.linalg.eigh(H)
    r=U.T@start
    times=np.linspace(pi/4,pi/2,65)*N/g
    vec=U@(np.exp(-1j*np.outer(ev,times))*r[:,None])
    prob=(abs(vec.reshape(m,d,len(times)))**2).sum(axis=1)
    assert np.max(abs(prob.sum(axis=0)-1))<1e-9
    y=prob[8:].sum(axis=0)
    if aligned:assert y.min()>yes-1e-8
    else:assert (1-prob[0]).max()<off_bound+1e-9
    print(('aligned' if aligned else 'natural'),'P(8 marks) min %.7f max %.7f. P(any mark) max %.7f.'%(min(y),max(y),max(1-prob[0])))
if __name__=='__main__':
    run(False)
    run(True)
    print('Both full models checked at 65 read times each, with 121 ideal path tests.')
