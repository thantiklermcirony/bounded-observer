"""Exact half-filled many-body calculation and a spectator check. Requires NumPy."""
from itertools import combinations, product
import numpy as np

dag = lambda x: x.conj().T
def equal(x,y):
    np.testing.assert_allclose(x,y,rtol=2e-11,atol=2e-11)

# Order (spin,hand,site). Each branch starts with both lower sites filled.
a,bp,c,d = 0,1,2,3
basis = np.array(list(combinations(range(8),4)))
initial = np.all(basis==[2,3,6,7],axis=1).astype(complex)
def wedge(u):
    return np.linalg.det(u[basis[:,None,:,None],basis[None,:,None,:]])

def lift(h):
    ans = np.zeros((70,70),complex)
    ix = {tuple(z):j for j,z in enumerate(basis)}
    for j,z in enumerate(basis):
        for r,x in enumerate(z):
            w = list(z)
            w.pop(r)
            for y in range(8):
                if y in w: continue
                i = ix[tuple(sorted(w+[y]))]
                ans[i,j] += h[y,x]*(-1)**(r+sum(t<y for t in w))
    return ans

def expih(h,t):
    v,w = np.linalg.eigh(h)
    return (w*np.exp(-1j*v*t)) @ dag(w)

def pulse(u,v,s,j=0):
    m = np.eye(8,dtype=complex)
    m[np.ix_([j,2+j],[j,2+j])] = s*(np.array([[0,1],[-1,0]]) if u else np.eye(2))
    m[np.ix_([4,6],[4,6])] = np.array([[1,v],[-v,1]])/np.sqrt(2)
    return m

# Twice the upper-lower coherence. The Hermitian parts are separate settings.
read = np.zeros((8,8),complex)
read[6,4] = 2
R = lift(read)
settings = list(product([0,1],[-1,1],[-1,1]))
launch = [np.stack([wedge(pulse(*k,j))@initial for k in settings],axis=1) for j in (0,1)]
coeff = np.array([(2*u-1)*v/4 for u,v,s in settings])

def contrast(evolution,j=0):
    y = evolution@launch[j]
    vals = np.sum(y.conj()*(R@y),axis=0)
    return vals@coeff

def trial(b,print_row=False):
    k = np.log((10+b)/b)/2
    c0 = np.log(b*(10+b))/2
    z = np.array([[c0,-k],[-k,c0]])
    h = np.kron(np.eye(2),np.kron(np.diag([1,-1]),z))
    H = lift(h)
    occ = np.array([[int(i in w) for i in range(8)] for w in basis])
    lower = (occ[:,0]+occ[:,1]+occ[:,4]+occ[:,5]==0)
    for both in (False,True):
        mult = occ[:,0]*occ[:,4] + int(both)*occ[:,1]*occ[:,5]
        for phi in (0.,.4,-1.,np.pi/2,np.pi):
            phase = np.exp(1j*phi*mult)
            F = phase[:,None]*H*phase.conj()[None,:]
            equal(np.linalg.eigvalsh(F),np.linalg.eigvalsh(H))
            equal(F[:,lower],H[:,lower])
            equal(F@initial,H@initial)
            for tau in (.17,np.pi/4,1.1):
                t = tau/k
                W = expih(F,t)
                free = wedge(expih(h,t))
                equal(W,phase[:,None]*free*phase.conj()[None,:])
                equal(abs(W)**2,abs(free)**2)
                value = np.exp(2j*c0*t)*contrast(W)
                exact = (np.cos(tau)*np.sin(tau))**2*(np.exp(-1j*phi)-1)
                equal(value,exact)
                equal(contrast(W,1),-np.exp(1j*phi)*contrast(W))
                if both and tau==np.pi/4:
                    # Two upper spins at site A, with the corresponding holes.
                    start = (basis==[0,3,4,7]).all(axis=1).astype(complex)
                    echo = abs(np.vdot(free@start,W@start))**2
                    equal(echo,np.cos(phi/2)**2)
                    if print_row:
                        print(f"phi={phi: .6f}   4C={value.real: .6f}{value.imag:+.6f}i"
                              f"   pair echo={echo:.6f}".replace("-0.000000"," 0.000000"))
rng = np.random.default_rng(571)
def spectator(n,j):
    # Arbitrary colour mixing, arbitrary input correlations, common one-body evolution.
    def draw():
        x = rng.normal(size=(8*n,8*n))+1j*rng.normal(size=(8*n,8*n))
        return np.linalg.qr(x)[0]
    v = draw()[:,:4*n]
    w = draw()
    m = np.kron(read,np.eye(n))
    vals = []
    for k in settings:
        y = w@np.kron(pulse(*k,j),np.eye(n))@v
        vals.append(np.trace(dag(y)@m@y))
    equal(coeff@vals,0)
    # A mixed initial one-body density gives zero too, by linearity.
def drift(phi,both):
    """Unrelated two-site unitaries on all four spin/hand blocks."""
    def random2():
        return np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    occ=np.array([[int(i in w) for i in range(8)] for w in basis])
    phase=np.exp(1j*phi*(occ[:,0]*occ[:,4]+int(both)*occ[:,1]*occ[:,5]))
    ca,cb,fac=[],[],[]
    for _ in range(17):
        a=random2()
        v,w=random2(),random2()
        u=np.zeros((8,8),complex)
        for j,x in enumerate((a,random2(),v,w)):
            u[2*j:2*j+2,2*j:2*j+2]=x
        ctrl=phase[:,None]*wedge(u)*phase.conj()[None,:]
        # A common random phase offset per matched sample.
        angle=np.exp(1j*rng.uniform(-np.pi,np.pi))
        ca.append(angle*contrast(ctrl))
        cb.append(angle*contrast(ctrl,1))
        fac.append(angle*abs(a[0,1])**2*v[0,0]*w[0,0].conjugate())
    equal(ca,np.array(fac)*(np.exp(-1j*phi)-1))
    equal(cb,np.array(fac)*(np.exp(1j*phi)-1))
    assert abs(np.mean(ca))>1.e-5
    equal(-np.mean(cb)/np.mean(ca),np.exp(1j*phi))
    # Opposite phase offsets erase both means. A ratio then has no meaning.
    for z in [ca,cb]:
        equal(np.mean(np.r_[z,-np.array(z)]),0)
    aa=np.r_[ca,-np.array(ca)]
    bb=np.r_[cb,-np.array(cb)]
    cross=-np.mean(bb*aa.conj())
    assert abs(cross)>1.e-5
    equal(cross/abs(cross),np.exp(1j*phi))
    # All independent pairs after complete cancellation contain no phase.
    equal(np.mean(np.outer(bb,aa.conj())),0)
    return abs(-np.mean(cb)/np.mean(ca)-np.exp(1j*phi))
if __name__ == "__main__":
    for b in (.5,.623,.75):
        trial(b,b==.75)
    for n in (1,3,8,15):
        for j in (0,1):
            for _ in range(5): spectator(n,j)
    print("90 half-filled evolutions, both dressings and 40 spectator checks passed")
    err=max(drift(phi,both) for both in (0,1) for phi in (.4,-1.,np.pi/2,np.pi))
    print("136 unknown block evolutions, randomized common phases and cancellation passed")
    print("Matched products recover the phase after all means vanish. Redrawing loses it.")
    print("All eight ratios recover the phase with absolute error below 1e-11")
    assert err<1.e-11
