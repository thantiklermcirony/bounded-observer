"""R89. No dependencies beyond Python. All checks use exact fractions."""
from fractions import Fraction as F
from math import factorial, isqrt

def _up(a,b):return (a+b-1)//b

def _packet():
    C=[1]
    for j in range(4):
        C=[(C[i] if i<=j else 0)+((j+i)*C[i-1] if i else 0) for i in range(j+2)]
    assert C==[1,10,45,105,105]
    assert 2*F(22,7)/5<F(13,10) and 3**2*5<49
    D=[7*F(13,10)**j for j in range(5)]
    J=[105*D[j]+j*D[j-1] for j in range(5)]
    def bound(v):
        return F(2,5)*sum(C[j]*v[4-j]/F(57,4)**(4+j) for j in range(5))
    outer=F(2,5)*sum(C[j]*D[4-j]*2**(4+j)/F(210)**j for j in range(5))
    return C,bound(D),bound(J),outer

def budget(n,spins,angular=9025,precision=1):
    """Return integer and Fraction upper bounds. n >= 1 encounters,
    spins >= 1 spin halves, all angular eigenvalues in [3/4,angular].
    Up to one joint spin intervention per output gap in the finite band.
    Integer precision >= 1 multiplies spacing. Error < 4.2e-6/precision.
    Dimension strictly below 10**rank_exponent.
    """
    if not all(type(x) is int and x>=1 for x in (n,spins,angular,precision)):
        raise ValueError("n, spins, angular and precision must be positive integers")
    lam=max(2,angular)
    b=1000*max(40,_up(1000*lam,9025))*_up(lam,9025)
    assert b>=40000 and lam*10**6<=9025*b and lam*lam*10**6<=9025**2*b
    u=b*n*precision
    spacing=3*u
    start=-2*u
    stop=(3*n-1)*u
    duration=stop-start
    assert duration==(3*n+1)*u
    a=F(133,2)
    v=F(57,4)
    h=a+v
    assert h==95-v
    C,B0,B1,far=_packet()
    assert 750**2<=v*u
    def kin(z):
        return 3*(h*B0+B1)/(7*750*z**3)+2*B0/(3*v*750*z**4)
    R=n*(lam/(2*a*a*u)+kin(u))
    O=n*far/(210*u)**3
    assert 9025/(2*a*a*10**6)+kin(40000)<F(1021,10**9)
    assert far/(210*40000)**3<F(1,10**18)
    assert precision*R<F(1021,10**9) and precision*O<F(1,10**18)
    # Static taper. Combined pointwise bound <= 2.5*b/r^2.
    r0=945*n*u
    delta=555*n*u
    room=r0+delta
    assert r0>=3*105*stop and 95*r0>2*lam
    for i in range(5):
        assert lam*F(factorial(i),2*r0*95**(i+1))<F(1,10)
        assert F(lam,2*r0)+lam*F(factorial(i),2*r0*r0*95**(i+1))<F(1,10)
    plane=2*F(2,5)*742*sum(c*F(23,10)**(4-i)*2**(4+i) for i,c in enumerate(C))
    assert plane/(945*40000)**2<1
    assert 1+F(14,5)*lam**2/95<F(5,2)*b
    assert (10000*n)**2<=3*r0
    wall=n*duration*(F(3,2*delta)+F(3,delta**2))*F(5*b,2*r0*10000*n)
    assert wall*precision<F(3,10**9)
    # Free band and cutoff defect at every gap. Use delta >= 105*u.
    cut=20000*n
    free=F(n*105**2,2)
    c1=F(3,2)*(1/(v*u)+F(1,105*u))
    c2=6/(v*u)**2+6*F(1,105*u)**2+F(9,2)/(v*105*u*u)
    defect=n*(105*c1+c2/2+lam/(2*a*a*u*u))
    norm=1-R-O
    leak=defect/((cut-free)*norm)
    assert norm>F(999998,10**6) and n*leak*precision<F(22,10**9)
    raw=4*R+wall
    box=raw/norm
    finite=(raw+3*n*leak+2*leak**2)/norm+leak
    assert 0<box<finite and precision*finite<F(42,10**7)
    # A ceiling in decimal digits without materializing the tensor power.
    per=1+room*(isqrt(2*cut)+1)//3
    bits=spins+n*per.bit_length()
    exponent=_up(bits*30103,100000)
    return dict(n=n,spins=spins,angular=angular,precision=precision,scale=b,
                spacing=spacing,u=u,start=start,first_center=0,last_center=(n-1)*spacing,
                last_time=stop,duration=duration,wall_radius=room,taper_start=r0,
                cutoff=cut,rank_bits=bits,rank_exponent=exponent,
                residual=R,outer=O,wall_error=wall,leakage=leak,
                box_error=box,probability_error=finite)

def main():
    assert 2**100000<10**30103
    for n in [1,2,3,7,14,101,10**6,10**20]:
        for angular in [1,2,26,310,361,362,9024,9025,9026,18050,10**8]:
            for q in (1,17,10**6):
                r=budget(n,8,angular,q)
                assert r['rank_exponent']>0
                assert r['last_time']-r['start']==r['duration']
                assert all(type(x) in (int,F) for x in r.values())
    print('PASS 264 exact budgets including large counts, scale changes and extra precision')
    print(' n  spins  angular  q  spacing  wall_radius  duration  cutoff  rank_exponent  box_error  probability_error')
    for args in [(1,2,9025,1),(7,8,9025,1),(14,8,9025,1),(7,8,310,1),
                 (1000,50,310,1),(10**6,1000,9025,1),(10**6,1000,9025,100)]:
        r=budget(*args)
        print(*args,*(r[k] for k in ('spacing','wall_radius','duration','cutoff','rank_exponent')),
            '%.9e %.9e'%(float(r['box_error']),float(r['probability_error'])))
    print('PASS decimal displays rounded. Default error bound below 0.0000042 for every n >= 1 by the written estimates.')
if __name__=='__main__':main()
