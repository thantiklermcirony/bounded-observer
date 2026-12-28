"""Finite rooms, exact tree counts, internal spectra and a countermodel."""
from fractions import Fraction
from web import np, grid, scattered, refine, measure, webs, incidence, stiffness


def tree(L):
    """Integer cofactor by fraction-free elimination. SPD needs no pivoting."""
    m = [[int(x) for x in row] for row in L.toarray()[1:,1:]]
    prev = 1
    for k in range(len(m)-1):
        piv = m[k][k]
        assert piv > 0
        for i in range(k+1,len(m)):
            for j in range(k+1,len(m)):
                a,r = divmod(piv*m[i][j]-m[i][k]*m[k][j], prev)
                assert r == 0
                m[i][j] = a
        prev = piv
    return m[-1][-1]


def tones(L, scale):
    vals = np.linalg.eigvalsh(scale*L.toarray())
    assert abs(vals[0]) < 1e-10 and vals[1] > 1e-6
    return vals[1:]


def instrument(x,y,e):
    sx,sy = x.sum()/(2*e), y.sum()/(2*e)
    k = np.exp(np.log(y/sy).sum()-np.log(x/sx).sum())
    return k, sy/sx, k*sx/sy


def twisted(web, direction, h, c=None):
    A = incidence(web,h*np.array(direction)).toarray()
    if c is None:
        c = np.ones(A.shape[0])
    L = A.conj().T @ (c[:,None]*A)
    return np.linalg.eigvalsh(L)[0]/h**2


def curvature(web, u, c=None):
    return (4*twisted(web,u,.02,c)-twisted(web,u,.04,c))/3


def shape_and_spectrum(label,p,t):
    k,G,L,C = measure(p,t)
    P,D = webs(p,t)
    n,e = len(p),len(P[1])
    assert (incidence(P).T@incidence(D)).nnz == 0
    if n <= 55:
        exact = Fraction(2*tree(C),tree(L))
        assert abs(float(exact)-k) < 1e-9
        print(label,'exact',exact)
    k0,r,s = instrument(tones(L,3.1),tones(C,3.1*k),e)
    assert abs(k0-k) < 1e-8 and abs(s-1)<1e-9 and abs(r-k)<1e-8
    assert abs(instrument(tones(L,5.9),tones(C,5.9),e)[2]-k)<1e-8
    error = 0.
    for u in [(1,0),(0,1),(1,1),(2,-1)]:
        pred = np.array(u)@G@u / n
        error = max(error, abs(curvature(P,u)/pred-1), abs(k*curvature(D,u)/pred-1))
    assert error < 2e-6
    print('%-12s sites %3d  k %.7f  ratio after tuning %.7f  twist error below 2 ppm'%(label,n,k,s))


def weighted():
    # On the n by n triangular torus multiply horizontal conductance by 3.
    p,t = grid(5)
    P,D = webs(p,t)
    d = p[P[2]]-p[P[1]]+P[3]
    x = np.isclose(d[:,1],0)
    y = np.isclose(d[:,0],0)
    c = 1.+2*x
    shifted = 1.+2*y
    k,G,L,C = measure(p,t,c)
    wrong,_,Cs,_ = stiffness(D,1/shifted)
    assert np.allclose(G,[[4,1],[1,2]]) and abs(k-14)<1e-10
    assert np.allclose(wrong,[[2/7,1/7],[1/7,4/7]])
    good = tones(C,k)
    bad = tones(Cs,k)
    assert np.allclose(good,bad,rtol=1e-12,atol=1e-12)
    ratios = [curvature(P,u,c)/(k*curvature(D,u,1/shifted)) for u in [(1,0),(0,1)]]
    assert np.allclose(ratios,[2,.5],rtol=1e-6)
    print('wrong registration has identical periodic spectra, directional squared ratios %.5f %.5f'%tuple(ratios))


def mixed():
    p,t = grid(5)
    P,D = webs(p,t)
    B,A = incidence(P).toarray(),incidence(D).toarray()
    for r in (1,6):
        Q = np.column_stack((B, r**.5*A))
        H = np.block([[np.zeros((Q.shape[1],)*2), Q.T],[Q, np.zeros((Q.shape[0],)*2)]])
        vals = np.linalg.eigvalsh(H)
        assert np.count_nonzero(abs(vals)<1e-7)==4
        freqs = np.sqrt(np.sort(np.r_[np.linalg.eigvalsh(B.T@B)[1:],r*np.linalg.eigvalsh(A.T@A)[1:]]))
        assert np.allclose(vals,np.r_[-freqs[::-1],np.zeros(4),freqs])
        print('single generator dimension',len(H),'r',r,'zero modes 4, positive tones',len(freqs))


if __name__ == '__main__':
    shape_and_spectrum("regular",*grid(4))
    shape_and_spectrum("stripes",*grid(6,True))
    p,t = grid(4)
    shape_and_spectrum("subdivided",*refine(p,t))
    shape_and_spectrum("scattered",*scattered(64,117))
    for j in range(4):
        k,G,*_ = measure(p,t)
        assert abs(k/6/(25/9)**j-1)<1e-10
        print('uniform subdivision',j,len(p),'sites, k %.6f'%k)
        p,t = refine(p,t)
    weighted()
    mixed()
    print('All finite comparison tests passed.')
