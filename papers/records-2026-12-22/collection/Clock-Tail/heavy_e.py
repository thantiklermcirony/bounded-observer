"""Lower bound on the heavy design's limiting energy. Standard library only."""
from fractions import Fraction as F
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

N = 240                 # cells per unit for the slowly varying multiplier
SUB = 200               # subcells per cell for the one-dimensional factors
n = N*SUB
Q = 10**12
T = 10**24
pi = 3141592653589      # pi*Q rounded down


def ceil(a,b):
    return -(-a//b)


def check_constants():
    def atan(a,j):
        return sum(F((-1)**k,(2*k+1)*a**(2*k+1)) for k in range(j))
    assert F(pi,Q)<16*atan(5,14)-4*atan(239,15)
    assert 16*atan(5,15)-4*atan(239,14)<F(pi+1,Q)
    G,beta=F('.095'),F('2.25')
    lo=12*sum(F((-1)**k,factorial(k)*factorial(k+1)) for k in range(6))
    assert lo>F('6.9')
    assert F(1,8)*F('.0375')*F(4,9)+F(1,192)*F(4,9)**2*F('.0375')*(F(1,16)+F(4,3)) < F('.0022')
    assert F('1.18')*(F('.125')*F('.3125')+F('.625')*F('.078125'))<F('.105')
    assert F('1.18')*F('.125')*F('.078125') < F('.012')
    assert G*(F('.105')+beta*F('.3125'))<F('.08')
    U=1/(1-F('.75')*(beta+F('1.23')*F('.75'))*G**2)
    assert U<F('1.03')
    D=F('6.82')
    X=(F('.105')+beta*F('.235'))*G/D
    assert X*F('1.001')<F('.0089')
    assert X*F('.625')/F('6.9') < F('.00082')
    assert F('1.23')*U*(G*F('.125')+F('.00082')*F('.625')) < F('.017')
    assert 1+F('.5')*G*F('.017') < F('1.001')
    for delay,psi,E,fac in [('.125','.997','.012','.9968'),('.5','.988','.105','.9865')]:
        assert 1-F(delay)*G*(F('.017')+beta*G*U)>F(psi)
        assert F(psi)*(1-F(E)*G/D)>F(fac)
    assert F('1.001')*(1+(F('.105')+beta*F('.078125'))*G/D)<F('1.005')


def step(i,L):
    """Enclose Q*S(i/L). Use 80 terms of exp(d) for d<32."""
    if i<=0: return 0,0
    if i>=L: return Q,Q
    if 2*i>L:
        lo,hi=step(L-i,L)
        return Q-hi,Q-lo
    a,b=L*(L-2*i),i*(L-i)
    if a>=32*b:
        assert F(27,10)**32>Q
        return 0,1
    lo=hi=l=h=Q
    for j in range(1,81):
        l=l*a//(b*j)
        h=ceil(h*a,b*j)
        lo+=l
        hi+=h
    hi+=h  # subsequent ratios below 1/2
    return Q*Q//(Q+hi),ceil(Q*Q,Q+lo)


def profile(L,total):
    s=[step(min(i,total-i) if total==n//2 else n-i,L)
       for i in range(total+1)]
    return [(min(a[0],b[0]),max(a[1],b[1])) for a,b in zip(s,s[1:])]


def trig(freq,count,sine):
    """Left endpoints by a fixed-point complex rotation. freq in Q units."""
    d=freq*T//(Q*n)
    assert 0<d<=T//2000
    terms=[d**j//(T**(j-1)*factorial(j)) for j in range(1,7)]
    c=T-terms[1]+terms[3]-terms[5]
    s=terms[0]-terms[2]+terms[4]
    x,y=T,0
    vals=[]
    for _ in range(count):
        vals.append((y if sine else x)*Q//T)
        x,y=(x*c-y*s)//T,(x*s+y*c)//T
    return vals


def factors(weights,vals):
    """Four bounds per cell, for the positive and negative parts."""
    err=ceil(13*Q,n)+1000
    out=[]
    for a in range(0,len(weights),SUB):
        pl=ph=nl=nh=0
        for i in range(a,a+SUB):
            l,h=weights[i]
            v=vals[i]
            pl+=l*max(0,v-err)
            ph+=h*max(0,v+err)
            nl+=l*max(0,-v-err)
            nh+=h*max(0,-v+err)
        out.append((pl,ph,nl,nh))
    return out


def kernel(t,r):
    """12 times the Bessel series at z/4=((3-t)^2-r^2)/9."""
    a,b=(3*N-t)**2-r*r,9*N*N
    lo=hi=0
    for k in range(7):
        num,den=12*Q*(-a)**k,b**k*factorial(k)*factorial(k+1)
        if k<=5: lo+=num//den
        hi+=ceil(num,den)
    return lo,hi


def multipliers(i):
    out=[]
    for j in range(N//2):
        t=i*N+j
        row=[]
        for r in range(N):
            lo=kernel(t,r)[0]
            hi=kernel(t+1,r+1)[1]+12*22*Q//10000
            row.append(((9968 if i==0 else 9865)*Q**2//(10000*hi),
                        ceil(1005*Q**2,1000*lo),ceil(89*Q**2,10000*lo)))
        out.append(row)
    return out


def main():
    check_constants()
    sr=profile(n//10,n)
    st=profile(n//20,n//2)
    radial=[(i*l,(i+1)*h) for i,(l,h) in enumerate(sr)]
    Zup=F(4*(pi+1)*sum((i+1)**2*h for i,(l,h) in enumerate(sr)),Q**2*n**3)
    scales=[multipliers(i) for i in (0,1)]
    # Spatial weights carry one extra n from the factor r.
    denom=Q**5*n**3*F('.45')*Zup
    totals=[F(0),F(0)]
    print("Heavy m=2/3, radius-three radial sine expansion")
    print("Cells per unit",N,"subcells per unit",n)
    print("Mode     first lower      second lower     cumulative energy lower")
    for k in range(1,13):
        freq=k*pi//3
        omega=isqrt(freq**2+(2*Q)**2//9)
        R=factors(radial,trig(freq,n,True))
        cos=trig(omega,5*n//4+1,False)
        C=factors(st,[cos[abs(j-n//4)] for j in range(n//2)])
        X=factors(st,[cos[5*n//4-j] for j in range(n//2)])
        vals=[]
        for i in (0,1):
            low=high=leak=0
            for row,(a,b,c,d),(_,e,_,f) in zip(scales[i],C,X):
                for (l,h,z),(p,q,r,s) in zip(row,R):
                    low+=l*(p*a+r*c)-h*(q*d+s*b)
                    high+=h*(q*b+s*d)-l*(p*c+r*a)
                    if i: leak+=z*(q+s)*(e+f)
            val=max(0,low-leak,-high-leak)/denom
            totals[i]+=F(4*pi,3*Q)*val**2
            vals.append(val)
        print("%4d   %.10f     %.10f       %.12f"%(k,*vals,sum(totals)))
    print("Probe energy lower bounds %.12f %.12f"%tuple(totals))
    print("Strict lower bound in units of 1e-9",int(sum(totals)*10**9))
    assert sum(totals)>F('.00261376')


if __name__=="__main__":
    main()
