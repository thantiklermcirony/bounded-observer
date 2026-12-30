# Four clocks and one binary detector

**Daniel John Murray · Bounded Observer R420 · 30 December 2026 · Proposed experiment and written bounds**

[Guide](README.md) · [Three-copy comparison](Triangle.md) · [Calculation](trial.py) · [Results](trial.txt) · [Earlier fixed-bias experiment](../Draft-R418/Settings.md)

Four clocks agree at every ordinary return time. A comparison of three copies can separate all four with a single fixed yes/no measurement. The two-wait design below needs **2,902 fresh triples** and has a worst-case misclassification probability below **0.70%** under the stated assumptions. The same detector works at one fixed wait with a tighter calibration budget and more trials.

## 1. What the detector sees

The four candidate spectra in common units are
$$
 A=(0,1,4,10,12,17),\qquad B=(0,1,8,11,13,17),\qquad
 17-A,\qquad 17-B.
$$
Here $17-A$ means reflecting each level about $17/2$. The nominal preparation has squared amplitude $1/6$ at each level. Write $\phi(t)=\sum_a w_a e^{-i E_a t}$ with $\hbar=1$. Ordinary return $|\phi(t)|^2$ depends only on the weighted energy differences, identical in the four nominal cases.

Prepare a product of three identical pure states. Evolve under the same candidate generator for effective durations $s_1,s_2,s_3$, nominally $t,2t,3t$. Use the cyclic permutation $V|a,b,c\rangle=|b,c,a\rangle$. With $u=s_2-s_1$ and $v=s_3-s_2$ its expectation is
$$
 Z=\phi(u)\phi(v)\overline{\phi(u+v)}.
$$
This follows by taking the three inner products of adjacent states around the cycle. An arbitrary common time offset cancels. At equal spacings it gives $B(t)=\phi(t)^2\overline{\phi(2t)}$, where $B(t)$ denotes the signal and $B$ without an argument denotes a candidate spectrum.

Fix the binary yes effect and its complement,
$$
 M=\tfrac12 I+\frac{1}{64}\frac{V+V^\dagger}{2}
       +\frac{21\sqrt3}{64}\frac{V-V^\dagger}{2i},\qquad I-M .
$$
Since $V^3=I$, the eigenvalues of $M$ on the $1,e^{2\pi i/3},e^{-2\pi i/3}$ sectors are $33/64,63/64,0$. This is a valid effect. It can also be implemented by measuring those sectors and accepting with those probabilities. Only the binary result enters the decision. Its mean is

```math
 p=\tfrac12+\mathrm{Re}\,Z/64+(21\sqrt3/64)\mathrm{Im}\,Z .
```

The orientation is a resource. Swapping the two nonreal detector labels reverses the imaginary sensitivity and exchanges each clock with its reflection at equal spacings. An orientation chosen fairly and then forgotten destroys that distinction. The effect commutes with the sum of three equal copy Hamiltonians since permutation leaves that sum invariant. A generator with three different rates need not commute with it. Preparing the copies, arranging their durations, joining them under equal readout conditions and implementing the oriented detector are assumptions.

## 2. Two windows and a majority in each

Choose the design before collecting data. In window 1 let **both** adjacent spacings lie in $[0.72,0.74]$. In window 2 both must lie in $[1.13,1.15]$. There is no requirement that the two spacings within either window be identical. A common nominal time error of up to $0.01$ with exact rates $1,2,3$ is one way to meet the constraint.

For the table below the two numeric columns give ideal equal-spacing ranges over each full window at uniform weights. All endpoints have been rounded outwards. The final column tells how to call a winner after the error allowances.

| Candidate | Window 1 | Window 2 | Majority pattern |
|---|---:|---:|---|
| $A$ | .448–.455 | .552–.554 | No, Yes |
| $B$ | .460–.463 | .445–.447 | No, No |
| $17-A$ | .544–.551 | .445–.447 | Yes, No |
| $17-B$ | .539–.541 | .552–.554 | Yes, Yes |

Use **2,001** trials for window 1 and **901** for window 2. A Yes majority requires at least 1,001 or 451 acceptances respectively. Count every trial. The tolerances below leave at least $.030$ and $.045$ separation from one half. Thus the two risks of a wrong majority are bounded by
$$
 \Pr[\mathrm{Bin}(2001,.470)\ge1001]<.003608,\qquad
 \Pr[\mathrm{Bin}(901,.455)\ge451]<.003388 .
$$
Their sum is less than $.007$. The [calculation](trial.py) sums both tails as exact rational numbers. The guarantee requires the probability bounds conditional on every prior record history. Fresh independent trials suffice. More generally, couple each error bit to a fresh uniform random number and dominate it by the corresponding worst-endpoint Bernoulli bit. Bounds on unconditional means alone cannot rule out a fault shared across the whole run.

### Timing and weight allowances

The following costs may be taken together. Each trial may have its own common preparation weights for the three copies, with $\sum_a |w_a-1/6|\le .01$. The nominal level differences are fixed. The calculation certifies that the uniform-weight magnitudes $|\phi(t)|,|\phi(2t)|$ are both at most $.51$ in both windows. Weight perturbation changes either amplitude by at most $.01$. By expanding the product, the change in the equal-spacing signal is at most $.52^3-.51^3$.

**Unequal spacings cost only second order at their midpoint.** Write $t=(u+v)/2$ and $d=(u-v)/2$. Then $|d|\le.01$ and $t$ lies in the same window. Symmetry of the sum gives
$$
 \phi(t+d)\phi(t-d)-\phi(t)^2
 =\sum_{a,b}w_aw_b e^{-i(E_a+E_b)t}
   \big(\cos((E_a-E_b)d)-1\big).
$$
Its magnitude is bounded by $`\mathrm{Var}_w(E)d^2`$ using $1-\cos x\le x^2/2$. Each nominal variance is $341/9$. Computing the new second moment about the old mean upper-bounds its variance by $341/9+.01\max_a(E_a-\bar E)^2<39$. Multiplication by $|\phi(2t)|$ costs a factor at most $.52$.

The detector converts a signal discrepancy into at most $.57$ times its magnitude by Cauchy–Schwarz. Allow a further **$.001$ total absolute probability error per trial** for all other effects together. The full cost is bounded by
$$
 .57\left(.52^3-.51^3+.52\cdot39\cdot .01^2\right)+.001
 < .006692 < .007
$$
with the inequalities checked using exact fractions. The separate $.001$ allowance must cover imperfect readout, copy mismatch and unmodelled evolution. For example, if each actual input density differs from its intended copy by trace distance at most $.0003$ and the three inputs remain a product, telescoping the three factors costs at most $.0009$ in any effect probability. Unchecked correlations between copies are outside that argument.

## 3. One wait as an alternative

With exact spacings $1.49$ and uniform weights the same detector gives the four probabilities below. This separate protocol allows **$.001$ total** absolute probability error from these nominal predictions, including all timing, weight and detector effects.

| Candidate | Predicted yes probability | Yes count in 6,000 trials |
|---|---:|---:|
| $A$ | .44409231 | 0–2,783 |
| $17-B$ | .48323440 | 2,784–3,005 |
| $B$ | .51968459 | 3,006–3,227 |
| $17-A$ | .55610881 | 3,228–6,000 |

Classify by the count interval. Enclosing the nominal probabilities outwards in thousandths and adding the error allowance, the largest sum of adverse binomial tails is below **0.94%**. This design trades calibration and sample cost for one fewer setting.

**Negative controls.** At spacing $\pi$, all four give $Z=1/9$ and $p=289/576$. At $\pi/2$ the values are $Z=-2i/27$ for $A,17-B$ and $+2i/27$ for $B,17-A$. Even infinitely many repetitions of either one of these settings alone leave ambiguities. These controls follow directly from the fourth roots of unity. The specified four-way classification assumes one of the four hypotheses. A count always receives a label and cannot by itself establish that assumption.

## 4. How the probability bands were checked

At uniform weights $Z$ at equal spacings is the average of $e^{-ift}$ over all 216 frequencies $f=E_a+E_b-2E_c$. For $|\phi(rt)|^2$ average over the 36 frequencies $r(E_a-E_b)$ with $r=1,2$. All have magnitude at most 34. The script evaluates sine and cosine through Taylor degree 180 using integer moments at grid step $.001$ and at $1.49$. For the largest argument the integral remainder is at most $(34\cdot1.49)^{181}/181!<10^{-19}$. The coefficient $\sqrt3$ is enclosed between consecutive trillionths by squaring.

For interpolation between grid points, the probability has absolute second derivative at most $.57\cdot6\mathrm{Var}(E)$ since the mean square frequency is $6\mathrm{Var}(E)$. The corresponding bound for $|\phi(rt)|^2$ is $2r^2\mathrm{Var}(E)$. On a cell of width $h$, linear interpolation costs at most $h^2/8$ times the derivative bound. A separate numerical calculation applies the actual cyclic permutation on 216 amplitudes at the three nominal settings to check the sign convention.

The settings were chosen by numerical exploration and then enclosed independently. These are model predictions and sufficient test sizes. No optimality, priority or laboratory result is claimed.
