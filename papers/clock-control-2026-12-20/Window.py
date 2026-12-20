"""Rational enclosure for the axial two-meter duration threshold. Standard library."""
from fractions import Fraction as Q
from math import comb, lcm, isqrt
from functools import reduce

if not __debug__:
    raise SystemExit("Enable Python assertions to run the certificate.")

N=160
SCALE=10**11
LO,HI=Q(2377,1000),Q(2378,1000)


def power_coefficients(D,imag):
    # cos(j theta0) and sin(j theta0)/sqrt(numerator(D)^2-denominator(D)^2)
    a,b=D.numerator,D.denominator
    seq=[Q(0),Q(1,a)] if imag else [Q(1),Q(b,a)]
    for _ in range(N+2):
        seq.append(2*Q(b,a)*seq[-1]-seq[-2])

    def value(j):
        return seq[abs(j)]/abs(j)

    A,B=3*D**3/4-D,D**3/4
    t,u=[1],[0,1]
    poly=[Q(0)]*(N+1)
    # Strip 2/pi from the kernel coefficients. It cancels the two moments.
    for n in range(N+1):
        if n%2==0:
            h=(A*(value(n-1)+value(n+1))+B*(value(n-3)+value(n+3)))*15*D**2/16
            if n==0:
                h/=2
            for k,d in enumerate(t):
                if d:
                    poly[k]+=h*d
        t,u=u,[-x+2*y for x,y in zip(t+[0,0],[0]+u)]
    return [x/4**i for i,x in enumerate(poly)]


def row(m):
    # Coefficients of x^p against U_(m-1), after removing powers of two.
    return [(p,comb(p,j)-(comb(p,j-1) if j else 0))
            for j,p in enumerate(range(m-1,N-1,2))]


def matrix(D,imag):
    a=power_coefficients(D,imag)
    den=reduce(lcm,[x.denominator for x in a])
    num=[int(x*den) for x in a]
    radical=(D.numerator**2-D.denominator**2) if imag else 1
    # Integrate both polynomials by exact integer moment contraction.
    out=[[0]*(N-3) for _ in range(N-3)]
    assert N%2==0
    for m in range(3,N):
        mid=[0]*(N-1)
        for p,b in row(m):
            for q in range(2+p%2,N-p+1,2):
                mid[q]+=b*comb(p+q,p)*num[p+q]*(-1)**q
        for n in range(m,N,2):
            if m+n>N+2:
                break
            raw=sum(b*mid[q] for q,b in row(n))
            k=isqrt((SCALE*raw)**2*radical//(den*den*m*n))
            out[m-3][n-3]=out[n-3][m-3]=k if raw>=0 else -k
    return out


def mul(A,B):
    Bt=list(zip(*B))
    return [[sum(x*y for x,y in zip(a,b)) for b in Bt] for a in A]


def linear(A,B):
    return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]


def sixth(R,C):
    # Frobenius norm squared of the cube, as a polynomial in the slope.
    out=[0]*7
    for parity in (0,1):
        r,c=([[v for v in row[parity::2]] for row in M[parity::2]] for M in (R,C))
        rr,rc,cc=mul(r,r),linear(mul(r,c),mul(c,r)),mul(c,c)
        coeff=[mul(rr,r),linear(mul(rr,c),mul(rc,r)),
               linear(mul(rc,c),mul(cc,r)),mul(cc,c)]
        flat=[sum(M,[]) for M in coeff]
        for i,P in enumerate(flat):
            for j,Q0 in enumerate(flat):
                out[i+j]+=sum(x*y for x,y in zip(P,Q0))
    return out


def certify(power,depth=0):
    # Strict positivity on [0,1] by coefficients in the Bernstein basis.
    # Recursion uses the power coefficients on each half separately.
    assert depth<25
    if all(sum(power[i]*Q(comb(k,i),comb(6,i)) for i in range(k+1))>0 for k in range(7)):
        return 1
    left=[x*2**(6-i) for i,x in enumerate(power)]
    right=[sum(comb(j,i)*left[j] for j in range(i,7)) for i in range(7)]
    return certify(left,depth+1)+certify(right,depth+1)


def finite(R,C,t):
    q=sixth(R,C)
    p=[int((SCALE*t)**6)*n-z for n,z in zip([1,0,3,0,3,0,1],q)]
    assert (SCALE*t).denominator==1
    return sum(certify([sign**j*v for j,v in enumerate(seq)])
               for seq in (p,p[::-1]) for sign in [-1,1])


def errors(D):
    # Squared norm tail of the two kernels taken together.
    return ((15*D**2/16)**2*Q(28,9)*16*(3*D**3/2-D)**2
            / (10*N**5*(1-Q(9,N**2))**2))


def evaluate(R,x):
    return Q(sum(a*b*t for a,row in zip(x,R) for b,t in zip(x,row)),
             SCALE*sum(a*a for a in x))


def certificate():
    total=Q(66,100000)
    for D in (LO,HI):
        e=errors(D)
        assert e < (total-2*Q(N,SCALE))**2
        print(f"D = {D}. Joint remainder below {float(total)} including entry rounding.")
        R,C=matrix(D,True),matrix(D,False)
        if D==LO:
            t=Q(9993,10000)
            leaves=finite(R,C,t)
            assert t+total<1
            print("All directions certified by sixth powers.",leaves,"intervals.")
            print("Upper bound including the tail:",t+total)
        else:
            x=sum(([a,0] for a in [10000,-1065,144,-45,22,-12,6,-3,1]),[])
            a,b=evaluate(R,x),evaluate(C,x)
            assert a>Q(94626,100000) and b>Q(32656,100000)
            lower=Q(10003,10000)
            assert a*a+b*b>(lower+total)**2
            print(f"Polynomial pulse coefficients before error: {float(a):.9f}, {float(b):.9f}.")
            print("Lower bound on combined ratio:",lower)
            # Finite example: v = 0.001, x=2v. cosh and cos series.
            # sinh(x)^2 - sinh(b*x)^2 - sin(a*x)^2
            # <= x^2*(1-lower^2)+2*x^4 for true normalized coefficients.
            assert a+total<1 and b+total<1
            x0=Q(1,500)
            assert 1-lower**2+2*x0**2<0
            print("Negative partial transpose certified at v = 0.001.")


if __name__=="__main__":
    certificate()
