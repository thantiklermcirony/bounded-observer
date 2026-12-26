"""Passive threshold examples in Hidden.md. All quantities are in model units."""
from fractions import Fraction as F
import cmath as cm
import numpy as np

def surface(z,h=1):
    # r=h^2 times the scalar resolvent at the end of a half-line.
    # Separate principal square roots give the retarded sheet.
    return (z-cm.sqrt(z-2*h)*cm.sqrt(z+2*h))/2

# One rank-one opening with a complex source. The reverse amplitude vanishes
# only at the threshold. Compare the two algebraic sheets to isolate the cusp.
print("One opening. Delta, new loss / sqrt(Delta), odd density / Delta^(3/2)")
for delta in (1e-2,1e-4,1e-6,1e-8):
    s=surface(delta)
    r=surface(delta-2)
    rp=delta-2-r
    A=(s-1j*s*s)/cm.sqrt(2)
    B=(s+1j*s*s)/cm.sqrt(2)
    odd=(r-rp)*A*B/(2*(1-r*s)*(1-rp*s))
    new=-r.imag*abs(B/(1-r*s))**2
    # explicit inverse of the two-site compression of the old half-line
    v=np.array([1,1j])/np.sqrt(2)
    X=np.linalg.solve(np.array([[delta-r,-1],[-1,delta-s]]),v)
    assert abs(X[0]-B/(1-r*s))<1e-12
    assert abs(-np.vdot(v,X).imag-new+s.imag*abs(X[1])**2)<1e-12
    odd_ratio=-odd.imag/delta**1.5
    print(f"{delta:.0e} {new/delta**.5:.6f} {odd_ratio:.6f}")
assert abs(new/delta**.5-1)<.001 and abs(odd_ratio+.25)<1e-6

# A binomial source can delay the total feature by any fixed order.
from math import comb
for m in range(1,13):
    norm=comb(2*m,m)**.5
    f=np.array([comb(m,j)*1j**j/norm for j in range(m+1)])
    assert abs(np.vdot(f,f)-1)<1e-13
    for z in (0.,.03,.75,1j):
        s=surface(z)
        row=np.array([s**(j+1) for j in range(m+1)])
        A,B=np.vdot(f,row),row@f
        assert abs(A-s*(1-1j*s)**m/norm)<1e-12
        assert abs(B-s*(1+1j*s)**m/norm)<1e-12
        if z==0.:
            assert abs(A)<1e-12 and abs(B)>1
print("12 binomial source orders checked.")

# Exact identities for two degenerate openings.
d=F(3,4)
mu=[1-d,1+d]
w=[mu[1]/2,mu[0]/2]
h2=1/(1+d*d)
eta=(1-d*d)/(1+d*d)
assert h2==F(16,25) and eta==F(7,25)
assert w[0]*mu[0]==w[1]*mu[1]
for m in mu:
    assert m*m*h2-m==-(1-m)*eta
print("Two openings. Exact denominator and weight identities passed.")
h=float(h2)**.5
def compare(z,weight):
    s=surface(z)
    r=surface(z,h)
    t=z-s
    G=[1/(t-float(m)*r) for m in mu]
    C=sum(a*g for a,g in zip(weight,G))
    simple=1/(z-(1+float(eta))*s)
    old=-s.imag*sum(a*abs(g)**2 for a,g in zip(weight,G))
    new=-r.imag*sum(a*float(m)*abs(g)**2 for a,m,g in zip(weight,mu,G))
    if z.imag==0:
        assert old>=-1e-14 and new>=-1e-14
        assert abs(old+new+C.imag)<1e-12
    return C,simple,old,new
weights=list(map(float,w))
for z in np.linspace(-1.99,1.99,797):
    C,S,old,new=compare(float(z),weights)
    assert abs(C-S)<1e-12
    if -1.59<z<1.59:
        assert new>0
    if abs(z)>1.61:
        assert abs(new)<1e-13
for x in np.linspace(-4.,4.,161):
    for y in (.001,.2,2.):
        C,S,_,_=compare(complex(x,y),weights)
        assert abs(C-S)<1e-12 and C.imag<0
print("Same source Green function at 797 real and 483 complex settings.")
print("E, old loss, new loss, total loss, single-lead loss")
for z in (-1.7,-1.6,-1.5999,-1.5,0.):
    C,S,old,new=compare(z,weights)
    print(f"{z:.4f} {old:.6f} {new:.6f} {-C.imag:.6f} {-S.imag:.6f}")
# Change the source while leaving the self-adjoint generator unchanged.
other=weights[::-1]
assert abs(compare(0.,other)[0]-compare(0.,other)[1])>.1
edge=-2*h
for a in (1.e-3,1.e-5,1.e-7):
    def defect(weight):
        mid=compare(edge,weight)[0]
        return max(abs((compare(edge+sgn*a,weight)[0]-mid).imag)
                   for sgn in (1,-1))/a**.5
    assert defect(weights)<1.0*a**.5
    assert defect(other)>.1
print("The orthogonal source restores the leading feature.")
# Truncated free leads check the central spectral moments independently.
def pencil(couplings,hops,L):
    H=np.zeros((1+len(hops)*L,)*2)
    for i,(coupling,hop) in enumerate(zip(couplings,hops)):
        j=1+L*i
        H[0,j]=H[j,0]=coupling
        for q in range(j,j+L-1):
            H[q,q+1]=H[q+1,q]=hop
    return H

L=32
mats=[pencil([1,h*float(m)**.5],[1,h],L) for m in mu]
mats.append(pencil([(1+float(eta))**.5],[1],L))
for H in mats:
    assert np.max(abs(H).sum(axis=1))<3
    assert np.array_equal(H,H.T)
states=[np.eye(len(H))[0] for H in mats]
for j in range(2*L+1):
    assert abs(weights[0]*states[0][0]+weights[1]*states[1][0]-states[2][0])<1e-12
    states=[(H/2)@v for H,v in zip(mats,states)]
print("65 scaled moments of finite real symmetric truncations agree.")
