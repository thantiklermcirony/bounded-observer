"""R475. Independent physical detector check on finite rings. NumPy only.

The 20-component simulator propagates every allowed memory configuration.
The other calculation uses two signed scalar fields, each on a double ring.
Compare amplitudes and subnormalized detector density matrices at each tick.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
import numpy as np


E = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
G1, G2, G3, G4 = [np.kron(p, q) for p, q in
                  ((Y, X), (Y, Y), (Z, E), (Y, Z))]
CHI = G1@G2@G3@G4
V = np.array([2., 1., 1., 1., 1.])/np.sqrt(8)
COIN = (np.eye(5)-1j*(2*np.outer(V,V)-np.eye(5)))/2
MU = np.arccos(2/3)
K = 1.606133266289084
TOL = 2.e-11


def check(a, b):
    err = np.max(np.abs(a-b))
    assert err < TOL, err


class Physical:
    """Explicit permutation on all basis states. The inactive sites stay zero."""

    def __init__(self, n, active, full):
        self.n = n
        self.active = active
        self.alphabet = (1, -1, 0) if full else (1, -1)
        self.words = tuple(product(self.alphabet, repeat=len(active)))
        self.index = {s:i for i, s in enumerate(self.words)}
        self.count = len(self.words)
        self.dimension = n*self.count
        target = np.empty(self.dimension, dtype=int)
        angles = np.zeros(self.dimension)
        for z in range(n):
            for b, s in enumerate(self.words):
                key = z*self.count+b
                after = list(s)
                if z in active:
                    j = active.index(z)
                    angles[key] = MU*s[j]
                    after[j] = -s[j]
                target[key] = (z+1)%n*self.count+self.index[tuple(after)]
        self.back = target
        self.forward = np.argsort(target)
        assert np.array_equal(target[self.forward], np.arange(self.dimension))
        self.cos, self.sin = np.cos(angles), np.sin(angles)

    def reflect(self, w):
        out = np.empty_like(w)
        out[0] = CHI@w[0]
        out[1:3] = -CHI@w[1:3]
        f = (np.eye(4)+G3)@w[3][:, self.forward]/2
        b = (np.eye(4)-G3)@w[3][:, self.back]/2
        out[3] = -CHI@(f+b)
        out[4] = -CHI@(self.cos*w[4]+1j*self.sin*(G4@w[4]))
        return out

    def step(self, w):
        return (COIN@(w+1j*self.reflect(w)).reshape(5, -1)).reshape(w.shape)

    def launch(self, f, g, source, weights, pair=False):
        # Start with a product at physical sites. No double-ring indexing.
        def lift(v):
            spin = np.zeros((4, self.n, self.count), complex)
            for detector, c in zip((1,-1), weights):
                if pair:
                    label = (detector,-detector,source)+(1,)*(len(self.active)-3)
                else:
                    label = (detector,source)+(-1,)*(len(self.active)-2)
                spin[::2, :, self.index[label]] = c*v
            return V[:, None, None]*spin.reshape(4, -1)
        w = lift(f)+self.reflect(lift(g))
        unit = np.linalg.norm(w)
        u = w.reshape(5, 4, self.n, self.count)
        assert not np.any(u[:, :, self.active[0]:])
        check(self.reflect(self.reflect(w)), w)
        return w/unit, unit

    def density(self, w):
        # State order is position, detector sign, remaining memory. Keep
        # the complex +,- entry, not just probabilities of the two marks.
        h = len(self.alphabet)
        a = w.reshape(20, self.n, h, -1)
        if h == 3:
            check(a[:, :, 2], 0.)
        return np.einsum("tzik,tzjk->zij", a[:, :, :2], a[:, :, :2].conj())

    def restored(self, w, source):
        # Restrict every memory except the detector to its original value.
        labels = [(d,source)+(-1,)*(len(self.active)-2) for d in (1,-1)]
        a = w.reshape(20,self.n,-1)[:, :, [self.index[s] for s in labels]]
        return np.einsum("tzi,tzj->zij", a, a.conj())


class Lifted:
    """Sector s=+1 with two coefficients per spinor on each lifted site."""

    def __init__(self, n, active, detector, source, g, j, unit, pair=False):
        self.word = ((detector,-detector,source)+(1,)*(len(active)-3)
                     if pair else (detector,source)+(-1,)*(len(active)-2))
        m = np.zeros(n)
        m[list(active)] = self.word
        sign = np.r_[m, -m]
        self.c = 1-abs(sign)/3
        self.s = np.sqrt(5)*sign/3
        self.g = np.hstack((g, np.zeros_like(g)))/unit
        self.j = np.hstack((j, np.zeros_like(j)))/unit
        self.f = self.h = None

    def prepare(self):
        self.f = 1j*self.g-(1+1j)*self.j
        u, v = self.g
        b = 2-self.c
        self.h = np.array([self.s*u+b*v-np.roll(v,-1),
                           b*u-self.s*v-np.roll(u,1)])/8

    def step(self):
        # H acts on the newer coefficient, independently of the full walk.
        u, v = self.j
        b = 2-self.c
        hj = np.array([self.s*u+b*v-np.roll(v,-1),
                       b*u-self.s*v-np.roll(u,1)])/8
        self.g, self.j = self.j, self.j+hj-self.g

    def fourth(self):
        u, v = self.g
        return np.array([self.s*u-self.c*v, -self.c*u-self.s*v])

    def amplitudes(self):
        u, v = self.g
        x = np.array([v, u])
        z = -np.array([np.roll(v,-1), np.roll(u,1)])
        return V[:,None,None]*(self.f+np.array([x,-x,-x,z,self.fourth()]))


def inner(a, b):
    # At a given lifted position, <b|a> over the two spin components.
    return np.sum(a*b.conj(), axis=0)


def overlap(a, b):
    # Cross density for two fields. The fourth route need not agree at
    # the detector itself. Using 7/8 everywhere loses this distinction.
    neigh = (np.roll(a.g[0]*b.g[0].conj(),1)
             + np.roll(a.g[1]*b.g[1].conj(),-1))
    return (inner(a.f,b.f)+inner(a.h,b.f)+inner(a.f,b.h)
            + (6*inner(a.g,b.g)+inner(a.fourth(),b.fourth())+neigh)/8)


def collapsed_left(branches, weights, analyzer, region):
    # Combine coefficients BEFORE evaluating a norm on the common
    # sheet-zero left lead. This is valid only where both clocks agree.
    coeff = weights*analyzer.conj()
    f = sum(c*b.f for c,b in zip(coeff,branches))
    g = sum(c*b.g for c,b in zip(coeff,branches))
    u,v = g
    h = np.array([v-np.roll(v,-1),u-np.roll(u,1)])/8
    neigh = np.roll(abs(u)**2,1)+np.roll(abs(v)**2,-1)
    return (inner(f,f)+.875*inner(g,g)+neigh/8+2*inner(h,f).real)[region].sum()


def pulse(n,k):
    z = np.arange(n)-4
    env = np.where(abs(z)<3, np.cos(np.pi*z/6)**2, 0.)
    g = np.array([1., 1j*np.exp(-.5j*k)])[:,None]*np.exp(1j*k*z)*env/np.sqrt(2)
    h = 2*np.sin(.5*k)/8
    j = np.exp(1j*np.arccos((1+h)/2))*g
    f = 1j*g-(1+1j)*j
    return f,g,j


def orbit_labels(physical, branches):
    # Direct combinatorial identification of the lifted states, independent
    # of the permutation built in Physical. At z=d the detector has not yet
    # flipped on sheet zero. Crossing d -> d+1 flips it.
    n, active = physical.n, physical.active
    labels = []
    for b in branches:
        label = []
        for x in range(2*n):
            p = x % n
            word = tuple(t*(-1 if ((p>j0) != (x>=n)) else 1)
                         for j0,t in zip(active,b.word))
            label.append(p*physical.count+physical.index[word])
        labels.append(np.array(label))
    assert len(set(np.concatenate(labels))) == 4*n
    return labels


def compare(n, d, repeats, source, phase, full, steps):
    active = (d,d+3)+tuple(d+5+2*q for q in range(repeats))
    end = d+5+2*repeats
    assert end < n
    physical = Physical(n, active, full)
    weights = np.array([1,np.exp(1j*phase)])/np.sqrt(2)
    pos = np.arange(n)
    f,g,j = pulse(n,K)
    w, unit = physical.launch(f, g, source, weights)
    branches = [Lifted(n, active, det, source, g, j, unit) for det in (1,-1)]
    labels = orbit_labels(physical,branches)
    lift = np.arange(2*n)
    flipped = (lift%n>d) != (lift>=n)
    quiet = (pos<d) | (pos>=end)
    left_arc = ((lift<n)&(lift<d)) | ((lift>=n)&(lift>=n+end))
    guarded = ((lift<d-1) | (lift>=n+end+1))
    physical_guard = (pos<d-1) | (pos>=end+1)
    # A guard of one and one spare site at each end, as in finite.py.
    region = slice(2,d-2)
    axis = (29468+8085j)/30557
    check(abs(axis),1.)
    largest_second = largest_change = largest_false = largest_mix = 0.
    for t in range(steps+1):
        for b in branches:
            b.prepare()
        # Check every physical amplitude, including zero on the complement.
        model = np.zeros_like(w)
        for b, lab, c in zip(branches,labels,weights):
            model[:,::2,lab] = c*b.amplitudes()
        check(model,w)
        rho = physical.density(w)
        check(np.trace(rho.sum(axis=0)),1.)
        # Off-diagonal interference is proportional to <psi_-|psi_+>.
        pair = np.empty((2*n,2,2),complex)
        for i in range(2):
            for k in range(2):
                pair[:,i,k] = (weights[i]*weights[k].conjugate()
                               *overlap(branches[i],branches[k]))
        # On the restored quiet arc both alternatives have the same source
        # and tail. No branch exchange or conjugation is required there.
        old = physical.restored(w,source)
        check(old[quiet].sum(axis=0),pair[left_arc].sum(axis=0))
        check(old[physical_guard].sum(axis=0),pair[guarded].sum(axis=0))
        lead = old[region].sum(axis=0)
        check(lead,pair[region].sum(axis=0))
        for sign in (1,-1):
            analyzer = np.array([1, sign*axis])/np.sqrt(2)
            prob = np.vdot(analyzer,lead@analyzer)
            check(prob, collapsed_left(branches,weights,analyzer,region))
            largest_mix = max(largest_mix,abs(prob-np.trace(lead)/2))
        # At a fixed physical site the two sheets have orthogonal tail
        # records. On the flipped sheet the detector labels exchange.
        actual = pair.copy()
        actual[flipped] = pair[flipped,::-1,::-1]
        check(rho,actual[:n]+actual[n:])
        check(rho[:d].sum(axis=0),actual[:d].sum(axis=0)+actual[n:n+d].sum(axis=0))
        off = rho[:,0,1].sum()
        largest_second = max(largest_second, np.trace(pair[n:].sum(axis=0)).real)
        largest_change = max(largest_change, abs(off-weights[0]*weights[1].conjugate()))
        largest_false = max(largest_false,abs(off-pair[:,0,1].sum()))
        if t<steps:
            w = physical.step(w)
            for b in branches:
                b.step()
    # Explicit negative controls. These runs visit the second sheet, change
    # the coherence, and expose the error of ignoring the label exchange.
    assert min(largest_second,largest_change,largest_false,largest_mix)>1.e-5
    print("%2d %4d %5d  %+d  %.3f   %3d  %.7f  %.7f  %.7f  %.7f" %
          (n,physical.count,physical.dimension*20,source,phase,steps+1,
           largest_second,largest_change,largest_false,largest_mix))


def exchange(n, d, depth, source, steps):
    """Singlet, zero, unknown sign, zero, consecutive positive mirror cells.

    Compare both parity probabilities at every physical site. The guarded
    return additionally requires that source and mirror signs be restored.
    """
    active = (d,d+1,d+3)+tuple(range(d+5,d+5+depth))
    assert active[-1]+1<n
    physical = Physical(n,active,False)
    weights = np.array([1,-1])/np.sqrt(2)
    f,g,j = pulse(n,.55)
    w,unit = physical.launch(f,g,source,weights,pair=True)
    branches = [Lifted(n,active,det,source,g,j,unit,pair=True) for det in (1,-1)]
    labels = orbit_labels(physical,branches)
    # The remaining source and mirror tuple distinguishes the two sheets.
    rest = tuple(product((1,-1), repeat=depth+1))
    old = rest.index((source,)+(1,)*depth)
    region = slice(2,d-2)
    z = np.arange(2*n)
    # Relative to the prepared pair on each branch, individual signs flip
    # with the outgoing crossing of the corresponding bond on sheet zero.
    flip1 = (z%n>d) != (z>=n)
    flip2 = (z%n>d+1) != (z>=n)
    split = flip1 != flip2
    assert np.array_equal(np.flatnonzero(split),[d+1,n+d+1])
    max_split = max_second = max_error = max_good = 0.
    for t in range(steps+1):
        model = np.zeros_like(w)
        for b,lab,c in zip(branches,labels,weights):
            b.prepare()
            model[:,::2,lab] = c*b.amplitudes()
        check(model,w)
        # Direct physical swap projection. The input singlet has parity -1.
        raw = w.reshape(20,n,2,2,-1)
        swapped = raw.swapaxes(2,3)
        exact = {}
        lead = {}
        for parity in (-1,1):
            ok = (raw+parity*swapped)/2
            exact[parity] = (abs(ok)**2).sum(axis=(0,2,3,4))
            lead[parity] = (abs(ok[:,region,:,:,old])**2).sum()
        check(sum(p.sum() for p in exact.values()),1.)
        # The orthogonal +- and -+ histories swap when the first two
        # signs are both untouched or both flipped. At the intervening
        # site they are ++ and --. Both of those have positive parity.
        a,b = branches
        mass = .5*(overlap(a,a)+overlap(b,b)).real
        cross = overlap(a,b).real
        naive_minus = (mass+cross)/2
        minus = np.where(split,0.,naive_minus)
        for parity,expected in ((-1,minus),(1,mass-minus)):
            check(exact[parity],expected[:n]+expected[n:])
            check(lead[parity],expected[region].sum())
            analyzer = np.array([1,parity])/np.sqrt(2)
            check(lead[parity],collapsed_left(branches,weights,analyzer,region))
        good = -source
        check(exact[-1][d+1],0.)
        check(lead[good]+lead[-good],mass[region].sum())
        assert lead[good] <= exact[good].sum()+TOL
        max_good = max(max_good,lead[good])
        max_split = max(max_split,mass[split].sum())
        max_second = max(max_second,mass[n:].sum())
        max_error = max(max_error,abs(naive_minus.sum()-exact[-1].sum()))
        if t<steps:
            w = physical.step(w)
            for b in branches:
                b.step()
    assert min(max_split,max_second,max_error,max_good)>1.e-6
    print("%2d %4d %5d  %+d  %+d   %3d    %.7f  %.7f  %.7f" %
          (n,physical.count,physical.dimension*20,source,-source,steps+1,
           max_second,max_split,max_error))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check(CHI,np.kron(X,E))
    print("N  mem  size   sign phase  ticks  max_sheet1 max_change swap_error mix_error")
    for src in (1,-1):
        compare(18,8,1,src,0.,True,180)
        compare(23,9,3,src,.61,False,212)
    print("All 20 components, every physical site, restored arc and guarded arc passed")
    print("Unnormalized complex detector matrices include every arrival and both seams")
    print("Both coherent analyzer outputs on the guarded first-sheet left lead passed")
    print("Singlet pair, k=0.55, adjacent detectors, shortened all-positive mirrors")
    print("N  mem  size   sign good ticks   max_sheet1 max_split naive_error")
    for src in (1,-1):
        exchange(18,8,1,src,180)
        exchange(23,9,3,src,212)
    print("Full amplitudes, both swap parities by site and guarded lead projections passed")
    print("Exactly one sign flipped at the intervening site gives only symmetric outcomes")
