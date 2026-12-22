"""Constant checks for Shear.md. Standard library only. Run with assertions enabled."""
from fractions import Fraction as Q
from math import factorial

A, C, s = Q('.00080594'), Q('.00034124'), Q('1e-7')
Y, m = 10600, 10**11
eps, jerr, eta = Q('3e-7'), Q('4e-6'), Q('4.4e-7')
rmin, dmin, oc = Q('.89'), 1-3*eta/2, Q('.9999')
T = Q('1.000001')


def exp_lo(x):
    return sum(x**j/factorial(j) for j in range(24))


def exp_hi(x):
    return exp_lo(x)+x**24/factorial(24)/(1-x/25)


def homogeneous():
    assert exp_lo(Q('9.27'))>Y and Q('3.05')**2>Q('9.27')
    assert (A+C*Y**3*(1+jerr)) < (m*eps)**2
    assert 3*C*(1-jerr)/(A+C*(1-jerr))>rmin
    assert 1+A/C+jerr<Q('1.84')**2
    assert (1+A/C+jerr)/(1-jerr)<Q('1.84')**2
    assert Q('1.84')**3<Q('6.3') and Q('1.84')*2/3<Q('1.23')
    # Low-frequency regime, xi <= 2.
    delta=Q('6.01e-7')
    assert 2*eps/oc**2<delta
    lam=Q('3.01e-7')
    assert delta/(2*dmin**2)<lam
    assert 2+3*eta+2*(3+Q('4.5')*eta*(1+eta/2)/dmin)<Q('8.1')
    l=Q('2e-6')
    assert (2+Q('8.1')/2)*lam<l
    assert 4*delta/dmin**2<Q('2.5e-6')
    assert 4/(3*(1-jerr)*oc**2*dmin**2)<2
    rate=max((1+Q('2.5e-6'))*exp_hi(2*l)-1,3*(exp_hi(2*l)-1))
    assert exp_hi(10*rate+l)<Q('1.001')
    assert 1/((1-jerr)*oc**2*dmin**2)<Q('1.001')**2
    # High-frequency regime, xi >= 2.
    assert 1+3*eps<T
    assert Q('4.5')*eps<Q('2e-6')
    assert Q('1.5')*T**2*(1+jerr)/(1-jerr)<Q('1.50002')
    assert eps/2<Q('.000388')**2
    gamma=10*Q('2e-6')+Q('1.50002')*(1+4*Q('.000388'))
    assert exp_hi(gamma)<Q('4.5')
    assert 3*(Q('4.5')*T)**2<Q('7.8')**2
    assert Q('1.415')**2>2 and Q('1.733')**2>3
    assert Y<103**2 and eps*103<Q('.0056')**2
    factor=Q('7.8')*(1+Q('.0056')*Q('1.415'))
    assert 3*(1+jerr)*(T*factor/2)**2<7**2
    assert (factor/(dmin*oc))**2 < rmin*Q('8.5')**2
    assert Q('1.001')*Q('15.5')<16
    assert 2/(Q('1.84')*eps)>3500000
    print('Per unit impulse, any nonzero output: |P| < 16, |V| < 16 once xi <= 2.')
    # Wavenumber band.
    assert 30**4*Y/(m*m*C)<Q('.000051')**2
    corr=(Q('4.6')+Q(500,3))*eta+Q('5e-10')
    assert (corr+7*eta)/(1-corr)<Q('.00009')
    assert eta/(2*dmin)<Q('2.21e-7')
    assert (4*eta**2+delta/rmin)/dmin**2<Q('6.8e-7')
    assert (4*eta**2+30**2*Y**2/(m*m*oc**2*rmin))/dmin**2<Q('1.3e-11')
    band=Q('1.001')
    Wmax=1+Q('1.23')*16
    assert Wmax<=Q('20.68')
    zeta=Q('6.3')*(16+Wmax)/3500000 + Q('2.52')*16*Q('9.01e-7')
    assert zeta<Q('.00011')
    assert Wmax+9*zeta+3*Q('2.21e-7')*16<21
    assert Wmax+(3*Q('1.733')*Q('7.8')*Y+9*Wmax)/3500000<21
    zb=Q('2.52')*band*(Q('2.21e-7')+Q('1.3e-11'))
    assert zb<Q('6e-7')
    assert band+Q('1e-9')+9*zb+3*Q('2.21e-7')*band<Q('1.002')
    assert (2+(Q('8.1')+Q('6.01')+3)/2)*Q('5.2e-12')*band+Q('9e-10')*band<Q('1e-9')
    print('Per unit impulse, divergence / (H K): below 21 overall and 1.002 for b <= 30.')


def endpoint(y, limits):
    H2=A+C*y**3*(1-jerr)
    h=Q('.04722') if y>1 else Q('.03387')
    assert H2 > h*h
    g=2*s/(3*C*y*(1-jerr))
    e=s*y*y/H2
    # Flux and reconstructed speed.
    db=900*y*y/(2*h*oc*m*dmin)
    qb=2/rmin*(3*Q('1e-9')+db*Q('.60009'))
    ql=2/rmin*(3*37+Q('1.001')*16)
    qh=2*Q('7.8')*Y/Q('.943')+2*Q('20.68')
    assert qb<Q('3.5e-7') and ql<287 and qh<176000
    assert Q('.943')**2<rmin
    assert 50000**4*y < 4*m*m*C
    assert Q('.000547')**2<3*s
    flux=s*y/h*max(qb/Q('.000547'),ql/30,qh/50000)
    speed=s*y/h*max(Q('1.002')/Q('.000547'),Q(21,30))
    rewind=Y*s/(Q('2.5')*h)
    vals=[16*g,Q('.60009')*g,21*e,Q('1.002')*e,flux,speed,
          Q('1.002')*rewind,Q('.60009')*Q('1.23')*rewind]
    print(f'y={float(y):.2f}. Bounds per unit integrated source, then at E=.01 and speed cap=.1')
    for tag,val,bound in zip(('density all', 'density b<=30', 'expansion all',
                              'expansion b<=30', 'energy flux all', 'divergence speed all',
                              'rewound band speed', 'P-only band impulse'), vals, limits):
        assert val<Q(bound),(tag,float(val),bound)
        print(f'{tag:24s} < {bound:11s}   < {float(Q(bound)*Q(".0405")):.8g}')


if __name__=='__main__':
    homogeneous()
    endpoint(Q('1.61'),['.00195','.000073','.00245','.000117','.000033','.00625','.00901','.00664'])
    endpoint(Q(1),['.00313','.000118','.00184','.000088','.000029','.00542','.01255','.00925'])
