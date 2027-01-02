"""R582. Tests of the clock comparison and the resolvent proof. Local NumPy."""
import numpy as np
from math import atanh, cosh, log, log1p, pi, sin, sinh, sqrt


def kron(*args):
    x = 1
    for y in args:
        x = np.kron(x, y)
    return x


def norm2(x):
    return np.vdot(x, x).real


def power(x, z):
    v, u = np.linalg.eigh(x)
    assert min(v) > 0
    return (u * (np.log(v) if z == 'L' else v**z)) @ u.conj().T


def sides(r, dims):
    a,b,c = dims
    h = r.reshape(dims + dims)
    l = np.trace(h, axis1=2, axis2=5).reshape(a*b, a*b)
    p = np.trace(h, axis1=0, axis2=3).reshape(b*c, b*c)
    b0 = np.trace(p.reshape(b,c,b,c), axis1=1, axis2=3)
    return l, b0, p


def expand(r, dims):
    a,b,c = dims
    l, m, p = sides(r,dims)
    return kron(l,np.eye(c)), kron(np.eye(a),m,np.eye(c)), kron(np.eye(a),p)


def metrics(r, dims):
    l, m, p = expand(r,dims)
    L = power(r,'L') - power(l,'L') + power(m,'L') - power(p,'L')
    return np.trace(r@L).real, norm2(L @ power(r,.5))


def echo(r,dims,t):
    l, m, p = expand(r,dims)
    s = power(r,.5)
    u, a, b, c = power(r,1j*t), power(l,1j*t), power(m,-1j*t), power(p,1j*t)
    f = a @ b @ c
    g = c @ b @ a
    return norm2((f-u)@s), norm2((g-u)@s), norm2((f-g)@s)/4


def budget(x,d,beta=1):
    return 2*(1+beta)*x*log1p(8*d/(x*beta))


def inv_bound(y,d):
    lo, hi = 0., 2*log(d)
    for _ in range(60):
        m = (lo+hi)/2
        if budget(m,d) < y:
            lo = m
        else:
            hi = m
    return lo


def random_state(rng,n):
    z = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    h = z@z.conj().T + .12*np.eye(n)
    return h / np.trace(h)


def endpoint(r, dims):
    # Evaluate the resolvent identity via the two matrix spectra independently.
    a,b,c = dims
    t = .71
    l, m, p = sides(r,dims)
    l, m = kron(l,np.eye(c)), kron(m,np.eye(c))
    s = power(r,.5)
    def V(z):
        return kron(np.eye(a), z @ power(p,-.5)) @ s
    def frame(left, right):
        v,u = np.linalg.eigh(left)
        w,o = np.linalg.eigh(right)
        x = u.conj().T @ (o * np.sqrt(w))
        return lambda f: u @ (f(v[:,None]/w) * x) @ o.conj().T
    lhs, rhs = frame(l,r), frame(m,p)
    ir = np.linalg.inv(r)
    assert norm2(V(power(p,.5))-s)<1e-24
    j, j0, j1, jm, h0, ht = 0., 0., 0., 0., 0., 0.
    dt = .08
    for n in range(-550,551):
        y = n*dt
        z = np.exp(y)
        # k=s*h. Use the equivalent large-s difference to avoid cancellation.
        f = (lambda x: z/(x+z)) if y<0 else (lambda x: -x/(x+z))
        k = lhs(f) - V(rhs(f))
        j += (norm2(k) + np.vdot(k,l@k@ir).real/z)*dt
        j0 += norm2(k)*dt
        j1 += norm2(k)*z*dt
        jm += norm2(k)/z*dt
        h0 += k*dt
        ht += np.exp(-1j*t*y)*k*dt
    x, v = metrics(r,dims)
    d = echo(r,dims,t)[0]
    assert abs(j-x)<1e-10 and j0<=j+1e-10
    assert max(j1,jm)<=4*c+1e-10
    assert abs(norm2(h0)-v)<1e-10
    assert abs(norm2(ht)-d*(pi/sinh(pi*t))**2)<1e-10
    print('resolvent quadrature: I=%.8f integral=%.8f h0^2=%.8f ht^2=%.8f' %
          (x,j,norm2(h0),norm2(ht)))


def chain():
    n = 5
    # A local, noncommuting example. The exponential state is specified by hand.
    z = np.diag([1.,-1.])
    x = np.array([[0.,1.],[1.,0.]])
    H = sum(kron(np.eye(2**j),z,x,np.eye(2**(n-j-2))) for j in range(n-1))
    l,w = np.linalg.eigh(.45*H)
    r = (w*np.exp(l)) @ w.T
    r = r/np.trace(r)
    root = power(r,.5)
    def part(i,j):
        a,b,c = 2**i,2**(j-i),2**(n-j)
        return np.trace(np.trace(r.reshape(a,b,c,a,b,c),axis1=0,axis2=3),
                        axis1=1,axis2=3)
    def Hs(m):
        return -np.trace(m@power(m,'L')).real
    pairs = [part(j,j+2) for j in range(n-1)]
    sites = [part(j,j+1) for j in range(1,n-1)]
    loss = sum(map(Hs,pairs)) - sum(map(Hs,sites)) - Hs(r)
    peels = [(part(j,n),(2,2,2**(n-j-2))) for j in range(n-2)]
    terms = [metrics(q,d)[0] for q,d in peels]
    assert abs(loss-sum(terms))<1e-12 and min(terms)>0
    def path(v):
        p = np.eye(2**n)
        for j,h in enumerate(pairs):
            p = p @ kron(np.eye(2**j),power(h,v),np.eye(2**(n-j-2)))
            if j < n-2:
                p = p @ kron(np.eye(2**(j+1)),power(sites[j],-v),np.eye(2**(n-j-2)))
        return p
    def score(t):
        f = path(1j*t)
        u = power(r,.5+1j*t)
        return norm2(u-f@root), norm2(u-path(.5+1j*t)), norm2((f-path(-1j*t).conj().T)@root)/4
    b = .2
    print('five qubits: X=%.10f, peels'%loss,', '.join('%.10f'%t for t in terms))
    for t in [.1,.5,1.]:
        global2, _, click = score(t)
        split = sum(sqrt(echo(q,d,t)[0]) for q,d in peels)
        cap = (n-2)*budget(loss,2*(n-2),b)*(sinh(pi*t)/pi)**2
        assert global2<=split**2+1e-12 and split**2<=cap+1e-12 and click<=cap+1e-12
        print(' t=%.1f global d^2=%.9f peel bound %.9f info bound %.8f p=%.9f'%
              (t,global2,split**2,cap,click))
    # Midpoints avoid the removable singularity at zero. Larger times are suppressed.
    vals=np.zeros(3)
    dt=.05
    for j in range(-120,120):
        t=(j+.5)*dt
        f,q,p=score(t)
        vals += .5*pi*dt*np.array([f/sinh(pi*t)**2,q/cosh(pi*t)**2,p/sinh(pi*t)**2])
    assert abs(sum(vals[:2])-loss)<1e-11 and vals[2]<=vals[0]
    print('chain integral: clock %.10f recovery %.10f local witness %.10f'%tuple(vals))


def main():
    rng = np.random.default_rng(58201)
    endpoint(random_state(rng,12),(2,2,3))
    count = 0
    for dims in [(2,2,2),(3,2,2),(2,4,3),(2,1,2)]:
        for _ in range(12):
            a,b,c = dims
            x0 = kron(*[random_state(rng,d) for d in dims])
            x1 = random_state(rng,a*b*c)
            for eps in (1.,.01,.0001):
                r = x0*(1-eps)+x1*eps
                x,v = metrics(r,dims)
                M = min(budget(x,min(a,c),j) for j in [.01,.1,.5,1,2])
                assert x>0 and v<=M
                for t in (.03,.4,.77):
                    f,h,p = echo(r,dims,t)
                    g = echo(r,dims,-t)[0]
                    assert abs(g-h)<1e-11
                    assert max(f,h,p) <= M*(sinh(pi*t)/pi)**2+1e-11
                    count += 1
    print('fixed-time comparisons with time reversal and generator tested:',count)
    I = np.eye(2)
    Z = np.diag([1.,-1.])
    X = np.array([[0.,1.],[1.,0.]])
    P = kron(Z,X,I)
    Q = kron(I,Z,Z)
    dims = (2,2,2)
    r = (np.eye(8)+.5*(P+Q))/8
    x,v = metrics(r,dims)
    print('three-qubit ordered clocks: minimum I=%.9f nats' % x)
    b = atanh(.5)
    for t in [.25,.5,pi/(4*b),pi/(2*b)]:
        f,h,p = echo(r,dims,t)
        assert abs(p-sin(b*t)**4)<1e-12
        print('time=%.8f p=%.9f implied I >= %.10g' %
              (t,p,inv_bound(p*(pi/sinh(pi*t))**2,2)))
    # A clock loop on two pairs may be nontrivial even at exact Markov equality.
    ab=random_state(rng,4)
    r=kron(ab, random_state(rng,2))
    l,m,p=expand(r,dims)
    comm = np.sqrt(norm2(power(l,'L')@power(p,'L')-power(p,'L')@power(l,'L')))
    assert abs(metrics(r,dims)[0])<1e-12 and comm>.05
    assert max(echo(r,dims,.5))<1e-23
    print('Markov input, uncorrected log commutator norm %.7f, corrected echo exact' % comm)
    parity = kron(Z,Z,Z)
    r=(np.eye(8)+.5*parity)/8
    f,h,p = echo(r,dims,pi/(2*b))
    assert p<1e-24 and f>1 and metrics(r,dims)[0]>.13
    print('hidden parity I=%.9f, local order p=%.1f, global echo p=%.9f' %
          (metrics(r,dims)[0],p,f/4))
    chain()
    print('rare entangled pair: r, V/[2 I log(1/I)], chosen upper ratio')
    for a in [4,8,16,32,64,96]:
        # Work in the joint eigenbasis analytically. Logarithms in nats.
        r = 10.**(-a)
        e = r**3
        l0 = log1p(-.75*e)
        l1 = -3*a*log(10.)-log(4.)
        p = (1-e)*r + .5*e
        m0, m1 = log1p(-p),log(p)
        x = -2*((1-p)*m0+p*m1)+(1-.75*e)*l0+.75*e*l1
        v = (1-.75*e)*((1-r)*(l0-2*m0)**2+r*(l0-2*m1)**2)
        v += .25*e*(r*(l1-2*m0)**2+(1-r)*(l1-2*m1)**2+2*(l1-m0-m1)**2)
        k = log(1/x)
        assert x>0 and v<=budget(x,2,1/k)
        print('1e-%-3d  %.8f  %.8f'%(a,v/(2*x*k),budget(x,2,1/k)/(2*x*k)))


if __name__=='__main__':
    main()
