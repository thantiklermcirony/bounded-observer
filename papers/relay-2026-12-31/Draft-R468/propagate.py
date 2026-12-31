"""R468. Fourier pairing, stable reconstruction, winding and layer costs."""
from tick import np,quat,g,short,mimic,su,I
def mesh(n):
    return np.moveaxis(np.indices((n,n,n)),0,-1)*2*np.pi/n

def fourier(k):return np.fft.fftn(k,axes=(0,1,2),norm='forward')
def check(fun,n):
    U=fun(mesh(n))
    V=fourier(U)
    J=(-np.arange(n))%n
    inv=V[np.ix_(J,J,J)]
    t=(abs(V)**2).sum(axis=(-1,-2))
    def energy(A):return A.swapaxes(-1,-2).conj()@A
    assert abs(t.sum()/2-1)<1.e-12
    assert abs(energy(V)+energy(inv)-t[...,None,None]*I).max()<1.e-12
    s=np.abs(np.fft.fftfreq(n)*n)
    d=np.maximum(np.maximum(s[:,None,None],s[None,:,None]),s[None,None,:])
    return [(d**p*t).sum()/2 for p in (2,3,4)]

for fun in [short,mimic,g]:
    b=check(fun,32)
    c=check(fun,64)
    print(fun.__name__,"folded moments 2,3,4 (32 grid)"," ".join("%.7f"%x for x in b))
    print(fun.__name__,"folded moments 2,3,4 (64 grid)"," ".join("%.7f"%x for x in c))

# Periodic integral of the oriented Jacobian by spectral differentiation.
for fun in [short,mimic,g]:
    n=48
    U=fun(mesh(n))
    Q=np.stack([U[...,0,0].real,U[...,0,1].imag,U[...,0,1].real,U[...,0,0].imag],axis=-1)
    C=fourier(Q)
    cols=[Q]
    for i in range(3):
        s=[1]*4
        s[i]=n
        freq=np.fft.fftfreq(n)*n
        cols.append(np.fft.ifftn(C*(1j*freq.reshape(s)),axes=(0,1,2),norm="forward").real)
    W=4*np.pi*np.linalg.det(np.stack(cols,-1)).mean()
    assert abs(W-(fun==g))<1.e-5
    print(fun.__name__,"oriented integral on 48 grid %.5f"%abs(W))
print("Fourier identities hold for every unpolarized pair tested. Integrals are quadratures.")
