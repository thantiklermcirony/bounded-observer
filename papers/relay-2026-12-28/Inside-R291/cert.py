"""Uniform certificates for two launch deadlines. Only integer arithmetic.
The coefficients came from grid fits with CVXPY/Clarabel. No optimizer
or grid sufficiency assumption is part of the certificates.

For f=exp(i tau x), p=sum a_k i^k T_k(x) on [-1,1] with real a_k,
symmetry reduces to [0,1]. Interpolation error between samples spaced
1/m is at most sup |(f-p)''|/(8m^2). Project on a complex direction
for the scalar remainder. Markov twice supplies k^4 for |T_k''|.
Equivalently use T_k'=k U_(k-1) and expand U_(k-1) as k exponentials
paired to cosines of order <k.

At rational nodes the polynomial uses exact integers. The phase uses
fixed-point Horner evaluation of Taylor through degree 150. Argument
error <1e-27 by Machin enclosure. The exponential moves by at most this.
Each component truncation below 1/Q contributes with accumulated bound
2 exp(19)/Q in vector norm. Taylor remainder <=19^151/151! for a real
argument. The sum of all errors here is below 1e-24.
"""
from math import factorial
from fractions import Fraction as F
Q=10**36
P=3141592653589793238462643383279
den=10**30
coeffs=[
  (4,10**6,[119884,-344165,-253063,311017,269679,-228485,-235958,101271,121454]),
  (6,10**8,[12906384,-25476356,-28516443,19439859,34701292,-4705834,
     -37196130,-18978201,23101426,38591485,13745709,-24003616,-41758717,
     -29165814,1527122,31431598,48497388,50862247,43231627,32561201,
     22552227,10345206])]

def atan_bounds(x):
    a=sum(F((-1)**k,(2*k+1)*x**(2*k+1)) for k in range(26))
    return a,a+F(1,53*x**53)

def phase(z):
    a,b=Q,0
    for j in range(150,0,-1):
        a,b=Q+(-z*b)//(j*Q),z*a//(j*Q)
    return a,b

def check(g,M,A,m,node,final):
    assert len(A) in (9,22)
    d=len(A)-1
    D=M*m**d
    zmax=0
    for i in range(m+1):
        y=g*P*i*Q//(den*m)
        assert 0<=y<19*Q
        re,im=phase(y)
        # u_k=m^k T_k(i/m)
        v,u=0,1
        x=[0,0]
        for k,c in enumerate(A):
            x[k%2]+=(-1)**(k//2)*c*u*m**(d-k)
            v,u=u,i if k==0 else 2*i*u-m*m*v
        zmax=max(zmax,(D*re-Q*x[0])**2+(D*im-Q*x[1])**2)
    assert zmax*10**10<(node*D*Q)**2
    bound=19**2+sum(F(abs(c)*k**4,M) for k,c in enumerate(A))
    err=F(node,10**5)+F(1,10**24)+bound/(8*m*m)
    assert err<F(final,1000),float(err)
    print(f"tau={g} pi, degree {d}, {m+1} nodes, amplitude < {final/1000:.3f}, "
          f"probability < {final**2/1000000:.6f}")

if __name__=='__main__':
    a,b=atan_bounds(5)
    c,d=atan_bounds(239)
    assert F(P,den)<16*a-4*d<16*b-4*c<F(P+1,den)
    assert 6*Q//den+1<Q//10**27
    assert F(2*3**19,Q)+F(19**151,factorial(151))+F(1,10**27)<F(1,10**24)
    check(*coeffs[0],4096,98510,986)
    check(*coeffs[1],8192,7210,74)
