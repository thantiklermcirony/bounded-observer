"""Local tests of area versus clock control. No observed data."""
from fractions import Fraction as F
from math import cos, sin, exp, sqrt
import numpy as np
from scipy.integrate import solve_ivp

nu = 2/sqrt(5)

def ratios(b):
    """b, final scalar, log lapse change and duration ratio on the plateau."""
    def ode(s, y):
        chi, speed, z, elapsed = y
        xi = (1-b)*s+b*chi
        g = 1+(1-cos(nu*xi))/nu**2+sin(nu*xi)/nu
        gp = cos(nu*xi)+sin(nu*xi)/nu
        return [speed, -.5*b*exp(s)*gp, (speed**2+exp(s)*g-1)/4, exp(s+z)]
    run = solve_ivp(ode, (0, .5), [0., 1., 0., 0.], method='DOP853',
                    rtol=2e-13, atol=2e-15)
    assert run.success
    x, _, z, T = run.y[:, -1]
    return [b, float(x), float(z), float(T/(exp(.5)-1))]

def exponential(x):
    assert 0 <= x <= 1
    p = total = F(1)
    for j in range(1, 13):
        p *= x/j
        total += p
    return total, total+p*x/(13-x)

def height(s):
    # Exact rational lower/upper bounds on sigma_0(s) at zero initial log lapse.
    w = F(4, 5)*s**2
    c = term = F(1)
    for j in range(1, 6):
        term *= -w/((2*j-1)*(2*j))
        c += term
    cu = c-term
    l, h = exponential(s)
    return (l*(1+(1-cu)*F(5, 4))-1)/4, (h*(1+(1-c)*F(5, 4))-1)/4

def certify():
    e1, e2 = exponential(F(1, 2))
    assert F(16487,10000) < e1 < e2 < F(16488,10000)
    assert height(F(1,2))[1] < F(213,1000)
    assert exponential(F(213,1000))[1] < F(124,100)
    # First positive interval and comparison constants.
    r = F(3,4)*(e2-F(3,2))
    assert r < F(112,1000) and 1 > F(3,4)*(e2-1)
    assert F(1,2)-e2*r/2 > 0
    assert 1+F(5,2)*2*r < F(156,100)
    # h = ((exp(1)-1)/2-exp(1/2)/2)/(4*(exp(1/2)-1)).
    lower = (e1**2-1-e2)/(8*(e2-1))
    upper = (e2**2-1-e1)/(8*(e1-1))
    assert lower > F(134,10000)
    assert upper*F(124,100)*F(156,100) < F(26,1000)
    assert e2*F(7,4)/4 < F(3,4) and e2*F(13,4)/4 < F(135,100)
    assert e2*F(124,100)*((1+F(3,4))**2+F(135,100)) < 10
    # 64-panel midpoint rule with explicit error and rounded-out local terms.
    n, scale = 64, 10**10
    low, high = 0, 0
    for j in range(n):
        s = F(2*j+1,4*n)
        a,b = height(s)
        l = exponential(s+F(int(a*scale),scale))[0]
        u = exponential(s+F(int(b*scale)+1,scale))[1]
        low += int(l*scale)
        high += int(u*scale)+1
    err = F(10,8*24*n*n)
    left = (F(low,2*n*scale)-err)/(e2-1)
    right = (F(high,2*n*scale)+err)/(e1-1)
    assert F(11052,10000) < left < right < F(11054,10000)
    cut = F(10985,10000)
    assert right-lower+F(6,1000) < cut < left-F(6,1000)
    print('Certified pure area ratio (1.1052, 1.1054).')
    print('Scalar-only ratio < 1.0920. Threshold 1.0985 with +/-0.006 total ratio error.')
    print('Certified decrease per unit b is between 0.0134 and 0.026.')
    previous = None
    print('b     clock       log lapse   duration ratio')
    for i in range(101):
        b, x, z, t = ratios(i/100)
        if i % 25 == 0:
            print('%.2f  %.8f  %.8f  %.8f'%(b,x,z,t))
        if previous is not None:
            assert .0134 < 100*(previous-t) < .026
        else:
            assert float(left) < t < float(right)
        previous = t
    assert previous < float(right-lower)

def local_checks():
    """Random local coefficient jets. No global or spectral claims from these tests."""
    rng = np.random.default_rng(46596)
    def mat(n):
        L = rng.normal(size=(n,n))
        return np.eye(n)+L@L.T/n
    def sym(A):
        return (A+np.swapaxes(A,-1,-2))/2
    def skew(A):
        return (A-np.swapaxes(A,-1,-2))/2
    for n in (1,2,4):
        for d in (1,2,3,7):
            for _ in range(10):
                k,t = rng.uniform(.7,2,size=2)
                M,N = mat(n),mat(d)
                X,Y = rng.normal(size=(2,d))
                Ms = sym(rng.normal(size=(n,n)))
                Bs = skew(rng.normal(size=(n,n)))
                Mc = sym(rng.normal(size=(d,n,n)))
                Bc = skew(rng.normal(size=(d,n,n)))
                def Mprime(w):return np.einsum('k,kij->ij',w,Mc)
                def Bprime(w):return np.einsum('k,kij->ij',w,Bc)
                Mt = Ms/t+Mprime(X)
                Bt = Bs/t+Bprime(X)
                Mx,Bx = Mprime(Y),Bprime(Y)
                A,B = (Bx-Mt)/k,(Mx-Bt)/k
                assert np.allclose(-sym(A)+skew(B),(Mt-Bt)/k)
                def kick(u,v):
                    return np.linalg.solve(N, (u+v)@(Mc-Bc)@(u-v)/2)
                def cubic(u,v):
                    r = kick(u,v)
                    return (Mprime(r)@u+Bprime(r)@v)/k
                def size(u,v):
                    quad = v@cubic(v,v*0)/4
                    quad += u@(cubic(u*0,v)+4*cubic(u/2,v)+cubic(u,v))/6
                    return 2*quad
                u,v,ux,vx = rng.normal(size=(4,n))
                Q = kick(u,v)
                assert np.isclose(size(u,v),Q@N@Q/k)
                ut = vx+np.linalg.solve(M,k*A@u+k*B@v)
                vt = ux
                balance = X@N@Q+u@M@ut+v@M@vt+(u@Mt@u+v@Mt@v)/2
                balance -= ux@M@v+u@M@vx+u@Mx@v
                assert abs(-t*balance-(u+v)@(Ms-Bs)@(u-v)/2)<2e-10
                H = np.array([t*(X+Y),t*(X-Y)])
                C = H@N@H.T/k
                h = H@N@Q/k
                assert h@np.linalg.pinv(C)@h <= size(u,v)+1.e-8
                if d<=2:
                    assert abs(h@np.linalg.pinv(C)@h-size(u,v))<1.e-8
                W = np.linalg.inv(np.linalg.cholesky(M).T)
                uv = [((r+l)/2,(r-l)/2) for r in W.T for l in W.T]
                vectors = np.array([kick(a,b) for a,b in uv])
                gram = vectors@N@vectors.T/k
                # Observe changes in the temporal derivative test after each kick.
                measured = []
                for q in vectors:
                    deltaX = q/t
                    deltaA = -Mprime(deltaX)/k
                    deltaB = -Bprime(deltaX)/k
                    recovered = t*(-sym(deltaA)+skew(deltaB))
                    measured.append([(a+b)@recovered@(a-b)/2 for a,b in uv])
                assert np.allclose(gram,measured,atol=1e-10)
                full = np.block([[C,H@N@vectors.T/k],[vectors@N@H.T/k,gram]])
                assert np.linalg.matrix_rank(full,tol=1e-9) == min(d,n*n+2)
    print('120 local jets verified. Carrier dimensions 1, 2, 4. Clock dimensions 1, 2, 3, 7.')
    print('Curvature, cubic response, projected norm, entire kick Gram matrix and ranks passed.')

def hidden():
    # M=exp(b chi_1+c chi_2), background chi=(s,0), unit velocity in one carrier.
    # Vary only the component orthogonal to the background clock.
    b = 1.
    for c in [0.,1.,3.]:
        # Quartic curvature coefficient for zero explicit area dependence at t=1:
        # -||Q||^2 where Q=(b,c)/2
        def state_at(h,amp):
            def ode(s,y):
                p,w,r,z=y
                coeff=-.5*amp**2*exp(s-b*p-c*r)
                return (w,b*coeff,z,c*coeff)
            y = solve_ivp(ode,(0,h),(0.,1.,0.,0.),method='DOP853',
                          rtol=1e-13,atol=1e-15).y[:,-1]
            return -.5*(y[1]**2+y[3]**2)/exp(h)
        h = .0005
        def dd(a):return (state_at(h,a)-2*state_at(0,a)+state_at(-h,a))/h**2
        estimate=(dd(2)-4*dd(1)+3*dd(0))/12
        exact=-(b*b+c*c)/4
        assert abs(estimate-exact)<2e-5
        print('hidden c %.0f: quartic curvature test %.4f, exact %.4f'%(c,estimate,exact))

def fourth_test():
    # Solve the original equations by total-degree-four Taylor recurrence,
    # with locally affine coefficient matrices and constant clock metric.
    rng = np.random.default_rng(72655)
    for rep in range(25):
        n,d = 3,4
        Z = rng.normal(size=(n,n))
        M = np.eye(n)+Z@Z.T/n
        Z = rng.normal(size=(d,d))
        N = np.eye(d)+Z@Z.T/d
        T = rng.normal(size=(d,n,n))*.4
        U = (T+T.transpose(0,2,1))/2
        V = U-T
        X,Y = rng.normal(size=(2,d))
        R,L,A,D = rng.normal(size=(4,n))
        k,t = rng.uniform(.7,2,size=2)
        def q(r,l):return np.linalg.solve(N,r@T@l/2)
        def series(amp,a):
            p = np.zeros((5,5,n))
            c = np.zeros((5,5,d))
            p[1,0],p[0,1] = amp*(R+L)/2,amp*(R-L)/2
            p[1,1],p[0,2] = amp*a/2,amp*a/4
            c[1,0],c[0,1] = X,Y
            def dt(z,i,j):return (i+1)*z[i+1,j]
            def dx(z,i,j):return (j+1)*z[i,j+1]
            def tt(z,i,j):return (i+1)*(i+2)*z[i+2,j]
            def xx(z,i,j):return (j+1)*(j+2)*z[i,j+2]
            def dM(w):return np.einsum('k,kij->ij',w,U)
            def dB(w):return np.einsum('k,kij->ij',w,V)
            for i in range(3):
                for j in range(3-i):
                    f = M@xx(p,i,j)
                    h = t*xx(c,i,j)-dt(c,i,j)
                    if i:h += xx(c,i-1,j)-tt(c,i-1,j)
                    for r in range(i+1):
                        for s in range(j+1):
                            l,m=i-r,j-s
                            v,w=dt(p,l,m),dx(p,l,m)
                            z,y=dt(c,r,s),dx(c,r,s)
                            f += (dB(y)-dM(z))@v + (dM(y)-dB(z))@w
                            f += dM(c[r,s])@(xx(p,l,m)-tt(p,l,m))
                            h += q(dt(p,r,s)+dx(p,r,s),v-w)
                    p[i+2,j] = np.linalg.solve(M,f)/((i+1)*(i+2))
                    c[i+2,j] = h/(t*(i+1)*(i+2))
            return 24*p[4,0]
        def cubic(a):return (series(2,a)/2-series(1,a))/3
        v = -t*M@(cubic(A)-cubic(A*0))/k
        measured = D@v/2-q(D,L)@N@q(A,L)/k
        actual = q(A,D)@N@q(R,L)/k
        assert abs(measured-actual)<1e-9
    print('25 fourth-derivative Gram tests passed by independent Taylor recurrence.')

if __name__=='__main__':
    certify()
    local_checks()
    hidden()
    fourth_test()
