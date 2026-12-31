"""A signed volume integral using Fourier derivatives of the raw amplitudes."""
from tables import four,three,coeff,quat,np,pi
def field(fun,d,part,N):
    F=coeff(fun,d,5)
    c=np.zeros((N,N,N,4),complex)
    for k,u in F.items():
        v=u[part:part+2,part]
        # first-column real pair order (a0,a_z,-a_y,a_x) preserves orientation
        c[k][:2]=v
    def paired(x):
        z=np.fft.ifftn(x[...,:2],axes=(0,1,2),norm="forward")
        return np.stack([z[...,0].real,z[...,0].imag,z[...,1].real,z[...,1].imag],-1)
    f=paired(c)
    p=(f*f).sum(-1)
    cols=[f]
    for ax in range(3):
        s=[1,1,1,1];s[ax]=N
        cols.append(paired(c*(1j*np.fft.fftfreq(N)*N).reshape(s)))
    density=np.linalg.det(np.stack(cols,-1))/p**2
    return float(4*pi*density.mean())
if __name__=="__main__":
    for name,fun,d,start,expected in [("single",three,3,0,1),("upper",four,4,0,1),("lower",four,4,2,-1),
          ("reflected",lambda x,y,z:four(-x,y,z),4,0,-1)]:
        vals=[field(fun,d,start,n) for n in (16,32,64)]
        print(name,"16 / 32 / 64"," ".join("%.8f"%v for v in vals))
        assert abs(vals[-1]-expected)<.00001
    print("Riemann sums check signs, not a topological proof")
