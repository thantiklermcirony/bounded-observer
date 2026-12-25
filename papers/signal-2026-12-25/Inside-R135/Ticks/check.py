"""Finite clock and resonance examples, all synthetic. Python standard library."""
from fractions import Fraction as Q
from math import cos, sqrt
from cmath import exp, phase
from itertools import combinations, product

def shell(m, p, d=0):
    return sqrt((m+d)**2+p*p)-d

def velocity(m, p, d=0):
    return p/(shell(m, p, d)+d)

def clock(m, h, p, d=0):
    r = (shell(m+h, p, d)-shell(m-h, p, d))/(2*h)
    v = (velocity(m+h, p, d)+velocity(m-h, p, d))/2
    a, b = shell(m+h, p, d)+d, shell(m-h, p, d)+d
    assert abs(v/r-p/(m+d)*(1+(a-b)**2/(4*a*b))) < 1e-13
    return v/r

def packet(m, h, p, sigma, time):
    points = [p+sigma*i/10 for i in range(-10, 11)]
    def gap(x):
        return shell(m+h, x)-shell(m-h, x)
    beat = sum(exp(-1j*time*gap(x)) for x in points)/len(points)
    drift = sum(velocity(m+dh, x) for x in points for dh in (h,-h))/(2*len(points))
    # By reflection use |p|>sigma>0, d/dp gap = v_plus - v_minus, with v increasing in p.
    D = velocity(m-h, abs(p)+sigma)-velocity(m+h, abs(p)-sigma)
    angle = D*time*sigma
    assert 0 < angle < 1
    assert abs(beat) >= cos(angle)
    assert abs(phase(beat*exp(1j*time*gap(p)))) <= angle
    assert abs(time*gap(p)) + angle < 3   # no alias in this example
    est = -phase(beat)/(time*2*h)
    assert abs(est-gap(p)/(2*h)) <= D*sigma/(2*h)
    assert abs(drift-(velocity(m+h,p)+velocity(m-h,p))/2) <= sigma/(m-h)
    return abs(beat), drift/est

def check_clocks():
    m, h, p = 1, .125, .8
    ordinary = clock(m,h,p)+2*clock(m,h,-p/2)
    assert abs(ordinary) > .004
    vis1, cm = packet(m,h,p,.001,8)
    vis2, cn = packet(m,h,-p/2,.001,8)
    print('Ordinary finite-gap triple %.8f, spread example %.8f, min visibility %.8f' %
          (ordinary, cm+2*cn, min(vis1,vis2)))
    for d in (0, .25):
        q = h*(m+d)/p
        u = []
        for P,R in [(p,q),(-p/2,-2*q)]:
            s = shell(m+h,P-R,d)-shell(m-h,P+R,d)
            assert abs(s) < 1e-14
            u.append(h/R)
        assert abs(u[0]+2*u[1])<1e-14
        print('Shift %.2f, exchange q %.7f, reverse q %.7f, finite triple zero' %
              (d,q,-2*q))
    # Can a narrow total energy record distinguish the two candidate
    # resonances when the same operational rest labels are fixed?
    q = h*(m+.25)/p
    miss = abs(shell(m+h,p-q)-shell(m-h,p+q))
    sigma, support, battery = .001,.001,.001
    budget = 2*sigma + support + battery
    assert miss>budget
    print('If rest labels fixed, unshifted miss %.7f vs synthetic budget %.3f' %
          (miss,budget))

def check_exchange():
    # Branch A energy exceeds B by D in units of one battery step.
    # The joint map only interchanges equal-energy labels in range.
    for D in range(-7,8):
        swap = {}
        for j in range(8):
            if 0 <= j+D < 8:
                a, b = ('A',j), ('B',j+D)
                swap[a],swap[b] = b,a
        basis = list(product('AB',range(8)))
        def total(s):
            return s[1]+(D if s[0]=='A' else 0)
        for state in basis:
            target = swap.get(state,state)
            assert swap.get(target,target) == state
            assert total(target)==total(state)
            if state[0]!=target[0] and state[1]==target[1]:
                assert D==0
    print('15 finite energy grids, 240 basis states, exact exchange and return passed.')

def check_ladder():
    # All entries are exact. No input names are measured isotope data.
    masses = [16,25,33,39,52,56,60,63,65]
    p = [63,60,56,52,39,33,25,16,0]
    m = [x-1 for x in masses]
    z = [Q(x*x,2) for x in p]
    for i,j in combinations(range(len(m)),2):
        assert z[i]-z[j]==Q((m[j]-m[i])*(masses[i]+masses[j]),2)
        assert p[i]**2 + masses[i]**2 == 65**2
        x = Q(p[i]+p[j],2)
        q = Q(p[i]-p[j],2)
        assert 2*x*q==z[i]-z[j]
        assert Q(masses[j]-masses[i],m[j]-m[i])==1
    print('Common top with 9 levels, 36 exact pair matches and unit response slope.')
    # At common energy, any consistent squared momenta telescope. Exercise
    # the inequality across nonuniform gaps and arbitrary errors in w,z.
    trials = 0
    for t in range(1,len(m)-1):
        a,b,c = m[0],m[t],m[-1]
        for x,y,j,k,l in product((-1,0,1),repeat=5):
            za,zb = z[0]+Q(x,5),z[t]+Q(y,5)
            A,B,C = a+1+Q(j,7),b+1+Q(k,7),c+1+Q(l,7)
            delta=max(abs((za-zb)/(b-a)-(A+B)/2),
                      abs(zb/(c-b)-(B+C)/2),
                      abs(za/(c-a)-(A+C)/2))
            assert abs(B-(A+(C-A)*Q(b-a,c-a)))<=4*delta
            trials+=1
    print('Endpoint line bound on %d perturbed triples.'%trials)
    # Passing all finite data does not fix the motion between matched levels.
    L=m[1]-m[0]
    eps=Q(1,100)
    assert 2*eps*Q(L*L,4)*L < masses[0]
    def extra(K):
        return eps*K*K*(L-K)**2 if 0<=K<=L else 0
    assert all(extra(x-m[0])==0 for x in m)
    print('Hidden between-level excess in squared momentum / 2 at K=4.5 is %.6f.'
          %extra(Q(L,2)))
    # F(m)=m^3/3 has exact three-clock balance but curved w=m^2.
    for a,b in combinations(m,2):
        r = Q(b**3-a**3,3*(b-a))-Q(a*a+b*b,2)
        assert r==-Q((b-a)**2,6)
    print('Cubic F passes the infinitesimal balance, fails every trapezoid comparison.')

if __name__=='__main__':
    check_clocks()
    check_exchange()
    check_ladder()
