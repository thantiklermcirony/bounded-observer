# Timing, conditioning and failures

**R272 · Reproducibility notes**

[Guide](README.md) · [Full forward simulation](pulses.py) · [Exact example](chain.txt) · [Strict fit](counts.txt) · [Joint fit](fit.txt)

## 1 · Even exact recovery can be fragile

A small late link influences the first endpoint only after many powers of the generator. In [the exact test](chain.py), the last link of an 18-site path changes from $1/2$ to $1$ with the preceding 16 links all $3/4$. The endpoint moments through order 33 agree. The first difference is $(3/4)^{33}$ at order 34. With a common generator norm bound $W$ and identical moments below order $m$, the Taylor series gives

$$
|f(t)-\tilde f(t)|\le 2 e^{W|t|}\frac{(W|t|)^m}{m!}.
$$

Exact derivative access at short times can conceal a severe data requirement.

In the first protocol take any two candidate early sequences obeying the mode bound $N$ and differing by at most $\epsilon$ in their $2N$ consecutive measured terms. Their difference is killed by a monic polynomial of degree $r\le 2N$ with roots on the unit circle. Its constant has modulus one and the sum of all coefficient magnitudes is at most $2^r$, by multiplying the linear factors. Therefore the missing **first** preceding term differs by at most $(2^{2N}-1)\epsilon$. This crude bound can compound. It concerns model-consistent alternatives, not arbitrary noisy fits. In either protocol a small blank count can amplify statistical errors.

## 2 · A constructed version of the 18-site chain

Use the 17 lengths of the local *Distances behind the edge* example. Four unit links come first, then thirteen from 1.0 through 2.2 at increments of 0.1. The hopping is minus the inverse length. The supplied size bound is 20. The experiment uses a new state and a new filter so that the distortion is controllable. It is not a measurement of the earlier static compressed snapshot.

At the common center of the scan use Majorana axes $a_0=X,a_1,a_2,\ldots$. Take the system state $(I+P)/D$ and final effect $(I+Q)/2$ expressed in this frame, with

```math
P=i a_0 a_3,\qquad Q=i a_3 a_\theta,\qquad
a_\theta=\cos\theta\,a_2+\sin\theta\,a_1.
```

Here $D$ is the many-body dimension. The axes anticommute and square to one. The state and effect are positive, the effect halves the rank and the blank weight is $1/2$. For the zero-field path the endpoint Majorana propagated by relative time $t$ has components $f(t)$ along $a_0$, a real even coefficient along $a_2$ and a real odd coefficient along $a_1$. Use the Jordan–Wigner convention with $a_1$ the second site's Y Majorana, so its coefficient is minus the imaginary part of the single-particle propagator entry. Write $y(t)$ for the component along $a_\theta$.

Expanding the products under the normalized trace leaves only scalar terms. For the upper timing $X(t)X$ and lower timing $X X(-t)$, respectively, the cross terms and the pulsed-to-blank weight ratios are

$$
C_+=f-y(t),\quad C_-=f+y(-t),\qquad b_\pm=1+2 f(C_\pm-f).
$$

For example the mixed term in the first cross trace is the scalar part of $Q X(t) X P$, which is $-y(t)$. Conjugating $P$ by $X(t)X$ gives coefficient $-2 f y(t)$ on $Q$. The other orientation interchanges the sign and evaluates at the opposite time. [Two hundred direct small Clifford products](counts.py) check both formulas after rotating the three orthogonal complement axes. Larger examples use the free single-particle reduction. The ground-state and other small many-body simulations in [pulses.py](pulses.py) and [fit.py](fit.py) separately propagate full amplitudes.

At zero tilt, rounding the first protocol's two arrays to six decimals with step 1.62 gave 18 sites and every length within 0.000012, including the final link. The initial distorted value 0.798505 at one step gave a reconstructed return of 0.151343 against 0.151348. At the same precision step 1.50 failed a diagnostic. Four decimals failed at both spacings. These demonstrations use rounded cross terms and assume a bandwidth below $\pi/\delta$. The tested norm was about 1.8555. Knowing a safe bandwidth in advance matters.

## 3 · Sampling experiment

In each timing pair and readout basis, simulate $M$ independent survivors. Conditional success probabilities in the sum and difference basis and in the branch basis are $1/2+C/(1+b)$ and $1/(1+b)$ respectively. Separate binomial draws produce the ratio estimate of [Port §2](Port.md). These are count simulations using the probabilities of the specified finite circuit, without modeling drift, readout faults or the number of launches needed for those survivors.

**First method.** With 59 nontrivial timing pairs, step 1.62 and zero tilt, the strict backward recurrence and inverse checks yielded a correct 18-site fit with maximum length error below 0.01 only 3 times in 100 at $M=10^{12}$. At $10^{15}$ it happened 89 times. The numerical implementation retains strict validation tolerances. These counts describe that particular solver. They are not fundamental sample lower bounds.

**Joint spectral fit.** With $L=80$, step 1.62 and tilt 0.61 the [joint fit](Joint.md) uses 158 timing pairs and both readout bases. With $M=10^4$ all 100 trials returned 18 sites, of which 67 had every link within 0.01. At $M=10^5$ all 100 met both requirements. At $M=10^3$ none recovered the correct size. At zero tilt the joint trace itself equals the return, making that setting easier. The protocols use different windows, conditioning tests and sample budgets. Their results cannot be divided into a universal speedup.

Each $L=80$, $M=10^5$ scan uses 31,600,000 retained readouts. Generating counts on a computer does not supply those laboratory records. The same initial model and end filter are held fixed within each scan. They are specified at the center for each new design.

## 4 · Tests away from the example

Using the same singular-value cutoff and $M=10^5$, draw paths of 8 through 20 sites with independent lengths uniform on $[1,1+w]$, step 1.48 and tilt uniform on $[0.3,1.3]$. For each row the required result is the correct size **and** maximum absolute link error below 0.01.

| Samples L | Width w | Fit returned | Right size | Right size and all links |
|---:|---:|---:|---:|---:|
| 100 | 0.05 | 192/200 | 125/200 | 125/200 |
| 100 | 0.30 | 198/200 | 120/200 | 118/200 |
| 240 | 0.05 | 199/200 | 165/200 | 165/200 |
| 240 | 0.30 | 200/200 | 148/200 | 148/200 |

These are exploratory generated populations. Random streams are seeded and reused across designs, with different numbers of draws. They do not give a paired comparison or a held-out laboratory test. The longer window was tried after inspecting the shorter one. In particular, a solver that returns a smooth-looking path can miss sites. The next useful improvement would give a certified interval for the number of visible modes under explicit noise and separation limits.
