# Can two readers trust the same bit?

[The autonomous apparatus](Reference.md) gives the right marginal distribution at any one time in a window. That result by itself allows the bit to fluctuate almost arbitrarily between readings. Here is a stronger statement for the **reference rings** construction.

## The claim

Choose any fixed sequence of 1 to 1,000 reading times in $[15,25]$. At each time copy the memory in the computational basis to a fresh blank register, using the memory as control. Never reset the memory. Retain every copy. In one run, the probability that any two copies disagree is **below 0.24%**. With 600 independent runs the probability that **any of the scheduled decisions at the 150 threshold** is wrong is below 0.3% for either starting size. Here the threshold is one quarter of 600. The proof allows arbitrary correlations across the readings within one run.

The writing of the first memory uses the static generator. The extra copy operations are specified ideal interventions, performed according to a state-independent schedule. The apparatus does not supply their blanks or trigger them. We do not infer permanence, continuous monitoring with arbitrary feedback, a 1,000-fold gain in sample size, or agreement of general measurements in other bases.

## One run

Use the notation in Reference. Write $|c_t\rangle$ for the free reference clock vector. Throughout the reading window the single-reference success probability exceeds the comparator threshold by at least 0.02, including the finite-line error. Thus

```math
\|L c_t\|\le \exp[-N(0.02)^2]\le\rho=2^{-200}.
```

This is a property of the reference vector. It does not claim the interacting clock remains uncorrelated with the measured pair.

Before the first copy compare the actual state with the product of the free clock and the ideal output after the gate at $s_0$. The comparison in the minus sector of the memory gives a norm error at most $dA$ by one Duhamel integral. The plus sector is exact. Both sectors start with amplitude $1/\sqrt2$. Replacing the controlled undo by the full undo adds at most $2\rho$. The first state error is at most $dA/\sqrt2+2\rho$.

The reference state continues after that time with free clock and pair evolution, leaving the original memory fixed except for copying it into unused records. On a segment $[u,v]$ of the reading window the error of the actual physical propagator versus this free continuation on a **reference input** is at most

$$
4\rho+d(v-u)\rho .
$$

To verify this, enter and leave the dressed representation at cost at most $2\rho$ at each end by replacing the side-controlled gate with the full gate. Between the ends compare $K+H+R\otimes(GHG-H)$ with $K+GHG$. The difference acts only on the left and has norm at most $d=10.2$ times the left clock norm on the comparison input. The full gates at the ends conjugate $GHG$ back to $H$. This argument works for any input of the pair and pointer entangled with the earlier copies, provided the comparison clock factors off.

Apply each identical ideal copy to both evolving states. Unitarity preserves the error already accumulated. The new discrepancy on each segment is evaluated on the reference state only. The total elapsed time in the window is at most ten. Hence the final vector distance is bounded by

$$
\Delta\le dA/\sqrt2+(2+4000+10d)\rho <0.04815 .
$$

In the reference output the copies agree with one another with certainty, even if the branch carrying a zero is in coherent superposition with the branch carrying a one. Projection onto disagreement annihilates that reference output. The actual probability of any disagreement is at most $\Delta^2<0.0024$. This controls the entire string in one step. The same probabilities apply to sequential projective readings with outcomes stored and never used to control later motion.

## Across runs

On a size-35 run, count the run as positive if **any** of the copies is one. Its probability is below $0.19435+0.0037+0.0024<0.201$. On a size-36 run, count it as positive only if **all** copies are one. Its probability exceeds $0.30682-0.0037-0.0024>0.300$. We used the first readout bound and added the single disagreement event. These are proof devices for the upper and lower bounds. The actual rule always tests the number of ones at that reading.

If any decision wrongly chooses 36, at least 150 size-35 runs had a one somewhere. If any decision wrongly chooses 35, fewer than 150 size-36 runs had a one throughout. Independent preparations and monotone coupling give the two bounds

$$
\Pr(\mathrm{Bin}(600,0.201)\ge150)<0.002023,\qquad
\Pr(\mathrm{Bin}(600,0.300)<150)<0.002895.
$$

This improvement over the 5% statement uses tighter binomial tails. Repeated observation of a single bit gives no independent information about the initial size under this guarantee. The assumptions on the 600 prepared inputs are unchanged.

## Reproduce the last inequalities

This Python standard-library calculation uses exact rational bounds before decimal display. It depends on the preceding analytic proof and [clock certificate](reference.txt).

~~~python
from fractions import Fraction as Q
from math import comb
N=1200**2
rho=Q(1,2**200)
assert N*Q(1,50)**2>=200
a=Q(8,1200)+25*(rho+Q(1,10**11))
D=Q(51,5)
distance=D*a*Q(708,1000)+(4*1000+10*D+2)*rho
assert Q(708,1000)**2>=Q(1,2)
assert distance**2 < Q(24,10000)
hi = Q(19435,100000)+Q(37+24,10000)
lo = Q(30682,100000)-Q(37+24,10000)
assert hi < Q(201,1000) and lo>Q(3,10)
def risk(p,rg):
    return sum(comb(600,k)*p**k*(1-p)**(600-k) for k in rg)
x = risk(Q(201,1000),range(150,601))
y = risk(Q(3,10),range(150))
assert x<Q(2023,10**6) and y<Q(2895,10**6)
assert distance<Q(4815,100000)
print(float(distance),float(distance**2),float(x),float(y))
~~~
