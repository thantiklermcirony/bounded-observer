"""Fixed six-vertex discrimination test. Synthetic counts only."""
from fractions import Fraction as F
from math import factorial
import numpy as np
from six import motion, direct

def enough(n,margin,events,limit):
    x=2*n*margin**2
    assert x>0 and sum(x**i/factorial(i) for i in range(45))>events*limit

def main():
    rng=np.random.default_rng(1481)
    for n,bias in ((145000,F(0)),(210000,F(1,1000))):
        enough(n,F(1,162)-bias,1,50000)
        for s in (1,-1):
            f,k,t,p,r=direct(motion(s),1)
            obs=p-s*bias
            assert 3*(p-F(1,3))*6**3==2*k
            assert f==F(36*(3*r-(3*p-1)/2)-5,210)
            assert F(36,2)*(3*p-1)==k/6
            assert F(1,3)*s<obs*s
            # Fresh exact integer random choices for rational Bernoulli rates.
            j=int(np.count_nonzero(rng.integers(obs.denominator,size=n)<obs.numerator))
            print("seam",s,"trials",n,"adverse bias",bias,"synthetic hits",j,
                  "classified",1 if 3*j>n else -1)
    # Joint error of estimating the three swap means and two cycle frequencies.
    n=350000
    enough(n,F(3,700),10,10000)
    print("Fidelity to 0.01 except 1/10000, sufficient per setting",n)
    print("Simple decision risk below 1/50000 per seam for both bias budgets")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
