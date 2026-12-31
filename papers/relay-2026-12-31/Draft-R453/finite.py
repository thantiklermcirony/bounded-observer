"""R453. Direct simulation of an autonomous, finite, one-slot decay source.
The static offset register is block diagonal. Tracing its pure superposition
is evaluated by summing its independent blocks with quadrature weights.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from scipy.special import roots_legendre
from math import pi,exp,sqrt

J=np.array([[0.,1.],[0.,0.]])
S=J.T@J
I=np.eye(2)
B=np.array([[.3,1.2],[1.2,-.3]])
def close(x,y,tol=1.e-9):
    if np.linalg.norm(x-y)>tol:
        raise ArithmeticError(np.linalg.norm(x-y))
def ket(U):
    return U.reshape(4)/sqrt(2)
def state(U):
    y=ket(U)
    return np.outer(y,y.conj())

def target(order,xs):
    # Exact count-resolved target up to the quadrature for one jump.
    node,weight=roots_legendre(order)
    A=-1j*B-S/2
    zero=state(expm(A))
    one=np.zeros_like(zero)
    mix=np.zeros_like(zero)
    for t,w in zip((node+1)/2,weight/2):
        f=J@expm(A*t)
        one+=w*state(expm((1-t)*A)@f)
        for x in xs:
            mix+=w/len(xs)*state(expm(-1j*(1-t)*(B+x*S/2))@f)
    # All counts without relying on the trajectory comparison.
    gen=np.kron(A.conj(),I)+np.kron(I,A)+np.kron(J,J)
    channel=expm(gen)
    y=np.zeros_like(zero)
    for i,j in np.ndindex(2,2):
        y[i::2,j::2]=(channel@np.outer(I[i],I[j]).reshape(-1,order="F")).reshape(2,2,order="F")/2
    higher=y-zero-one
    assert np.linalg.eigvalsh(higher).min()>-1e-10
    close(np.trace(y),1.)
    close(np.trace(mix+zero),1.)
    return np.stack([zero,one,higher]),np.stack([zero,mix,np.zeros_like(zero)])

def distance(x,y):
    return sum(np.linalg.norm(a,ord="nuc") for a in x-y)/2

def grid(n):
    return np.tan(pi*((np.arange(n)+.5)/n-.5))

def simulate(M,xs,B):
    coeff=np.ones(M)/M
    for _ in range(3):
        coeff=np.convolve(coeff,np.ones(M)/M)
    d=len(coeff)
    g=coeff/(2*coeff[d//2])
    freq=(np.arange(d)-d//2)*pi/2
    link=sp.kron(sp.csr_matrix(g[:,None]),J)
    X=np.zeros((2+2*d,2),complex)
    X[:2]=I
    zero=np.zeros((4,4),complex)
    one=np.zeros_like(zero)
    for x in xs:
        lower=sp.kron(sp.eye(d),B+x*S/2)+sp.kron(sp.diags(freq),I)
        H=sp.bmat([[sp.csr_matrix(B),link.getH()],[link,lower]],format="csr")
        close(sp.linalg.norm(H-H.conj().T),0.)
        Y=expm_multiply(-1j*H,X)
        close(Y.conj().T@Y,I)
        close(Y.conj().T@(H@Y),B,1.e-7)
        if M==2:
            close(Y,expm(-1j*H.toarray())@X)
        zero+=state(Y[:2])/len(xs)
        rows=Y[2:].reshape(d,4)/sqrt(2)
        one+=rows.T@rows.conj()/len(xs)
    close(np.trace(zero+one),1.)
    return np.stack([zero,one,np.zeros_like(zero)])

if __name__=='__main__':
    assert np.linalg.norm(B@S-S@B)>1
    xs=grid(15)
    target1,stop=target(40,xs)
    target2,other=target(61,xs)
    close(target1,target2)
    close(stop,other)
    print("Amplitude damping, rate one. Driven port, entangled launch.")
    print("Count probabilities",*(f"{np.trace(v).real:.7f}" for v in target1))
    tail=1-2/exp(1)
    print(f"Poisson cap-one ceiling for the ideal construction {tail:.7f}")
    print(f"Finite 15-offset comparison versus the full target {distance(target1,stop):.7f}")
    print("M   private dim    finite-to-cutoff    finite-to-full   P(empty)")
    for M in (2,4,8,16,32,64):
        r=simulate(M,xs,B)
        print(f"{M:2d}  {len(xs)*(4*M-2):7d}        {distance(r,stop):.7f}         {distance(r,target1):.7f}    {np.trace(r[0]).real:.7f}")
    assert distance(r,stop)<.04 and distance(r,target1)<tail
    print("Probability errors use trace distance for one launch, one count bin per sector.")
    print("Energy, isometry, positive density and quadrature checks passed.")
