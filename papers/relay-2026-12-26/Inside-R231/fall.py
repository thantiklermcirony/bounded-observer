"""Exact radial tests and finite proper-time averages for the dust construction."""
from fractions import Fraction as F
from itertools import product
from math import pi, cos, sin, fsum


def contractions(r, z, c0=0, c2=0):
    # Change the second radial derivative of the inverse metric's 00 or 22
    # component in a normal frame. R_{i1i1} changes by +c_i/2.
    sec={(0,1):2*z-r/2+c0/2, (0,2):-z, (0,3):-z,
         (1,2):z-r/2+c2/2, (1,3):z-r/2, (2,3):-2*z}
    sig=(1,-1,-1,-1)
    ric=[sum(sig[j]*sec[tuple(sorted((i,j)))] for j in range(4) if j!=i)
         for i in range(4)]
    R=sum(x*s for x,s in zip(ric,sig))
    Q=sum(x*x for x in ric)
    G=4*sum(x*x for x in sec.values()) -4*Q+R*R
    return R,Q,G


def bc(m,r,z):
    R,Q,G=-r,r*r,48*z*z-16*z*r
    i,j,k=m
    a=i*R**(i-1)*Q**j*G**k if i else 0
    b=j*R**i*Q**(j-1)*G**k if j else 0
    c=k*R**i*Q**j*G**(k-1) if k else 0
    return -a+8*z*c, a-r*b+4*z*c


def check_radial():
    # All monomials through degree three in R,Q,G except 1,R,G.
    cols=[m for m in product(range(4),repeat=3) if sum(m)<=3 and
          m not in [(0,0,0),(1,0,0),(0,0,1)]]
    basis={}
    for i,j in product(range(1,8),repeat=2):
        r,z=F(i),F(j,5)
        assert contractions(r,z,F(),F())==(-r,r*r,48*z*z-16*z*r)
        for da,db,want in [(1,0,(-1,0,8*z)),(0,1,(1,-r,4*z))]:
            up,lo=[contractions(r,z,F(k*da),F(k*db)) for k in (1,-1)]
            assert tuple((a-b)/2 for a,b in zip(up,lo))==want
        for channel in range(2):
            # Difference from a fixed positive density at the same z.
            row=[bc(m,r,z)[channel]-bc(m,F(1),z)[channel] for m in cols]
            for idx,v in enumerate(row):
                if not v:continue
                if idx not in basis:
                    basis[idx]=[x/v for x in row]
                    break
                row=[x-v*y for x,y in zip(row,basis[idx])]
    assert len(basis)==len(cols)==17
    print('49 dust frames and 98 principal contractions checked.')
    print('Cubic columns other than constant, R, G. Exact rank',len(basis))


def integrate(k,phases,steps,tag):
    n=2*pi*k
    eps=n**(-.5)
    mass=[]; inv=[]; pred=[]; pm=[]
    minp=1.
    for i in range(k*phases):
        q=1+(i+.5)/(k*phases)
        s=sin(n*q)
        c=cos(n*q)
        radial=sin(pi*(q-1))**2
        radialp=pi*sin(2*pi*(q-1))
        b,bp,bpp=eps*s/n,eps*c,-n*eps*s
        eta,etap=.5+tag*eps*c,-tag*n*eps*s
        assert 0<eta<1
        for j in range(steps):
            t=1+(j+.5)/steps
            gate=sin(pi*(t-1))**2
            W=gate*radial
            Wp=gate*radialp
            u=t-b
            p=1-2*q*bp/(3*u)
            minp=min(minp,p)
            pp=-2*((bp+q*bpp)/u+q*bp*bp/u**2)/3
            A=u**(2/3)*p
            rho=4/(3*u*u*p)
            theta=2/u+2*q*bp/(3*u*u*p)
            rhop=rho*(2*bp/u-pp/p)
            # Use a single exact spatial integration by parts before quadrature.
            L=W*eta*(2*theta**2*rho-1.5*rho*rho)
            L-=2*rhop*(Wp*eta+W*etap+W*eta*rhop/rho)/A**2
            inv.append(q*q*L)
            mass.append(q*q*W*eta)
            r=4/(3*t*t)
            D=2*q*r/(3*t)
            pred.append(-q*q*W*(D/2+tag*r)*D/(r*t**(4/3)))
            pm.append(q*q*W/2)
    assert minp>.6
    return fsum(inv)/fsum(mass)/n, fsum(pred)/fsum(pm)


if __name__=='__main__':
    check_radial()
    print('Cycles, material R^2 energy divided by angular frequency')
    print('Columns: equal sampling, positive density tag, negative density tag')
    for k in (4,16,64,256):
        rows=[integrate(k,16,24,t) for t in (0,1,-1)]
        coarse=[integrate(k,12,16,t) for t in (0,1,-1)]
        assert max(abs(x[0]-y[0]) for x,y in zip(rows,coarse))<.0003
        print(k,*(f'{row[0]:.6f}' for row in rows))
    print('Limit',*(f'{row[1]:.6f}' for row in rows))
    assert rows[0][0]<0 and rows[1][0]<0<rows[2][0]
    assert max(abs(x-y) for x,y in rows)<.01

