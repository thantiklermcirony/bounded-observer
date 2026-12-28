"""R344. Exact directed bounds from the pinned printed Bao60 rows.
Usage: python -B orientation.py PATH_TO_R341 PATH_TO_R343
"""
from pathlib import Path
from fractions import Fraction as R
import sys
if not __debug__ or len(sys.argv)!=3:raise RuntimeError("Supply R341 and R343. Enable assertions.")
sys.path.insert(0,str(Path(sys.argv[2]).resolve()))
from relative import pi_box
from copies import data,c

L,N=122,60
H=10**24

def phases():
    lo,hi=pi_box()
    delta=2*(hi-lo)
    def round_component(pair):
        a,b=pair
        q=((a+b)*H+c.S)//(2*c.S)
        assert R(q-1,H)<=R(a,c.S)-delta
        assert R(q+1,H)>=R(b,c.S)+delta
        return R(q,H)
    return [[round_component(t) for t in c.rotation(-2*i*lo/L)] for i in range(L)]

def show(x,up):
    return c.show(x,up) if x>=0 else "-"+c.show(-x,not up)

def check():
    rows=data("Bao60")
    assert len(rows)==L
    lo,hi=pi_box()
    move=max(abs(x-2*i*t/L) for i,(x,y,e) in enumerate(rows) for t in (lo,hi))
    assert move<R(1,10**12)
    # A signal generator of norm 60 moves any probability by <=120*angle.
    error=[3*e+2*N*move for x,y,e in rows]
    phase=phases()
    def interval(k,h):
        mid=rad=R(0)
        for i,(x,y,e) in enumerate(rows):
            q=phase[i*k%L][h]
            mid+=q*y
            rad+=abs(q)*error[i]+(abs(y)+error[i])/H
        return (mid-rad)/L,(mid+rad)/L
    def cap(k):
        return sum(max(map(abs,interval(k,h)))**2 for h in (0,1))
    small=max(cap(k) for k in range(1,N))
    real=interval(N,0)
    imag=interval(N,1)
    bound=R(".018")
    assert small<bound**2
    assert real[0]>R(".060") and imag[1]<R("-.005")
    print("Absolute values of coefficients 1 through 59 below 0.018.")
    for name,ball in [("Real part",real),("Imaginary part",imag)]:
        print(name,"of order 60 from",show(ball[0],False),"to",show(ball[1],True))
    print("Unique nonconstant coefficient with real part above 0.060 and imaginary part below -0.005.")
    print("All 122 printed angles and three bars per row. Conditional degree-60 one-pass model.")
if __name__=="__main__":check()
