"""Certified inequalities for Jacobi.md and finite matrix consistency checks.

No simulation of the nonlinear quantum system is performed.
"""
from fractions import Fraction as Q
from math import sqrt, pi
import numpy as np
from scipy.linalg import expm

PL, PH = Q('3.14159'), Q('3.14160')
A, B = 99999, 101600

def exponential(x, n=60):
    """Positive-power Taylor enclosure."""
    assert x >= 0 and n+2 > x
    y = z = Q(1)
    for j in range(1,n+1):
        y *= x/j
        z += y
    return z, z + y*x/(n+1)/(1-x/(n+2))

def exp_lo(x):
    return exponential(x)[0]

def exp_hi(x):
    return exponential(x)[1]

def check():
    assert Q(A)*exp_lo(Q('.016')) > B
    assert exp_lo(Q('2.08'))>8
    assert 8*exp_lo(Q('9.434')) > A
    assert exp_lo(Q('11.514')) > A
    ds = Q('.016')
    c = Q('1.003e6')
    assert 1 + B*Q('2.4e-8') < Q('1.00244')
    assert Q('1.00244')*(1+Q('1e-10'))*10**6 < c
    assert B*Q('125.001') < Q('1.3e7')
    assert B*Q('1.77e-5') < 2
    u = Q(52500)
    assert 2*B*42000/PL < u*u
    # H is monotone, H'(q)=2 e^(2q)/(1+e^(2q))^2 decreases for q>=1.
    a = exp_lo(Q(2))
    assert a>7 and 2*a/(1+a)**2 < Q('.211')
    assert 2*Q('.211')*Q('.015')==Q('.00633')
    beta = Q('2.27e-11')
    assert Q('1e-10')*(Q('.211')+Q('.015'))/Q('.999')<beta
    diag=Q('1e-10')/Q('.999')*u*(Q('.00633')*Q('1.3e7')+(2*Q('.211')+Q('.015'))*2)
    J = beta*(c*c+c*u)+diag
    comm=beta*c*u
    assert J**2+comm**2 < 26**2
    M=Q('.42')
    sup=Q('1.000001')+(ds+PH/A)*M
    assert 1+(Q('.53')/10**6)**2<Q('1.000001')**2
    assert 26*ds*sup < M and sup<Q('1.007')
    assert Q('1.000001')+M*(ds+Q('9.434')) < 5
    print('Read adjoint: combined curvature norm < 26, terminal-interval E < 0.42.')
    print('Backward free estimate at area 8: rms position < 5.')
    first, second = Q('4.1e-7'),Q('2.32e-12')
    assert PH**2/5+2*Q('.41')**2<second*10**12
    c1=Q('1.0001e6')
    assert 10**6+8*Q('2.3e-8')*10**6 < c1
    assert first*(c1+1000)/2<Q('.206')
    assert second*10**6/2+(second+first**2)*c1*1000<Q('.0025')
    ds1=Q('2.08')
    m=Q('.70')
    assert exp_hi(Q('.206')*ds1)*(M+Q('.0025')*ds1*(5+ds1*m)) < m
    assert 5+Q('1.2')*ds1*m<Q('6.75')
    assert (Q('1.65')-Q('1.25'))*(Q('1.65')-1)>Q('.25')
    assert Q('1.65')*m**2/(2*PL)<Q('.129')
    print('Variance / hbar beyond launch mode N < 0.129 / (1+N).')
    variance=(Q('.1')*Q('6.75')**2+Q('11.65')*m**2)/(2*PL)
    assert variance<Q('1.65')
    print('At launch: E < 0.70, rms position < 6.75, variance / hbar < %.6f'%(float(variance)+1.e-6))
    theta=Q('.53')
    err=Q('.0024384')
    assert B*Q('2.4e-8')==err
    assert B*Q('8.6e-6')-theta*(1+err)>Q('.30')
    assert B*Q('2.21e-6')-theta*(1-err)<-Q('.30')
    assert theta*(1+err)<Q('.532')
    z=Q('7.38')
    assert z*z*Q('.001')*Q('1.65')<Q('.30')**2 and 2*PL > Q('2.5')**2
    tail=1/(exp_lo(z*z/2)*z*Q('2.5'))
    assert tail<Q('1e-13')
    print('Comparison margin > 0.30. At hbar 0.001 and zero frequency 0.1: Gaussian tail < %.6g.'%(float(tail)*1.00001))

    local_variance=Q('.001')*(Q('1.65')+(1+theta**2/10**12)/(2*PL))
    zl=Q('7.05')
    assert zl*zl*local_variance<Q('.30')**2
    assert 1/(exp_lo(zl*zl/2)*zl*Q('2.5'))<Q('1e-12')
    print('At interior aperture ratio 1 the limiting Gaussian tail stays below 1e-12.')
    # Lower bound from the initial output zero momentum.
    assert 1+Q('.211')**2*Q('.015')**2<Q('1.01')**2
    assert Q('1.004e6')*Q('1.01e-10')<Q('.001')
    assert (theta/10**6+ds*(M+Q('.001')*Q('1.007')))/Q('.999')<Q('.007')
    assert (Q('1.3e7'))**2+2**2<Q('1.31e7')**2
    corr=Q('1.007')/Q('.999')*(Q('5e-13')*Q('1.004e6')+Q('1.01e-10')*(Q('1.31e7')+Q('1.004e6')))
    assert corr<Q('.002') and M/Q('.999')+corr<Q('.43')
    assert Q('5e-13')*Q('.007')+Q('1.01e-10')*Q('1.007')<Q('2e-10')
    lw=Q('1.1e-8')*(B-A)**3/(6*A)
    imp=100*Q('1.003')**2*(ds*Q('2e-10')+Q('1.0001')*(
        ds*(5000*Q('.007')*Q('1e-6')+Q('.211')*Q('.007'))+Q('1.007')*lw))
    imp+=200*Q('1.0001')*Q('1.003')*Q('.43e-6')*ds
    assert imp<Q('.0101')
    assert 1-Q('.007')-Q('.0101')*Q('11.514')>Q('.87')
    print('Output-adjoint log-velocity impulse < 0.0101. Mean launch coefficient above 0.87.')
    # Gaussian tail > phi(x)*x*(x*x+5)/(x**4+6*x*x+3).
    # The derivative of the difference has the sign of -24/(x**4+6*x*x+3)**2.
    # The difference tends to zero at positive infinity.
    assert Q('2.50664')**2>2*PH
    for f,root,target in [(Q(1),Q('2.50664'),Q('.06')),(Q('.1'),Q('7.92670'),Q('.0000005'))]:
        assert root**2 > 2*PH/f
        a=Q('.532')*root/Q('.87')
        bound=a*(a*a+5)/(a**4+6*a*a+3)/Q('2.50664')/exp_hi(a*a/2)
        assert bound>target
        print('hbar=1, zero preparation %.1f: weak-branch error above %.7g.'%(float(f),float(target)))

def oscillator_test(n):
    """Independent Hamiltonian and Bogoliubov time evolutions for a finite test potential."""
    count=3*(n+1)
    w=np.repeat(np.maximum(np.arange(n+1,dtype=float),1.),3)
    eye=np.eye(count)
    empty=eye*0
    J=np.block([[empty,eye],[-eye,empty]])
    G=np.diag(np.sqrt(w))
    Gi=np.diag(1/np.sqrt(w))
    S=np.block([[G,1j*Gi],[G,-1j*Gi]])/sqrt(2)
    # Use the explicit inverse on the quadrature columns.
    Sinv=np.block([[Gi,Gi],[-1j*G,1j*G]])/sqrt(2)
    gen=np.array([[0.,1.,-2.],[-1.,0.,3.],[2.,-3.,0.]])
    hess=np.array([[1.,.5,-1.],[.5,1.,.75],[-1.,.75,-2.]])
    x=np.arange(512)*pi/512+pi/1024
    basis=np.cos(np.arange(n+1)[:,None]*x)*sqrt(2/512)
    basis[0]/=sqrt(2)
    A=.08*np.kron((basis*(1-np.cos(x)))@basis.T,gen)
    V=.21*np.kron((basis*np.cos(2*x))@basis.T,hess)
    K=np.block([[-A,eye],[-np.diag(w**2)-V,-A]])
    D=-.5*(G@A@Gi+Gi@A@G)-.5j*Gi@V@Gi-1j*np.diag(w)
    T=-.5*(G@A@Gi-Gi@A@G)-.5j*Gi@V@Gi
    Kc=np.block([[D,T],[T.conjugate(),D.conjugate()]])
    assert np.linalg.norm(S@K@Sinv-Kc)<1e-10
    U=expm(.42*K)
    assert np.linalg.norm(U.T@J@U-J)<1e-10
    assert np.linalg.norm(S@U@Sinv-expm(.42*Kc))<1e-10
    # Forward covariance and backward Wronskian for the same projected momentum.
    probe=np.zeros(count*2)
    probe[count+2]=1
    cov=np.diag(np.r_[1/w,w])/2
    direct=probe@U@cov@U.T@probe
    zeta=np.linalg.solve(U,J@probe)
    reverse=zeta@J@cov@J.T@zeta
    assert abs(reverse-direct)<1e-11
    return np.linalg.norm(np.diag(w)@(S@U@Sinv)[:count,count:])

def main():
    check()
    checks=[(n,oscillator_test(n)) for n in (4,8,16,32)]
    print('Synthetic smooth coupling: canonical, oscillator and adjoint comparisons passed.')
    for row in checks:
        print('max mode %d, weighted antilinear block norm %.6f'%row)
    print('Clock test at x=pi/3: direct pi times mode sum minus log cutoff')
    for N in [32,1024,32768,262144]:
        n=np.arange(1,N+1)
        values=2*(np.cos(pi*n/3)**2)/n
        d=values.sum()-np.log(float(N))
        assert abs(d)<1
        print('%d %.6f'%(N,d))

if __name__=='__main__': main()
