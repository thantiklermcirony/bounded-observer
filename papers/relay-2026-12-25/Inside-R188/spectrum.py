"""R188. Integer residual certificates and rational bounds. Standard Python."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError('Assertions are required.')
S = 1 << 125
N, ORDER = 32, 45
H = F(3, 2)
K0 = 2 * 3 * 768768
STEPS = 32
PL = F(3141592653589793238, 10**18)
PU = PL + F(1, 10**18)

def atan_box(d):
    terms = [F((-1)**n, d**(2*n+1)*(2*n+1)) for n in range(23)]
    return sum(terms[:-1]), sum(terms)

al, au = atan_box(5)
bl, bu = atan_box(239)
assert PL < 16*al-4*bu < 16*au-4*bl < PU

def profile(i):
    v = [1]
    for _ in range(3):
        new = [0]*(len(v)+2)
        for j,c in enumerate(v):
            new[j] += c*i*(N-i)
            new[j+1] += c*(N-2*i)
            new[j+2] -= c
        v = new
    return [64*c for c in v]

B = [profile(i) for i in range(N)]
def column(m, j, x, y):
    """Propagate (U,U'/k) across the unit interval at k=3(2j+1)/4."""
    p = 3*(2*j+1)
    den = 4*N*108*N**6
    top = p*108*N**6
    budget = 0
    for row in B:
        # Fixed point Taylor polynomial in u=N*t-i. Both rows have denominator den.
        bottom = [-p*m*c for c in row]
        bottom[0] -= top
        a, b = [x], [y]
        for r in range(ORDER):
            Y = sum(v*a[r-k] for k,v in enumerate(bottom) if k<=r)
            a.append((top*b[r])//((r+1)*den))
            b.append(Y//((r+1)*den))
        # Integrated residual bounded by sum of absolute coefficients.
        # Low orders each have rounding error < r+1 in scaled units per row.
        budget += den*ORDER*(ORDER+1)
        budget += abs(top*b[-1])
        for r in range(ORDER,ORDER+7):
            budget += abs(sum(v*a[r-k] for k,v in enumerate(bottom) if r-k<=ORDER))
        x,y = sum(a), sum(b)
    # Free rotation removed, amplification <= exp(k*|m|/108) < 5.
    assert 10**23*5*budget < den*S
    return x,y

def beta2(m,j):
    a,c=column(m,j,S,0)
    b,d=column(m,j,0,S)
    val=F((a-d)**2+(c+b)**2,4*S*S)
    assert 0<=val<F(1,4000)
    return val

def truncated(z):
    return z-z*z/2

# b=64t^3(1-t)^3. b'' ranges from -24 to 96/5. TV(b'')=624/5.
# Each branch estimate uses only the explicitly listed inequalities.
def radii(m,J):
    r=F(abs(m),108)
    W=r/(2*(1-r))
    M=W/(1-W**2/6)
    E=M-W
    D=(r*F(624,5)/(4*(1-r)**2) + 5*r*r*48/(4*(1-r)**3)
       +9*r**3*32/(8*(1-r)**4))/4
    assert W<=F(1,70) and M*M<F(1,4000)
    a=J*H
    tail=D*D/(5*a**5)+2*D*E/(3*a**3)+E**2/a
    # entire log vs quadratic polynomial, using exact integral upper bound
    # 1 + u/2 - sqrt(1+u) = u^2/(2(1+sqrt(1+u))^2)
    gap=r*r*F(1024,3003)/(2*(2-r)**2)
    rem=gap*(1+M*M)*M**4/3
    return K0*tail/PL,K0*rem

def branch(m,J):
    z=H*sum(truncated(values[m][j])/((j+F(1,2))*H)**2 for j in range(J))
    ell,delta=radii(m,J)
    return K0*z/PU-F(1,10**13), K0*z/PL+ell+delta+F(1,10**13)

def signed(box):
    l,u=F(0),F(0)
    for m,n in ((3,1),(1,-3),(-1,3),(-3,-1)):
        a,b=box[m]
        l+=n*(a if n>0 else b)
        u+=n*(b if n>0 else a)
    return l,u

def show(a,b):
    return '[%.9f, %.9f]' % (float((10**9*a)//1)/1e9, -float((-10**9*b)//1)/1e9)

def direct(m):
    s=F(0)
    c=F(1)
    for n in range(1,19):
        c*=F(3-2*n,2*n)
        if n>=2:
            s-=c*F(m,108)**n*F(4**(3*n)*factorial(3*n)**2,factorial(6*n+1))
    e=F(36,35)*F(1,36)**19
    return K0*(s-e),K0*(s+e)

if __name__=='__main__':
    assert H*2*(1+F(1,36))<PL
    assert 3*(2*STEPS-1)*3 < 4*108*F(3,2)
    print('Four channels, k=3(2j+1)/4. Values are model calculations.')
    values={m:[beta2(m,j) for j in range(STEPS)] for m in (3,1,-1,-3)}
    print('128 transfer matrices. Column error < 1e-23 by residual bound.')
    for m,seq in values.items():
        print('m=%2d   first reflected power %.11f   K0 times deficit %s' %
              (m,float(seq[0]/(1+seq[0])),show(*branch(m,STEPS))))
    y=values[-3][1]
    assert F('0.00011602')+F(1,10**22)<y/(1+y)<F('0.00011604')-F(1,10**22)
    # (1-p)^40000 <= exp(-40000*p). Truncate a positive exponential series.
    assert sum((40000*F('0.00011602'))**j/factorial(j) for j in range(16))>100
    print('At m=-3, k=9/4: power in (0.00011602,0.00011604).')
    al,au=signed({m:direct(m) for m in values})
    print('Independent binomial integration',show(al,au))
    assert F('-3.11814362')<al<au<F('-3.11814360')
    # If each power measurement has absolute error <= e, clip the estimates
    # to [0,1/4001]. Then |delta z| <= (4001/4000)^2 e.
    sensitivity=K0*8*PU/(2*H)*F(4001,4000)**2
    print('Power error amplification <',int(sensitivity)+1)
    for J in (8,12,16,20,24,32):
        l,u=signed({m:branch(m,J) for m in values})
        print('%3d readings %s  width < %.9f rad' % (4*J,show(l,u),float(1+(u-l)*10**9//1)/1e9))
        assert l<=al and u>=au
        if J==20:
            assert u-l<F('0.00184')
            assert u-l+2*sensitivity*F(1,10**9)<F('0.08')
        if J==32:
            assert u-l<F('0.001')
    v=F(1,36)
    assert 4*v/(1-v)**2+F(5,2)*v**2/(1-v)**3<F(1,8)
    delta=F(1,8*K0-1)
    error=8*delta+4*delta**2
    assert delta<F('2.8e-8') and delta/(1-delta)<F('3e-8')
    assert error/(1-error)<F('2.4e-7')
    l,u=signed({m:branch(m,20) for m in values})
    assert u-l+F('4.8e-7')<F('0.00184')
    print('80-power interval for transmitted phase',show(l-F('2.4e-7'),u+F('2.4e-7')))
    print('PASS')
