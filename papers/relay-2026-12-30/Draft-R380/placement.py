"""Controlled insertion witness, arbitrary initial state. Python 3.11, NumPy."""
import os
for var in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[var]='1'
from fractions import Fraction as Q
from itertools import combinations
import numpy as np

RNG=np.random.default_rng(380017)
X=np.array([[0,1],[1,0]],complex)
def dag(a): return a.conj().T
def check(a,b):
    assert np.max(abs(np.asarray(a)-np.asarray(b)))<3e-9
def herm(a): return (a+dag(a))/2
def unitary(d):
    z=RNG.normal(size=(d,d))+1j*RNG.normal(size=(d,d))
    q,r=np.linalg.qr(z)
    return q*(np.diag(r)/abs(np.diag(r)))
def powers(a,n):
    u=[np.eye(len(a),dtype=complex)]
    for _ in range(1,n):
        u.append(u[-1]@a)
    return np.array(u)
def scale(d,J,K):
    return Q(J*K-d*(J+K-1),d*(J-1)*(K-1))
def optimal(D):
    # Port-controlled clock and shift, in the physical port basis.
    z=np.exp(1j*np.pi/D)
    clock=np.diag(z**(2*np.arange(D)))
    shift=np.roll(np.eye(D),1,axis=0)
    zero=np.zeros((D,D),complex)
    return np.block([[clock,zero],[zero,z*shift]])
def paths(u,v,j,K):
    U=powers(u,K)
    Vj=np.linalg.matrix_power(v,j)
    return np.array([U[K-1-r]@Vj@U[r] for r in range(K)])
def pair_sign(u,v,j,K):
    w=paths(u,v,j,K)
    return sum(herm(dag(w[r])@w[s]) for r,s in combinations(range(K),2))*2/(K*(K-1))
def average(u,v,J,K,slow=False,tight=False):
    d=len(u)
    A=powers(u,K)
    B=powers(v,J)
    adj=A.conj().swapaxes(1,2)
    ident=np.eye(d)
    pos=ident/J
    signed=np.zeros_like(u,dtype=complex)
    for j in range(1,J):
        m=np.mean(adj@B[j]@A,axis=0)
        if tight:
            check(m,np.trace(B[j])*ident/d)
            check(abs(np.trace(B[j]))/d,1 if j%d==0 else 0)
        g=dag(m)@m
        pos=pos+2*(J-j)/J**2*g
        bit=(K*g-ident)/(K-1)
        if slow:
            check(bit,pair_sign(u,v,j,K))
        signed+=2*(J-j)/(J*(J-1))*bit
    check(signed,(J*K*pos-(K+J-1)*ident)/((K-1)*(J-1)))
    assert np.linalg.eigvalsh(pos)[0]>=1/d-2e-9
    assert np.linalg.eigvalsh(signed)[0]>=float(scale(d,J,K))-2e-9
    if tight:
        check(signed,float(scale(d,J,K))*ident)
    return signed

def raw_law(u,v,J,K):
    # Direct use of the signed a,b return expression. No state sampling.
    d=len(u)
    a,b=powers(u,K),powers(v,J)
    total=0
    for y in b:
        for z in b:
            W=a.conj().swapaxes(1,2)@(dag(y)@z)@a
            total+=np.einsum('rij,sij->',W.conj(),W).real
    assert total>=J**2*K**2-1.e-8
    projected=total/(d*J**2*K**2)
    signed=np.trace(average(u,v,J,K)).real/d
    check(projected,((J-1)*(K-1)*signed+J+K-1)/(J*K))

def exact_ideal(K):
    # At the start of each time step, dephase or replace the off-diagonal
    # block of the controller state in the PORT basis. Unnormalized
    # blocks are fine. Test the four matrix units and every placement pair.
    count=0
    for j in range(1,K):
        times=j+K-1
        for r,s in combinations(range(K),2):
            for reset in (False,True):
                for a in range(4):
                    m=np.eye(4,dtype=int)[a].reshape(2,2)
                    for t in range(times):
                        m=np.diag(np.diag(m)) if not reset else np.eye(2,dtype=int)*np.trace(m)
                        if r<=t<r+j:m=m[::-1,:]
                        if s<=t<s+j:m=m[:,::-1]
                    assert not m.any()
                    count+=1
    return count

def circuit(u,j,K,r,s):
    # Full two-arm controlled circuit on control, port and bath.
    d=len(u)
    pulse=np.kron(X,np.eye(d//2))
    x=np.kron(X,np.eye(d))
    blank=np.eye(d)
    plus=np.vstack((blank,blank))/np.sqrt(2)
    steps=np.kron(np.eye(2),u)
    z=np.zeros_like(u)
    y=plus
    for t in range(K-1+j):
        p=pulse if r<=t<r+j else blank
        q=pulse if s<=t<s+j else blank
        y=np.block([[p,z],[z,q]])@steps@y
    w=paths(u,pulse@u,j,K)
    check(dag(y)@x@y,herm(dag(w[r])@w[s]))

if __name__=='__main__':
    assert __debug__
    print("Ideal off-diagonal integer maps checked:",exact_ideal(9))
    total=0
    for D in range(1,8):
        d=2*D
        pulse=np.kron(X,np.eye(D))
        for case in range(7):
            u=unitary(d)
            v=pulse@u
            raw_law(u,v,5,6)
            for J,K in [(3,5),(d+1,d+2),(2*d,2*d),(3*d,4*d)]:
                average(u,v,J,K,slow=K<=12)
                total+=1
            circuit(u,3,7,0,6)
            circuit(u,5,9,3,5)
            circuit(u,1,11,3,4)
    print("Matrix lower bounds across every initial state:",total)
    print("Raw trace sums:",total//4,"explicit controlled circuits:",3*total//4)
    for D in [1,2,3,4,5,6,7,8,12,16]:
        d=2*D
        u=optimal(D)
        v=np.kron(X,np.eye(D))@u
        check(dag(u)@u,np.eye(d))
        check(dag(v)@v,np.eye(d))
        for J,K in [(d,d),(2*d,2*d),(3*d,2*d),(4*d,4*d)]:
            average(u,v,J,K,tight=True)
        print("D=%d short schedule %d calls gap %s, longer %d calls gap %s"%
              (D,4*d-2,scale(d,2*d,2*d),8*d-2,scale(d,4*d,4*d)))
    print("All 40 equality cases passed, including non-power-of-two dimensions.")
    print("Integer ideal maps, rational gaps and NumPy tolerance 3e-9. Synthetic only.")
