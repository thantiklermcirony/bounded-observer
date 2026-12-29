"""Finite tracial quantum votes. Run with Python 3.10+ and NumPy, assertions on."""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

from itertools import product
from math import prod
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm, svd

SEED = 378105
TOL = 2.e-9
CUT = 1.e-7   # spectral clustering only, not an assertion tolerance
rng = np.random.default_rng(SEED)
Z2 = np.array([[0., 1.], [-1., 0.]])
PAULI = (np.array([[0, 1], [1, 0]]), -1j*Z2, np.diag([1., -1.]))


def check(a, b):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < TOL


def vec(a):
    return a.reshape(-1)


def dag(a):
    return a.conj().T


def real(z):
    check(z.imag, 0.)
    return float(z.real)


def randmat(d):
    return (rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/np.sqrt(2*d)


def unitary(d):
    q, r = np.linalg.qr(randmat(d))
    phase = np.diag(r)
    return q*(phase/np.abs(phase))


def single(b):
    # Row-major vectorization of Y -> b Y b^dagger.
    return np.kron(b, b.conj())


def reverse(v):
    d = len(v)
    trans = np.eye(d*d).reshape(d,d,d*d).swapaxes(0,1).reshape(d*d,d*d)
    return single(v)@trans


def choi(c, d):
    return c.reshape(d,d,d,d).transpose(2,0,3,1).reshape(d*d,d*d)


def channel(c, d):
    eye = vec(np.eye(d))
    check(c@eye, eye)
    check(dag(c)@eye, eye)
    z = choi(c, d)
    check(z, dag(z))
    assert eigvalsh(z)[0] > -TOL
    check(np.vdot(eye, z@eye), np.trace(c))


def paired(k, j, d):
    l = j@dag(k)@j
    for p in (k, l):
        z = choi(p, d)
        check(z, dag(z))
        assert eigvalsh(z)[0] > -TOL
    channel(k+l, d)
    check(dag(k@j), l@j)
    return l


def odd_vote(f, j):
    # General traceless involution. If Jf=-f this is a same-sector vote.
    d = len(f)
    e = vec(np.eye(d))
    return np.outer(e+vec(f), (e-j@vec(f)).conj())/(2*d)


def alternative_votes(v):
    # Mix complementary singular directions with arbitrary complex bases.
    d = len(v)
    weights = rng.dirichlet(np.ones(3))
    out = 0
    for p in weights:
        u = unitary(d)
        x = rng.random(d//2)
        x[0] = rng.choice((0., 1.))
        amp = np.sqrt(np.r_[x,1-x])
        w = v@u.conj()
        w = np.roll(w, d//2, axis=1)
        out += p*single((u*amp)@dag(w))
    return out


def p_m(k, c, d, m):
    e = vec(np.eye(d))
    state = k@e
    for _ in range(1,m):
        state = k@(c@state)
    return real(np.vdot(e,state)/d)


def check_copositive(k, l, j, d):
    a = k@j
    check(a+dag(a), (k+l)@j)
    for _ in range(8):
        x = randmat(d)
        u, s, vh = svd(x)
        left = (u*s)@dag(u)
        right = (dag(vh)*s)@vh
        ax = (a@vec(x)).reshape(d,d)
        ar = (a@vec(right)).reshape(d,d)
        al = (a@vec(left)).reshape(d,d)
        z = np.block([[ar,ax],[dag(ax),al]])
        check(z,dag(z))
        assert eigvalsh(z)[0]>-TOL
        v = abs(np.vdot(x, ax))
        b = real(np.vdot(vec(right),(a+dag(a))@vec(left)))/2
        assert v<=b+TOL and b<=norm(x)**2/2+TOL
    # Sampling angles supplies a numerical check only.
    for theta in np.arange(8)*np.pi/4:
        z = np.exp(1j*theta)*a
        assert eigvalsh((z+dag(z))/2)[-1]<=.5+TOL


def pairings(items):
    if not items:
        yield []
        return
    for k in range(1,len(items)):
        for tail in pairings(items[1:k]+items[k+1:]):
            yield [(items[0],items[k])]+tail


def cells(n):
    # A single given site is a singleton with probability 3/(2n+1).
    if n==1:
        yield [(0,)],1.
        return
    alpha = (1 if n%2 else 3)/(2*n+1)
    yield [(i,) for i in range(n)],alpha
    options = []
    for fixed in (range(n) if n%2 else [None]):
        for pairs in pairings([i for i in range(n) if i!=fixed]):
            options.append(pairs+([] if fixed is None else [(fixed,)]))
    for partition in options:
        yield partition,(1-alpha)/len(options)


def signed(options):
    return [s*a for s in (-1,1) for a in options]


def generators(n, cell):
    i = cell[0]
    e = np.eye(n)
    if len(cell)==1:
        return signed([np.kron(np.outer(e[i],e[i]), p) for p in PAULI])
    u = np.outer(e[i],e[cell[1]])
    return signed([np.kron(u+u.T,p) for p in PAULI]+
                  [1j*np.kron(u-u.T,np.eye(2))])


def odd_frame(d, sign, j, w):
    # Each matrix has normalized Hilbert-Schmidt norm one.
    mats, weights = [], []
    if sign==1:
        match = list(pairings(list(range(d))))
        for pairs in match:
            for orientations in product((-1,1),repeat=d//2):
                x = np.zeros((d,d),complex)
                for (a,b),s in zip(pairs,orientations):
                    x[a,b],x[b,a] = 1j*s,-1j*s
                mats.append(x)
                weights.append(1/(len(match)*2**(d//2)))
    else:
        for partition,weight in cells(d//2):
            options = [generators(d//2,c) for c in partition]
            for choice in product(*options):
                mats.append(sum(choice))
                weights.append(weight/prod(map(len,options)))
    mats = w@np.array(mats)@dag(w)
    weights = np.array(weights)
    check(weights.sum(),1.)
    check(mats,mats.conj().transpose(0,2,1))
    check(mats@mats,np.eye(d))
    check(mats.trace(axis1=1,axis2=2),0.)
    vectors = mats.reshape(len(mats),-1)
    check(j@vectors.T,-vectors.T)
    gram = vectors.T@(weights[:,None]*vectors.conj())/d
    check(gram,(np.eye(d*d)-j)/(d*(d-sign)))
    return vectors,weights


def involution(w):
    """Odd under X -> w X^T w^dagger, including when this map isn't involutive."""
    d = len(w)
    r = w@w.conj()       # antiunitary squared
    y = (r-dag(r))/(2j)
    a,b = eigh(y)
    nonreal = np.abs(a)>CUT
    f = (b*np.where(nonreal,np.sign(a),0))@dag(b)
    v = b[:,~nonreal]
    nd = int(nonreal.sum())
    assert nd%2==0
    if len(v.T):
        eig, q = eigh(dag(v)@((r+dag(r))/2)@v)
        check(np.abs(eig),1.)
        v = v@q
        vp, vm = v[:,eig>0], v[:,eig<0]
    else:
        vp = vm = v
    npair,nk = vp.shape[1],vm.shape[1]
    assert npair%2==nk%2==0 and npair+nk+nd==d

    def theta(x):
        return w@x.conj()

    def complete(cols, target, symplectic):
        selected = []
        for u in cols.T:
            if len(selected)==target:
                break
            z = u.copy()
            for _ in range(2):
                for col in selected:
                    z -= np.vdot(col,z)*col
            if norm(z)<CUT:
                continue
            z /= norm(z)
            if symplectic:
                selected.extend((z,theta(z)))
            else:
                fixed = z+theta(z)
                if norm(fixed)<.5:
                    fixed = 1j*(z-theta(z))
                fixed /= norm(fixed)
                check(theta(fixed),fixed)
                selected.append(fixed)
        assert len(selected)==target
        basis = np.column_stack(selected)
        check(dag(basis)@basis,np.eye(target))
        return basis

    if npair:
        plus = complete(vp,npair,False)
        f += plus@np.kron(np.eye(npair//2),1j*Z2)@dag(plus)
    if nk:
        minus = complete(vm,nk,True)
        f += minus@np.diag([1.,-1.]*(nk//2))@dag(minus)
    check(f,dag(f))
    check(f@f,np.eye(d))
    check(np.trace(f),0.)
    check(w@f.T@dag(w),-f)
    return f,(npair,nk,nd)


def antiunitary_tests(v,j):
    d = len(v)
    profiles = set()
    count = 0
    # Cover every even multiplicity triple. Use repeated angles and mixed bases.
    for a in range(0,d+1,2):
        for b in range(0,d-a+1,2):
            c = d-a-b
            t = .37
            rot = np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
            ort = np.eye(d)
            ort[a:a+b,a:a+b] = np.kron(np.eye(b//2),Z2)
            ort[a+b:,a+b:] = np.kron(np.eye(c//2),rot)
            h = unitary(d)
            w = h@ort@h.T
            f,profile = involution(w)
            assert profile==(a,b,c)
            profiles.add(profile)
            u = (dag(v)@w).conj()
            check(u@dag(u),np.eye(d))
            gap = single(u)
            check(j@gap@vec(f),-vec(f))
            k = odd_vote(f,j)
            paired(k,j,d)
            for m in (2,5,11):
                check(p_m(k,gap,d,m),.5)
            count += 1
    for _ in range(8):
        u = unitary(d)
        gap = single(u)
        f,profile = involution(v@u.conj())
        assert profile in profiles
        check(j@gap@vec(f),-vec(f))
        k = odd_vote(f,j)
        paired(k,j,d)
        for m in (2,5,11):
            check(p_m(k,gap,d,m),.5)
        count += 1
    return count


def from_kraus(v,j,d,sign):
    ops = [randmat(d) for _ in range(3)]
    total = sum(dag(op)@op for op in ops)
    vals, basis = eigh(total)
    # Trace-preserving CP maps, including ones which are not unital.
    right = (basis/np.sqrt(vals))@dag(basis)
    ops = [op@right for op in ops]
    c = sum(single(op) for op in ops)
    check(dag(c)@vec(np.eye(d)),vec(np.eye(d)))
    f = sum(abs(np.trace(op))**2 for op in ops)/d**2
    check(np.trace(c)/d**2,f)
    trace = real(np.trace(j@c))
    skew = 0.
    for op in ops:
        b = v@op.conj()
        skew += norm((b-b.T)/2)**2
    check(trace,d-2*skew)
    assert trace<=d-(2*d*f if sign==-1 else 0)+TOL


def check_gap(c,delta,j,d):
    channel(c,d)
    h = j@c
    check(h,dag(h))
    e = eigvalsh(h)
    assert e[0]>=-delta-TOL and e[-1]<=1+TOL


def gap_witness(c,j,d,sign,vecs,weights):
    """Check mean odd correlation and a single vote pair at least as strong."""
    corrs = (vecs.conj()*(c@vecs.T).T).sum(axis=1)/d
    check(corrs.imag,0.)
    check(weights@corrs,np.trace((np.eye(d*d)-j)@c)/(d*(d-sign)))
    f = real(np.trace(c))/d**2
    low = (d*f-1)/(d-1) if sign==1 else ((d+2)*f-1)/(d+1)
    assert real(weights@corrs)>=low-TOL
    best = np.argmax(corrs.real)
    alpha = corrs[best].real
    k = odd_vote(vecs[best].reshape(d,d),j)
    paired(k,j,d)
    fair = np.eye(d*d)/2
    for m in (2,5,11):
        p = p_m(k,c,d,m)
        check(p,.5*((1+alpha)/2)**(m-1))
        check(p_m(fair,c,d,m),2.**(-m))
        assert max(p,2.**(-m))>=.5*((1+max(0.,low))/2)**(m-1)-TOL


def compressed_bound(d,delta):
    # S and T obey S^dagger S+T^dagger T=I. Check the contraction lemma
    # independently of any construction of the factors for a vote.
    q = unitary(2*d)[:,:d]
    s,t = q[:d],q[d:]
    check(dag(s)@s+dag(t)@t,np.eye(d))
    u = unitary(d)
    h = (u*np.linspace(-delta,1,d))@dag(u)
    assert norm(t@h@dag(s),2)<=(1+delta)/2+TOL
    # Attain the norm bound in a two-dimensional off-diagonal corner.
    s,t = np.diag([0.,1.]),np.diag([1.,0.])
    h = np.array([[1-delta,1+delta],[1+delta,1-delta]])/2
    check(norm(t@h@dag(s),2),(1+delta)/2)


def suite(d,sign,rotated):
    i = np.eye(d)
    e = vec(i)
    ident = np.eye(d*d)
    w = np.eye(d)
    if rotated:
        w = np.linalg.qr(rng.normal(size=(d,d)))[0]
        if sign==1:
            w = w@np.diag([1.,1j]*(d//2))
    form = i if sign==1 else np.kron(np.eye(d//2),Z2)
    v = w@form@w.T
    check(v.imag,0.)
    v = v.real
    check(v.T,sign*v)
    check(v@v.T,i)
    j = reverse(v)
    check(j,dag(j))
    check(j@j,ident)
    vecs,weights = odd_frame(d,sign,j,w)
    units = antiunitary_tests(v,j)
    votes = []
    for _ in range(3):
        from_kraus(v,j,d,sign)
        k = alternative_votes(v)
        l = paired(k,j,d)
        check_copositive(k,l,j,d)
        votes.append(k)
    x = vecs[0]
    cmax = (np.outer(e,e)+ident+j)/(d+2)
    cmin = (np.outer(e,e)-np.outer(x,x.conj()))/d
    check(j@cmin,(np.outer(e,e)+np.outer(x,x.conj()))/d)
    f0 = 1/(d if sign==1 else d+2)
    check(np.trace(cmax)/d**2,f0)
    check(np.trace(cmin),0.)
    for t in (0.,.17,.5,.96,1.):
        compressed_bound(d*d,t)
        for c,delta,f in ((t*ident+(1-t)*cmax,t,t+(1-t)*f0),
                          (t*cmax+(1-t)*cmin,0.,t*f0)):
            check_gap(c,delta,j,d)
            check(np.trace(c)/d**2,f)
            gap_witness(c,j,d,sign,vecs,weights)
            kstar = odd_vote(x.reshape(d,d),j) if f>=f0 else ident/2
            for m in (2,5,11):
                target = .5*((1+delta)/2)**(m-1)
                check(p_m(kstar,c,d,m),target)
                for k in votes:
                    assert p_m(k,c,d,m)<=target+TOL
    for _ in range(4):
        v1 = single(unitary(d))
        v2 = single(unitary(d))
        # Generic CP gap and its symmetrized version.
        left = .4*v1+.6*v2
        channel(left,d)
        gap_witness(left,j,d,sign,vecs,weights)
        c = (left+j@dag(left)@j)/2
        delta = max(0.,-eigvalsh(j@c)[0])
        check_gap(c,delta,j,d)
        gap_witness(c,j,d,sign,vecs,weights)
        for k in votes:
            for m in (2,5,11):
                assert p_m(k,c,d,m)<=.5*((1+delta)/2)**(m-1)+TOL
    return len(vecs),units


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    print("Seed",SEED,"absolute tolerance 2e-9. Only finite-dimensional checks.")
    count = 0
    for d in (2,4,6,8):
        for sign in (1,-1):
            names = {1:"symmetric",-1:"skew"}
            a,u = suite(d,sign,False)
            b,r = suite(d,sign,True)
            assert (a,u)==(b,r)
            count += u+r
            print("d=%d %s: %d odd involutions per frame, %d unitary gaps per basis"%
                  (d,names[sign],a,u))
    print("Canonical and rotated forms passed. Unitary gaps:",count)
    print("Each produced a paired CP instrument attaining p_m=1/2 for m=2,5,11.")
    print("Both fidelity branches, Choi positivity, weighted odd frames, trace identities,")
    print("co-CP inequalities and the factor contraction checks passed.")
    print("Seeded model checks only. No physical data.")


if __name__=="__main__":
    main()
