"""Interval certificate of a compact law. No optimizer is used for verification."""
from flint import arb as B, arb_poly, ctx
from pathlib import Path
from math import factorial,comb
from fractions import Fraction as F

ctx.prec=152
S=B('0.54')
h=B('0.00275')
p=8
r=B('0.083')
C=r+p*h
X=10000
N=32
EXTRA=18000
# Exact decimals from the model, including the radiation factor.
d=B('147.76460497')
W=B('1e-7')
Y=B(10)**6
R=B('2.4729027417213614e-5')*(d/B('2997.92458'))**2*(1+B(7)/8*(B(4)/11)**(B(4)/3)*B('3.044'))
J=3*B('0.00033987793462')*Y+4*R*Y**2

def a(k):
    b=B(k)**2-1
    return 3/(b+1)*(8/b)**(B(351)/20000)*((3*J+16*W)/(3*J+2*W*b))**2

def nodes():
    limit=X+N
    K=limit+EXTRA
    # Exact sign conventions, with ball enclosures of transcendental quantities.
    w=[C/B.pi()*(C*k).sinc()*(h*k).sinc()**p for k in range(K+limit+1)]
    coeff=[B(0)]*3+[a(k) for k in range(3,K+1)]
    A=arb_poly([-v for v in coeff[:0:-1]]+coeff)
    window=arb_poly(w[:0:-1]+w)
    result=A*window
    err=2*(h*EXTRA)**(-p)/(EXTRA*K)
    u=[result[2*K+limit+j]+B(0,err) for j in range(limit+1)]
    return u,err

def coefficients(u):
    x=[B(s) for s in Path(__file__).with_name('pulses.txt').read_text().split()]
    t=[C+i*(S-2*p*h-r)/(len(x)-1) for i in range(len(x))]
    def row(z):
        return [(v*z).sin() for v in t]
    f,g=row(1),row(2)
    def rhs(z,v):
        return -u[z]/(h*z).sinc()**p - sum(b*k for b,k in zip(x[1:-1],v[1:-1]))
    a1,a2=rhs(1,f),rhs(2,g)
    det=f[0]*g[-1]-f[-1]*g[0]
    assert not det.contains(0)
    x[0]=(a1*g[-1]-a2*f[-1])/det
    x[-1]=(f[0]*a2-g[0]*a1)/det
    assert sum(abs(q) for q in x)<7
    assert abs(det)>B(".001")
    return t,x

def correct(u,t,x):
    values=[B(0) for k in u]
    for angle,weight in zip(t,x):
        for j in range(1,len(u)):
            values[j]+=weight*(angle*j).sin()
    v=[b0+(h*j).sinc()**p*b1 for j,(b0,b1) in enumerate(zip(u,values))]
    for j in (0,1,2):
        assert v[j].contains(0)
        v[j]=B(0)
    return v

def product(poly,a,b):
    return [a*z+b*y for z,y in zip(poly+[0],[0]+poly)]
def stencil(n):
    # Homogeneous Bernstein numerator: t=v/(1+v).
    offsets=list(range(1-n//2,1+n//2))
    def basis(skip):
        cf=[1]
        for k in offsets:
            if k==skip:cf=product(cf,1,1)
            else:cf=product(cf,-k,1-k)
        return cf
    numer=basis(None)
    mat=[]
    for j,k in enumerate(offsets):
        den=factorial(j)*factorial(n-j-1)*(-1)**(n-j-1)
        mat.append([B(c)/den for c in basis(k)])
    return offsets,list(zip(*mat)),numer

def certificate(v):
    offsets,matrix,rest=stencil(N)
    bound=10*S**N/factorial(N)
    for k in range(X):
        samples=[v[k+i] if k+i>=0 else -v[-k-i] for i in offsets]
        sign=-1 if k==1 else 1
        for j,row in enumerate(matrix):
            # numerator vanishes at nodes 0, 1 and 2 by exact construction.
            if (j==0 and k<=2) or (j==N and k<=1):continue
            lower=(sign*sum(u*z for u,z in zip(samples,row))-abs(rest[j])*bound)/comb(N,j)
            assert lower>0,(k,j,lower)
            if k<3:assert lower>B("1e-9")
            if k>=3:
                # J(z) >= 10^-7/(1+z)^2 throughout this part.
                assert lower*(k+1)**2>B('1e-7'),(k,j,lower)

    print('Bernstein margins above 1e-9 at all non-forced coefficients on cells 0,1,2')
    print('J(z)*(1+z)^2 above 1e-7 from 3 through 10000')
def remote(X):
    # Uniform error bound for all z >= X. The last terms decrease by the
    # log derivative bound. Using 1/a(X) directly also covers all larger z.
    D=B(X)/10
    m1=B(2)/3*(1+8/(7*h))
    mass=lambda d:B(2)/3*(1/d+B(1)/8)/(h*d)**8
    far=4/(3*D*5)/(h*D*5)**8/a(X)
    pulse=7/(h*X)**8/a(X)
    large=7*m1/X/B('.9')**8+129*mass(D)+far+pulse
    assert large<B('.5')
    D=B(X)/20
    m2=B(2)/3*((1+1/h)**2+1/h+1/h**2/6)
    refined=30*m2/X**2/B('.95')**9+129*mass(D)
    refined+=B(7)/X*B(2)/3*(1+D/7)/(h*D)**8+far+pulse
    return large,refined

def main():
    u,err=nodes()
    t,x=coefficients(u)
    print('integer omitted tail below 1.2e-22, pulses',len(t),flush=True)
    assert err<B('1.2e-22')
    print('end coefficients',*(q.str(12,radius=False) for q in (x[0],x[-1])),flush=True)
    v=correct(u,t,x)
    assert max(q.rad() for q in v)<B('2e-20')
    print('integer radii below 2e-20')
    certificate(v)
    print('whole intervals certified',X,'nodes per interpolant',N)
    print('relative tail bounds above 10000 and 40000',remote(10000)[0].str(7,radius=False),remote(40000)[1].str(7,radius=False))
    assert remote(40000)[1]<B('.004')
    print('strictly positive quotient on the real line')
if __name__=='__main__':main()
