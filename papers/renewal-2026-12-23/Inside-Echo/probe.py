"""A lag sampled uniformly over one return. Finite-grid and continuous versions."""
from math import pi
import numpy as np
from scipy.integrate import quad
from fractions import Fraction as F
def coeff(r,x,fold=1):
    return np.cos(np.arange(1,r,2)*pi*x/r*fold).mean()
def score(r,f,fold):
    return r*coeff(r,f)*coeff(r,f,fold)
def run():
    print('r  grid/tick  same grid factor  base score  alias on grid  alias uniform  second moment')
    for r in [4,6,8,16]:
        for grid in [2,5]:
            fold=1+2*r*grid
            ticks=np.arange(r*grid)/grid
            x=np.mean([score(r,t,1) for t in ticks])
            y=np.mean([score(r,t,fold) for t in ticks])
            # Fourier series integrate with oscillatory quadrature for high frequencies.
            c=2/r*sum(quad(lambda t:coeff(r,t),0,r,weight='cos',wvar=j*pi*fold/r)[0]
                      for j in range(1,r,2))
            s=quad(lambda t:r*coeff(r,t)**2,0,r)[0]
            assert np.allclose([x,y,c,s],[1,1,0,r],atol=1e-11,rtol=0)
            print('%2d %7d %13d %13.6f %12.6f %12.6f %10.3f'%(r,grid,fold,x,y,abs(c),s))
    for r in [4,6,8,16,32]:
        for j in range(1,r,2):
            for k in range(-6,7):
                amp=quad(lambda t:coeff(r,t),0,r,weight='cos',wvar=(j+2*r*k)*pi/r)[0]
                assert abs(amp-(k==0))<1e-10
    print('Continuous score resolves individual windings k=-6..6 through r=32.')
    print('m  central guarantee        long-run mean     rival protocol mean')
    for m in [2,3,4,5,8,16]:
        print('%2d %16.6f %22.6f %21.6f'%(m,1-1/m**2,1-1/(2*m),(1+1/m)/2))
    # Completely rational check on near-ideal read example
    assert 1-(5*F(1,1000)+F(5,1000))/2==F(995,1000)
if __name__=='__main__':run()
