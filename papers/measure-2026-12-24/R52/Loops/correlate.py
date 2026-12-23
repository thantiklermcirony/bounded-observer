"""Macroscopic correlation comparison. Exact inequalities and finite quadrature."""
from fractions import Fraction as F
from math import cos, pi, sqrt
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
n=100000001
w=10**6
Y=10*pi*sqrt(5)/w
assert 6*F(71,31)/n < F(".000001")
assert F(".258")+F(".0026")+F(".000001")<F(".261")
assert (1-F(".261")**2/4)**2>F(".965")
assert (1+F(".965")-F(".000003"))/2>F(".9824")
assert F(71,31)*(14143+2)/10**8+F(".0013")<F(".001625")
assert F(".001625")**2<F(".000003")
def probability(u,N):
    x=np.exp(-Y*(np.arange(N)+.5)/N)
    def h(E):
        return np.sqrt((1+x**3)**2+x**4*(u+(E-u)/n)/2)
    a,b,c=h(0),h(2),h(4)
    A=4*w*Y*(x/(a+b)).mean()
    B=4*w*Y*(x/(b+c)).mean()
    return (6+2*cos(A+B)-4*cos(A)-4*cos(B))/16

def validate():
    # Exact local weights from averaging the two histograms.
    low=(F(1,2),F(1,2),0); high=(0,F(1,2),F(1,2))
    marg=tuple((a+b)/2 for a,b in zip(low,high))
    assert marg==(F(1,4),F(1,2),F(1,4))
    probs=[]
    for u,k in [(1,21),(3,19)]:
        assert k**2<F(4000,8+u)<(k+F('.258')*7/22)**2
        p=probability(u,512)
        assert p>.965 and abs(p-probability(u,4096))<1e-9
        print("Exterior energy per square",u,"hit",f"{p:.10f}")
        probs.append(p)
    print("Correlated mixture hit",f"{sum(probs)/2:.10f}","at n =",n)
    print("All stated inequality checks passed.")
validate()
