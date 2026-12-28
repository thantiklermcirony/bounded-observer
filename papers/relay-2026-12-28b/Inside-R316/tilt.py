"""R316. Offset averages, arbitrary positive linear filters and a signed escape."""
from math import pi, sin, cos
import numpy as np

assert __debug__

def moment(L):
    """Midpoint integration folded into the positive octant."""
    x = 4*np.sin(pi*(np.arange(L//2)+.5)/L)**2
    z = x[:, None]+x
    e = T = 0.
    for i in x:
        w = np.sqrt(z+i)
        e += w.sum()
        T += (i*x/w**3).sum()
    return e/(L//2)**3, T/e

def minimum(t):
    return (1-9*t)/(16*(1-3*t))

print("Midpoint grid     e              t         offset bound")
for L in (32, 64, 128, 256, 512):
    e, t = moment(L)
    print(f"{L:3d}       {e:13.10f}   {t:.10f}   {minimum(t):.10f}")
assert .01792859 < minimum(t) < .01792860
A = .5/(1-3*t)
B = .5-A
print(f"Normal offsets  {A:.10f}  {B:.10f}")

def quadratic(m):
    # First 3 means on E cells and final 3 on B cells.
    X, Y = m[:3], m[3:]
    cross = sum((X[i]-Y[j])**2 for i in range(3) for j in range(3) if i != j)
    within = sum((w[i]-w[j])**2 for i in range(3) for j in range(i) for w in (X, Y))
    return (cross-3*t*within)/8

assert abs(quadratic(np.array([A,0,0,B,.5,.5]))-minimum(t)) < 1.e-14
centers = np.array([.5,0,0,0,.5,.5])
trans = np.array([1,2,4,5])
rng = np.random.default_rng(316)
for j in range(6000):
    z = np.arange(-2.,4.)-centers[:,None]
    w = rng.random((6,6))**(1+j%100)
    w /= w.sum(axis=1, keepdims=True)
    m = (z*w).sum(axis=1)
    V = ((z-m[:,None])**2*w).sum(axis=1)[trans].sum()
    S = (m[1]-m[5])**2+(m[2]-m[4])**2
    assert V+S >= .5-1.e-12
    assert quadratic(m) >= 2*minimum(t)*S-1.e-12
    assert V+quadratic(m) >= minimum(t)-1.e-12
print("6000 positive, generally asymmetric filters passed the offset bounds.")

def stencil(k, mode):
    if mode == 'tilt':
        # offsets 1/2,3/2 for E1 and 0,-1 for B1
        return np.array([(1.5-A)*np.exp(.5j*k)+(A-.5)*np.exp(1.5j*k),
                         1.,1.,1.+B-B*np.exp(-1j*k),np.exp(.5j*k),np.exp(.5j*k)])
    if mode == 'signed':
        g = (9*cos(k/2)-cos(3*k/2))/8
    else:
        assert mode == 'midpoint'
        g = cos(k/2)
    return np.array([g,1.,1.,1.,g,g])

def fast(L, mode):
    """Periodic frequencies and sum over two transverse polarizations."""
    k = 2*pi/L
    x = np.arange(L//2+1)
    counts = np.where((x==0)|(x==L/2),1,2)
    y = 4*np.sin(pi*x/L)**2
    r, wt = y[:,None]+y, counts[:,None]*counts
    ux, uy, _, bx, by, _ = stencil(k, mode)
    e = pair = 0.
    for i in range(L):
        a, b = 2*sin(pi*i/L), 2*sin(pi*(i-1)/L)
        p, q = np.sqrt(r+a*a), np.sqrt(r+b*b)
        F = p*q/(p+q)
        inv = np.divide(1.,p*q,out=np.zeros_like(p),where=p*q>0)
        f = uy-(bx*r+by*a*b)*inv
        g = by-(ux*r+uy*a*b)*inv
        e += (p*wt).sum()
        pair += (F*(np.abs(f)**2+np.abs(g)**2)*wt).sum()/8
    D = 2*(1-abs(by)**2)
    return (D+6*pair/e)/k**2, pair/L**3

def matrices(L, mode):
    """Full projected Cartesian matrix calculation without axial reduction."""
    k = 2*pi/L
    p = 2*pi*np.indices((L,L,L)).reshape(3,-1).T/L
    def frame(p):
        d = 2*np.sin(p/2)
        u = np.linalg.norm(d, axis=1)
        n = d/np.where(u>0,u,1.)[:,None]
        projector = np.eye(3)-n[:,:,None]*n[:,None,:]
        cross = np.cross(n[:,None,:],np.eye(3)).transpose(0,2,1)
        return u, projector, cross
    u, X, J = frame(p)
    v, Y, K = frame([k,0,0]-p)
    e, b = np.split(stencil(k, mode),2)
    mat = (X*e)@Y + (J.transpose(0,2,1)*b)@K
    return np.mean(u*v/(u+v)*(np.abs(mat)**2).sum(axis=(1,2)))/8

def directly(L,mode):
    """Dense singular frequencies of the real, weighted, periodic curl."""
    I = np.eye(L**3)
    x, y, z = [np.roll(I.reshape(L,L,L,-1),-1,axis=i).reshape(I.shape)-I for i in range(3)]
    O = I*0.
    C = np.block([[O,-z,y],[z,O,-x],[-y,x,O]])
    k = 2*pi/L
    n = np.repeat(np.arange(L),L*L)
    g = np.sqrt(2.)*(stencil(k,mode)[:,None]*np.exp(1j*k*(centers[:,None]+n))).real
    E, Bf = np.split(g.reshape(-1),2)
    def energy(P):
        W = np.sqrt(1+P*Bf[:,None])*C*np.sqrt(1+P*E)
        return np.linalg.svd(W,compute_uv=False)[:2*(L**3-1)].sum()/(2*L**3)
    base = energy(0.)
    def ratio(h):
        return (energy(h)+energy(-h)-2*base)/(2*h*h)
    return (4*ratio(.005)-ratio(.01))/3

modes = ('midpoint','tilt','signed')
for mode in modes:
    for L in (3,4,5,8,13,24):
        pair = fast(L,mode)[1]
        assert abs(matrices(L,mode)-pair) < 5.e-15
        if L < 6:
            # Linear weights in this small-amplitude test. No direct term.
            assert abs(directly(L,mode)+pair) < 1.e-8
print("18 full matrix and 9 independent real-space spectral checks passed.")
print(" L     (delta - 6 E/e_L)/k^2")
print("         midpoint       tilted      signed")
for L in (8,16,32,64,128,256):
    data = [fast(L,mode)[0] for mode in modes]
    print(f"{L:3d}   "+'    '.join(f"{x:.9f}" for x in data))
    assert data[0] >= 2*sin(pi/L)**2/(2*pi/L)**2
assert abs(data[0]-.5)<.0001
assert abs(data[1]-minimum(t)) < .0001
assert abs(data[2])<.0001
print("Limits tested at finite sizes. Signed interpolation violates monotonicity.")
