"""Joint spectral fit on two one-sided sequences. No exact order or length supplied."""
import os
for k in ('MKL_NUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ[k]='1'
from counts import draw,links
import numpy as np
from math import sqrt
from numpy.lib.stride_tricks import sliding_window_view

def design(step,L,alpha,links=links):
    h=np.diag(-1/links,1)+np.diag(-1/links,-1)
    e,U=np.linalg.eigh(h)
    assert max(abs(e))*step<np.pi
    z=np.exp(-1j*np.outer(np.arange(1,L)*step,e))@(U[0,:,None]*U[:3,:].T)
    f=z[:,0].real
    odd=-np.sin(alpha)*z[:,1].imag
    even=np.cos(alpha)*z[:,2].real
    C=np.array([f-even-odd,f+even-odd])
    return C,1+2*f*(C-f),f

def fit(g,step,n,cap):
    L=len(g)
    s=L//2
    a=sliding_window_view(g,s)
    u,w,v=np.linalg.svd(a,full_matrices=False)
    # Heuristic sample-count threshold fixed in advance of inference.
    r=int(sum(w>10*sqrt(L/n)))
    if r<1 or r>cap or r>=u.shape[1]:return None
    z=np.linalg.eigvals(np.linalg.lstsq(u[:-1,:r],u[1:,:r],rcond=None)[0])
    if min(abs(z))<.8 or max(abs(z))>1.2:return None
    angles=np.angle(z)
    if np.max(np.abs(np.sort(angles)+np.sort(angles)[::-1]))>1e-7:return None
    coeff=np.linalg.lstsq(np.exp(1j*np.outer(np.arange(L),angles)),g,rcond=None)[0]
    weights=coeff.real
    if min(weights)<=0:return None
    units=np.zeros((r,r))
    units[:,0]=np.sqrt(weights/sum(weights))
    links=[]
    for i in range(r-1):
        v=angles/step*units[:,i]
        v-=units[:,:i+1]@(units[:,:i+1].T@v)
        norm=np.linalg.norm(v)
        if norm<1e-10:return None
        links.append(1/norm)
        units[:,i+1]=v/norm
    return np.array(links)

def experiment(step,L,alpha,n,seed=2072,trials=100):
    C,B,f=design(step,L,alpha)
    g=np.r_[1.,C.mean(axis=0)]
    d=fit(g,step,10**15,20)
    if L>=80:
        assert d is not None and len(d)==17 and max(abs(d-links))<1e-7
    rng=np.random.default_rng(seed)
    valid,ranks,errors=0,0,[]
    for k in range(trials):
        data=draw(C.ravel(),B.ravel(),n,rng).reshape(2,-1)
        ans=fit(np.r_[1.,data.mean(axis=0)],step,n,20)
        if ans is not None:
            valid+=1
            if len(ans)==len(links):
                ranks+=1
                errors.append(max(abs(ans-links)))
    return valid,ranks,sum(x<.01 for x in errors)

def fresh(L):
    # Fresh paths with the same path and bandwidth assumptions, no tuning of the cutoff.
    rng=np.random.default_rng(447272)
    for spread in (.05,.3):
        got=[]
        for run in range(200):
            d=rng.integers(8,21)
            l=rng.uniform(1.,1.+spread,size=d-1)
            step=1.48
            angle=rng.uniform(.3,1.3)
            C,B,_=design(step,L,angle,l)
            data=draw(C.ravel(),B.ravel(),100000,rng).reshape(2,-1)
            result=fit(np.r_[1.,data.mean(axis=0)],step,100000,20)
            right=result is not None and len(result)==d-1
            ok=right and max(abs(result-l))<.01
            got.append((result is not None,right,ok))
        print('Fresh paths, L',L,'spread',spread,'of 200 fit size accurate',*np.sum(got,axis=0))

def direct():
    from filter import path,local,X,I,random_unitary,propagator
    from pulses import read
    rng=np.random.default_rng(7227)
    for i in range(12):
        bonds=rng.uniform(.6,1,size=rng.integers(3,6))
        n=len(bonds)+1
        _,spec=path(bonds)
        psi=spec[1][:,0]
        V=np.kron(I,random_unitary(rng,2**(n-1))[:2**(n-2)])
        step=1.35
        L=30
        X0=local(n,0,X)
        U=[propagator(spec,j*step) for j in range(2*L+1)]
        base=V@U[-1]@psi
        def c(s,t):return read(base,V@U[2*L-t]@X0@U[t-s]@X0@U[s]@psi)
        g=np.array([(c(L,L+j)+c(L-j,L))/2 for j in range(L)])
        v=fit(g,step,10**14,8)
        assert v is not None and len(v)==n-1 and max(abs(v-1/bonds))<1e-7
    print("12 direct ground-state evolutions and joint fits passed.")

def main():
    print('step   samples tilt   survivors       fit  size18  error<.01   (100 trials)')
    for step,L,alpha in [(1.62,40,0.),(1.62,80,0.),(1.5,80,.61),(1.62,80,.61),(1.62,120,.61)]:
        for n in (10**3,10**4,10**5,10**6):
            scores=experiment(step,L,alpha,n)
            print(f'{step:.2f} {L:5d} {alpha:6.2f} {n:12d}',*(f'{v:5d}' for v in scores))
    direct()
    fresh(100)
    fresh(240)
if __name__=='__main__':main()
