"""Recover the compression from one biased field per ray. Check hidden dimensions."""
from itertools import combinations
import numpy as np

rng = np.random.default_rng(419)
nodes = (0,1,-1,2,-2,0.5,-0.5)
w = np.array([np.prod([(1j-b)/(a-b) for b in nodes if b != a]) for a in nodes])
den = 1+np.square(nodes)
for k in range(7):
    assert abs(w @ np.power(nodes,k)-1j**k)<1.e-12


def dagger(x):
    return x.conj().T


def rnd(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))


def herm(n):
    a = rnd(n,n)
    return (a+dagger(a))/(4*np.sqrt(n))


def derivatives(h,y,g):
    # Compute the two probability derivatives from biased amplitude coefficients.
    a = h+g*np.outer(y,y.conj())
    f = a@y
    ff = a@f
    b1,b2,b3,b4 = [np.vdot(x,z).real for x,z in [(y,f),(f,f),(f,ff),(ff,ff)]]
    return 2*(b1*b1-b2), 2*b4-8*b1*b3+6*b2*b2


def recover(n,measure,g):
    # No hidden-size, spectrum or input energies in this function.
    e = np.eye(n)
    m = np.zeros((n,n),complex)
    dots = []
    for i,j in combinations(range(n),2):
        parts = []
        for phase in [1,1j]:
            ys = [(e[i]+phase*t*e[j])/np.sqrt(1+t*t) for t in nodes]
            two,four = np.array([measure(y,g) for y in ys]).T
            a,b = w@(den**2*two), w@(den**3*four)
            if abs(a)<1e-9:
                assert abs(b)<1e-8
                z = 0j
            else:
                z = -b/(4*g*a)
                assert abs(z*z-a/2)<1e-7 and abs(z**3+b/(8*g))<1e-7
            parts.append(z.imag/2)
            dots.append((i,j,z.real))
        m[i,j] = parts[0]-1j*parts[1]
        m[j,i] = m[i,j].conjugate()
    for i,j,d in dots:
        if not i:
            m[j,j] = -d
    assert all(abs(m[i,i]-m[j,j]-d)<1e-7 for i,j,d in dots)
    def second(y):
        return -measure(y,g)[0]/2+np.vdot(y,m@y).real**2
    return m,polarize(n,second)


def polarize(n,f):
    e = np.eye(n)
    a = np.diag([f(x) for x in e]).astype(complex)
    for i,j in combinations(range(n),2):
        base = (a[i,i]+a[j,j])/2
        a[i,j] = (f((e[i]+e[j])/np.sqrt(2))-base
                  -1j*(f((e[i]+1j*e[j])/np.sqrt(2))-base))
        a[j,i] = a[i,j].conjugate()
    return a


def joint(m,n2,q,r):
    # Block moments from powers one to four.
    l = n2-m@m
    d = q-m@m@m-m@l-l@m
    t = r-n2@n2-m@l@m-m@d-d@m
    return l,d,t,np.block([[l,d],[d,t]])


def rank(a):
    return np.linalg.matrix_rank(a,tol=2e-7)


def extension(m,l,d,t,k):
    n = len(m)
    lam, u = np.linalg.eigh(k)
    assert min(lam)>-2.e-8
    keep = lam>2.e-7
    if not any(keep):
        return m
    z = np.sqrt(lam[keep])[:,None]*dagger(u[:,keep])
    b, f = z[:,:n],z[:,n:]
    p = np.linalg.pinv(b,rcond=1.e-7)
    assert np.allclose(f@p@b,f,atol=1e-7)
    a = f@p
    c = a + dagger(a)@(np.eye(len(a))-b@p)
    assert np.allclose(c,dagger(c),atol=1e-7)
    assert np.allclose(c@b,f,atol=1e-7)
    return np.block([[m,dagger(b)],[b,c]])


def check(n,k,g):
    h = herm(n+k)
    j = np.linalg.qr(rnd(n+k,n))[0]
    def measure(x,g):
        return derivatives(h,j@x,g)
    m,n2 = recover(n,measure,g)
    h = h-np.vdot(j[:,0],h@j[:,0]).real*np.eye(n+k)
    def moment(x,s):
        return np.vdot(j@x,np.linalg.matrix_power(h,s)@j@x).real
    q,r = [polarize(n,lambda x:moment(x,i)) for i in (3,4)]
    for a,s in zip([m,n2,q,r],range(1,5)):
        assert np.allclose(a,dagger(j)@np.linalg.matrix_power(h,s)@j,atol=1.e-7)
    l,d,t,gram = joint(m,n2,q,r)
    short = extension(m,l,d,t,gram)
    assert rank(l)==min(n,k) and rank(gram)==min(2*n,k)
    assert len(short)==n+rank(gram)
    for s in range(1,9 if rank(l)==rank(gram) else 5):
        assert np.allclose(np.linalg.matrix_power(short,s)[:n,:n],
                           dagger(j)@np.linalg.matrix_power(h,s)@j,atol=2.e-6)
    return rank(l),rank(gram)


def main():
    runs = 0
    for n in (2,3,5):
        for k in (0,1,n,2*n+1):
            for g in (-0.75,1.25):
                for _ in range(4):
                    ranks = check(n,k,g)
                    runs += 1
            print('probe size',n,'extra size',k,'ranks',ranks)
    print('Complex hidden systems',runs)
    h = np.diag([0,0,1,2])
    m,n2 = recover(4,lambda x,g:derivatives(h,x,g),2)
    assert np.allclose(m,h) and np.allclose(n2,h@h)
    print('Constant circles handled.')
    # PSD alone lets one assign a nonzero fourth moment to a zero-variance ray.
    z = np.zeros((2,2))
    l,d,t,k = joint(z,z,z,np.diag([1.,0.]))
    assert min(np.linalg.eigvalsh(k))==0 and not np.allclose(t@np.eye(2),z)
    print('Kernel condition rejects a spurious positive matrix.')
    # Two hidden layers. The last diagonal remains free through order four.
    e = np.array([1,0,0])
    table = []
    for a in (0,1):
        h = np.array([[0,1,0],[1,0,1],[0,1,a]])
        table.append([int(e @ np.linalg.matrix_power(h,s) @ e) for s in range(6)])
    print('Growing rank. Moments through order five',table)
    assert table[0][:5]==table[1][:5] and table[0][5]!=table[1][5]


if __name__ == '__main__':
    main()
