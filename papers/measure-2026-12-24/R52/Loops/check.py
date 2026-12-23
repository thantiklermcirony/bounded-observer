"""Graph replay with rational interval checks and independent integration."""
from fractions import Fraction as F
from math import pi, sqrt, exp, cos, sin
import numpy as np

if not __debug__: raise RuntimeError("Enable assertions")
om=10**6
p=F(22,7)
s5=F('2.23606797'); s6=F('2.44948974'); u=F(1,10**8)
assert s5*s5<5<(s5+u)**2 and s6*s6<6<(s6+u)**2
Ymax=10*p*(s5+u)/om
err=om*Ymax**2/(2*(1-Ymax))
assert err<F('.0026')
a,b=F('.361'),F('.281')
assert 40*(5-2*(s5+u))>21 and p*(40*(5-2*s5)-21)<a
assert 40*(s5*s6-5)>19 and p*(40*((s5+u)*(s6+u)-5)-19)<b
assert (1-(a*a+b*b)/8-err/2)**2>F('.945')
assert (err/2)**2<F('.000002')
print("Certified phase variation <",float(err))
print("Mean upper, branch lower",float((err/2)**2),float((1-(a*a+b*b)/8-err/2)**2))

def H(z):
    return np.array([[2,-1,0,-z],[-1,2,-1,0],[0,-1,2,-1],[-z,0,-1,2]],float)
def eig(z): return np.linalg.eigh(H(z))
for m in range(5):
    d=(np.linalg.matrix_power(H(1),m)-np.linalg.matrix_power(H(-1),m))[0,0]
    assert d==4*(m==4)
    print("Moment",m,"difference",d)
def h(z):
    l,V=eig(z)
    return np.dot(V[0]**2,np.sqrt(4+l/2))
print("Mean of branch rate, square and reversed",h(1),h(-1),"gap",h(-1)-h(1))
Y=10*pi*sqrt(5)/om
def transition(branch,z,n):
    l,V=eig(z)
    x=np.exp(-Y*(np.arange(n)+.5)/n)[:,None]
    d=(1+x**3)**2
    if branch: rate=4*om*np.sqrt(d+x**4*l/2)/x**3
    else: rate=om*x*l/np.sqrt(d+x**4)
    phase=Y*rate.mean(axis=0)
    return abs(np.dot(V[2]*V[0],np.exp(-1j*phase)))**2
for branch in (False,True):
    for z in (1,-1):
        a,b=[transition(branch,z,n) for n in (512,4096)]
        assert abs(a-b)<1e-10
        if z==-1:assert b<1e-19
        elif branch: assert b>.945
        else: assert b<.000002
        print("branch" if branch else "mean","ordinary" if z==1 else "reversed",f"{b:.12g}")

# Controlled Pauli operations, sums and products along two alternatives.
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
for V,z in [(X,1),(Z,-1)]:
    R=np.eye(8)*2
    for i,j,u in [(0,1,X),(1,2,V),(0,3,V),(3,2,X)]:
        R[2*i:2*i+2,2*j:2*j+2]=-u.T
        R[2*j:2*j+2,2*i:2*i+2]=-u
    assert np.allclose(np.linalg.eigvalsh(R),np.repeat(eig(z)[0],2))
    assert np.array_equal(np.linalg.matrix_power(R,2)[4:6,:2],V@X+X@V)
print("Two-operation controls passed.")
