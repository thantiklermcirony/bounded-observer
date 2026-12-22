"""Rational finite-expansion bounds. Display only uses floating point."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def show(label,*numbers):
    print(label, " ".join("%.11g"%float(q) for q in numbers))


def bounds(h,m,g):
    beta=1/m**2
    a=1/(1-3*h)
    base=F('.134')
    k=base+beta*F('.5475')
    # First and second probe, early cross, signal, integrated energy.
    norms=[F(0),F(0)]
    lower=[F(0),F(0)]
    cross=signal=integral=F(0)
    d=1+a/4
    phi2=4*F(22,7)*d**3*8/105
    assert phi2<F('1.372')**2
    for i in (0,1):
        duration=F(1,16)
        for j in range(8):
            s=i+j*duration
            c=s+duration
            w=(duration-(F('.025') if j in (0,7) else 0))/F('.45')
            z=m*m*(3-s)**2
            lo=27*m*m*(1-z/8+z**2/192-z**3/9216)
            z=m*m*((3-c)**2-F('1.25')**2)
            hi=27*m*m*(1-z/8+z**2/192)
            den=lo-g*(base+beta*[F('.5475'),F('.09125')][i])
            assert den>0
            delay=c*c/2 if not i else c/2-F(1,8)+(c-1)**2/2
            r0=delay*F('1.01')
            rm=delay*F('1.23')
            U=1/(1-r0*(beta+rm)*g*g)
            M=rm*g*U
            # nonnegative rescaled massless kernel on positive arguments
            P=1+r0*g*M
            assert 1<U<F('1.09') and M<F('.141')
            b=F('.528')*w*P/den
            norms[i]+=b
            if not i:
                cross+=b*g*k/lo
            signal+=b*(M+beta*g*P)
            # Nonnegative pointwise test on every cell.
            coeff=3*a*a/(d*d)+m*m*a**3/2
            assert 1-1/(d*d)-coeff/16 > 0
            lowmult=(2-U)*(1-base*g/den)/hi
            lower[i]+=w*lowmult
            # Prefix free energy and mixed energy.
            free=a**6*(signal**2+norms[0]**2+(norms[1]+cross)**2)/2
            mix=a**3*(M*b/F('.528')+beta*F('.528')**2*w*P**2/(2*den**2*F('.45')))
            integral+=duration*free+mix
        if not i:
            integral+=free/2
        z=m*m*(3-i)**2
        lowtail=27*m*m*(1-z/8+z**2/192-z**3/9216)
        lower[i]=lower[i]*(1-F('.547')/d**2)-coeff*F('.0172')/lowtail
        if i:
            lower[i]-=F('1.372')*a**3*cross
    assert min(lower)>0
    e_min=sum(p*p for p in lower)/(2*phi2)
    e_max=free
    qlo=e_min-10*h*integral-14*h*h
    qhi=(1+16*h)*e_max+14*h*h
    show("m, E lower/upper, integrated energy",m,e_min,e_max,integral)
    show("raw tail and ratio brackets",qlo,qhi,qlo/(1+28*h)**2,qhi/(1-28*h)**2)
    assert e_max<F('.017') and integral<F('.116')
    return qlo/(1+28*h)**2,qhi/(1-28*h)**2


h=F(1,7500)
a=1/(1-3*h)
b=1/(1-6*h)
assert b < F('1.001') and (b-1)/h < F('6.01')
# The two mixture profiles, width variation bounded by a uniform distribution.
for mean,width,p,goal in ((F('.95'),F('.1'),5,F('.547')),
                         (F('.225'),F('.05'),3,F('.0172'))):
    var=width**2/12
    if p==5:
        assert F(3,5)*(mean**5+10*mean**3*var+5*mean*var*(width/2)**2)/mean**3<goal
    else:
        assert (mean**3+3*mean*var)/(3*mean)<goal

# Upper alternating and absolute series by parity, with geometric tails.
def series(z,start,step,power):
    from math import factorial
    def term(j):
        return z**j/(factorial(j)**power if power else factorial(2*j+1))
    n=start+10*step
    return sum(term(j) for j in range(start,n,step))+term(n)/(1-term(n+step)/term(n))

assert a**4*series((F('1.5')*a)**2*h*h,0,1,0)<F('1.01')
assert a**4*series((F('1.5')*a)**2*(F(4,9)*a+h*h),0,1,0)<F('1.23')
assert 8/b**3>F('7.8')
assert (3*b)**2*(F(4,9)*b+h*h)/4 < F('1.01')
for parity in (0,1):
    assert series(F('1.01'),parity,2,2)<F('1.27')
assert F('1.27')*(F('6.01')+4*h)<F('7.8')
# Dilation of a delay starting no earlier than 0, ending at 3.
# Average (1-2Ht)^-1 <= 1 + H*(3+t_start)*b.
# First probe starts by .5, hence the relative squared delay grows by < 7.02 H.
lag=F('3.5')*b
assert (2*lag+lag**2*h)<F('7.02')
delay=F(4,9)*9*F('7.02')/8
r=2*(F('7.8')+delay)
assert ((1+h*r)*(1+F('3.01')*h)*(1+F('.7')*h)-1)/h<28
assert ((1-h)**-7-1)/h<F('7.1')
assert (1+F('3.6')*h)**2*(1-h)**7>1
assert (1+F('3.01')*h)**2>=b
assert (1+F('2.51')*h)**2*(1-h)**5>=1
assert ((1+F('3.6')*h)*(F('.6')*F('.56')+F('6.5')*F('.505'))+F('3.6')*F('.216')+2*h)/8<F('.56')
# n>=2 massless tail contribution, |5 alpha|<=1.01
t=F('1.01')*(3*b)**2/20
assert F('1.01')*t/(1-t*h*h)<F('.55')
assert F('.55')*a**3*F('5.2')*4*F(22,7)/3<14
assert F('1.09')*F('6.3')*(F('.141')+4*F('.14')*F('1.09'))<F('5.2')
assert 1+24*h*b < F('1.01') and b**2<F('1.01')
assert (F('3.9')/(1+F('1.01')*h*F('4.5'))-a*(1+16*h))>F('2.7')
assert 4*a-1<F('3.1') and (4*b-1)*F('4.5')<16
assert (F('3.1')+F('.05')*a+6*a*(1+16*h))<10
assert (a**2-1)/h<F('6.1') and (a**3-1)/h<F('9.1')
assert F('6.1')*22+F('9.1')<145 and (1+F('.53')*a**3)/2+2*a*h<1
assert (F('.106')**2+2*F('.153')**2)*4*F(22,7)/3<F('.51')**2
assert F('.19')*600+10*F('.116')+16*F('.017')+14*h<120
assert (120+F('.017')*(56+784*h))/(1-28*h)**2<125
show("H max",h)
light=bounds(h,F(1,2),F('.135'))
heavy=bounds(h,F(2,3),F('.095'))
assert light[0]>F('.00468217') and heavy[1]<F('.00456876')
print("Both threshold tests passed.")
