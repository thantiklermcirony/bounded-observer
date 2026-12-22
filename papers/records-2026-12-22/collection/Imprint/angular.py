"""Rod and angular radiation subsystem. Evolution of the direct exchange only."""
from bath import *
from scipy.integrate import solve_ivp
from scipy.linalg import expm
def ladder(n):
    j=np.arange(n+2,dtype=float)
    e=n*(n+2)
    return np.sqrt(np.maximum(0.,j*j*(e+1-j*j)/(4*j*j-1)))
def stream(n):
    d=ladder(n)
    return np.diag(d[1:-1],k=1)-np.diag(d[1:-1],k=-1)
def test():
    for n in [2,3,7,15,50]:
        E=n*(n+2)
        d=ladder(n)
        M=stream(n)
        assert d[n+1]==0 and np.linalg.norm(M.T+M)==0
        # Uniform directional average of the propagated monopole is zonal.
        assert max(abs(np.linalg.eigvalsh(1j*M)-np.arange(-n,n+1,2)))<1e-12
        for x in [.03,.6,1.1,2.9]:
            assert abs(expm(M*x)[0,0]-sin((n+1)*x)/((n+1)*sin(x)))<1e-12
        assert abs(45*(d[1]*d[2])**2/(16*E)-(E-3)/4)<1e-10
def direct(n):
    # Use constant scale factor to isolate the reciprocal coupling.
    # Unit a, rho/kappa. This is a frozen coefficient experiment.
    e=n*(n+2)
    d=ladder(n)
    a2rho=1.
    A=np.zeros((n+3,n+3))
    A[:n+1,:n+1]=stream(n)
    A[2,-1]=3*d[1]*d[2]/e
    A[-1,2]=-16*a2rho/(15*d[1]*d[2])
    A[-2,-1]=1.
    A[-1,-2]=-e
    mat=np.diag([1.]*(n+1)+[e*(e-3)/(4*a2rho),(e-3)/(4*a2rho)])
    assert np.max(abs(A.T@mat+mat@A))<1e-12
    v=np.zeros(n+3)
    v[2]=1.
    length=1/sqrt(e)
    u=expm(A*length)@v
    free=expm(stream(n)*length)@v[:-2]
    power=u[-2:]@mat[-2:,-2:]@u[-2:]
    assert abs(u@mat@u-1)<1e-11
    return power,np.linalg.norm(u[:-2]-free),16*a2rho*length**2/(10*e)
def bounds(b,Y0=Y):
    # Conservative analytic coefficient, all total radiation may free stream.
    # Integrate H >= sqrt(C_min) y^(3/2); analytic inner integral.
    Ct=.00033*.99995
    R=1.3e-7
    ell=b*b/w
    integral=2/Ct*(2/3*(Y0**1.5-1)-(Y0-1))
    return 24*R/(5*ell)*integral
if __name__=='__main__':
    test()
    print('direct exchange: n  rod_fraction  radiation_change  bound')
    for n in [2,3,5,10,20,40]:
        p,u,v=direct(n)
        assert u<v
        print('%d %.7g %.7g %.7g'%(n,p,u,v))
    print('b  Y=10600  Y=1060  (upper bounds per unit peak quadrupole)')
    for b in [1,2.5,5.,7.5,10,30]:
        print('%g %.7g %.7g'%(b,bounds(b),bounds(b,1060)))
