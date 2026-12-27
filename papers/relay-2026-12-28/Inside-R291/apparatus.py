"""Common autonomous clock charging both kinds of device usage.
An edge carries one gate with arbitrary permutations immediately
before and after. A forward oracle does not supply this Hamiltonian.
"""
from math import cos,sin,pi
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
import load
from bare import TABLE,ordered_pairs
from spectral import chain,weights,clipped

def paid(device,chi=pi/15,known=pi/15):
    I=np.eye(128)
    labels=load.prepare()
    program=labels.copy()
    for j in range(8):
        perm=load.flip(load.PAYLOAD,lambda x:j<4-load.index(x))
        program.extend((perm,('U',None),perm))
    program+=labels[::-1]
    blocks=[]
    pending=I
    for gate in program:
        typ=gate[0]
        if typ=='P':
            pending=pending[gate[1],:]
            continue
        x=known if typ=='Q' else device*chi
        M=np.array([load.apply(list(v),gate,cos(x),sin(x)) for v in I]).T
        blocks.append(M@pending)
        pending=I
    blocks[-1]=pending@blocks[-1]
    assert len(blocks)==22
    return blocks

def plain(device,chi=pi/15):
    c,s=cos(chi*device),sin(chi*device)
    blocks=[]
    for row in TABLE:
        m=c*np.eye(8)
        for a,b in ordered_pairs(row):
            m[a,b]=s
            m[b,a]=-s
        blocks.append(m)
    return blocks

def first(device,chi=pi/15):
    x=chi*device
    R=np.array([[cos(x),sin(x)],[-sin(x),cos(x)]])
    return [np.kron(np.eye(2),R)]*7+[np.kron(R,np.eye(2))]

def clock(L,a):
    if a==pi/2:
        j=np.arange(1,L+1)
        step=np.sqrt(j*(L+1-j))/L
        return np.diag(step,1)+np.diag(step,-1)
    x=clipped(L,a)
    return np.triu(np.tril(chain(x,weights(x)),1),-1)

def best(device,chi=pi/15,known=pi/15):
    # Basis order (signal,answer) with a spare high bit.
    x=np.array([cos(known),sin(known)])
    Q=np.outer(x,x)
    R=np.kron(np.eye(2),np.eye(4)+np.kron(Q,np.array([[-1,1],[1,-1]])))
    c,s=cos(chi*device),sin(chi*device)
    U=c*np.eye(8)
    for a,b in [(0,1),(2,4),(3,5),(6,7)]:
        U[a,b],U[b,a]=s,-s
    return [R]+[U]*7

def replay(blocks,a,identity):
    D=len(blocks[0])
    L=len(blocks)
    K=clock(L,a)
    assert np.max(abs(np.linalg.eigvalsh(K)[[0,-1]]-[-1,1]))<1.e-10
    H=sparse.kron(sparse.diags(K.diagonal()),sparse.eye(D),format='csr')
    v=np.eye(D)[:,0]
    history=[v]
    for j,U in enumerate(blocks):
        assert np.max(abs(U@U.T-np.eye(D)))<1.e-12
        e=sparse.coo_matrix(([K[j+1,j]],([j+1],[j])),shape=(L+1,L+1))
        h=sparse.kron(e,sparse.csr_matrix(U),format='csr')
        H=H+h+h.T
        v=U@v
        history.append(v)
    assert (H-H.T).nnz==0
    t=a*L
    for factor in (1.,.986):
        small=expm_multiply(-1j*t*factor*K,np.eye(L+1)[:,0])
        big=expm_multiply(-1j*t*factor*H,np.eye(1,(L+1)*D)[0]).reshape(L+1,D)
        assert np.linalg.norm(big-small[:,None]*np.array(history))<1.e-10
        if factor==1.:
            flag=np.linalg.norm(big[-1])**2
            zero=np.linalg.norm(big[-1,identity])**2
        elif a==pi/2:
            assert abs(np.linalg.norm(big[-1])**2-sin(a*factor)**(2*L))<1.e-10
    return flag,zero

if __name__=='__main__':
    print("architecture   distance   dimension  a=tau/L  arrival    equal-prior success")
    for model,target in [(first,.9947730550807),(best,.9969881958149),(plain,1.),(paid,1.)]:
        identity=[1,2,3] if model is best else [0]
        for a in (1.2,pi/2):
            A,B=model(0),model(1)
            p0,x=replay(A,a,identity)
            p1,y=replay(B,a,identity)
            correct=(1+x-y)/2
            assert abs(p0-p1)<1e-11
            assert abs(correct-(.5+p0*(target-.5)))<2e-11
            if a==pi/2: assert abs(correct-target)<2e-11
            print(f"{model.__name__:13s} {len(A):6d}  {len(A[0])*(len(A)+1):9d}     {a:.5f}   {p0:.8f}   {correct:.9f}")
    print("16 full Hamiltonians at two times matched every history component.")
    print("Robust margin at nominal eight-slot deadline")
    for timing,angle in [(0,0),(.005,.0001),(.01,.0001),(.02,.00025)]:
        arrival=cos(timing/8)**16
        loss=(1-arrival)/2+9*angle
        print(f"{timing:.4f} timing, {angle:.5f} angular, guaranteed >= {.9969881958-loss:.8f}")
