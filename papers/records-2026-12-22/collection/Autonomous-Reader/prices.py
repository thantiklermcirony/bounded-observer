"""Rational bounds for the two clock charges. See Price.md."""
from fractions import Fraction as Q
def calc(m,G):
    b=1/m**2
    K=Q('.134')+Q('.5475')*b
    den0=27*m*m*(1-9*m*m/8+(9*m*m)**2/192-(9*m*m)**3/9216)-G*K
    assert den0>0 and Q('.625')/den0<G and Q('.625')*K/den0**2<1
    assert Q('.134')>Q('1.18')*(Q('.125')*Q('.75')+Q('.625')*Q('.125'))*Q('.625')
    N=8
    T1=T2=Tx=E=0;tl=[0,0]; pos=0
    for i in range(2):
        total=0
        for j in range(N):
            a=i+j*Q('.5')/N; c=i+(j+1)*Q('.5')/N
            def cdf(t):return min(max((t-Q('.025'))/Q('.45'),0),1)
            if j==0:w=cdf(c-i)
            elif j==N-1:w=1-cdf(a-i)
            else:w=(c-a)/Q('.45')
            total+=w
            arg=m*m*(3-a)**2
            v=27*m*m*(1-arg/8+arg*arg/192-arg**3/9216)
            arg=m*m*((3-c)**2-Q('1.25')**2)
            vh=27*m*m*(1-arg/8+arg*arg/192)
            den=v-G*(Q('.134')+b*[Q('.5475'),Q('.09125')][i])
            z=Q('.5')*c*c if not i else Q('.5')*c-Q('.125')+Q('.5')*(c-1)**2
            q=Q('1.23')*z
            H=1/(1-z*(b+q)*G**2)
            M=q*G*H
            P=1+z*G*M
            e=z*(b+q)*G**2*H
            assert den>=den0 and 0<v<vh and 0<e<1 and w>0
            u=Q('.528')*w*P/den
            E+=u*(M+b*G*P)
            if i==0:
                T1+=u
                Tx+=u*G*K/v
                pos+=u*G*K/v*Q('1.37')
            else:T2+=u
            tl[i]+=w*(1-e)*(1-Q('.134')*G/den)/vh
        assert total==1
    trial=1-Q('.56')/Q('1.25')**2
    num=[p*trial-Q('.018')*(3/Q('1.25')**2+m*m/2)/
         (27*m*m*(1-z/8+z*z/192-z**3/9216))-(pos if i else 0)
         for i,(p,z) in enumerate(zip(tl,[m*m*9,m*m*4]))]
    phi2=4*Q(22,7)*Q('1.25')**3*8/105
    assert phi2<Q('1.37')**2 and min(num)>0
    assert 1-1/Q('1.25')**2-(3/Q('1.25')**2+m*m/2)/16>0
    lower=sum(a*a for a in num)/2/phi2
    upper=Q('.5')*(E**2+T1**2+(Tx+T2)**2)
    print("m",m,"rounded projection lower %.8f %.8f   source norms upper %.8f %.8f %.8f %.8f"%
          tuple(map(float,[*num,E,T1,T2,Tx])))
    print("    frozen energy endpoints (rounded) %.9f and %.9f"%(float(lower),float(upper)))
    return lower,upper
assert Q('.528')**2*4*Q('3.14159')*Q('.95')**3/3>1
assert Q(3,5)*(1+Q('.9')**5)/(2*Q('.95')**3)<Q('.56')
assert (Q('.2')**3+Q('.25')**3)/(6*Q('.225'))<Q('.018')
low=calc(Q(1,2),Q('.135'))[0]
high=calc(Q(2,3),Q('.095'))[1]
assert low>Q('.004707') and high<Q('.004514')
# Explicit finite-amplitude continuity allowance
G=Q('.14')
d=(Q('6.3')*Q('5.2')+Q('3.15')*Q('2.6'))*Q('.776')
assert d<32
chi=Q('1.2')
psi=Q('1.3')
F=Q('1.09')+G*psi
J=G*chi+4*G*G*psi+Q('.141')+8*G*Q('1.09')
assert Q('.776')*J<psi and Q('.92')*F<chi
assert F*F+J*J<Q('2.2')**2
assert Q('1.03')**2*4*Q(22,7)*Q('1.01')**3/3 < Q('2.15')**2
assert (Q('2.15')**2/2)*(Q('5.2')**2+Q('2.6')**2)<79
D=Q('2.2')*Q('2.15')*32
assert D<152
lam=Q(1,10**6)
assert 2*low>Q('.097')**2 and 2*high<Q('.0951')**2
a=(Q('.097')-152*lam)**2/2
c=(Q('.0951')+152*lam)**2/2+79*lam
print("at lambda <= 1e-6: rounded lower for light %.10f and upper for heavy %.10f"%(float(a),float(c)))
assert a>Q('.00468') and c<Q('.00462')
assert Q('.00468')/(1+Q('.000096'))**2>Q('.00467')
assert Q('.00462')/(1-Q('.000096'))**2<Q('.00463')
