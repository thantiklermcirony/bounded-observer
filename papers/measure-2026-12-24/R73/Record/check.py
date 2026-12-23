"""Two null records. Outward enclosures for the complete signal, clock and readout calculation."""
from flint import arb as A,ctx
ctx.prec=160
one=A(1)
qs=(1,0,-1,-2)
h=one/64
u0=A(3)/20
def sc(q,x):
    if q==0:return x,one
    if q==1:return x.sin_cos()
    b=A(-q).sqrt()
    return (b*x).sinh()/b,(b*x).cosh()
def turn(q,v,alpha):
    u=u0+h*v/(1+h/2)
    s,c=sc(q,u)
    sd,cd=sc(q,u-u0)
    X=-2*s*c*(alpha*h/2).sin()**2
    Y=s*(alpha*h).sin()
    prod=one
    for n in range(1,17):
        R=(1-q*(X*X+Y*Y)).sqrt()
        assert abs(X)<A('.01') and abs(Y)<A('.01')
        if n==8 or n==16:
            den=s*R+c*X
            assert den>0 and Y>0
            assert Y/den<A(".02")
            a=(Y/den).atan()
            if n==8:
                first=a
                rd=den
                z0=Y/den
            else:
                z1=Y/den
                rat=prod*rd/den*(one-z1**2/3).union(one)/(one-z0**2/3).union(one)
                return first,a,rat
        rho=(127+2*n)*one/(129+2*n)
        H=((one+R)/2).sqrt()
        C=(cd*(1+R)-q*sd*X)/(2*H)
        B=(one-rho**2*(1-C*C)).sqrt()
        g=(B+rho*C)/(2*H)
        if n>=8:prod*=g
        sd*=rho
        cd=(1-q*sd**2).sqrt()
        s,c=s*cd+c*sd,c*cd-q*s*sd
        pp=g*X
        Y*=g
        nc=(1-q*((sd+pp)**2+Y**2)).sqrt()
        X=cd*pp+sd*q*(2*sd*pp+pp**2+Y**2)/(cd+nc)
def box(q,m=32,na=2):
    out=[]
    for j in range(m):
        v=A('5.94')+A(2*j+1,1)*A('.12')/(2*m)
        for k in range(na):
            amp=A('.7')+A(2*k+1,1)*A('.6')/(2*na)
            a,b,r=turn(q,v,amp)
            if not out:out=[a,b,r]
            else:out=[p.union(t) for p,t in zip(out,(a,b,r))]
    return out
from math import prod
c=prod((128+2*n)*one/(129+2*n) for n in range(10,17))
d=2*one/147; e=2*one/161
K=d*(1-c)
L=d*(d/e*c**2-1)/2

# c transfers a unit offset from (10,8) to (17,1).
P=one/125
eps=A('0.00001')
eg=A('0.0000005')
J=2**16
def tail(p,tol):
    return A(J).sqrt()/((J//8)*(A.pi()*tol/p).sin())**8
def G(f):
    return f*(K+L*f)
def main():
    assert c<1 and c>A('.95') and L>0 and K>A('.00060')
    print("Clock transfer %.12f. Coefficients K %.12g L %.12g."%(float(c),float(K),float(L)))
    assert d/4<2*one/163
    r=A('.1')
    for q in qs:
        assert sc(q,u0+h*A('6.06')/(1+h/2))[0]<A('.25')
    assert h*A('6.06')/(1+h/2)+A('.25')*h*A('1.3')<r
    wave=sc(-2,r/2)[0]**2*2/e/4096**2
    assert wave<A("2.5e-8")
    assert G(one/4)+wave+eg<one/4000
    ea=4*P*(eg+A('2.5e-8'))/K+eps
    assert ea<A('.000038')
    print("Wave contamination <= 2.5e-8, reconstructed first turn error <= 3.8e-5.")
    ranges=[('.686','.717'),('.534','.558'),('.434','.459'),('.364','.391')]
    clean=[('.697','.705'),('.545','.547'),('.444','.449'),('.374','.381')]
    for i,q in enumerate(qs):
        a,b,r=box(q)
        assert a>A('.0024') and a<A('.0061') and b>A('.0009') and b<A('.0043')
        assert r>A(clean[i][0]) and r<A(clean[i][1])
        V=r*(1+A(0,eps)/b)/(1+A(0,ea)/a)
        assert V>A(ranges[i][0]) and V<A(ranges[i][1])
        first,last,_=turn(q,A(6),one)
        print('q=%2d  centre turns %.9f %.9f  ideal %s  with errors %s'%(q,float(first),float(last),clean[i],ranges[i]))
    for q in (0,-1,-2):
        assert turn(q,A(6),A('.7'))[1]<A('.0017')<turn(q,A(6),A('1.3'))[1]
    print('Common late angle 0.0017 attained by q = 0, -1, -2.')
    assert 8*(J//8-1)<J
    err=2*tail(P,eps)+tail(one/2000,eg)
    assert err**2<A('4e-18')
    print('Three Fourier read errors, combined norm %.6g and probability %.6g.'%(float(err),float(err**2)))
    b=one
    for n in range(10,17):
        z=one/(128+2*n)
        b*=1/(1-z*z)
    assert abs(b-c*c*d/e)<A('1e-42')
    assert abs(G(one/8)-one/8*K-L/64)<A('1e-42')
    print('Expansion excess factor %.12f; strict positivity tested.'%float(b))
    assert ((1+one/4)/2)**2/(one/4)==A(25)/16
    assert ((1+one/2)/2)**4/(one/4)==A(81)/64
    print('Two histories with equal total expansion: excess factors 25/16 and 81/64 tested.')
main()
