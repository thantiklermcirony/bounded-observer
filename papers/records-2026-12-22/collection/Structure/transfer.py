"""Rational checks of constants and discrete modes. Charts also solve the slow ODE."""
from fractions import Fraction as Q
import math
from scipy.integrate import solve_ivp
A,C,w,m,Y=Q('0.00080594'),Q('0.00034124'),Q('1e-7'),10**11,10600
def strength(n): return (w*n*(n+2))**2*Y/(6*m*m*C)
def mode(b):
    n=int(math.sqrt(math.sqrt(6*m*m*float(C)*b/Y)/float(w)+1))-1
    assert strength(n)<=Q(str(b))<strength(n+1)
    return n
def series(b,a,terms):
    t=s=Q(1)
    for i in range(1,terms+1):
        t*=-3*b/(i*(a+2*i-2))
        s+=t
    return s
def curve(b):
    return float(series(Q(str(b)),5,19))
def slow(b):
    ac=float(A/C)
    def rhs(N,z):
        p,w=z
        r=1.5/(1+ac*(math.exp(N)/Y)**3)
        return [-p+r*w,(1-b*math.exp(-N))*p-r*w]
    res=solve_ivp(rhs,[0,math.log(Y)],[.6,.4],method='DOP853',rtol=1.e-12,atol=1.e-14,dense_output=True)
    assert res.success
    return res.sol
def rows():
    ref=slow(0)(math.log(Y))[0]
    ans=[]
    for j in range(121):
        n=mode(j/20) if j else 2
        b=float(strength(n))
        ans.append([n,math.sqrt(float(w)*n*(n+2)),b,curve(b),slow(b)(math.log(Y))[0]/ref])
    return ans

def certificate():
    u=Q('4e-13')
    E=Q('4.4e-7')
    assert (A+2*C)<(Q('.9999')*u*m)**2 and u**2*Y**3<E**2
    assert 1-3*E**2>Q('.9999')**2
    assert ((1/(1-Q(16,3)*E))/(1-Q('2.36')*E)-1)/E<8
    assert (1/(1-8*E)/(1-3*E**2)-1)*6/E<50
    assert 6/(1-8*E)/(1-3*E**2)<Q('6.01')
    assert 3*C*(1-8*E)/(A+C*(1-8*E))>Q('.89')
    assert Q(3,4)*8/(1-8*E)<7
    assert 6*Q('6.01')<Q('6.1')**2
    L=Q('6.1')
    i=1/(1-3*E/2)
    a=max(3*L/4,Q(9,2))*i
    assert 1+i*L/2<5 and 3+Q(9,2)*E*i<5
    b=Q('1.5')*5 + (L+3*Q('6.01')+3*(L+3*E))*i
    assert a+b<60
    assert (4+3*E)*Q('6.01')<Q('24.1')
    assert (2+2*E)*L<Q('12.3')
    M=Q('4.6')
    assert Q('6.01')/2+L/4<M
    deriv=(Q('3.1')+Q('1.5'))*M+Q('24.1')/2+Q('12.3')/4
    assert deriv<37
    assert 6+Q('6.01')+L/2+110*E<16
    assert 110+37+M*(16+6)<250
    assert Q(3,2)/(1+(A/C)*(Q(3,Y))**3)>Q('1.499')
    assert 4*Q('1.55')*Q('2.049')>Q('3.501')**2
    assert 2**10*3**11<Q('2.7')**20
    for G,limit in [(Q('2.7'),Q('.00056')),(1,Q('.00008'))]:
        coeff=M*E+G*250*2*E/3
        sup=G*(1+M*E)/(1-coeff)
        err=G*M*E+coeff*sup
        assert err<limit
        print('Propagator cap %.1f    exact-to-slow absolute error < %.8f'%(G,float(err)))
    assert 3*C/(2*A+5*C)>Q('.30')
    assert (1+A/C)*4/9<Q('1.23')**2
    d=Q('.60')*Q('2.7')*6*Q('1.23')/Y
    end=(Q(3,7)+Q(2,7))*Q('2.7')*6/Y
    drift=Q(2,7)*6*Q('2.7')*Q(3,4)*A/C/Y
    total=(d+Q('.00056'))/Q('.30')+end+drift
    assert total<Q('.008')
    print('Transfer ratio error < %.8f'%float(total))
    assert strength(2)<Q('1e-15')
    assert Q(30)**4*Y/(6*m*m*C)<Q('5e-10')
    assert (Q('.00008')+Q('5e-10'))/Q('.30')<Q('.00027')
    print('Wavenumbers <= 30: final contrast ratio error < 0.00027')
    print('Target   n          k_today     b_initial    formula      certified low   certified high')
    for x in (1,2,3,3.25,3.46,4,5.5,6):
        n=mode(x)
        b=strength(n)
        lo,hi=series(b,5,19),series(b,5,20)
        assert 0<hi-lo<Q('1e-19')
        if x<=3.25:assert lo>Q('.008')
        if x>=3.46:assert hi<-Q('.008')
        print('%5.2f %9d %12.5f %12.8f %12.8f %15.8f %15.8f'%(x,n,math.sqrt(float(w)*n*(n+2)),float(b),float(lo),math.floor((lo-Q('.008'))*10**8)/10**8,math.ceil((hi+Q('.008'))*10**8)/10**8))
    assert series(Q(13,4),5,19)>Q('.01163')
    assert series(Q(13,4),7,3)>Q('.13')
    assert Q(1,7)**2<4*Q(3,154)*Q(3,7)
    kernel=Q('3.6e-6')
    assert (1+8*E)<(1+kernel)**2*(1-8*E)
    assert (1-8*E)*(1+kernel)>1
    assert kernel*Q('.7')+(1+kernel)*Q('1.23')*Q('.000080001')<Q('.000102')
    x=Q('.000102')/Q('.4')
    y=Q('.00027')
    v=Q('.00055')
    assert (1+x)*(1+kernel)/(1-y)+Q('1e-9')<1+v
    assert (1-x)*(1-kernel)/(1+y)-Q('1e-9')>1-v
    assert Q('.808004')*(1+v)/(1-v)<Q('.809')
    assert Q('.808002')*(1-v)/(1+v)>Q('.807')
    print('First sign bracket and tracer velocity error budget passed.')
    print('Numerical slow-system cross-check')
    data=rows()
    assert max(abs(z[3]-z[4]) for z in data)<.0003
    print('121 examples. Maximum slow response minus formula in absolute value: %.7f'%max(abs(z[3]-z[4]) for z in data))
    print('Final cold potential for initial (0.6,0.4): %.9f'%slow(0)(math.log(Y))[0])
if __name__=='__main__':certificate()
