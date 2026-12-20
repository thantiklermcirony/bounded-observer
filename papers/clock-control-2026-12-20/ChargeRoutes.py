"""Exact positive carriers and signed phase differences in ChargeRoutes."""
from fractions import Fraction as F
from itertools import product


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def times(n,a):
    return tuple(n*x for x in a)


def check():
    u,v = (1,-1),(1,1)
    w = add(u,v)
    for q in (-3,0,1,4):
        for broken in (False,True):
            # Positions O,B,D in the paper. Charge in the final component.
            state = [add(w,u)+(q,),v+(0,),times(-1,add(w,v))+(-q,)]
            # At B the neutral u line goes to a common output.
            state[1] = add(state[1],times(-1,u)+(0,))
            for start,end,d,c in [(0,1,u,q*broken),(1,2,v,q*broken),(0,2,w,q*(not broken))]:
                state[start] = add(state[start],times(-1,d)+(-c,))
                state[end] = add(state[end],d+(c,))
            assert not any(any(entry) for entry in state)
    assert 1+1-2**2-0**2 == -2
    assert sum(F(d[1]**2,d[0]) for d in (u,v))-F(w[1]**2,w[0]) == 2
    print("Two histories, four charges. All transport and charge residuals zero.")
    print("Omit a transfer comparison: normalized defects -2 and 2.")


def triangle():
    # In the u,v coordinates integrate a one-form s^i t^j ds or dt along
    # bottom and right edges minus the diagonal, then integrate its curl.
    def moment(i,j):
        return F(1,(j+1)*(i+j+2))
    count=0
    for i,j in product(range(12),repeat=2):
        diag = F(1,i+j+1)
        ds = F(j==0,i+1)-diag
        dt = F(1,j+1)-diag
        assert ds==(-j*moment(i,j-1) if j else 0)
        assert dt==(i*moment(i-1,j) if i else 0)
        count+=2
    print(count,"exact line versus area checks. Triangle weight",moment(0,0))
    # Constant fields in the observables table. Differences for halving the size.
    for h in (F(1),F(1,2),F(1,4)):
        print(f"d={h}: frozen defect {-8*h/9}, triangle {h**2/2}, curvature {h**3/6}")


if __name__=="__main__":
    check()
    triangle()
    print("Illustrative coefficients only. No physical data.")
