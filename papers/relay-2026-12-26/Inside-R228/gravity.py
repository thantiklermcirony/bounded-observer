"""R228. A second gravitating recorder, and a calibration-free shear test."""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
import coupled as c


def tf(a):
    return a - np.trace(a)*c.unit/3


def rhs(t, state, alpha):
    T,h,K,A,dA = c.split(state)
    q,p = state[-2:]
    hi,n,rf,pf,S,omega,rw = c.stress(h,A,dA)
    theta = np.trace(K)
    trace = rf - 3*pf - dA@dA + np.trace(hi@S) + 2*c.bare*(A@A)
    R = (1-q)/(2*alpha) if alpha else -trace
    dtheta = -.5*(R+theta**2+np.trace(K@K))
    dK = tf(hi@S)/q-(theta+p/q)*tf(K)+dtheta/3*c.unit
    ddA = -theta*dA - (c.bare+c.lam*n+omega)*A
    ddq = (trace+R)/3-theta*p
    return np.r_[c.join(1.,2*h@K,dK,dA,ddA),p,ddq]/(c.lam*A[0]**2)


def forward(alpha=.1, step=.01):
    assert alpha >= 0 and step > 0
    sol = solve_ivp(rhs,(0,.8),np.r_[c.initial(),1.,0.],args=(alpha,),
                    method="DOP853",max_step=step,atol=5e-14,rtol=5e-13,
                    dense_output=True)
    assert sol.success
    return sol.sol


def solution(alpha=.1, step=.01):
    """Return s(t) -> (amplitudes,lapse) for counter t in [0,.8]."""
    path = forward(alpha, step)
    def read(t):
        t = np.asarray(t)
        assert ((t>=0)&(t<=.8)).all()
        A = path(t.ravel())[19:27].reshape((8,)+t.shape)
        return A, 1/(c.lam*A[0]**2)
    return read


def validate(path, alpha):
    # Independent (00) and spatial field equations, including trace.
    for t in np.linspace(0,.8,101):
        state = path(t)
        T,h,K,A,dA = c.split(state)
        q,p = state[-2:]
        dot = rhs(t,state,alpha)*c.lam*A[0]**2
        dK = c.split(dot)[2]
        ddq = dot[-1]
        hi,n,rf,pf,S,omega,rw = c.stress(h,A,dA)
        theta = np.trace(K)
        Rtt = -np.trace(dK)-np.trace(K@K)
        Rsp = dK+theta*K
        R = Rtt-np.trace(Rsp)
        f = R-alpha*R**2
        assert min(A)>.05 and np.min(np.linalg.eigvalsh(h))>.5 and q>.9
        assert abs(q-(1-2*alpha*R))<1.e-10
        assert np.max(abs(h@K-(h@K).T))<1.e-10
        assert abs(q*Rtt-.5*f+theta*p-rf-rw)<1.e-10
        spatial = hi@S + (pf+.5*(dA@dA-np.trace(hi@S)-c.bare*(A@A)))*c.unit
        residual = q*Rsp+(.5*f-ddq-theta*p)*c.unit+p*K-spatial
        assert np.max(abs(residual))<1.e-10
        # Angular null contractions in the eigenbasis of the permutation symmetry.
        if t==0:
            S0 = rf+pf+dA@dA + (S[0,0]-S[0,1])
            S1 = rf+pf+dA@dA + (S[0,0]+2*S[0,1])
            F0 = Rtt+Rsp[0,0]-Rsp[0,1]
            F1 = Rtt+Rsp[0,0]+2*Rsp[0,1]
            assert abs((F1-F0)-(S1-S0))<1.e-11
            assert abs(F0-S0-ddq)<1.e-11
            print("Initial rays S, F, F/S: %.7f %.7f %.7f and %.7f %.7f %.7f" %
                  (S0,F0,F0/S0,S1,F1,F1/S1))
    print("101 samples of (00), spatial, scalar and positivity checks passed.")


def contrast(archive, step):
    # Only central-line stored pointer means and counter spacing are supplied.
    # Four endpoints 1/8, 5/16, 1/2, 11/16 with intervening bins.
    f = c.read(archive,step)[:,[0,1,4]]
    u = f[1:-1]
    v = (f[2:]-f[:-2])/(2*step)
    w = (f[2:]-2*u+f[:-2])/step**2
    assert np.min(abs(v[:,0]))>.05
    Ma,Mb = (-(w[:,1:]-v[:,1:]*(w[:,:1]/v[:,:1]))/u[:,1:]).T
    X,Y = Mb-Ma,2*Ma-Mb/2
    assert np.min(np.minimum(X,Y))>0
    F = 1/abs(v[:,0])
    L = F*np.sqrt(X)*Y
    P = u[:,1]**2
    J = u[:,2]**2
    W = cumulative_trapezoid(F*(X*(P+4*J)-Y*(P+J)),dx=step,initial=0)
    V = cumulative_trapezoid(1/(F*L),dx=step,initial=0)
    M = cumulative_trapezoid(W/(F*L),dx=step,initial=0)
    G = .5*np.log(Y/X)
    assert (len(G)-1)%3==0 and len(G)>=4
    d = (len(G)-1)//3
    def slopes(y):
        return np.diff(y[::d])/np.diff(V[::d])
    assert np.min(abs(np.diff(slopes(M))))>1.e-4
    low,high = np.diff(slopes(G))/np.diff(slopes(M))
    return low,high,high/low


def trial(path, N, noise=0.):
    assert N%16==0
    times = np.arange(N//8-1,11*N//16+2)/N
    archive = c.write(path,times,1/N,np.array([.1,.22,-.27]))
    if noise:
        archive += noise*np.sin(np.arange(len(times))[:,None]*2.23+
                                np.arange(13)[None,:]*.87)
    return contrast(archive,1/N)


def blind_term():
    # Algebraic test for the derivative of the Pontryagin scalar.
    from itertools import permutations
    eps = np.zeros((4,)*4,dtype=int)
    for p in permutations(range(4)):
        eps[p] = (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
    e = np.eye(4,dtype=int)
    def biv(u,v):
        return np.outer(u,v)-np.outer(v,u)
    B = biv(e[0]+e[2],e[1]+e[3])
    def contract(i,j):
        A = biv(e[i],e[j])
        # Different signs for time-space and space-space two-forms.
        return (-1 if i==0 else 1)*np.einsum('abcd,ab,ef,cd,ef',eps,A,A,B,B)
    assert sum(contract(0,j) for j in (1,2,3))==0
    assert sum(contract(i,j) for i,j in ((1,2),(2,3),(3,1)))==0
    assert abs(contract(0,1))==8
    print("Pontryagin variation. Absolute coefficient of electric split:",abs(contract(0,1)))


def first_tag():
    # A smooth completed window spans the first counter interval [0,width].
    paths = forward(0.),forward(.1)
    m3 = (1-3/np.pi**2)/8
    expected = .6*(-.33)*6.9451*m3/6
    assert abs(c.W@(((c.X+1)/2)**3)/2-m3)<1.e-12
    print("Leading fourth-order phase coefficient %.7f" % expected)
    for width in [.04,.02,.01,.005]:
        a = [c.write(f,np.array([width/2]),width/2,np.zeros(3)) for f in paths]
        shift = np.arcsin(-a[1][0,0])-np.arcsin(-a[0][0,0])
        print("Span %.3f, phase difference / span^4 %.6f"%(width,shift/width**4))
    assert abs(shift/width**4/expected-1)<.05


def small_alpha():
    ts = np.linspace(0,.8,3201)
    def rates(path):
        A = path(ts)[19:27]
        return (A[1:]/A[:1])**2
    base = rates(forward(0.))
    print("alpha, initial null offset, integrated absolute rate changes, integral/alpha")
    for alpha in (1.e-2,1.e-3,1.e-4,1.e-5,1.e-6):
        path = forward(alpha)
        # Each pair's squared trigonometric factors sum to one.
        d = np.abs(rates(path)-base)
        total = np.trapezoid(d.sum(axis=0),x=ts)
        off = rhs(0.,path(0.),alpha)[-1]
        assert abs(off-6.9451/3)<1.e-12 and 1.2<total/alpha<1.8
        print("%.0e %.7f %.8f %.5f"%(alpha,off,total,total/alpha))


if __name__=="__main__":
    for alpha in (0.,.1):
        print("alpha",alpha)
        path = forward(alpha)
        check = forward(alpha, .005)
        t = np.linspace(0,.8,81)
        assert np.max(abs(path(t)-check(t)))<1.e-10
        if not alpha:
            assert np.max(abs(path(t)[:35]-c.evolve()(t)))<1.e-10
        validate(path, alpha)
        print("q(.8) %.7f, L(.8) %.7f" % (path(.8)[-2],1/path(.8)[19]**2))
        print("Grid, first coefficient, second coefficient, ratio")
        for N in [32,64,128,256,512]:
            a,b,r = trial(path,N)
            print("%3d %.7f %.7f %.7f" % (N,a,b,r))
        assert (.999 < r < 1.001) if not alpha else (.78 < r < .79)
        a,b,r = trial(path,64,1.e-9)
        print("64 disturbed. First %.6f, second %.6f"% (a,b))
        assert a<0 or b<0
        print("Rejected. At least one inferred attractive Einstein coefficient is negative.")
    first_tag()
    small_alpha()
    blind_term()
