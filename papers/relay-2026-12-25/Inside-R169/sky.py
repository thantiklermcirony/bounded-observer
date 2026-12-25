"""GW170817 timing illustration plus exact directions and blindness tests."""
from fractions import Fraction as F
from itertools import combinations
def q(A,n):
    return sum(a*x*y for row,x in zip(A,n) for a,y in zip(row,n))
def run():
    # Rounded metres per Mpc. Fixed short-distance travel-time convention.
    T=F(26*30856775814913673000000,299792458)
    def r(delay):
        return delay/(T-delay)  # c_g/c_light - 1 in a constant-speed model
    def f(e):
        g=(1+e)**2
        return ((g-1)/(g+1))**2
    lo,hi=r(F(169,100)-10),r(F(179,100))
    assert F(-311,10**17)<lo<0<hi<F(67,10**17)
    assert max(f(lo),f(hi))<F(1,10**29)
    print('26 Mpc, reference travel time %.9e s'%float(T))
    print('0 to 10 s launch lag and 1.69 to 1.79 s arrival lag')
    print('speed ratio minus one, %.8e to %.8e'%(float(lo),float(hi)))
    print('equal-weight relative variance at most %.8e'%float(max(f(lo),f(hi))))
    print('if instead 100 s intrinsic lag and 1.74 s observed, %.8e'%float(r(F(174,100)-100)))
    I=[[int(i==j) for j in range(3)] for i in range(3)]
    probes=I+[[a+b for a,b in zip(x,y)] for x,y in combinations(I,2)]
    # Arbitrarily many observed rays in a plane miss the normal.
    split=[[1,0,0],[0,1,0],[0,0,4]]
    assert all(q(split,[i,j,0])==q(I,[i,j,0]) for i in range(-12,13) for j in range(-12,13))
    assert q(split,I[2])==4
    # Even six spanning probes can be blind at finite relative accuracy.
    # The line w is never tested. Make it almost null in the reference form.
    w=[1,-1,1]
    e=F(1,10**18)
    def metric(lam):
        return [[I[i][j]+(lam-1)*w[i]*w[j]/3 for j in range(3)] for i in range(3)]
    A,B=metric(e),metric(4*e)
    err=max(abs(q(B,n)/q(A,n)-1) for n in probes)
    assert err<10*e and q(B,w)/q(A,w)==4
    print('625 planar checks, squared travel time ratio on normal 4.')
    print('Six probes worst fractional squared-time error %.4e, unseen ratio 4.'%float(err))
    print('PASS. Rational sensitivity calculations. Measurement assumptions in Evidence.md.')
if __name__=='__main__':run()
