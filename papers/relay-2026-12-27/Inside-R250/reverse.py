"""A coherent zero-bin witness and its resource bill. Detector banks kept reversible."""
import numpy as np
from fractions import Fraction as F
from math import isqrt,pi,sin,asin,sqrt
from bounds import N,rate,minus_exp
from bench import K,W,dilate
from scipy.linalg import block_diag,hadamard

def device(D,axes):
    A=dilate(K,D,[0,1])
    B=dilate(K.T,D,axes)
    size=D+2*W
    exchange=np.eye(size)
    for i in range(W):
        j=W+D+i
        exchange[[i,j]]=exchange[[j,i]]
    first=block_diag(B,np.eye(W))@exchange@block_diag(A,np.eye(W))
    late=exchange@block_diag(B,np.eye(W))
    # Initial two binary choices are step and input port.
    # Preserve a separate setting label for EVERY input. Untagged ports interfere.
    port_swap=np.eye(size)
    port_swap[[0,1]]=port_swap[[1,0]]
    V=block_diag(first,first@port_swap,late,late@port_swap)@np.kron(hadamard(4)/2,np.eye(size))
    # Only the first-start final visible positions signal a return.
    flag=np.ones(4*size);flag[:W]=-1;flag[size:size+W]=-1
    return V,flag

def check(V,flag,M):
    R=np.linalg.norm(V[flag<0,0])**2
    origin=np.zeros(len(V));origin[0]=1
    phase=2*np.diag(origin)-np.eye(len(V))
    U=phase@V.conj().T@np.diag(flag)@V
    terms=[]
    x=origin
    for _ in range(M):
        terms.append(x)
        x=U@x
    # Unprepare the uniform index by a unitary inverse discrete Fourier transform.
    result=np.fft.ifft(np.array(terms)/sqrt(M),axis=0,norm='ortho')
    assert abs(np.linalg.norm(result)-1)<1e-11
    quiet=np.linalg.norm(result[0])**2
    exact=1 if R<1e-25 else (sin(M*asin(sqrt(min(1.,R))))/(M*sqrt(R)))**2
    assert abs(quiet-exact)<1e-11 and quiet*R*M*M<=1+1e-9
    return R,quiet

def cost(a,b):
    assert 0<a<=b
    # m=ceil(3/a) is sufficient since exp(-3)<.05.
    m=-((-3)//a)
    M=isqrt((20//a))+1
    if (M-1)**2*a>=20:M-=1
    assert (M-1)**2*a<20<=M**2*a and m*a>=3
    # If a circuit is within 1/8 in state norm and M2**2*a>=128,
    # bad zero-bin amplitude is bounded by 1/sqrt(128)+1/8 < sqrt(0.05).
    M2=isqrt(128//a)+1
    assert M2**2*a>=128 and M2>=M
    return m,M,2*(M-1),(M-1).bit_length(),2*(M2-1)

if __name__=='__main__':
    assert minus_exp(F(3))[1]<F(1,20)
    print('Two-step test. D, R, selector length, probability of zero')
    for D,axes,M in [(2,[1,0],12),(3,[0,2],26),(4,[2,3],26)]:
        R,q=check(*device(D,axes),M)
        assert abs(R-{2:5/32,3:((5-sqrt(5))/8)**2/4,4:0}[D])<1e-12
        print(f'{D} {R:.9f} {M} {q:.9f}')
        assert (q<.05 if D<4 else abs(q-1)<1e-12)
    V,flag=device(3,[0,2])
    # Deliberately erase the distinguishing input-port label BEFORE interrogation.
    # The new preparation is the equal coherent wave at each start, not a port mixture.
    wave=(V[:,0]+V[:,1])/sqrt(2)
    r_wrong=2*np.linalg.norm(wave[:7][flag[:7]<0])**2
    assert abs(r_wrong-((5-sqrt(5))/8)**2/4)>.02
    print('Untagged launch, invalid for the random-port statistic:',f'{r_wrong:.9f}')
    rng=np.random.default_rng(250)
    for _ in range(200):
        U=np.linalg.qr(rng.normal(size=(7,7))+1j*rng.normal(size=(7,7)))[0]
        check(U,np.array([1,-1,1,-1,1,1,1]),rng.integers(2,101))
    print('200 complex unitary zero-bin checks passed.')
    print('D, sufficient iid trials, M, coherent calls, index qubits, calls for 1/8 state-norm tolerance')
    for D in [538,N//2,3*N//4,9*N//10,N-1]:
        print(D,*cost(*rate(D)))
