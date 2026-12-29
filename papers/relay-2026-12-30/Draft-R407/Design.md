# A four-time test with a binary decision rule

**Daniel John Murray · Bounded Observer R407 · 30 December 2026 · Prospective design**

[Hamiltonian](Clock.md) · [General theorem](Hierarchy.md) · [Special-case algebra in Lean](Four.lean) · [Report](Four-log.txt) · [Design calculation](design.py) · [Output](design.txt)

## 1. What would count

Choose times $57,58,59,60$ in units of $\pi/60$ on the clock in section 3. Reset the apparatus independently to the same initial condition for each trial. The only information reaching the device about the input is the prepared qubit. Randomize privately which output to read, with no intermediate interventions and no leakage of the selected setting to the dynamics.

* With probability one half prepare $I/2$ and score the $Z$ result at time 57 as $\pm1$. Its expectation is $s_z$.
* Otherwise select $j$ uniformly from $0,1,2$ and a fair sign. Prepare the corresponding signed equatorial axis at angle $j\pi/3$, read $Z$ at time $58+j$ and multiply the result by the input sign. The mean in this branch is $W$.

Fix all axes, signs, time units, inclusion criteria and calibration tests ahead of the run. Every launch must return a binary score. Missing detections require a fixed scoring rule and a revised error analysis, or an inconclusive test. Do not select only successful preparations. Any alternative choice of schedule, threshold or model after seeing the data needs a new test or a multiplicity adjustment.

The probability of a positive score is $P_+=(2+W+s_z)/4$. Every common classical tree has $P_+\le 11/12$. The specific model below has $P_+>0.923$. Allow at most $1/2000$ absolute systematic error in $P_+$ on either side. This is a **requirement to substantiate independently**, without using this test to fit the correction.

**Decision.** For 80,000 independent, identically distributed binary launches, reject the specified classical null at 73,600 or more plus scores. Under those conditions the probability of a false rejection is below 0.002 and the probability of missing the model is below 0.0047. An inconclusive result or a rejection tests a conjunction of premises. If trials drift or share hidden state across launches, this calculation cannot simply be reused.

## 2. An elementary proof of the classical limit

This proof is independent of the product maximization in [Contrast](Contrast.md). Refine the first instrument into Kraus operators $K_i$, writing $K_i^\dagger K_i=p_i(I+r_i\sigma_{v_i})$ with unit $v_i$ and $0\le r_i\le1$. Then $\sum_i p_i=1$ and $s_z\le\sum_i p_i r_i$. All later channels conditional on this first label are trace preserving. Hence the absolute contribution to the $`j`$th signed contrast is bounded by

```math
 \frac12\|K_i\sigma_{u_j}K_i^\dagger\|_1
 =p_i\sqrt{1-r_i^2+r_i^2(v_i\cdot u_j)^2}.
```

Indeed the Hermitian matrix has trace $2p_i r_i(v_i\cdot u_j)$ and determinant $-p_i^2(1-r_i^2)$. Projecting $v_i$ onto the measurement plane and normalizing can only increase the bound. For a zero projection choose any in-plane direction.

Suppress the branch index. With in-plane angle $\alpha$ write $u_j'=\sin^2(\alpha-j\pi/3)$ and $x_j=\sqrt{1-r^2u_j'}$. Then $\sum_j u_j'=3/2$ and $\sum_j (u_j')^2=9/8$ by expansion. Let
$$
 P(z)=1/2+(z-1/4)-(4/9)(z-1/4)^2.
$$
For $0\le x\le1$, $P(x^2)-x=(4/9)(x-1/2)^2(1-x)(2+x)\ge0$. Averaging gives
$$
 \frac13\sum_j x_j\le1-\frac{r^2+r^4}{6}
 = \frac53-r-\frac{(1-r)^2[(r+1)^2+3]}6 .
$$
Multiply by the branch probabilities and sum. Thus $W+s_z\le5/3$, precisely the tangent test of [Contrast, section 5](Contrast.md) at unit displacement for three axes. [Four.lean](Four.lean) verifies the polynomial majorant, moments, branch inequality and aggregation with the stated scalar inputs. The instrument reduction and matrix step are written arguments.

## 3. A specific autonomous model

Use [Clock, section 1](Clock.md) with $n=3$, $d=\pi/20$ replacing the small conservative choice there and $\eta=(2/3+\sqrt3-1)/2$. The free clock energies are $0,30,60,90$. The extra flag generator connects idle and level one with matrix entry one half. The environment has 20 levels. The target instants still select exactly the reset and then the three binary channels. For every three times in the **entire interval** $[0,\pi]$, the classical simulation in [Hierarchy](Hierarchy.md) still applies. The full tuple is excluded using the sharper inequality above.

The exact readings are

```math
 s_z=\cos^2(\pi/40),\qquad
 W=\frac{\eta}{3}\{1+\cos^2(\pi/60)+\cos^2(\pi/120)\}.
```

They give $s_z\simeq0.99384417$, $W\simeq0.69856047$, $P_+\simeq0.92310116$. The [calculation](design.py) checks the Hamiltonian, its later return and a rational lower bound on $P_+$ using $\cos^2 t\ge1-t^2$, $\pi<22/7$ and $\sqrt3>1.73205$. At $2\pi$ the qubit returns exactly. Adding that time permits a two-snapshot exclusion by [Clock, section 2](Clock.md).

## 4. Certifying the error probabilities

In an upper tail of $M$ Bernoulli trials with success probability $p=a/b$ the ratio of successive masses beyond $k$ is at most $\rho=(M-k)a/[(k+1)(b-a)]$. For $\rho<1$ the inclusive tail is at most

```math
 \binom Mk\,\frac{a^k(b-a)^{M-k}}{b^M(1-\rho)} .
```

Use the worst allowed $p=5503/6000$ for the classical tail at $k=73600$. For the alternative count minus outcomes with probability at most $31/400$ and $k=6401$. Monotonicity follows by coupling each trial through one uniform random variable. The script uses integer arithmetic for both comparisons, displaying rounded bounds.

**Interpretation.** A passing physical result would exclude a common four-time tree under trusted preparations, timing and scoring. It would not by itself show that every smaller tuple is classical. That part here is a mathematical property of an identified device model. A purpose-built implementation tests the construction. It cannot certify a unique law of nature or establish that a biological observer uses this mechanism.
