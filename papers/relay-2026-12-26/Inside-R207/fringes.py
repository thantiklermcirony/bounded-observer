"""Signed reconstruction with a resolved or a binned radial rule."""
import numpy as np
from math import pi, sin
def close(a,b,t=1e-10):assert np.max(abs(np.asarray(a)-b))<t
def intervals(n,bins):
    # Each component represents g restricted to one subinterval.
    cuts=np.unique(np.r_[np.arange(bins+1)/bins,(2*np.arange(2*n)+1)/(4*n)])
    low,hi=cuts[:-1],cuts[1:]
    mid=(low+hi)/2
    W=4*((hi-.5)**3-(low-.5)**3)
    idx=(mid*bins).astype(int)
    sign=np.sign(np.cos(2*pi*n*mid))
    p=np.bincount(idx,weights=W)
    m=np.bincount(idx,weights=W*sign)
    return np.sqrt(W),sign,m[idx]/p[idx]
def run(n,bins):
    g,J,t=intervals(n,bins)
    mu=.75/n**2
    r=J*g
    close(np.vdot(r,g),mu)
    close(np.vdot(t*g,g),mu)
    A=np.vdot(t*g,r).real
    close(A,np.vdot(t*g,t*g))
    assert mu**2-1.e-10<=A<=1+1.e-10
    if bins%(4*n)==0:close(J,t)
    def amplitudes(s,mask):
        qs=[]
        Ns=[]
        flags=[]
        for l in (1,-1,-1j,1j):
            u=g+l*r
            v=u+(s-1)*g*np.vdot(g,u)
            w=np.vdot(u,u).real
            N=np.vdot(v,v).real
            close(N,w)
            p=.5+.5*np.vdot(v,mask*v).real/w
            assert 0-1.e-10<=p<=1+1.e-10
            qs.append(w*(2*p-1))
            Ns.append(w)
            flags.append(p)
        close([Ns[0]+Ns[1],Ns[2]+Ns[3]],4.)
        Z=(qs[0]-qs[1]+1j*(qs[2]-qs[3]))/4
        for i,component in [(0,Z.real),(2,Z.imag)]:
            plus=(Ns[i]*flags[i]+Ns[i+1]*(1-flags[i+1]))/4
            close(2*plus-1,component)
        return Z
    for angle in [0.,.21,1.734,pi,4.85]:
        s=np.exp(1j*angle)
        Z=amplitudes(s,t)
        close(Z,mu**2+(A-mu**2)*s.conjugate())
        close(amplitudes(s,J),mu**2+(1-mu**2)*s.conjugate())
        close(abs(Z-A)/2,(A-mu**2)*abs(sin(angle/2)))
    return A-mu**2
for b in [1,2,4,8,16,32,64,128]:
    gains=[run(n,b) for n in range(1,65)]
    if b==1:close(gains,0.)
print("512 cycle/bin pairs and 5 phases each. Full and coarse flag formulas passed.")
print("Cycles   ideal gain   8 bins   32 bins   128 bins")
for n in [1,2,4,8,16,32,64]:
    print("%6d     %.6f   %.6f   %.6f   %.6f"%(n,1-.75**2/n**4,*[max(0,run(n,b)) for b in [8,32,128]]))
# Independent two-sector controls including loss to an unmeasured output.
rng=np.random.default_rng(2071)
for _ in range(600):
    z=lambda n:rng.normal(size=n)+1j*rng.normal(size=n)
    F,G=z(15),z(15)
    F/=np.linalg.norm(F);G/=np.linalg.norm(G)
    J=rng.choice([-1.,1.],size=15)
    U=np.linalg.qr(z(900).reshape(30,30))[0]
    C=U[:15,:15]
    M=U[:15,15:]
    # F is incident in sector one. JG is incident in sector two.
    b=C@F
    h=M@(J*G)
    q=[np.vdot(b+l*h,J*(b+l*h)).real for l in (1,-1,-1j,1j)]
    Z=(q[0]-q[1]+1j*(q[2]-q[3]))/4
    close(Z,np.vdot(b,J*h))
    assert abs(Z-np.vdot(b,G))<=np.linalg.norm(h-J*G)+1e-10
print("600 two-sector unitary examples passed polarization and imperfect-reference bounds.")
