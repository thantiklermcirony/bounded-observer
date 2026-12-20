"""A spatial lower bound for the step size. Standard library, exact integers."""
from itertools import product
import box

def tent(m, r):
    return max(0, m-abs(r))

def norms(m):
    rs=range(-m-1,m+3)
    f=lambda r: tent(m,r)
    return (sum(f(r) for r in rs),
            sum(abs(f(r)-f(r-1)) for r in rs),
            sum(abs(f(r)-2*f(r-1)+f(r-2)) for r in rs))

def check(m):
    # h need not be in the gauge h_0a=0. Test the general operator directly.
    def h(x,i,j):
        i,j=sorted((i,j))
        t,a,b,c=x
        return ((31*i+73*j+2)*(a+9)**3+(41*j-t*b+5)*(c-3)+b*a*c+11*i*t*t)%37-18
    G=box.released(h)
    def B(x,i,j):
        return h(x,i,j)-(sum(h(x,k,k) for k in box.S) if i==j else 0)
    def w(x):
        return tent(m,x[1])*tent(m,x[2])*tent(m,x[3])
    lhs=rhs=0
    for p in product(range(1-m,m+2),repeat=3):
        x=(2,*p)
        if w(x):
            lhs+=w(x)*G(x,0,0)
        for i,j in product(box.S,repeat=2):
            a,b=box.add(x,i,-1),box.add(x,j,-1)
            rhs+=B(x,i,j)*(w(x)-w(a)-w(b)+w(box.add(a,j,-1)))
    assert lhs==rhs and abs(lhs)<=48*18*m**4
    return int(lhs)

def run():
    for m in (1,2,3,4,10,100,1000):
        assert norms(m)==(m*m,2*m,4)
    print("Tent mass m^2, first norm 2m, second norm 4 for m=1,2,3,4,10,100,1000.")
    print("Weighted sums matched direct geometry and summation by parts:",[check(m) for m in range(1,5)])
    def h(x,i,j):
        return (1 if i==1 else -1)*x[1]*(x[1]-1) if i==j and i else 0
    G=box.released(h)
    assert all(G((0,x,0,0),0,0)==4 for x in range(-25,26))
    print("Quadratic example gives G00=4 at 51 sampled positions.")
if __name__=="__main__":
    if not __debug__: raise SystemExit("Enable assertions.")
    run()
