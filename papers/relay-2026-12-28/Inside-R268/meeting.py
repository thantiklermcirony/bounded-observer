"""Two free carriers with removal on first contact. No physical clock registers."""
from math import sqrt, asin
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from parity import step, integral
from counts import walk, measurements, infer, batch
from shell import phase

def prep(L,c,scale):
    p=scale/sqrt(L)
    W=walk(c,p,0.)
    C,P,_,_,D=infer(measurements(W))
    a=C*sqrt(1-P)
    M=(asin(a+sqrt(D))-asin(a-sqrt(D)))/2
    assert abs(M-asin(sqrt(p)))<1e-12
    return W,M

def direct(L,wide):
    U,M=prep(L,.6,.21)
    V,N=prep(L,.8,.17)
    state=np.eye(4,dtype=complex)[:,:,None,None]/2
    results=np.zeros(9)
    if L<=3:ref=batch(U,V,L,3*L,1+int(wide))
    for t in range(1,3*L+1):
        state=step(state,V)
        state=step(state[[0,2,1,3]].swapaxes(-1,-2),U)[[0,2,1,3]].swapaxes(-1,-2)
        if t<L:continue
        for g in range(1+int(wide)):
            l=np.arange(2*(t-L)+g+1)
            k=2*L+l-g
            m=L-t+l
            prob=(abs(state[:,:,k,l])**2).sum(axis=(0,1))
            state[:,:,k,l]=0.
            if L<=3:
                for x,y in zip(m,prob): assert abs(ref.pop((t,x-g,x))-y)<1e-13
            b=1-2*(k%2)
            h=1-2*(l%2)
            assert np.all(b*h==(-1)**g)
            u,v=np.clip((m+L)/t,-.6,.6),np.clip((m-L)/t,-.8,.8)
            F=b*np.cos(2*t*phase(u,M))
            G=h*np.cos(2*t*phase(v,N))
            D=b*np.cos(2*t*phase(np.clip((m-g+L)/t,-.6,.6),M))
            results+=np.array([np.ones_like(b),b,h,b*h,F,G,F*G,D,D*G])@prob
    assert abs(results[0]+np.sum(abs(state)**2)-1)<2e-11
    if L<=3:assert not ref
    return results
if __name__=='__main__':
    print('Fixed deadline 3L. p=(.21,.17)/sqrt(L), bright stay, c=(.6,.8).')
    print('   L    mass    mean1    mean2    parity   match1   match2   product  own x1   own prod')
    def show(name,A):
        print(f'{name:>5}',f'{A[0]:.6f}',*(f'{x:.5f}' for x in A[1:]/A[0]))
    for w in (True,False):
        print('Wide' if w else 'Vertex')
        mass=integral(72)[:,0].sum()*(1. if w else .5)
        ref=mass*np.array([1.,0.,0.,float(not w),.5,.5,.25,.5,.25])
        for L in (3,8,16,32,48):
            A=direct(L,w)
            show(L,A)
        show('limit',ref)
        assert abs(A[0]-mass)<.035
    print('The L=3 arrays agree with direct path propagation. Every launch norm is accounted for.')
