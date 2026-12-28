"""R332. Discrete local equilibration and a reversible history on a finite alphabet."""
from math import log1p
from web import np, grid, refine, scattered, webs, stiffness
from packing import angles
from ports import levels

def groups(n,t):
    neighbors = [set() for _ in range(n)]
    incident = [[] for _ in range(n)]
    for face in t:
        for j,i in enumerate(face):
            pair = (face[(j+1)%3],face[(j+2)%3])
            neighbors[i].update(pair)
            incident[i].append(pair)
    colors = {}
    for i in range(n):
        used = {colors[j] for j in neighbors[i] if j in colors}
        colors[i] = next(k for k in range(n) if k not in used)
    for col in range(max(colors.values())+1):
        sites = np.array([i for i in range(n) if colors[i]==col])
        assert all(colors[j]!=col for i in sites for j in neighbors[i])
        row = np.repeat(np.arange(len(sites)),[len(incident[i]) for i in sites])
        j,k = np.array([p for i in sites for p in incident[i]]).T
        yield sites,row,j,k


def tick(x,colors,h,M):
    y = x.copy()
    for sites,row,j,k in colors:
        b,c = np.exp(h*y[j]),np.exp(h*y[k])
        def deficit(z):
            a = np.exp(h*z[row])
            half = np.sqrt((b*c)/(a*(a+b+c)))
            return 2*np.pi-2*np.bincount(row,weights=np.arctan(half))
        start = y[sites].copy()
        sign = -np.sign(deficit(start)).astype(np.int64)
        lo = np.zeros_like(start)
        hi = np.where(sign>0,M-start,M+start)+1
        while np.max(hi-lo)>1:
            step = (lo+hi)//2
            ok = deficit(start+sign*step)*sign < -1e-12
            lo,hi = np.where(ok,step,lo),np.where(ok,hi,step)
        y[sites] += sign*lo
    return y


def simulate(p,t,precision,seed):
    n = len(p)
    h = log1p(2.**(-precision))
    M = int(12/h)
    rng = np.random.default_rng(seed)
    x = rng.integers(-int(1/h),int(1/h)+1,n)
    origin = x.copy()
    colors = list(groups(n,t))
    P,D = webs(p,t)
    def measure(z):
        K,c,_ = angles(t,h*z,P)
        G = stiffness(P,c)[0]
        Gd = stiffness(D,1/c)[0]
        assert np.max(abs(Gd*float(np.linalg.det(G))-G))<1e-9
        return max(abs(K)),np.linalg.det(G)
    before = measure(x)
    slots = []
    for j in range(10000):
        y = tick(x,colors,h,M)
        assert np.max(abs(y))<M
        # Fresh record is a modular difference. A symbolic inverse recovers old x.
        slots.append((y-x)%(2*M+1))
        if np.array_equal(x,y):
            break
        x = y
    else:
        raise AssertionError('deadline')
    err,d = measure(x)
    assert err<max(np.bincount(t.ravel()))*h+2e-11
    for v in slots[::-1]:
        x = (x-v+M)%(2*M+1)-M
    assert np.array_equal(x,origin)
    print('%4d  %2d  %2d  %4d  %.6f  %.8f  %.8f  %.8f'%(
        n,len(colors),precision,len(slots),before[0],err,before[1],d))
    return err,d


def small():
    # 3 by 3 triangulated torus. Move vertex 0 first. Every other vertex is at zero.
    p,t=grid(3)
    P,D=webs(p,t)
    for z in (1,0):
        u=np.zeros(len(p))
        u[0] = z*np.log(2)
        K,c,_ = angles(t,u,P)
        d = np.linalg.det(stiffness(P,c)[0])
        print('central reading',2**z,'angle deficit %.8f, squared-speed ratio %.9f'%(K[0],d))
        assert (z==0 and abs(d-1)<1e-12) or (z==1 and d<.97 and K[0]>0)
    # Exact sign follows from six equal incident angles, no numerical tie choice.
    assert levels((0,0),[(0,1),(1,0)],24)[-1]==[2**24]*2


if __name__=='__main__':
    print('size groups bits sweeps  initial K   final K   initial d   final d')
    for p,t in [refine(*grid(4)), scattered(64,117),scattered(100,130)]:
        for prec in (6,10,14):
            e,d = simulate(p,t,prec,52)
        assert abs(d-1)<.002
    small()
    print('Each saved path was inverted. Numerical comparisons use the tolerance in tick().')
