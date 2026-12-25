"""Simulated probabilities and exact envelopes. No physical measurements."""
from infer import blank,F,I,infer,law,counts,Inconclusive,Rejected
from math import isqrt,prod,ceil,factorial

W=2**30
def residence(U):
    # Midpoint rule in a/W on [1,8]. m = U - (U-1) S(t).
    # Floor each 1/sqrt(m) to 1e-13 using integers only.
    M=2**16
    S=10**13
    def term(i):
        n=8*(2*i+1)
        d=2*M+7*(2*i+1)
        g=U*d**5-(U-1)*n**3*(10*d*d-15*d*n+6*n*n)
        return isqrt(S*S*d**5//g)
    ramp=F(7*sum(term(i) for i in range(M)),M*S)
    error=F(57*7**3,24*M*M)
    h=1/I(U).sqrt()
    N=1+h+I(ramp-error,ramp+error+F(7,S))
    x,y=F(W-6,W)*h/N,F(W-6,W)/N
    assert x.h-x.l<F(2,10**8) and y.h-y.l<F(2,10**8)
    return (x.h+x.l)/2,(y.h+y.l)/2

def product(row):
    return [prod(p if bits&(1<<j) else 1-p for j,p in enumerate(row)) for bits in range(16)]

def templates(u):
    # Fixed gates with fixed, imperfect reporting. Cosine through order 48.
    b=[F(i,100) for i in (2,3,4,2)]
    sensitivity=[F(i,100) for i in (98,97,95,99)]
    # 3.141592653589793238 < pi < lower + 1e-18.
    p=F(3141592653589793238,10**18)
    def atan(n):
        a=sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(16))
        return a,a+F(1,33*n**33)
    l,h=atan(5)
    l2,h2=atan(239)
    assert p<16*l-4*h2<16*h-4*l2<p+F(1,10**18)
    assert F(5**49,factorial(49))<F(1,10**15)
    t=F(16,9)*p*p/u
    z=term=F(1)
    for j in range(1,25):
        term=-term*t/((2*j-1)*2*j)
        z+=term
    v=F(round((1-z)*10**13/2),10**13)
    a=[x+(y-x)*(v if j<2 else 1) for j,(x,y) in enumerate(zip(b,sensitivity))]
    return product(a[:2]+b[2:]),product(b[:2]+a[2:]),product(b)

def mix(x,y,tables):
    return [x*a+y*b+(1-x-y)*c for a,b,c in zip(*tables)]

def power(a,k):
    def enclose(r):
        q=k.denominator
        p=k.numerator
        scale=10**12
        f=int(float(r)**float(k)*scale)
        num,den=scale**q*r.numerator**p,r.denominator**p
        assert f**q*den<=num<(f+1)**q*den
        return I(F(f,scale),F(f+1,scale))
    return I(enclose(a.l).l,enclose(a.h).h)

def demo():
    rows=[]
    for u in [1,2,3,4]:
        if u==4:
            eps=F(10,10**6)
            first,a,b=[infer(pre,eps)[2] for pre in rows]
            zp,zq=first/a,first/b
            predicted=(zp*zp+zq*zq-1).sqrt()
            rival=zp+zq-1
            print('Before AB, square-root forecast',predicted,'log forecast',rival)

        x,y=residence(u)
        tables=templates(u)
        row=mix(x,y,tables)
        rows.append(row)
        a,b,r=infer(row,F(1,10**7))
        if u==4:
            observed=first/infer(row,eps)[2]
            print('AB observation',observed)
            assert observed.h<rival.l and observed.has(2) and predicted.has(2) and predicted.h<rival.l

        assert a.has(x) and b.has(y) and (r*r).has(F(1,u))
        print('U',u,'area weights %.6f %.6f'%(x,y),'raw lamp one %.6f'%sum(row[1::2]),'ratio',r)
    for e in [F(1,2),1,5,10,20]:
        ratios=[infer(row,F(e,10**6))[2] for row in rows]
        x,y,z,d1,d2=law(ratios)
        print('ppm',e,'log',d1,'root',d2)
        assert d2.has(0)
        assert d1.has(0)==(e==20)
        if e==F(1,2):
            for k in [F(19,10),F(21,10)]:
                g=power(z,k)-power(x,k)-power(y,k)+1
                print('exponent',k,'residual',g)
                assert (g.h<0 if k<2 else g.l>0)

    for e in [20,50,80,100,150,200]:
        t=F(e,10**6)
        ratios=[infer(row,t,blank(templates(i+1)[2],t))[2] for i,row in enumerate(rows)]
        x,y,z,d1,d2=law(ratios)
        print('blank ppm',e,'log',d1,'root',d2)
        assert d1.has(0)==(e>=150) and d2.has(0)

    return rows

def counterfeit():
    # Two different hidden populations. A shared dropout makes all 16 probabilities equal.
    # The third component emits the ordinary (all dark before reporting) law.
    a,b,c=templates(3)
    x,y=F(1,10),F(1,5)
    r,s=F(1),F(1,2)
    direct=mix(r*x,s*y,(a,b,c))
    reduced=[s*i+(1-s)*j for i,j in zip(b,c)]
    fake=mix(x,y,(a,reduced,c))
    assert direct==fake
    assert x/y==F(1,2)
    for d in [None,blank(c,F(0))]:
        lo,hi,q=infer(fake,F(0),d)
        assert q.has(1) and not q.has(F(1,2))
    print('Same 16 outputs, physical ratio 1/2 or 1, even with matched blanks')
    try:infer(c,F(1,10**6))
    except Inconclusive: pass
    else:raise AssertionError('zero contrast')
    try:infer([F(1,2),*([F(0)]*14),F(1,2)],F(0))
    except Rejected:pass
    else:raise AssertionError('positive cross covariance')
    print('Weak signal and sign rejection passed')

def design(rows):
    # Synthetic integer counts, no trial run. Check both interfaces.
    def roundrow(row,n):
        a=[int(p*n) for p in row]
        a[0]+=n-sum(a)
        return a
    for pilot,ncells,ppm,h in [(False,4,10,F(4)),(True,8,100,F(9,2))]:
        radius=F(ppm,2*10**6)-F(1,10**7)
        n=ceil(h/(radius*radius))
        print('Sufficient batches',ncells,'each',n,'total',ncells*n)
        data={}
        for u,(key,row) in enumerate(zip(('0','A','B','AB'),rows),1):
            data[key]=roundrow(row,n)
            if pilot:
                data[key]={'on':data[key],'off':roundrow(templates(u)[2],n)}
        counts(data,F(4,10**8),pilot)

if __name__=='__main__':
    design(demo())
    counterfeit()
    print('PASS')
