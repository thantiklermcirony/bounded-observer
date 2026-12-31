"""R452 practical checks. Exact unitary evolution to numerical precision."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from source import np, pi, expm, close, law, ideal, distance, stack, slot, rate, cut
from detune import Model

def pointer(m):
    counts=np.convolve(np.ones(m),np.ones(m))
    u=counts**.5/m
    P=np.outer(u,u)
    Q=np.eye(len(u))-P
    J=np.diag(m+pi*np.arange(len(u)))
    return P,Q,J,Q@J@Q,u

def relay():
    print("Two stored responses. Time 1, rate 1, early means a source mark through 0.6.")
    print("m1 m2  M    P(early) P(both,early)  P(both|early)   joint block error")
    for m1,m2,M in [(5,3,32),(5,3,96),(8,4,96),(12,4,96)]:
        p,q,j,h,u=pointer(m1)
        a,b,l,c,v=pointer(m2)
        coupling=np.kron(p,c)+np.kron(q,l)
        plus=np.kron(h,np.eye(len(v)))+coupling
        minus=np.kron(j,np.eye(len(v)))+coupling
        both=np.kron(q,b)
        x=np.kron(u,v)
        target=ideal(1,plus,minus,x,64)
        close(target,ideal(1,plus,minus,x,94))
        actual=law(M,1,plus,minus,x)
        for label,y in [(f"{M:3d}",actual),("ref",target)]:
            early=np.trace(y[1]).real
            together=np.trace(both@y[1]).real
            print(f"{m1:2d} {m2:2d} {label}   {early:.6f}     {together:.6f}       {together/early:.6f}         {distance(y,target):.6f}")
        assert np.trace(both@actual[0]).real<.05
    print("First-flip limit only. Two or more arrivals cannot be counted by this source.")

def zeno():
    # A detector of dimension one with a two-state port suffices.
    z=np.zeros((1,1))
    M=8
    H,x,_,_=stack(M,1,z,z,np.ones(1))
    s=slot(M)[1]
    print("Repeated empty-source checks before time 1.")
    print("reads  any occupied   upper")
    for n in [1,2,4,8,16,64,256,1024]:
        survive=abs((expm(-1j*H.toarray()/n)@x)[0])**2
        alarm=1-survive**n
        bound=min(1.,s@s/n)
        assert alarm<=bound+1e-10
        print(f"{n:5d}    {alarm:.7f}   {bound:.7f}")

def scan():
    g=1.25
    print("Finite midpoint certificate, spectral interval [-12,12].")
    model=Model([[0]],[[g]],[[0]],[1])
    for n in [24,48,96,192,384,768]:
        width=24/n
        a=np.linspace(-12+width/2,12-width/2,n)
        prob=model.real_batch(a)[0]
        cost=width*(-np.log1p(-np.maximum(0.,prob-width/4))).sum()
        assert cost<=2*pi*g**2
        print(f"{n:3d} settings certify g >= {(cost/(2*pi))**.5:.6f}   actual g={g:.2f}")

if __name__=='__main__':
    scan()
    zeno()
    relay()
