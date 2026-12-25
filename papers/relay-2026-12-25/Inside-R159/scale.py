"""Two different ways to hide an energy surplus. No empirical inputs."""
from math import hypot,sin,copysign,sqrt
Y=(.5,-.25,-.25)

def lattice(b,p):
    a=b**-6
    s=sin(a*p)/a
    h=2*sin(a*p/2)**2/a
    for y in Y:
        E=hypot((1+2*y*sqrt(a)/3)*s,1+h)
        for sign in (-1,1):
            yield y*(1-2*h/3)+sign*E

def hidden(b,p):
    G=b**6
    a=G**-2
    s=sin(a*p)/a
    for y in Y:
        g=copysign(G,y)
        c=s*sqrt(abs(y)/3)
        E=hypot((1+2*y/(3*sqrt(G)))*s,1)
        for sign in (-1,1):
            d=y+sign*E
            delta=g-d
            assert abs(d)<G/2
            e=d-2*c*c/(delta+copysign(hypot(delta,2*c),delta))
            assert abs(e)<G/2<abs(g+d-e)
            yield e

def surplus(model,b,p):
    def ordered(k):
        v=sorted(model(b,k))
        assert v[2]<0<v[3]
        return v
    x=ordered(p)
    cost=x[3]-ordered(-p)[2]
    return ordered(3*p)[-1]-x[-1]-cost, -ordered(-3*p)[0]+ordered(-p)[0]-cost

def main():
    for model in [lattice,hidden]:
        print(model.__name__)
        print("    b   D(b^2)      Dh(b^2)       D(b^3)      Dh(b^3)")
        for b in (5,10,20,40,100):
            (A,a),(B,h)=[surplus(model,b,r) for r in (b**2,b**3)]
            print(f"{b:5d} {A:12.7f} {a:12.7f} {B:12.7f} {h:12.7f}")
            assert A>0>B
            assert B+h>0 and (A,a)==surplus(model,b,-b**2) and (B,h)==surplus(model,b,-b**3)
        assert abs(A-.75)<.006 and abs(a-.75)<.006 and abs(B+h-2)<.0001 and abs(B+1/3)<.00001
    print("PASS. Limits are analytical. Display values use floating point.")
if __name__=="__main__": main()
