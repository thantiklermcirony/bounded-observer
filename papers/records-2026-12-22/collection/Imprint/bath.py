"""Radiation, expansion and calibration in the observer example."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Return-Field'))
import sky
import numpy as np
from math import sqrt,pi,sin,exp,log
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.constants import G,c,k as kb,hbar
A=.00080594
C=.00034124
w=1e-7
Y=10600
T=2.72548
B=.02237
NE=3.044
mpc=3.085677581491367e22
L=c/1e5
rho=pi**2/15*(kb*T)**4/(hbar**3*c**5)
OM=8*pi*G*rho/(3*(1e5/mpc)**2)
OR=OM*(1+7/8*(4/11)**(4/3)*NE)
def radii(rd=147.,ne=NE,ob=B,ct=C,at=A,yd=1060.):
    og=OM*(rd/L)**2
    r=og*(1+7/8*(4/11)**(4/3)*ne)
    b=ob*(rd/L)**2
    f=3*b/(4*og)
    def inv(u):
        return 1/sqrt(r+ct*u+at*u**4)
    def prop(u):
        return inv(u)/sqrt(3*(1+f*u))
    def integral(func,first=0.,last=1/yd):
        return quad(func,first,last,epsabs=2e-13,epsrel=2e-13)[0]
    late=integral(inv,1/yd,1)
    return [rd,og,r,b,ct/r,integral(inv,1/Y),integral(prop,1/Y),integral(inv),integral(prop),
            sin(sqrt(w)*late)/sqrt(w)]
def parameters(rd,ct=C,at=A):
    h=sqrt((at+ct)*(L/rd)**2+OR)
    return h*100,ct*(L/rd)**2-B

def proof():
    from fractions import Fraction as F
    m=10**11
    a=F('.00081')
    c=F('.00035')
    lo=F('4.9e-8')
    hi=F('1.3e-7')
    y=2000000
    eps=F('.015')
    assert a+2*c*y**3+hi*y**4<(eps*m)**2
    assert F('1.5')*(F(33,7)+F('12.5')*eps)<8*(1-F('2.36')*eps)
    # Integrated H/m in log y via sqrt of each term separately
    assert F('.03')**2>a and F('.027')**2>2*c and F('.000361')**2>hi
    assert 1415**2>y
    integral=(F('.03')*15+F('.027')*y*1415*2/3+F('.000361')*y**2/2)/m
    assert integral<F('.008')
    assert 1/((1-8*integral)*(1-F('2.36')*eps))<F('1.12')
    assert (1-8*integral)/(1+F('2.36')*eps)>F('.9')
    assert a/Y**3+F('1.12')*c<lo*Y
    assert F('1.12')*c/(lo*y)*100<F('.41')
    assert a+m*m/3<lo*(10*y)**4
    assert a+2*c*Y**3+hi*Y**4<(F('5e-7')*m)**2
    e=F('5e-7')
    assert 1/((1-80*e)*(1-F('2.36')*e))<F('1.00005')
    assert (1-80*e)/(1+F('2.36')*e)>F('.99995')
def table():
    return [radii(rd,ne) for ne in (0.,NE) for rd in range(135,161)]
if __name__=='__main__':
    proof()
    print('Photons and expansion (SI and physical densities)')
    print('rho_gamma %.10g omega_gamma %.10g omega_rel %.10g'%(rho,OM,OR))
    print('rd   R_gamma   R_total   C_b   equality_y    light_Y   sound_Y   light_all  sound_all  DM/d')
    for row in table():
        if row[0] in (135,140,147,150,155,160):print(' '.join('%.9g'%z for z in row))
        assert 4.9e-8<row[1]<=row[2]<1.3e-7 and row[6]<.96
    for ne in (0.,NE):
        d=brentq(lambda r:radii(r,ne)[8]-1,100.,205.)
        print('neff %.4f  d for fixed y_drag=1060 %.8f H0 proxy %.8f'%(ne,d,100*sqrt((A+C)*(L/d)**2+OM*(1+7/8*(4/11)**(4/3)*ne))))
        f=radii(147,ne)
        print('radiation/matter at Y %.8g; at 1060 %.8g'%(Y/f[4],1060/f[4]))
        print('relative H at Y %.8g'%sqrt(1+Y/f[4]))
    # Conservative upper sound distance across the full range, early field error included.
    U=1/1060
    V=1/Y
    low=4.9e-8
    cc=.00033*.99995
    F=3*.02237/(4*OM)
    u=np.linspace(V,U,100001)
    f=1/np.sqrt(3*(1+F*u)*(low+cc*u))
    max_s=(U-V)*f[:-1].mean()
    print('maximum sound from Y for C >=0.00033',round(max_s,7))
    assert max_s<.98
    for d in (135.,147.,160.):
        f=radii(d)
        print('rd %.1f DESI distance %.7g photon early fraction %.7g'%(d,
            sky.score(sky.trial((A,0,C,0,f[2],w))),f[1]*Y/(C+f[2]*Y)))
    print('all checks passed')
