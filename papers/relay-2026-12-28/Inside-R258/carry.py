"""Reduced matrix replay of the exact transfer and retained energy window."""
import numpy as np
from itertools import product

def slices():
    n=27
    y,t=np.indices((n,n))
    for m in range(5):
        # Locked local Fourier word after removing the common dressing.
        a=np.exp(-2j*np.pi*m*((y+3*t)%n)/n)/n
        c=np.fft.ifft2(a)*n
        goal=np.zeros_like(c)
        goal[m,3*m]=1
        assert np.linalg.norm(c-goal)<2e-13
        for lo in (-12,-11):
            band=np.arange(lo,13)%n
            assert abs(np.linalg.norm(c[:,band])-1)<2e-13
    print("Five 27-by-27 shear amplitudes. Both retained bands keep every word.")
    # Full local frequency space on locked sheets. One can send p=12
    # to 15 = -12 at N=27. For loss on both bands use r=1, p=10.
    assert (10+3)%27 not in set(np.arange(-12,13)%27)
    print("A retained auxiliary charge 10 with matter frequency 1 leaves both bands.")

def model():
    # Two vertices, one logical mode per site. Inside the locked chart
    # choose only matter frequencies 0 and 1 matching the neutral word.
    # Add one other Fourier frequency per word to test leakage penalties.
    n=9
    labels=list(product(range(2),range(2)))
    valid=[(0,0),(1,1)]
    basis=list(product(labels,labels,range(n),range(n)))
    row={x:i for i,x in enumerate(basis)}
    H=np.zeros((len(basis),len(basis)),float)
    E=np.array([[0,0,0,0],[0,.3,-.8,0],[0,-.8,-.2,0],[0,0,0,1.1]])
    norm=np.linalg.norm(E,2)
    emin=np.linalg.eigvalsh(E)[0]
    penalty=7.
    mu=4.
    floor=min(penalty-norm,mu)
    for k,(a,b,p,q) in enumerate(basis):
        H[k,k]=penalty*((a not in valid)+(b not in valid))+mu*((p!=0)+(q!=0))
        if a in valid and b in valid:
            for j in range(4):
                H[row[valid[j//2],valid[j%2],p,q],k]+=E[j,2*a[0]+b[0]]
    keep=[v for v in basis if all(min(t,n-t)<=3 for t in v[2:])]
    code=[(a,b,3*a[0],3*b[0]) for a,b in product(valid,repeat=2)]
    # Wc adjoint sends old p to new p+3*frequency modulo n.
    perm=[row[a,b,(p-3*a[1])%n,(q-3*b[1])%n] for a,b,p,q in keep]
    assert len(set(perm))==len(keep)
    K=H[np.ix_(perm,perm)]
    charge=np.array([sum(t if t<=3 else t-n for t in v[2:]) for v in keep])
    delta=charge[:,None]-charge
    assert np.max(abs(K[delta%n!=0]))==0
    removed=np.count_nonzero(K[delta!=0])
    K[delta!=0]=0
    assert removed>0
    J=np.eye(len(keep))[:,[keep.index(v) for v in code]]
    assert np.max(abs(K@J-J@E))==0
    assert list(J.T@charge)==[0,3,3,6]
    off=[i for i,v in enumerate(keep) if v not in code]
    actual=np.linalg.eigvalsh(K[np.ix_(off,off)])[0]-emin
    assert actual>=floor-1e-10
    print("Two-site reduced chart dimensions",len(basis),len(keep),"code 4.")
    print("Continuous twirl removed",removed,"off-code matrix entries. Intertwining error zero.")
    print("Floor above ground %.6f. Actual complement above ground %.6f."%(floor,actual))
    psi=J@np.array([0,1,1,0])/np.sqrt(2)
    phi=J@np.array([0,1,-1,0])/np.sqrt(2)
    x,y=[v.reshape(16,49) for v in (psi,phi)]
    assert np.allclose(x@x.T,y@y.T) and np.allclose(x.T@x,y.T@y)
    difference=phi@K@phi-psi@K@psi
    assert abs(difference-1.6)<1e-12
    print("Both marginals agree. Joint energy difference %.6f."%difference)

if __name__=='__main__':
    slices()
    model()
