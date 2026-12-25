"""One complete microscopic Hamiltonian, one clock, two gates and two pointers.
Uses one lab layer and two exterior layers. No wide launch or asymptotic claim."""
import numpy as np
from scipy.sparse import csr_matrix,eye,kron
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from math import pi,sqrt,sin,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Medium'))
from check import C,A

def tensor(ops):
    y=np.ones((1,1))
    for m in ops:y=np.kron(y,m)
    return y

def sk(x,y):return kron(x,y,format='csr')

def trial(long):
    # 12 active Majoranas and 2 inert, represented on 7 spins.
    n=128
    i=np.eye(2);x=i[::-1];z=np.diag([1.,-1.]);y=1j*x@z
    ops=[csr_matrix(tensor([z]*j+[p]+[i]*(6-j))) for j in range(7) for p in (x,y)]
    B=[1j*ops[j]@ops[2+j] for j in (0,1)]
    I=eye(n,format='csr')
    H=-.5j*sum(ops[4+4*j]@ops[5+4*j] for j in range(3))
    M=np.kron(np.eye(3),A)
    for j in range(1+long):
        i0=2+4*j
        H=H-1j*sum(C[a,b]*ops[i0+a]@ops[i0+4+b] for a,b in zip(*np.nonzero(C)))
        M[4*j:4*j+4,4*j+4:4*j+8]=-2*C
        M[4*j+4:4*j+8,4*j:4*j+4]=2*C
    rho=((I+B[0])@(I+B[1])).toarray()/n
    eig,vec=np.linalg.eigh(rho)
    assert abs(eig.sum()-1)<1e-12 and min(eig)>-1e-12
    source=vec[:,eig>1e-12]*np.sqrt(eig[eig>1e-12])
    assert source.shape==(128,32)
    # Block order clock x spin x first pointer x second pointer.
    def shift(m):return np.eye(3)[[m,1 if m==2 else 0,0 if m==2 else 2]]
    F=[shift(j) for j in (1,2)]
    def gate(j):
        return sum(sk((I+sign*B[j])*.5,np.kron(f,i3) if j==0 else np.kron(i3,f))
                   for sign,f in zip((1,-1),F))
    i3=np.eye(3)
    U=[gate(j) for j in (0,1)]
    assert np.linalg.norm((U[0]@U[1]-U[1]@U[0]).data)<1e-12
    k=5;T=4.5;g=pi/(4*T)
    thresholds=[ceil(k*sin(pi/8)**2),3]
    chain=sk(eye(k+1),sk(H,eye(9)))
    free=chain.copy()
    dim=n*9
    W=csr_matrix(chain.shape,dtype=complex)
    for j in range(k+1):
        w=eye(dim)
        for a,t in enumerate(thresholds):
            if j>=t:w=U[a]@w
        W=W+sk(csr_matrix(([1.],([j],[j])),shape=(k+1,k+1)),w)
        if not j:continue
        hop=csr_matrix(
            ([g*sqrt(j*(k+1-j))],([j],[j-1])),shape=(k+1,k+1))
        bond=sk(hop,U[thresholds.index(j)] if j in thresholds else eye(dim))
        chain=chain+bond+bond.conj().T
        free=free+sk(hop+hop.T,eye(dim))
    plain=sk(eye(k+1),sk(H,eye(9)))
    assert np.linalg.norm((chain-plain-W@(free-plain)@W.conj().T).data)<1e-10
    init=np.zeros((chain.shape[0],32),complex)
    init[:dim:9,:]=source
    sign=1 if not long else -1
    right=1+long
    inp=init[:dim,:]
    tests=[]
    for j,t in enumerate((T/2,T)):
        u=expm(-1j*t*H.toarray())@source
        P=(I+sign*B[j])*.5
        e=1-np.linalg.norm(P@u)**2
        assert abs(1-2*e-sign*expm(t*M)[j,j])<1e-10
        tests.append(e)
        inp=U[j]@expm_multiply(-1j*(T/2)*sk(H,eye(9)),inp)
    ideal=np.linalg.norm(inp.reshape(n,3,3,-1)[:,right,right,:])**2
    assert 1-ideal<=4*sum(tests)+1e-12
    result=expm_multiply(-1j*chain,init,start=0,stop=2*T,num=5)
    for idx,state in enumerate(result):
        joint=np.linalg.norm(state.reshape(-1,9*32),axis=0)**2
        joint=joint.reshape(3,3,32).sum(axis=2)
        assert abs(joint.sum()-1)<2e-10
        if not idx:assert abs(joint[0,0]-1)<1e-12
    print(('long' if long else 'short'),'free errors %.5f %.5f, ideal joint success %.5f'%(*tests,ideal))
    for j,row in enumerate(joint):
        print('  '+' '.join('%.6f'%v for v in row))
    return joint


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print('Five clock hops, 6912 dimensions, 32 occupied initial directions. Blank, plus, minus in that order.')
    a,b=trial(0),trial(1)
    print('Total variation between complete pointer distributions %.6f' %(.5*abs(a-b).sum()))
