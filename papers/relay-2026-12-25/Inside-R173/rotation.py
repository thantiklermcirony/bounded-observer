"""Turn reconstruction and a rounded-table comparison. Published matter
phases from arXiv:2206.06696, Tables 1 and T1, supplemental Eq. 8.
"""
from math import cos, radians, sqrt
from statistics import mean, stdev
from itertools import product
import numpy as np


def line(A, W, u, path):
    return sum((u+W@((x+y)/2))@A@(y-x) for x,y in zip(path,path[1:]))


def cross(v):
    x,y,z=v
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0.]])


def geometry():
    A = np.array([[5,2,1],[2,4,-1],[1,-1,7.]])
    assert np.linalg.eigvalsh(A)[0]>0
    U=np.eye(3)
    T=np.zeros_like(A)
    x = np.array([.25,3.,-4.])
    for i,j in product(range(3), repeat=2):
        b,c=U[(j+1)%3],U[(j+2)%3]
        route=[x,x+b,x+b+c,x+c,x]
        assert line(A,np.zeros_like(A),U[i],route)==0
        T[j,i]=line(A,cross(U[i]),x,route)
        assert T[j,i]==-line(A,cross(U[i]),-x,route[::-1])
    assert np.array_equal(np.trace(T)*U/2-T,A)
    print('One-way turn response on unit coordinate squares (rows) per turn (columns)')
    for v in T:
        print(' '.join(f'{x:3.0f}' for x in v))
    print('All nine responses, reversals and translation controls passed.')


def study():
    # Use the displayed fits. The third sample on each axis used nominal 801 ms.
    rows = [
        ('X',4.0750,-1.7,.7,221.5702,[221.572,221.572,222.409,221.569,221.524,221.587]),
        ('Y',4.1251,-9.3,6.,221.5574,[221.545,221.548,222.389,221.584,221.557,221.559])]
    const = 14743247.08 * 9.809279 * 7.2921150e-5 * cos(radians(48.83587))/2
    print('Axis   Table eps   prose eps   reported   discrepancy (mrad, table / prose)')
    for mode in range(2):
        residuals=[]
        for axis,tilt,eps,other,reported,observed in rows:
            main = const*cos(radians(tilt))*.400002**3
            calc,alt = [main*(1-2*e*1e-6/3) for e in (eps,other)]
            assert abs(calc-reported)<3e-5 and abs(alt-reported)>3e-4
            if not mode:
                print(f'{axis}     {calc:.6f}  {alt:.6f}  {reported:.4f}     '
                      f'{1000*(calc-reported):+.4f} / {1000*(alt-reported):+.4f}')
            for i,fit in enumerate(observed):
                pred=(alt if mode else calc)*((.400502/.400002)**3 if i==2 else 1)
                residuals.append((fit/pred-1)*1e6)
        m,s=mean(residuals),stdev(residuals)
        print('Prose' if mode else 'Table', 'residuals X then Y (ppm)')
        print(' '.join(f'{x:+.1f}' for x in residuals))
        print(f'mean {m:+.2f} ppm   sample sd {s:.2f} ppm   sd/sqrt(12) {s/sqrt(12):.2f} ppm')
    print('Rounded inputs, common timing offset assumed, equal weights. No raw refit.')


if __name__=='__main__':
    geometry()
    study()
