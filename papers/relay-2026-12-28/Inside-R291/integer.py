"""Finite 97-level design. Arrival and width certified with integers.
Set hbar=1, duration 576/5. The only nonzero Hamiltonian entries
are the 96 real adjacent couplings listed below, divided by 10000.
Neither floating-point diagonalization nor an asymptotic approximation
is required. Rotating coordinate j by i^j makes the Taylor recurrence real.
"""
from math import factorial
from fractions import Fraction as F

left=[1455,2170,3790,6894,5776,3617,3818,5286,5975,4876,4278,4681,
      5360,5368,4876,4683,4888,5158,5167,4978,4867,4922,5041,5084,
      5025,4954,4945,4991,5034,5031,4995,4971,4979,5005,5019,5009,
      4990,4983,4994,5007,5009,4999,4991,4993,5001,5005,5000,4994]
links=left+left[::-1]

def prove():
    assert len(links)==96
    # Positive leading minors of (9999/10000) I-H after scaling.
    # Alternating signs on basis words map H to -H.
    a,b=1,9999
    for g in links:
        a,b=b,9999*b-g*g*a
        assert b>0
    # Exact evaluation from the end of the degree-440 exponential series.
    p,q,n=576,5*10000,440
    v=[1]+[0]*96
    den=1
    for k in range(n,0,-1):
        u=[0]*97
        for j,g in enumerate(links):
            u[j]-=p*g*v[j+1]
            u[j+1]+=p*g*v[j]
        den*=k*q
        u[0]+=den
        v=u
    # The Taylor integral remainder uses unitarity for real time.
    rem=F(576,5)**(n+1)/factorial(n+1)
    assert rem<F(1,10**55)
    lo=F(abs(v[-1]),den)-rem
    hi=lo+2*rem
    assert 0<lo<=hi<=1
    # Uniform ladder probability. Alternating sine series for 1.2.
    x=F(6,5)
    ss=sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(12))
    assert 0<ss**192 < (ss+x**25/factorial(25))**192 < F(14,10**7)
    assert (lo**2)*10**10//1==(hi**2)*10**10//1
    # Independent static perturbation with row sum <= .0001, plus
    # time error <= .02. Triangle and Duhamel bound the missed norm.
    fail=F(1,10000)*F(576,5)+F(2,100)
    missed=1-lo**2
    assert missed<F(17,1000)**2
    assert (F(17,1000)+fail)**2<F(1,400)
    return lo**2,hi**2

if __name__=='__main__':
    a,b=prove()
    floor=a*10**10//1
    print("96 links. Spectral width strictly below 1.9998.")
    print(f"Endpoint success in [{floor}, {floor+1}] / 10000000000.")
    print("Uniform ladder at width 2 and same duration below 0.0000014.")
    print("Worst absolute row error at most .0001 and timing error at most .02:")
    print("width at most 2 and probability > .9975.")
