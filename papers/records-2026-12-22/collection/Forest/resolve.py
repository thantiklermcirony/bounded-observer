"""Resolve rapid oscillations by integrating them separately from the smooth kernel."""
from waves import *
from score import Metric,read
from scipy.special import j0
from scipy.fft import dct
from numpy.linalg import norm
orders=[1,2,4,8,16,32]
def moments(n,count):
    # Integrate over dense b nodes. Chebyshev interpolation applies to the kernel only.
    x=(np.arange(count)+.5)/count
    b=15+22*x
    v=22/count*interp(b)[:,0]**2*AS*(b/(RD*.05))**(NS-1)/b
    y=np.column_stack([v*patch(b,m) for m in orders])
    t0=np.ones_like(x)
    t=2*x-1.
    z=[t0@y,t@y]
    for i in range(2,n):
        t0,t=t,2*(2*x-1)*t-t0
        z.append(t@y)
    return np.array(z)
def flux(d,n=80,angles=100,step=1.,count=40000):
    # Cosine nodes in b, Gauss quadrature over direction, smooth position grid.
    u,w=roots_legendre(angles)
    u=(1+u)/2
    ar,at=ap()
    b=26+11*np.cos(np.pi*(np.arange(n)+.5)/n)
    ps=np.arange(0,300.01,step)
    ts=np.arange(0,200.01,step)
    def shell(k):
        l=k*u
        t=k*np.sqrt(1-u*u)
        bias=.1078*(1+1.743*u*u)+.0563*(1+.625*u*u)*np.exp(-6.51*l)
        weight=(w*.5*bias**2*np.exp(-2*k*k)*np.sinc(2*ar*l/np.pi)*np.sinc(2*at*t/np.pi))
        return (np.cos(ps[:,None]*ar*l)*weight)@j0(t[:,None]*at*ts)
    rows=np.stack([shell(b0/(RD*hh)).ravel() for b0 in b])
    coeff=dct(rows,type=2,axis=0)/n
    coeff[0]*=.5
    h=moments(n,count).T@coeff
    fine=[RectBivariateSpline(ps,ts,r.reshape(len(ps),-1)).ev(d.p,d.t) for r in h]
    return d.D@(np.column_stack(fine)*((1+d.z[:,None])/(1+Z))**3.8)
def main():
    d=read()
    m=Metric(d)
    v=flux(d)
    finer=flux(d,112,160,.5,80000)
    early=Projection(d).apply()['full'][:,0]
    print('cycles all_cells fixed_mask_raw cleaned_gap nearer_gap convergence observed_dQ')
    near=Metric(d,25,12)
    full=np.linalg.cholesky(d.cov)
    from scipy.linalg import solve_triangular
    for a,b,j in zip(v.T,finer.T,orders):
        v0=m.clean(early-d.y)
        z=m.clean(b)
        err=norm(m.clean(a-b))
        assert err<.001
        print(j,*('%.7g'%k for k in [norm(solve_triangular(full,b,lower=True)),norm(m.white(b)),
                norm(z),norm(near.clean(b)),err,2*(v0@z)+z@z]),flush=True)
if __name__=='__main__':main()
