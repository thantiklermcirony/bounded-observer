"""FourWays. Local counts, finite resource estimates and geometry. Stdlib."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))


def times(n,x):
    return tuple(n*a for a in x)


def flow():
    x,y = (1,-1),(1,1)
    p,q = plus(x,y),y
    o,b,c,d = (0,0),q,p,plus(p,q)
    # The common beam x arrives at B and leaves at C.
    branches = [[(o,d),(b,c)],[(o,b),(o,c),(b,d),(c,d)]]
    def arrow(edge):
        a,t = edge
        return plus(t,times(-1,a))
    for legs in branches:
        count = {o:plus(p,q),b:x,c:times(-1,x),d:times(-1,plus(p,q))}
        for e in legs:
            a,t = e
            v = arrow(e)
            assert v[0]>0
            count[a] = plus(count[a],times(-1,v))
            count[t] = plus(count[t],v)
        assert not any(any(v) for v in count.values())
    def result(f):
        a,b = [sum(f(arrow(e)) for e in legs) for legs in branches]
        return a-b
    assert all(result(lambda v:v[i]*v[j])==0 for i,j in product(range(2),repeat=2))
    assert result(lambda v:F(v[1]**4,v[0]**2))==F(-8,9)
    print("Four vertices balanced on both positive routes. All constant tensor phases = 0.")
    print("Constant nonlinear directional response = -8/9 per leg parameter.")


def finite():
    rng = Random(7495)
    for _ in range(70):
        f = [rng.randint(-100,100) for _ in range(201)]
        def E(x,y):
            return f[x+2*y]-2*f[x+y]+f[x]-2*f[y]
        def B(x,y):
            return f[x+y]-f[x]-f[y]
        for x,y,z in product(range(1,7),repeat=3):
            assert 2*(B(x+y,z)-B(x,z)-B(y,z))==E(x,y+z)-2*E(x+y,z)+E(x,z)-E(x+2*z,y)
            assert 2*(f[2*x]-4*f[x])==E(x,x)+2*E(2*x,x)+E(3*x,x)-E(x,2*x)
        atoms = [rng.randint(1,6) for _ in range(rng.randint(1,14))]
        n = len(atoms)
        settings = [(a,a) for a in atoms]+[(2*a,a) for a in atoms]
        settings += [(3*a,a) for a in atoms]+[(a,2*a) for a in atoms]
        for j in range(2,n):
            for k in range(1,j):
                x,y,z=sum(atoms[:k]),atoms[k],atoms[j]
                settings.extend([(x,y+z),(x+y,z),(x,z),(x+2*z,y)])
        e = max(abs(E(x,y)) for x,y in settings)
        fit = F(sum(B(x,y) for x,y in product(atoms,repeat=2)),2)
        assert abs(f[sum(atoms)]-fit) <= F(5,4)*((n-1)*(n-2)+n)*e
    print("15120 forward triples and 70 finite reconstructions passed.")


def moment(i,j):
    # Integrate indicator of [s,1-s]^2 over s from 0 to 1/2.
    def coeff(n):
        return [F((-1)**k*comb(n,k)-(k==n),n) for k in range(n+1)]
    return sum(a*b*F(1,2**(k+l+1)*(k+l+1)) for k,a in enumerate(coeff(i+1))
               for l,b in enumerate(coeff(j+1)))


def geometric():
    assert moment(0,0)==F(1,6)
    count=0
    for i,j in product(range(9),repeat=2):
        up = F(1,i+j+1)
        down = sum(F((-1)**k*comb(j,k),i+k+1) for k in range(j+1))
        edge_p = F(1+(j==0),i+1)
        edge_q = F(1+(i==0),j+1)
        pp = -F(j*(j-1),2)*moment(i,j-2) if j>=2 else 0
        qq = -F(i*(i-1),2)*moment(i-2,j) if i>=2 else 0
        pq = i*j*moment(i-1,j-1) if i*j else 0
        assert (up+down-edge_p)/2==pp
        assert (up+down-edge_q)/2==qq
        assert up-down==pq
        count+=3
    print(count,"exact polynomial checks of weighted curvature, mass 1/6.")


if __name__=="__main__":
    flow()
    finite()
    geometric()
    print("Model checks only.")
