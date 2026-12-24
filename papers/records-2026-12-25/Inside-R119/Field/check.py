"""Finite tests of phase reading, entropy cost and clock coding. No measured data."""
from math import log2, log, sqrt, atanh, comb, pi
from fractions import Fraction as F
import numpy as np

rng=np.random.default_rng(472299)
def entropy(p):return -sum(x*log2(x) for x in p if x>0)
def h(z):return entropy([z,1-z])
def J(p,k,cyclic=False):
    x=np.sqrt(p)
    if cyclic:return float(x@np.roll(x,k))
    return float(x[k:]@x[:-k])
def f(c):return h((1-sqrt(1-c*c))/2)
def dk(c):
    y=sqrt(1-c*c)
    d=c*atanh(y)/(y*log(2))
    return d,min(d/(3+c),1/(3*log(2)))
def bound(m,c):return m*f(c)+(m//2)*dk(c)[1]*c*(1-c)

# At c=4/5, f=log2(5)-8/5, k=20/57. Compare exponentials as integers.
for m in (4,8,12,16):
    D=2**(3*m//4)
    assert ((D-1)**285)*2**(448*m) < 5**(285*m) < (D**285)*2**(448*m)
    print('90 percent, %2d settings, lower bound %.8f bits, at least %d energies'%(m,bound(m,.8),D))
for m in range(1,12):
    N=15*(2**(m-1))
    r=np.ones(N)/N
    assert min(J(r,2**m+2**j) for j in range(m))>=.8-1e-12
    assert F(N-1,2**m)<F(15,2)
print('Eleven finite coherent ladders passed at fixed width budget.')
bin_tail=F(sum(comb(100,k)*9**(100-k) for k in range(3)),10**100)
assert bin_tail<F(2,1000)
l,r=0.,.5
for _ in range(60):
    b=(l+r)/2
    if h(b)<.5:l=b
    else:r=b
mult=128*pi/(b-.05)
assert 6698<mult<6700
print('Randomized test tail %.10f, speed multiplier %.6f'%(float(bin_tail),mult))

# Four-residue affine correction, including all proper faces.
for n in range(2400):
    use=np.array([((n%15+1)>>j)&1 for j in range(4)])
    p=use*rng.random(4)**3
    p/=p.sum()
    u=2*sqrt(sum(p[::2])*sum(p[1::2]))
    j,v=J(p,1,True),J(p,2,True)
    c=rng.uniform(.03,.97)
    d,k=dk(c)
    t=2*f(c)+k*c*(1-c)+(d+(1-c)*k)*(j-c)+(d-c*k)*(v-c)
    assert 4*j<=u*(3+v)+1e-13 and t<=entropy(p)+1e-13
print('2400 four-residue laws checked, including faces.')

# Off-lattice clocks, with three fractional classes in each nominal bin.
for one in (False,True):
    for m in range(1,7):
        M=2**m
        for _ in range(25):
            r=rng.random(12*M)**4
            r/=r.sum()
            p=r.reshape(-1,3).sum(axis=1)
            q=p.reshape(-1,M).sum(axis=0)
            vals=[]
            for i in range(m):
                s=2**i+(M if one else 0)
                v=J(r,3*s)
                vals.append(v)
                assert v<=J(p,s)+1e-13 and J(p,s)<=J(q,2**i,True)+1e-13
            assert bound(m,min(vals))<=entropy(q)+1e-12
            assert m*f(sum(vals)/m)<=entropy(q)+1e-12
            assert entropy(q)<=entropy(p)+1e-12<=entropy(r)+2e-12
print('300 fractional-ladder clocks on two menus checked.')

# Independent cyclic lifts with carries, then adding a high digit.
for b in range(1,5):
    B=2**b
    K=4
    for _ in range(12):
        q=rng.random(B)
        q/=q.sum()
        p=np.tile(q,K)/K
        z=np.zeros((len(p)-1)*B+1)
        z[::B]=p
        product=np.convolve(p,z)
        M=B*B
        tag=np.zeros(3*M+1)
        tag[::M]=.25
        wide=np.convolve(product,tag)
        for j in range(b):
            g=2**j
            assert J(p,g)>=J(q,g,True)-1/K-1e-13
            for k in (g,B*g):
                assert J(product,k)>=J(p,g)-1e-13
                assert J(wide,k+M)>=.75*J(product,k)-1e-13
for m in range(1,10):
    p=rng.uniform(.03,.49)
    a=sqrt(p*(1-p))
    r=np.ones(1)
    for _ in range(m):r=np.kron(r,[p,1-p])
    for i in range(m):
        assert abs(J(r,2**i)-sum(a**k for k in range(1,m-i+1)))<1e-13
print('48 cyclic lifts, product carries, high digits and 45 binary shifts checked.')

def von(A):return entropy(np.maximum(np.linalg.eigvalsh(A),0))
def expect(Fx,phi,rho):
    return np.trace(Fx@np.kron(np.outer(phi,phi.conj()),rho)).real

# Form the optimal commuting effects directly and perturb them for a stability test.
count=0
for m in range(1,5):
    M=2**m
    N=2*M+1
    E=np.arange(N)
    times=2*pi*np.arange(-M//2,M//2)/M
    for pure in (True,False):
        v=rng.normal(size=(N,1 if pure else 3))+1j*rng.normal(size=(N,1 if pure else 3))
        rho=v@v.conj().T
        rho/=np.trace(rho).real
        memories=[]
        for t in times:
            U=np.exp(-1j*t*E)
            memories.append(U[:,None]*rho*U.conj()[None,:])
        chi=von(sum(memories)/M)-von(rho)
        asym=entropy(np.diag(rho).real)-von(rho)
        assert chi<=asym+1e-11
        for mismatch in (0.,.002):
            cost=0.
            for i in range(m):
                gap=M+2**i
                H=np.r_[E,E+gap]
                diff=np.kron([[0.,1.],[1.,0.]],rho)
                D=diff*(H[:,None]==H[None,:])
                values,W=np.linalg.eigh(D)
                Fx=(W*(values>1e-13))@W.conj().T
                assert np.linalg.norm(Fx*H[:,None]-Fx*H[None,:],2)<1e-12
                Jmeas=values[values>0].sum()
                ideal=J(np.diag(rho).real,gap)
                assert Jmeas<=ideal+1e-12
                if pure:assert abs(Jmeas-ideal)<1e-12
                actual=H.copy().astype(float)
                if mismatch:
                    actual[N:]+=mismatch
                    Fx=(1-1e-4)*Fx+1e-4*np.ones_like(Fx)/(2*N)
                delta=np.linalg.norm((actual[:,None]-actual[None,:])*Fx,2)
                err=(1-np.trace(Fx@diff).real)/2
                j=m-1-i
                errors=[]
                for n,clock in zip(range(-M//2,M//2),memories):
                    low=n%(2**j)
                    phi=np.array([1,np.exp(-1j*pi*low/(2**j))])/sqrt(2)
                    plus=expect(Fx,phi,clock)
                    errors.append(plus if (n>>j)&1 else 1-plus)
                cap=err+(pi/2)*(delta+mismatch/2)
                assert np.mean(errors)<=cap+1e-12
                if not mismatch:assert abs(np.mean(errors)-err)<1e-12
                cost+=1-h(min(.5,cap))
                count+=1
            assert cost<=chi+1e-11
print(count,'direct energy-sector and translated-clock tests, pure and mixed, exact and perturbed.')
print('All checks passed.')
