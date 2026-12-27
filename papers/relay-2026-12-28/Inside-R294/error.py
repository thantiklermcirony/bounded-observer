"""R294. Test probability stability from the visible advance alone."""
from math import pi,sin,cos,sqrt
import numpy as np
from scipy.linalg import expm
from bands import read,close,block
from half import r0

def constants(n,B,kind):
    a=2*pi/n
    if kind=='one':
        assert n==4 and B<3.5*pi
        s=min(2*a,3.5*pi-B)/4
        D=pi/(4*s)
        C=1/(2*sin(s/4))
        c=4*sqrt(r0)
        H=(c+4)*D+2*(sqrt(3)*C+2*D*sqrt(34)/c)
        return c,H,s
    assert B<2*pi+2*a
    s=min(2*a,2*pi+2*a-B)/4
    D=pi/(4*s)
    widths=[max((k+1)*a-s,B-k*a+3*s) for k in range(2,n)]
    if kind=='two':
        c=1/cos(pi/(2*n))
        cs=[1/sqrt(2)]+[1/(2*cos(w/4)) for w in widths]
        M=n
    else:
        assert kind=='generator'
        c=pi
        cs=[pi/2]+[w/(2*sin(w/2)) for w in widths]
        M=n*B/2
    H=(c+M)*D+sqrt(n*sum(v*v for v in cs))
    return c,H,s

def protection(n,B,kind):
    c,H,s=constants(n,B,kind)
    return c/n,H*sqrt(2*n)/n

def ramp(y,n,B,kind):
    c,H,s=constants(n,B,kind)
    a=2*pi/n
    left=(B/2-a/2-s if kind=='one' else -3*s)
    x=(y-left)%(2*pi)
    t=np.maximum(0.,np.minimum(2*s,np.minimum(x,a+2*s-x)))
    return np.sin(t*pi/(4*s))

def inspect(K,n,B,kind):
    N=len(K)
    a=2*pi/n
    c,H,s=constants(n,B,kind)
    D=pi/(4*s)
    vals,V=np.linalg.eigh(K)
    assert min(vals)>-1.e-10 and max(vals)<B+1.e-10
    U=expm(-1j*K)
    e=2*n*max(0,1-read(K,n,1.,1))
    G=(V*ramp(vals,n,B,kind))@V.conj().T
    g2=np.trace(G@G).real/N
    Z=np.diag(np.repeat(np.exp(1j*a*np.arange(n)),N//n))
    A=K if kind=='generator' else expm(-.5j*K)
    S=np.zeros_like(A)
    errors=0.
    approx=0.
    cover=0.
    for k in range(n):
        W=np.linalg.matrix_power(Z,k)
        S+=(-1)**k*W.conj().T@A@W
        errors+=np.linalg.norm(W.conj().T@U@W-np.exp(-1j*a*k)*U)**2/N
        y=ramp(vals+k*a,n,B,kind)
        cover+=y*y
        approx+=np.linalg.norm(W.conj().T@G@W-(V*y)@V.conj().T)**2/N
    close(cover,1.)
    close(errors,e)
    assert approx<=D*D*errors+1.e-10
    assert abs(sqrt(n*g2)-1)<=D*sqrt(errors)+1.e-10
    R=read(K,n,None if kind=='generator' else .5,n//2)
    close(np.linalg.norm(S)**2/N,n*n*R)
    assert n*sqrt(R)>=c-H*sqrt(errors)-1.e-9
    return H*sqrt(errors)<c

def run():
    rng=np.random.default_rng(294)
    cnt=positive=0
    for n in (4,6,8):
        a=2*pi/n
        for d in (1,2,3):
            dim=n*d
            for b in ([1.9,2.,2.8,3.,3.35,3.49] if n==4 else [2.,2.+2./n]):
                B=b*pi
                shift=(B-(n-1)*a)/2
                H=block(n,[(shift+j*a)*np.eye(d) for j in range(n)])
                V=np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))[0]
                L=(V*rng.uniform(0.,B,dim))@V.conj().T
                for noise in (0,1e-6,1e-4,1e-3,.01,.3,1):
                    K=(1-noise)*H+noise*L
                    for mode in (['one'] if n==4 else [])+(['two','generator'] if B<2*pi+2*a else []):
                        positive+=inspect(K,n,B,mode)
                        cnt+=1
    print(cnt,"matrix checks,",positive,"with nonzero bound.")
    for b in (2.,2.5,2.9,3.,3.25,3.45):
        for kind in (['two','generator'] if b<3 else [])+['one']:
            a,z=protection(4,pi*b,kind)
            print("%.2f pi  %-10s amplitude %.7f - %.7f sqrt(error), nontrivial below %.8g"%(b,kind,a,z,(a/z)**2))
if __name__=='__main__':run()
