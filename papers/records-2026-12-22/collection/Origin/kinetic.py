"""Kinetic.md, certified inequalities for the minimax state, plus free-shear examples."""
from fractions import Fraction as R
import math
def verify():
    # y_c / y_1, k_c/m, force, stretching, range
    m=10**11
    assert (1000**2/R('.66')) < 11**6
    assert 30*11*33*10**7/m<1.1
    assert 4+2*R('1.733')+R(18,m*m)<8
    assert (1+8+R('1.1')**2)/10**6<R('.000011')
    stretch=R('1.000001')
    assert stretch**2*(1-R('.34')/10**6)>1
    # N_s>=ln(1e3)/3 > 2. N_s<36.9 from e^3>20 and e^110.7>3.01e45.
    assert R(11,4)**6<1000
    assert sum(R(3)**j/math.factorial(j) for j in range(14))>20
    assert 20**36>4*10**45 and 36*stretch<37
    # L in (2,37). Small integration bounds.
    v=R('.000011')
    assert 4/stretch>R('3.99')
    assert 37*v/R('3.99')<R('.00011')
    assert 1/(1-R('.00011'))<R('1.00012')
    assert 37*v/R('3.99')*R('1.00012')<R('.00012')
    assert R('1.00012')**2/R('.99988')+R('1.00012')<R('2.01')
    assert R('1.00012')/R('.99988')<R('1.01')
    assert R('2.01')**2+R('1.01')**2<6
    assert R('.99988')/R('1.00012')>R('.999')
    assert (R('.999')/37)**2>v*6
    assert (1-R('.00012'))*2>R('1.99') and (1+R('.00012'))*37<38
    # rms bound, apply gain from X_c to Y, then the velocity projection
    f2=R('2.1e-49')**2*R('1.1')**3/1000*(38*(1+R('1.1')**2)
                   +10**6*(1+R('1.00012')**2)/R('1.99'))
    assert f2<R('8e-48')**2
    b=R('1.28')*R('8e-48')*(R('1.1')*m/10600)**2
    assert b<R('1.2e-33')
    assert (R('1.00012')/R('3.99')**2)*v<R('.00001')
def table():
    rows=[]
    for i in range(13):
        L=35.
        z=i/12
        # Normalization: hbar / (kappa a_c^3 H_c)=1. Slope is dQ/dz_physical.
        # Equal endpoints; later position rms halved; time-local round covariance.
        rows.append([z,math.hypot(1-z,z),math.hypot((1-z)/2,2*z),math.hypot(1,z*L)/math.sqrt(L)])
    return rows
if __name__=='__main__':
    verify()
    print('Kinetic estimates passed. Free shear L=35 only, rms relative to optimal endpoint.')
    print('fraction   minimax   halve late   round at late')
    for r in table():print('%.4f     %.6f  %.6f     %.6f'%tuple(r))
