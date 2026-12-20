"""A focused positive-energy wave packet in d=3, m=c=hbar=1.
Moment evaluation in momentum space. Product Gauss quadrature is
checked at two orders. Transverse momenta are standard normal,
longitudinal momentum is Gaussian with mean T and variance T.
"""
import csv
import math
import numpy as np

def flight(T,order):
    # r^2 / 2 is exponential for two standard transverse Gaussians.
    x,w=np.polynomial.laguerre.laggauss(order)
    z,v=np.polynomial.hermite_e.hermegauss(order)
    w=w[:,None]*v[None,:]/math.sqrt(2*math.pi)
    w/=w.sum()
    p=T+math.sqrt(T)*z[None,:]
    r2=2*x[:,None]
    E=np.sqrt(1+p**2+r2)
    avg=lambda m:float(np.sum(m*w))
    price=avg(E)
    drift=avg(p/E)
    varV=avg(r2/E**2+(p/E-drift)**2)
    # Chosen spectral phase +T E/2 at launch. Position variance
    # at launch and reception matches exactly.
    width2=.5+1/(4*T)+(T*T/4)*varV
    lower=.5*T*avg(2/E+1/E**3)
    universal=T*(1+1/(2*price**2))/price
    assert width2>=lower-2e-9 and lower>=universal-2e-9
    return price,drift,width2,lower,universal,price*width2/T

def run():
    data=[]
    for T in (64,100,160,256,400,640,1024,1600,2560,4096,6400,10240,16384):
        ref=flight(T,32)
        alt=flight(T,48)
        diff=max(abs(i-j) for i,j in zip(alt,ref))
        assert diff<1e-8
        data.append((T,*alt,diff))
    with open("focus.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(['T','mean_energy','mean_speed','radius_squared','trace_lower',
                    'energy_lower','ratio','quadrature_error'])
        w.writerows(data)
    for t in (0,6,-1):
        print("Time %d  energy %.8f  speed %.11f  radius^2 %.9f  ratio %.9f"%
              (*data[t][:4],data[t][6]))
    e=.9**.5-.1**.5
    print("90 percent disk bound coefficient",e*e*(math.sqrt(1+e/2)-1)/8)
    assert 1<data[-1][6]<1.0002
    print('PASS  13 focused packets, two quadrature orders.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
