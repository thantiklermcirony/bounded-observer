"""R400. Product supplies, disjoint local gates and an exact moving profile."""
from math import ceil, log2, sqrt
import numpy as np
from scipy.integrate import solve_ivp


def deficit(q):
    return sum(t*log2(t) for t in (1+q, 1-q) if t > 0)/2


def circuit(d, layers, q, whole):
    # Site labels run from 0 through d-1. Track every classical probability.
    gates = [[] for _ in range(layers)]
    if whole:
        assert layers >= 2
        k = max(1, ceil((d-2)/(2*(layers-1))))
    else:
        k = ceil(d/(2*layers))
    lo, hi = 0, d
    if whole and k > 1:
        lo, hi = int(d-2 >= 2*k), d-1
        if lo:
            gates[-1].append(("grow",0,1))
        gates[-1].append(("grow",d-1,d-2))
    lengths = np.full(k, (hi-lo)//k)
    lengths[:(hi-lo)%k] += 1
    words = np.arange(2**d)
    p = np.full(2**d, 2.**(-d))
    a = q**(1/k)
    for idx, length in enumerate(lengths):
        length = int(length)
        if whole and idx:
            gates[-1].append(("mask",lo-1,lo))
        left = right = lo + (length-1)//2
        p *= 1 + a*(1-2*((words >> left) & 1))
        t = 0
        if length > 1:
            gates[0].append(("grow",right+1,right))
            right += 1
            t += 1
        while left > lo or right < lo+length-1:
            if left > lo:
                gates[t].append(("grow",left-1,left))
                left -= 1
            if right < lo+length-1:
                gates[t].append(("grow",right+1,right))
                right += 1
            t += 1
        lo += length
    pos = p[p>0]
    cost = k*deficit(a)
    assert abs(d + pos@np.log2(pos) - cost) < 1e-10
    for layer in gates:
        occupied = set()
        for op,i,j in layer:
            assert abs(i-j)==1 and 0<=i<d and 0<=j<d
            assert i not in occupied and j not in occupied
            occupied.update([i,j])
            if op == "grow":
                p = p[words ^ (((words >> i) & 1) << j)]
            else:
                p = (p + p[words ^ (1<<i) ^ (1<<j)])/2
    parity = np.array([1-2*(x.bit_count()%2) for x in range(2**d)])
    assert abs(p@parity-q) < 1e-11
    if whole:
        assert np.max(abs(p*2**d - 1 - q*parity)) < 1e-11
    return k, cost


def area(z):
    # Integral from the left up to z on the first half of the profile.
    u = np.maximum(z-1,0.)
    return np.clip(z,0.,1.)**5/5 + u + 2*u**2 - 2*u**3/3


def pulse(n,w):
    assert w >= 8 and n > 4*w
    speed = 2*sqrt(1-24/w**2)  # b=1
    # The two halves are mirror images. Integrate from the nearer end
    # to avoid subtraction of almost equal values at a moving boundary.
    grid = np.arange(n+1,dtype=float)
    size = 2*area(2.)
    def control(t):
        z = (grid-speed*t)/w
        r = 4-z
        L = np.diff(area(z))
        R = -np.diff(area(r))
        weights = np.where(z[1:]<=2,L,np.where(z[:-1]>=2,R,
                           size-area(z[:-1])-area(r[1:])))
        u = np.sqrt(np.maximum(weights,0)/size)
        x = np.maximum(0.,np.minimum(z,r))[1:-1]
        phi = np.where(x<=1,x**4,3-2*(x-2)**2)
        denom = 2*size*w*u[:-1]*u[1:]
        g = np.divide(speed*phi,denom,out=np.zeros(n-1),where=denom>0)
        assert np.max(abs(g)) < 1+1e-10
        return u,g

    def rhs(t,a):
        _,g = control(t)
        da = np.zeros_like(a)
        da[1:] += g*a[:-1]
        da[:-1] -= g*a[1:]
        return da

    end = (n-4*w)/speed
    first = control(0)[0]
    target = control(end)[0]
    assert np.linalg.norm(first[4*w:]) < 1e-10
    assert np.linalg.norm(target[:-4*w]) < 1e-10
    assert np.linalg.norm(target[-4*w:]-first[:4*w]) < 1e-10
    ts = np.linspace(0,end,41)
    result = solve_ivp(rhs,[0,end],first,t_eval=ts,method="DOP853",
                       rtol=2e-10,atol=5e-12,max_step=.3)
    assert result.success
    for t,actual in zip(ts,result.y.T):
        expected,_ = control(t)
        assert np.linalg.norm(actual-expected)<2e-7
    return len(ts)



def three_columns():
    # Reduced-coordinate test with independently integrated bond controls.
    # Each initial column has 4*w cells and the gap is two cells.
    n,w = 119,8
    width = 12*w+4
    offsets = np.arange(3)*(4*w+2)
    speed = 2*sqrt(1-24/w**2)
    size = 2*area(2.)
    grid = np.arange(n+1,dtype=float)[:,None]

    def control(t):
        z = (grid-offsets-speed*t)/w
        r = 4-z
        weights = np.where(z[1:]<=2,np.diff(area(z),axis=0),
                   np.where(z[:-1]>=2,-np.diff(area(r),axis=0),
                            size-area(z[:-1])-area(r[1:])))
        u = np.sqrt(np.maximum(weights,0)/size)
        x = np.maximum(0.,np.minimum(z,r))[1:-1]
        phi = np.where(x<=1,x**4,3-2*(x-2)**2)
        den = 2*size*w*u[:-1]*u[1:]
        g = np.divide(speed*phi,den,out=np.zeros_like(den),where=den>0)
        assert np.max(np.sum(u>1e-12,axis=1))<=1
        assert np.max(np.sum(g>1e-12,axis=1))<=1
        assert np.max(g.sum(axis=1)) < 1+1e-10
        return u,g.sum(axis=1,keepdims=True)

    def rhs(t,a):
        _,g = control(t)
        a = a.reshape(n,3)
        da = np.zeros_like(a)
        da[1:] += g*a[:-1]
        da[:-1] -= g*a[1:]
        return da.ravel()

    end = (n-width)/speed
    ts = np.linspace(0,end,31)
    res = solve_ivp(rhs,[0,end],control(0)[0].ravel(),t_eval=ts,method="DOP853",
                    rtol=2e-10,atol=5e-12,max_step=.3)
    assert res.success
    for t,a in zip(ts,res.y.T):
        u = a.reshape(n,3)
        assert np.linalg.norm(u-control(t)[0]) < 2e-7
        assert np.linalg.norm(u.T@u - np.eye(3)) < 2e-7

if __name__ == "__main__":
    checks = 0
    for d in range(2,13):
        for L in range(1,6):
            for q in (0.,.3,.85,1.):
                k,cost = circuit(d,L,q,False)
                checks += 1
                if L>1:
                    K,total = circuit(d,L,q,True)
                    assert total+1e-10>=max(cost,K*deficit(q))
                    if q==1.:
                        assert abs(total-K)<1e-10
                    checks += 1
    print(f"{checks} disjoint circuit tests on 2..12 sites, including complete output laws.")
    print("10 sites, depth 2, parity +1: expectation needs 3 input bits, whole law needs 4.")
    samples = sum(pulse(n,w) for n,w in [(48,8),(79,9),(105,12)])
    print(f"Three exact-pulse models: {samples} integrated profiles within 2e-7 in norm.")
    three_columns()
    print("Three simultaneous columns: 31 checks of shape and orthogonality within 2e-7.")
    print("All sampled bond widths below 1 with tolerance 1e-10.")
