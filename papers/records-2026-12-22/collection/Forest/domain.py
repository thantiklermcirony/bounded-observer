"""An explicit change to global shell variances outside the accessible covariance region."""
import numpy as np
from scipy.integrate import quad
from transfer import A,C,R,W,RD,AS,NS
Y0=1.e6
J=3*C*Y0+4*R*Y0**2
indices=np.array([56920,75900,101200])
loss=np.array([.108,.498,.228])
def b(j):return np.sqrt(W*(j*j-1))
def seed(j):return -3*J/(2*b(j)**2+3*J)
def base(j):
    return AS*(b(j)/(.05*RD))**(NS-1)*seed(j)**2/j
def poly(j):return (j*j-1.)*(j*j-4.)
def hat(j):
    # Uniform box radius pi/20, convolved sixteen times on the circle.
    return np.where((j%20==0)&(j!=0),0.,np.sinc(j/20.)**16)
def profile(j,k):
    return (1-2*((j-k)%2))*j/k*(poly(j)/poly(k))*(hat(j-k)-hat(j+k))
def change(j):
    return -sum(e*base(k)*profile(j,k) for k,e in zip(indices,loss))
def kernel(theta,j):
    s=np.minimum(theta,np.pi-theta)
    return np.sinc(s*j/np.pi)/np.sinc(s/np.pi)*np.where(theta>np.pi/2,1-2*((j-1)%2),1)
def radius(y):
    return quad(lambda v:1/np.sqrt(A+C*v**3+R*v**4),y,Y0,
                points=[2,10,100,1000,10000,100000],epsrel=1.e-11)[0]
def tail(cut,k,d):
    u=float(cut-k)
    return (1+u/(k-2.))**d*(20/np.pi)**16/(15-d)/u**15
def main():
    for y in (1,0):
        D=radius(y)
        print('from Y=1e6 to y=%d radius %.9f diameter_angle %.9f'%(y,D,2*np.sqrt(W)*D))
    bound=1/np.sqrt(A)+2/np.sqrt(C)
    print('analytic all-time diameter bound %.9f support starts %.9f'%(2*np.sqrt(W)*bound,np.pi/5))
    assert 2*np.sqrt(W)*bound<np.pi/5
    print('j n b k_Mpc multiplier')
    for k,p in zip(indices,loss):
        t=1+change(k)/base(k)
        assert abs(t-(1-p))<1e-13
        print(k,k-1,'%.10f %.10f %.6f'%(b(k),b(k)/RD,t))
    print('effect on three-shell ratio %.9f'%((1-loss[1])/np.sqrt((1-loss[0])*(1-loss[2]))))
    assert all(np.max(abs(profile(np.array([1,2]),k)))==0 for k in indices)
    upper=(1+20/(min(indices)-2))**11
    print('uniform response bound %.9f  guaranteed positive factor %.9f'%(upper,1-upper*loss.sum()))
    assert upper<1.01
    cut=150000
    j=np.arange(3,cut+1)
    ratio=1+change(j)/base(j)
    assert np.min(ratio)>.15
    print('sample min max %.9f %.9f'%(ratio.min(),ratio.max()))
    for d in [5,9]:
        print('relative tail bound exponent',d,'%.6g'%max(tail(cut,k,d) for k in indices))
    # Spot checks of the normalized covariance changes for the potential and
    # its Laplacian. For the latter multiply variance by b_j^4.
    angles=np.r_[np.linspace(0,np.pi/5,129),np.pi]
    delta=change(j)
    for s in (0,4):
        mag=sum(loss*base(indices)*b(indices)**s)
        values=delta*b(j)**s/mag
        corr=np.array([kernel(t,j)@values for t in angles])
        print('derivative power',s,'local max %.5g antipode %.7f'%(max(abs(corr[:-1])),corr[-1]))
        assert max(abs(corr[:-1]))<1e-9 and corr[-1]>1
if __name__=='__main__':main()
