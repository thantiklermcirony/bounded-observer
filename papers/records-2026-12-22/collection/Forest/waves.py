"""A positive counterexample for all three widths, using no measured flux values."""
from project import *
import numpy as np
from scipy.special import roots_legendre, i0, i1
raw=np.loadtxt(root/'transfer.txt')
interp=CubicSpline(raw[:,0],raw[:,1::4])
centers=np.array([18.,24.,32.])
def targets(widths=(0.,.05,.10),order=80):
 t,w=roots_legendre(order)
 x=centers[None,None,:]*np.exp(np.array(widths)[:,None,None]*t[None,:,None])
 y=interp(x)
 return np.einsum('j,ijk->ik',w,np.log(abs(y[:,:,:,1]/y[:,:,:,0])))
def coefficients():
 w=np.array([0.,.5,1.])
 return np.linalg.solve(np.column_stack([1+w*0,w**2/3,w**4/5]),targets())
c=coefficients()

def patch(b,m):
    out=np.zeros_like(b)
    for idx,bc in enumerate(centers):
        sel=(b>bc*np.exp(-.14))&(b<bc*np.exp(.14))
        x=10*np.log(b[sel]/bc)
        h=c[0,idx]+x*x*(c[1,idx]+c[2,idx]*x*x)
        assert h.max()<0
        a=2*np.sqrt(-h)
        for _ in range(5):
            a-=(i0(a)-np.exp(-h))/i1(a)
        assert np.max(abs(np.log(i0(a))+h))<1e-12
        win=1-rise(abs(x),1,1.4)
        out[sel]=win*np.expm1(h+a*np.sin(m*np.pi*x))
    return out

def geometric(m,order=512):
    t,w=roots_legendre(order)
    b=centers[None,None,:]*np.exp(np.array([0.,.05,.1])[:,None,None]*t[None,:,None])
    a=np.log1p(patch(b,m))
    return .5*np.einsum('i,jik->jk',w,a)

def contribution(x,m,r):
    # Limited to the support of the changed spectrum. Use h/Mpc for k.
    k=x/(hh*RD)
    T=interp(x)[:,0]
    return AS*(x/(RD*.05))**(NS-1)*T*T*patch(x,m)*np.sinc(r[:,None]*k/np.pi)/x
def sphere(m,r):
    # Explicit degree sum as a check without the Euclidean radial approximation.
    q=np.arange(2,int(37/np.sqrt(W))+1)
    nu=(q+1)*np.sqrt(W)
    b=np.sqrt(nu**2-W)
    mask=b>15.
    b,nu,q=b[mask],nu[mask],q[mask]
    rho=r/(hh*RD)
    xi=np.sinc(rho[:,None]*nu/np.pi)/np.sinc(np.sqrt(W)*rho[:,None]/np.pi)
    return xi@(interp(b)[:,0]**2*AS*(b/(RD*.05))**(NS-1)*patch(b,m)/(q+1))
def main():
    print('relative geometric means, rows for 0, 0.05 and 0.10')
    for row in targets():
        print(*('%.8f'%k for k in np.exp(row)), 'ratio %.8f'%np.exp(row@[-.5,1.,-.5]))
    print('coefficients, rows for 0, 2 and 4')
    for row in c:print(*('%.10f'%k for k in row))
    assert abs(targets(order=160)-targets()).max()<1e-6
    b=np.linspace(15.,37.,100001)
    p0=AS*(b/(RD*.05))**(NS-1)*interp(b)[:,0]**2
    r=np.arange(20.,181.,2.)
    print('cycles minimum_multiplier maximum_multiplier max_Delta2 log_match_error max_abs_change_xi_sphere max_abs_change_xi_flat')
    for m in [1,2,4,8,16,32]:
        k=1+patch(b,m)
        err=abs(geometric(m)-targets()).max()
        assert err<1e-10 and k.min()>0
        xc=sphere(m,r)
        xf=np.trapezoid(contribution(b,m,r),b,axis=1)
        print(m,*('%.7g'%v for v in [k.min(),k.max(),max(k*p0),err,max(abs(xc)),max(abs(xf))]))
if __name__=='__main__':main()
