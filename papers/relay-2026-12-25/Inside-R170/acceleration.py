"""R170 accelerated probe. Exact algebra except explicitly marked numerical checks."""
from fractions import Fraction as F
from itertools import permutations
from math import cosh, sinh, exp, sqrt, isclose


def series(a, b, n):
    """Product of two Taylor series through order n."""
    return [sum((a[i]*b[j-i] for i in range(j+1)), F(0)) for j in range(n+1)]


def power(a, p, n):
    """Rational power of a series with constant coefficient one."""
    assert a[0] == 1
    b = [F(1)]
    for k in range(1, n+1):
        b.append(sum(((p*j-(k-j))*a[j]*b[k-j] for j in range(1, k+1)), F(0))/k)
    return b


def local_stationarity():
    # In the basis V,V', N(1,y) has N''=-k, N'''=2*k*alpha.
    # Mean chord divided by step has transverse coefficient of order h^2.
    for k in (F(1), F(5,3)):
        for a in (F(0),F(-1),F(7,3)):
            for da in (F(-2),F(1,2)):
                x2,x4=k/24, (k*k+2*k*da+k*a*a)/1920
                y2=a/24
                c4=x4-k*y2*y2/2
                assert c4 == k*(k+2*da-F(2,3)*a*a)/1920
                assert x2 > 0

    # For F(s)=0.5/(1-s^2)+0.5/(1-s^2/9), compute derivatives of
    # Q=1/F about two centers. After forcing the leading acceleration
    # coefficient k=1, b=3*alpha' - alpha^2 would have to be constant.
    ans=[]
    for x in (F(0), F(1,2)):
        def sq(r):return [1-r*x*x,-2*r*x,-r,F(0),F(0)]
        den=sq(F(5,9))
        inv=power([c/den[0] for c in den],-1,4)
        q=[c/den[0] for c in series(series(sq(F(1)),sq(F(1,9)),4),inv,4)]
        P=q[1]**2/4-q[0]*q[2]
        P1=-3*q[0]*q[3]
        P2=-3*q[1]*q[3]-12*q[0]*q[4]
        b=-3*q[0]*(q[1]*P1+q[0]*P2)/(2*P**2)+2*q[0]**2*P1**2/P**3
        ans.append(b)
    assert ans[0]!=ans[1]
    print("After fixing the quadratic chord term, normalized fourth-order tests differ:",
          *(f"{float(v):.7f}" for v in ans))


def rational_branch_test():
    # Each term w / ((1-a*s)(1+b*s)) has two positive residues
    # in the representation sum_z weight(z)/(1-z*s).
    nodes=[F(i,4) for i in range(-2,3)]
    factor=lambda a,b,s:(1-a*s)*(1+b*s)
    def run(laws):
        atoms=[pair for w,a,b in laws for pair in ((a,w*a/(a+b)),(-b,w*b/(a+b)))]
        def corr(s):
            v=sum(w/factor(a,b,s) for w,a,b in laws)
            assert v==sum(w/(1-s*z) for z,w in atoms)
            return v
        q=[1/corr(s) for s in nodes]
        c=[1/prod(s-t for t in nodes if t!=s) for s in nodes]
        h=nodes[-1]
        P0=q[2]
        P1=(q[4]-q[0])/(2*h)
        P2=(q[4]+q[0]-2*q[2])/(2*h*h)
        gap=-sum(w*r for w,r in zip(c,q))
        waves=sum(w*(P0*z*z+P1*z+P2)**2/prod(1-s*z for s in nodes)
                  for z,w in atoms)
        mismatch=sum(abs(w)*(P0+P1*s+P2*s*s-r)**2/r for s,w,r in zip(nodes,c,q))
        assert gap==waves+mismatch and min(waves,mismatch)>=0
        return gap
    assert run([(F(1),F(1),F(1,2))])==0
    d=run([(F(1,2),F(1),F(1)),(F(1,2),F(1,3),F(1,3))])
    assert d>0
    print("Five-chord defect for speeds 1 and 3 with equal rest weight:",d)
    n=0
    for a,b,r in permutations(range(1,8),3):
        assert run([(F(2,5),F(a,6),F(b,6)),(F(3,5),F(r,6),F(1,2))])>0
        n+=1
    print(n,"asymmetric two-branch positive decompositions.")
    # The same hidden split can exactly mimic one reciprocal quadratic at four nodes.
    def Q(s):return 1/(F(1,2)/(1-s*s)+F(1,2)/(1-s*s/9))
    u,v=F(1,4),F(1,2)
    c2=(Q(v)-Q(u))/(v*v-u*u)
    c0=Q(u)-c2*u*u
    assert all(Q(s)==c0+c2*s*s for s in (u,v,-u,-v))
    assert c0>0>c2 and c0!=Q(F(0))
    print("Four symmetric slopes admit a false single law:",c0,c2)


def prod(seq):
    a=F(1)
    for y in seq:a*=y
    return a

def designs():
    # Verify the fourth-moment identity symbolically with p^2=p+1,
    # storing a+b*p as the integer pair (a,b).
    def mul(x,y):
        a,b=x
        c,d=y
        return (a*c+b*d,a*d+b*c+b*d)
    def times(c,x):return (c*x[0],c*x[1])
    def add(x,y):return (x[0]+y[0],x[1]+y[1])
    unit=(1,0)
    p=(0,1)
    u=mul(p,p)
    den=mul(add(unit,u),add(unit,u))
    pure=times(2,add(unit,mul(u,u)))
    mixed=times(12,u)
    assert times(5,pure)==times(6,den)
    assert times(5,mixed)==times(12,den)
    assert times(5,u)==den
    # Along the final line, ellipsoid pair I+K, I-K is distinguished.
    # K=vv'-I/5. K has eigenvalues (4,-1,-1)/5.
    fourth=lambda q:q*q/5
    assert fourth(F(1))==F(1,5)
    f6=(fourth(F(9,5))+fourth(F(1,5)))/2
    var=F(5,6)*(5*F(1,5)+f6)-1
    assert var==F(8,75)
    print("Six-line quartic coefficients exact. Five-line hidden radial variance",var)


def bounds():
    h=F(1,10)
    tol=F(1,10**7)
    L=2
    y=(h*L)**2
    R=(5-3*y)/(1-y)**2
    for name,axes in [("one speed",[F(1)]),("two speeds",[F(9,5),F(1,5)])]:
        # axes = squared radii in the calibrated slowness coordinates.
        J=sum(1/(1-h*h*a) for a in axes)/len(axes)
        true=sum((a-1)**2 for a in axes)/len(axes)
        low=max(F(0),5*(J-tol-1-h*h)/(R*h**4)-1)
        high=(J+tol-1-h*h)/h**4-1
        assert low<=true<=high
        print(name,"radial variance, lower / actual / upper:",
              *(f"{float(v):.7f}" for v in [low,true,high]))
        if len(axes)==1:assert high<F(12,1000)
        else:assert low>F(56,100)


def examples():
    # Numerical checks of full two-time stationarity for a single hyperbola
    # and the singular-edge exception, in unnormalized null coordinates.
    for gamma in (.5,1.0,1.25):
        for h in (.1,.5,1.0,2.0):
            ref=(2*sinh((2-gamma)*h/2)/(2-gamma))**gamma
            ref*=(2*sinh(gamma*h/2)/gamma)**(2-gamma)
            for t in (-1.5,-.3,0,.8,1.2):
                left=(exp(-(2-gamma)*(t-h/2))-exp(-(2-gamma)*(t+h/2)))/(2-gamma)
                right=(exp(gamma*(t+h/2))-exp(gamma*(t-h/2)))/gamma
                assert isclose(left**gamma*right**(2-gamma),ref,rel_tol=1e-12)
    # Quadrature of the beta-law at gamma=1/2 via z=2*sin^2(theta)-1.
    from math import pi,cos,sin
    m=256
    for j in range(-7,8):
        s=j/8
        got=sum(2*cos(t)**2/(1-s*(2*sin(t)**2-1))**2/m
                for t in ((i+.5)*pi/(2*m) for i in range(m)))
        assert isclose(got,(1-s)**(-.5)*(1+s)**(-1.5),rel_tol=1e-12)
    print("60 numerical stationary chords, 15 singular-edge quadratures. PASS.")


if __name__=="__main__":
    local_stationarity()
    rational_branch_test()
    designs()
    bounds()
    examples()
