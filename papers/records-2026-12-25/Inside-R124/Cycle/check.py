"""R124 Cycle. Exact certificates, followed by finite synthetic replays."""
from fractions import Fraction as F
from math import isqrt, comb, pi, sqrt
import numpy as np

def sqrt_bounds(q):
    den=10**28
    z=isqrt(q.numerator*den**2//q.denominator)
    return F(z,den),F(z+1,den)

def moment(k,t):
    # q(1+x)=x^3 (1-x)^3 (2x-1)
    return sum(F((-1)**(j+k-i)*comb(3*k,j)*comb(k,i)*2**i,3*k+i+j+1)
               *t**(3*k+i+j+1) for j in range(3*k+1) for i in range(k+1))

def integral_bounds(sign,end):
    # Coefficients of (1+2*j*q)^(-1/2) have modulus at most 1
    n=12
    err=F(1,32)**(n+1)*F(32,31)
    z=sum(F((-sign)**k*comb(2*k,k),2**k)*moment(k,end) for k in range(n+1))
    a,b=sqrt_bounds(F(1,2))
    assert z>0
    return a*z-err,b*z+err

def tail(a,margin):
    # L=4. Delta=pi/2. M=2^20, n0=M^2. Use pi < 22/7.
    M=2**20
    return (F(11,7)/M)**2*(1+((a-1)/2)**2)/margin**2


def pressure():
    # Bernstein certificates on 16 rational subintervals.
    # All six degree-seven tests are affine in the signed modulation.
    def floor(coeff):
        b=[sum(coeff[i]*F(comb(j,i),comb(7,i)) for i in range(j+1))
           for j in range(8)]
        pieces=[b]
        for _ in range(4):
            split=[]
            for p in pieces:
                triangle=[p]
                while len(p)>1:
                    p=[(a+c)/2 for a,c in zip(p,p[1:])]
                    triangle.append(p)
                split.extend([[row[0] for row in triangle],
                              [row[-1] for row in reversed(triangle)]])
            pieces=split
        return min(map(min,pieces))
    def slope(z):
        # a*d/da in variable x=a-1.
        return [i*z[i]+(i+1)*(z[i+1] if i<7 else 0) for i in range(8)]
    def diff(x,y,k=1):
        return [k*a-b for a,b in zip(x,y)]
    for j in (-1,1):
        M=[1,0,0,-4*j,20*j,-36*j,28*j,-8*j]
        J=diff(M,slope(M),4)
        Q=diff(M,slope(M))
        B=diff(J,slope(J))
        lower=[floor(e) for e in (M,Q,diff(M,Q,3),J,B,diff(J,B,3))]
        assert min(lower)>0
        print('stress certificate %+d, positive floors x1000'%j,
              [int(1000*v) for v in lower])


def certificates():
    assert all(moment(k,F(1))==0 for k in range(1,14,2))
    tau=F(1,25)
    lo,hi=F(3934,10000),F(3937,10000)
    for sign in (1,-1):
        u,v=integral_bounds(sign,F(1,2))
        print('midpoint signed center %+d in [%.12f, %.12f] (rounded)'%
              (sign,float(tau+u),float(tau+v)))
        margin = u+tau-hi if sign==1 else lo-v-tau
        assert margin>F(5,10000)
    u,v=integral_bounds(1,F(1))
    assert (u,v)==integral_bounds(-1,F(1))
    print('terminal center %.12f (rounded)'%float(tau+u))
    assert tau+u>F(73,100) and tau+v<F(76,100)
    p=F(9801,10000)
    e=tail(F(3,2),F(5,10000))
    assert e<F(96,10**7) and p*(1-2*e)>F(98008,100000)
    print('midpoint tail <= %.12g, receiver gap >= %.12f'%(float(e),float(p*(1-2*e))))
    end=tail(F(2),F(3,100))
    assert end<F(32,10**10)
    print('unreturned spatial tag probability <= %.12g'%float(end))
    # Additional laps. Place the center at lap+0.396.
    assert 2+F(3,2)*(4+F(396,1000)-F(73,100))<8
    e=tail(F(8),F(2,1000))
    assert e<F(75,10**7)
    print('later lap tail <= %.12g, active probability >= %.12f'%(float(e),float(p*(1-e))))
    # Exact three-level recurrence for a separate constant material load.
    for n,m in enumerate((31,41,49),1):
        assert 720*n+241==m*m and m%2==1
    print('exact three-line recurrence: square roots 31, 41, 49 in common units')
    print('occupied lines',2*2**20-1,'smallest index',2**40-2**20+1)

def finite_gate():
    # Local scattering grid on a separate, small tag model. Reverse
    # the ordered collisions (including the sign of the rotation).
    L=4
    cells=7
    eye=np.eye(cells)
    active=eye.copy()
    gates=[]
    for a in range(4):
        for b in range(4,7):
            theta=(a+1)*(b-3)/24
            g=eye.copy()
            i=np.ix_([a,b],[a,b])
            g[i]=[[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]]
            active=g@active
            gates.append(g)
    for g in reversed(gates):
        active=g.T@active
    H=np.roll(np.eye(L),1,axis=0)
    W=np.kron(H,eye)
    U=W@np.kron(np.diag([1,0,0,0]),active-eye) + W
    assert np.linalg.norm(U-W)<1e-12
    assert np.linalg.norm(np.linalg.matrix_power(U,L)-np.eye(cells*L))<1e-12
    for n in range(-7,8):
        p=2*pi*n/L
        vec=np.kron(np.exp(1j*p*np.arange(L)),eye[:,0])
        assert np.linalg.norm(np.exp(1j*p)*U@vec-vec)<1e-12
    print('12 collisions and inverse, 4-lap reset, 15 boundary eigenvectors checked')

def chord():
    # Small replay checks adjacent-coefficient bound for curved phases.
    L=4
    M=256
    indices=np.arange(-M,M+1)
    n0=M*M
    h=2*pi/L
    P0=h*n0
    c=np.cos(pi*indices/(2*M))/sqrt(M)
    c[0]=c[-1]=0
    assert abs(c@c-1)<1e-14
    for A in (1,1.5,2,8):
        # A constant history mu=P0, centered quadratic remainder.
        u=indices/n0
        D=2*P0*(A-1)*(-u**2/(2*sqrt(2)*(np.sqrt(2+u)+sqrt(2))**2))
        z=c*np.exp(-1j*D)
        cost=np.sum(abs(z[1:]-z[:-1])**2)
        bound=(pi/(2*M))**2+(h*(A-1)/(2*M))**2
        assert cost<=bound+1e-14
        grid=np.arange(4096)/4096
        packed=np.zeros(4096,complex)
        packed[indices%4096]=z
        dens=abs(np.fft.ifft(packed))**2*4096
        distance=L*np.minimum(grid,1-grid)
        assert abs(dens.sum()-1)<1e-13
        assert abs(dens@(4*np.sin(pi*grid)**2)-cost)<1e-13
        assert dens@(distance**2)<=(L/4)**2*cost+1e-14
        print('small clock A=%3.1f   adjacent cost %.9g   bound %.9g'%(A,cost,bound))

if __name__=='__main__':
    pressure()
    certificates()
    finite_gate()
    chord()
