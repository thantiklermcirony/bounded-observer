# Hearing a difference after the first signal

**R556 · Two tests of one specified model**  
[Why the first 32 orders agree](Horizon.md) · [Optimal bounded polynomial at order 33](Precision.md) · [Energy calculation](later.txt) · [Contact calculation](contact.txt)

Two possible initial circumferences, 35 and 36. Two adjacent particles. Can an observer tell which preparation was used without being told the circumference? In the model the answer is yes, even if the only reading is whether the particles are still neighbours at a specified time.

Here we set $U=0$, $h=1$, $a=2$, zero price for size, and allow $0.45\le m\le0.55$. Units are fixed by $h$ and $\hbar=1$. The observation laws are the usual quantum probabilities. Either use the unbounded graph or the ring with a maximum of 60. Both tests require the same choice of initial size across independent fresh trials. Neither follows a single pair through repeated invasive observations.

| Test | What is read per trial | Sufficient independent trials for either error at most 5% |
|---|---|---:|
| Energy, two candidate sizes | One calibrated energy | 43 |
| Same, absolute energy error at most $10^{-4}$ | One clipped energy | 74 |
| Neighbours, two candidate sizes | One bit at $t=10$ | 600 |

The figures are sufficient bounds for preselected rules under the specified model. They are neither experimental results nor sample minima. The energy instrument may itself require global access. The neighbour test needs only a relation but has to know when to read it.

## 1. Why the first difference is a poor guide to the cost

Start with the nominal $m=0.5$. At half-width $W=5$ the best contrast of any degree-33 polynomial bounded by one throughout the certified energy interval is about $0.000316913$. For the two-sample sign test in [Precision](Precision.md), that gives a conservative sufficient count of **477,247,686 per preparation**. The calculation concerns a restricted class of observables.

Evaluate $T_n(E/W)$ instead, where $T_n(\cos\theta)=\cos(n\theta)$. There is no need to collect a separate energy measurement for each degree. The observer keeps the same energy readings and changes the number applied to each one. With $D_n$ denoting the expected score at 35 minus that at 36, exact rational recurrence gives

| $n$ | $D_n$, rounded | Sufficient count per preparation |
|---:|---:|---:|
| 33 | 0.000316913 | 477,247,686 |
| 45 | 0.749171963 | 86 |
| 46 | −0.761772666 | 83 |
| 48 | 0.727755019 | 91 |

For 46 reverse the score sign before testing. Degree 46 wins among the individual $T_n$ for $0\le n\le49$ at this width. This is a search on the generator, independent of sampled data. It makes no optimality claim across mixtures, higher degrees or other readouts. At order 33 a single exchanged walk supplies the entire signal. At later orders many walks can contribute. The first inequality on the moments misses this structure.

## 2. A fixed score that tolerates an uncertain link

Fix the score $Y=T_{48}(E/5.1)$. The norm of motion is at most $2a+2m\le5.1$ by the directed counts. The score is bounded by one. For both starting states all diagonal powers through 49 are insensitive to the cap at 60. A path that visits 61 and returns needs at least 50 steps.

The [integer recurrence](later.py) computes polynomials of degree at most 48 in $m$, one for each initial state. At the 49 equally spaced rational values of $m$ in the interval it evaluates the diagonal using directed orbits. The operation is exact because the diagonal similarity leaves those entries invariant. Set $x=(m-0.45)/0.10$. Recover each polynomial in the basis $\binom{48}j x^j(1-x)^{48-j}$ by exact interpolation, and verify all 49 values after conversion. Uniqueness follows from the degree bound. These basis functions are nonnegative and sum to one, so the smallest and largest coefficients enclose each whole curve. Rounded outward,

$$
0.02934<\mathbb E_{35}Y<0.04207,\qquad
-0.76193<\mathbb E_{36}Y<-0.73169 .
$$

An [independent coefficient recursion](interval.py) checks monotonicity by bounding the derivative term by term after shifting the variable to $20m-9$. [Its output](interval.txt) gives contrast above 0.773763 for shared $m$. The exact [Bernstein bound](later.txt) gives contrast above 0.761043 even if the two links differ. A [symmetric sparse recurrence](crosscheck.py) agrees at both ends and the midpoint, with the same [values at caps 60 and 75](crosscheck.txt).

**Single unknown preparation.** Average $Y$ over 43 fresh energy records. Choose 35 if the mean is at least $-0.35$ and 36 otherwise. The distance to the wrong side is at least $3/8$ in expectation. For independent readings in $[-1,1]$ the one-sided [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) is $\exp[-N(3/8)^2/2]$, below 5% at 43. An absolute energy error of at most $\eta$ after clipping to the certified interval changes a score by at most $48^2\eta/5.1$ because $|T_n'|\le n^2$ on $[-1,1]$. At $\eta=10^{-4}$, reduce the margin by that amount and 74 records suffice. A systematic calibration error larger than the allowed amount is outside this conclusion.

**Two known preparations.** To test a nonpositive mean difference against a difference at least $3/4$, use threshold $3/8$. The calculation in Precision gives 86 per preparation, or 148 with the same bounded measurement error. This is a different statistical question from labelling a single preparation.

**Synthetic check.** A separate [dense diagonalisation](pilot.py) used the generator's spectral probabilities, three intermediate link values and seed 556. In [120,000 simulated batches](pilot.txt) of 43, one classification failed. A single reading with the same threshold frequently failed. This simulation tests implementation consistency. It supplies no empirical estimate of error in nature. Changing the eigensolver or the random sampling implementation may change the exact batch counts.

## 3. Eliminating the energy instrument

Prepare, evolve until $t=10$, record whether the two particles are adjacent at **any** circumference, and discard that trial. No size appears in the projector $`P=1_{\{d=1\}}`$. Define

```math
p_L(m)=\|P\exp(-10iH(m))|L,1\rangle\|^2.
```

The time was selected by scanning the model. It has to be fixed before taking any experimental data. At $m=0.5$, $p_{35}\simeq0.172951$ and $p_{36}\simeq0.323362$. The bounds below hold for the whole link interval.

**Exact-arithmetic certificate.** The [contact program](contact.py) evaluates the degree-164 Taylor polynomial of the evolution on the uncapped graph. Each finite power touches only finitely many sites. At the nine values $m=j/80$ for $36\le j\le44$, multiplying $10H$ by 8 gives integer links. A common denominator $8^{164}164!$ suffices for the full polynomial, with even and odd terms accumulated separately. Under the directed orbit representation the squared amplitude of each contact orbit receives the factor $s_{\rm start}/s_{\rm end}$. This is two at the equal-gap site $(1,1)$, one at every other contact. The sign of the imaginary component drops out of its square.

For real spectral arguments the exponential Taylor remainder has modulus at most $\epsilon=51^{165}/165!$ by the integral remainder along the imaginary axis. The spectral theorem therefore bounds the probability error by $(2+\epsilon)\epsilon<10^{-12}$. This bound needs the unitary remainder, since the Taylor terms can be individually huge.

**Between the points.** Write $H(m)=A+mB$. The links give $`\|B\|\le2`$. Differentiating the unitary by inserting $B$ once and twice in the time integral gives $`\|\partial_m\psi\|\le20`$ and $`\|\partial_m^2\psi\|\le400`$ at time 10. Use $P-I/2$ in the expectation, adding the constant $1/2$ back. Its norm is $1/2$, hence $|p_L''|\le400+20^2=800$. Linear interpolation across a gap $1/80$ has error at most $800/(8\cdot80^2)$. The [resulting exact comparisons](contact.txt), rounded outwards, are

$$
p_{35}<0.19435,\qquad p_{36}>0.30682 .
$$

The bounds also work at cap 60 with negligible extra error. The [cap estimate](Pair.md) with $\alpha=2$ bounds the probability change by $2e^{-48}(e^{5.5\sinh 2}-1)/\sinh 2<10^{-12}$.

**Decision.** For 600 independent trials choose 36 if at least a quarter are adjacent, and 35 otherwise. The probability of either error is at most $\exp[-2\cdot600(0.05)^2]<0.05$. The extra precision of the displayed enclosure is unnecessary. A counter with a saturated value of 150 successes and a separate trial counter suffice.

## 4. A finite clock, with its cost exposed

The time in this calculation is a resource. Here is one explicit substitute for a perfectly timed readout. Couple the protocol to an independent counter which fires after 160,000 exponential waiting intervals, each of rate 16,000 in the chosen units. It can be represented by 160,001 classical stages, or 18 counter bits plus a source of ticks. The stop time $\tau$ has mean 10 and variance $100/160000$. Assume a fresh clock per trial and no disturbance before it fires.

For both initial states $`\|H\psi\|^2=a^2+m^2\le4.3025`$ and $`\|H^2\psi\|\le5.1\sqrt{4.3025}`$ at all times by unitarity. Again center the projector. The second time derivative of the contact probability has absolute value at most $4.3025+5.1\sqrt{4.3025}<15$. Taylor expansion about 10 now bounds the change after averaging over the random time by $`15\,\mathrm{Var}(\tau)/2=0.0046875`$. The linear term cancels. The resulting probabilities are still below 0.20 and above 0.30, so the same 600-trial test works.

This exhibits a bounded readout conditional on a calibrated, independent tick process. The rate, preparation, measurement interaction and resets come from outside the two-particle Hamiltonian. A change of all rates together with the reciprocal change of time cannot be detected by this experiment. An autonomous clock built from the same dynamics, with its back-action and record costs included, is an open requirement. The calculation predicts what such an instrument would have to preserve.
