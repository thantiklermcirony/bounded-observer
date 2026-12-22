"""Reanalyse a published curve and stress-test the proposed spin reader.

The 128 ordinates are digitized from the cyan Data trace of Fig. 4(d) of
Haifeng Qiao et al., "Coherent Multispin Exchange Coupling in a Quantum-Dot
Spin Chain", Phys. Rev. X 10, 031006 (2020), doi:10.1103/PhysRevX.10.031006
(CC BY 4.0, https://creativecommons.org/licenses/by/4.0/).
Source for extraction: https://arxiv.org/pdf/2001.02277v2 page 5.
Coordinates were rescaled. These are published plot values, not raw shots.
"""
import sys
import numpy as np
from math import pi, sqrt, cos, sin
from fractions import Fraction as F

Y = np.fromstring("""
985.172 966.18 833.289 709.332 487.902 334.551 233.414 207.441
246.973 310.023 359.477 363.242 324.895 278.48 251.074 266.617
341.363 438.402 536.34 586.969 565.793 486.988 367.434 284.223
255.832 291.566 384.328 489.891 552.711 574.445 536.285 458.82
368.086 299.656 286.254 317.742 360.543 394.238 391.168 375.371
331.43 301.672 303.57 327.613 365.668 427.926 472.605 480.063
453.871 421.211 378.039 355.355 347.016 381.051 427.641 451.91
460.148 446.523 419.941 381.434 345.98 336.422 348.566 370.648
383.848 405.617 411.469 392.719 377.281 355.398 358.836 361.934
392.102 407.172 413.563 413.801 402.27 391.867 378.559 368.277
374.227 386.602 417.254 419.938 425.465 418.527 402.871 375.191
368.27 365.395 379.141 391.773 399.02 406.215 395.785 389.043
371.992 371.359 371.965 385.352 394.066 405.363 404.594 386.59
386.402 375.699 379.797 382.504 395.961 400.023 409.18 416.25
392.176 389.867 392.91 390.684 401.445 402.285 388.699 394.906
390.215 382.297 380.09 374.301 386.254 384.426 404.527 398.145
""",sep=' ')


def source_check():
    from pypdf import PdfReader
    from urllib.request import urlopen
    from io import BytesIO
    with urlopen('https://arxiv.org/pdf/2001.02277v2',timeout=30) as f:
        pdf=PdfReader(BytesIO(f.read()))
    pic=pdf.pages[4]['/Resources']['/XObject']['/Im8']['/Resources']['/XObject']['/Im4']
    path=pic.get_data().decode('latin-1').split('0.00392151 0.720703 0.792969 RG\n')[1]
    m=path.split('\nS\n')[0].splitlines()
    x,y=np.array([[float(z) for z in row.split()[:2]] for row in m]).T
    np.testing.assert_array_equal(Y,y)
    np.testing.assert_allclose(150*(x-4268.64)/(5098.54-4268.64),np.arange(128),atol=.003)
    print('PASS source PDF coordinates')


def spectrum():
    assert len(Y)==128
    p=.2+.8*(Y-170.672)/(1003.72-170.672)
    print('Fig 4(d), data only, published line cut. Right pair probabilities')
    print('t=0,7,19,127 ns',*(f'{p[i]:.5f}' for i in [0,7,19,127]))
    print('record bins MHz',1000/len(p))
    print('frequency bands MHz [20,50), [50,90), [90,125)')
    for n in [128,64]:
        for taper in ['flat','Hann']:
            w=np.ones(n) if taper=='flat' else np.hanning(n)
            power=np.abs(np.fft.rfft(w*(p[:n]-p[:n].mean()),n=100000))
            peaks=[(i+power[i:j].argmax())/100 for i,j in [(2000,5000),(5000,9000),(9000,12500)]]
            print(n,taper,*(f'{v:.2f}' for v in peaks))
    print('ideal 3-spin exchange gaps at equal nominal bonds (MHz)',35,70,105)


def rates(n,J,d):
    v=sqrt(J*J+(n*n-1)*d*d)/n
    f=(J/(n*v))**2
    return v,f


def clock(n,J,d):
    freq,F0=rates(n,J,d)
    angle=pi*freq/70
    if n==4:
        return F0*sin(6*angle)**2
    first=cos(6*angle)**2
    if n==3:
        return first*cos(3*angle)**2
    return first*F0*sin(3*angle)**2


def check_bounds(n):
    # Rational stress box relative to the target J0. These are design assumptions.
    u,d=F(1,100),F(3,100)
    scale=n*n-1
    e=u+scale*d*d/(2*(1-u))
    phase=(F(22,7)*e/n)**2 * (36 if n==4 else 45)
    loss=scale*(d/(1-u))**2 if n!=3 else 0
    loss=loss/(1+loss)
    assert phase+loss < F(1,50)
    return float(phase+loss)


def budget():
    print('MHz scale, J0=70. Ideal durations in ns',*(f'{k/(2*70)*1000:.6f}' for k in [6,3]))
    print('n J d frequency restore corrected_ratio joint_good')
    for n in [2,3,4]:
        for J,d in [(70,0),(80,0),(70,10)]:
            v,f=rates(n,J,d)
            assert abs(v*sqrt(f)/J-1/n)<1e-13
            print(n,J,d,*(f'{v:.7f}' for v in [2*v,f,v*sqrt(f)/J,clock(n,J,d)]))
        print('certified box failure upper bound',n,f'{check_bounds(n):.7f}')


def evolve(h,t):
    val,vec=np.linalg.eigh(h)
    return (vec*np.exp(-2j*pi*t*val))@vec.conj().T


def spin():
    # Full three-spin matrices, order 123, two incoming columns.
    s=np.array([0.,1.,-1.,0.])/sqrt(2)
    I=np.eye(2)
    singlet=np.outer(s,s)
    A=np.kron(I,singlet)
    B=np.kron(singlet,I)
    U=np.kron(I,s[:,None])
    S=np.eye(8).reshape(2,2,2,8).transpose(2,1,0,3).reshape(8,8)
    V=S@U
    K=A+B-np.eye(8)
    delta=A-B
    np.testing.assert_allclose(K@U,V/2,atol=1e-13)
    Z=np.diag([.5,-.5])
    z1=np.kron(Z,np.eye(4))
    z3=np.kron(np.eye(4),Z)
    z2=np.kron(np.kron(I,Z),I)
    X=np.array([[0.,1.],[1.,0.]])
    c=np.zeros((16,16));c[:8,:8]=np.eye(8);c[8:,8:]=S
    for n in [2,3,4,8]:
        a=1/n
        u=np.array([1.,0.])
        v=np.array([a,sqrt(1-a*a)])
        for J,d in [(70,0),(70,10),(80,-10)]:
            r,f=rates(n,J,d)
            H=(J+d)*np.outer(u,u)+(J-d)*np.outer(v,v)-J*I
            state=evolve(H,1/(4*r))@u
            assert abs(abs(v@state)**2-f)<1.e-12
    print('PASS crossed singlet prediction in four sizes')
    print('spin analogue at nominal t=1/(2 J0). All units MHz.')
    print('J d gradient common offset P(pointer1) P(1 and pair23) P(1 and full Bell return) crossed_no_pointer')
    for J,d,G,H,W in [(70,0,0,0,0),(70,10,0,0,0),(70,0,10,0,0),
                       (70,0,0,10,0),(70,0,0,0,35)]:
        D=J*K+d*delta
        field=G*(z1-z3)+H*(z1+z2+z3)
        t=1/140
        state=c@evolve(np.kron(X,D+W*np.eye(8))+np.kron(I,field),t)@c[:,:8]@U
        one=state[8:]
        P=np.linalg.norm(one)**2/2
        Y=np.linalg.norm(A@one)**2/2
        bell=abs(np.trace(U.T@one)/2)**2
        other=np.linalg.norm(B@evolve(-D+field,t)@U)**2/2
        if G==H==W==0:
            v,f=rates(2,J,d)
            np.testing.assert_allclose([P,Y,bell],np.array([1,f,f])*np.sin(2*pi*v*t)**2,atol=1.e-12)
        if H:
            assert abs(bell-cos(pi*t*H)**2)<1.e-12 and abs(Y-1)<1.e-12
        if W:
            assert P<1.e-12
        print(J,d,G,H,W,*(f'{x:.7f}' for x in [P,Y,bell,other]))


if __name__=='__main__':
    if '--source' in sys.argv:
        source_check()
    spectrum()
    budget()
    spin()
