"""Same contact twice. Exact least integrated two-body spectral norm in
the two-particle one-A, one-B sector, using complete occupation histories.
The price refers to ONE invocation of the repeated gate, in radians."""
from steer import *
from scipy.linalg import expm
from math import acos,asin

def counts(z,l,h):
    # First outputs both, A only, B only, neither.
    # l,h refer to transfer of a single residual low or high particle.
    x,y,t,w=abs(z)**2
    return np.array([[0,0,0,x],[0,0,y*h,y*(1-h)],
                     [0,t*l,0,t*(1-l)],w*np.array([x,y,t,w])])
def reference(l,h):
    return np.kron(np.sqrt([l,1-l]),np.sqrt([h,1-h]))
def least(P):
    x,y,t,w=P.sum(axis=1)
    h=P[1,2]/y if y>0 else None
    l=P[2,1]/t if t>0 else None
    z=np.sqrt([x,y,t,w]).reshape(2,2)
    vec=lambda p:np.sqrt(np.clip([p,1-p],0,1))
    if h is None and l is None:
        # nonnegative singular vectors on a diagonal matrix
        l=h=1. if x>=w else 0.
    elif h is None:
        a=z.T@vec(l)
        h=a[0]**2/(a@a) if a@a>0 else 0.
    elif l is None:
        a=z@vec(h)
        l=a[0]**2/(a@a) if a@a>0 else 0.
    l,h=np.clip([l,h],0,1)
    target=z.reshape(4)
    close(P,counts(target,l,h))
    v=reference(l,h)
    b=min(1.,float(target@v))
    cross=np.outer(target,v)-np.outer(v,target)
    d=np.linalg.norm(cross,2)
    angle=acos(b)
    # In the output interaction frame exp(-i K) takes v to target.
    K=1j*cross*angle/d if d>1.e-12 else 0*cross
    close(np.linalg.norm(K,2),angle,1e-7)
    close(expm(-1j*K)@v,target,1e-7)
    return angle
def main():
    assert counts(np.array([1.,0.,0.,0.]),0.,0.)[0,3]==1.
    tiny=np.sqrt([0.,1.e-14,0.,1.-1.e-14])
    close(least(counts(tiny,0.,1.)),pi/2)
    close(least(counts(np.array([0.,0.,0.,1.]),0.,1.)),0.)
    print('A positive row of mass 1e-14 can fix the price at pi/2. A missing row can allow zero.')
    rng=np.random.default_rng(28104)
    n=0
    for j in range(500):
        H0=cn(rng,4,4)
        H=H0+adj(H0)
        H*=rng.uniform(.02,1.8)/np.linalg.norm(H,2)
        l,h=rng.random(2)
        z=expm(-1j*H)@reference(l,h)
        P=counts(z,l,h)
        close(P.sum(),1.)
        C=least(P)
        assert C<=np.linalg.norm(H,2)+1e-7
        x,y,t,w=abs(z)**2
        eps=1-x-y*h-t*l-w*x
        close(eps,y*(1-h)+t*(1-l)+w*(1-x))
        assert w*w<=eps+1e-12
        p,q=y*h,t*l
        simple=max(0,acos(sqrt(x))-acos(sqrt((p/(p+eps))*(q/(q+eps)))))
        assert C>=simple-1e-8
        n+=1
    for bits in product(range(3),repeat=4):
        if sum(bits)==0:continue
        z=np.sqrt(np.array(bits)/sum(bits))
        for l,h in product([0.,.4,1.],repeat=2):
            P=counts(z,l,h)
            assert least(P)<=acos(min(1.,z@reference(l,h)))+1e-7
            n+=1
    print(n,"history completions including zero rows and endpoint cases.")
    print('Exact earliest simultaneous, conditional concurrence, per-use angle/pi')
    for s in (1,.75,.5,.25,0):
        z=np.sqrt([s,(1-s)/2,(1-s)/2,0])
        P=counts(z,1.,1.)
        b=least(P)
        close(b,asin(sqrt(conditional(z))))
        print(f'{s:9.4f}   {conditional(z):12.7f}    {b/pi:.9f}')
    P=counts(np.sqrt([.25,.25,.25,.25]),.5,.5)
    close(least(P),0)
    print("Passive control, nontrivial times, required price zero.")
if __name__=='__main__':main()
