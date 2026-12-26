# What survived the tests?

[Research guide](README.md) · [Interactive comparison](index.html) · [Reproduction instructions](Checks.md)

Only the first row uses measured data. The other seven are calculations in specified quantum models.

| Question | Calculation | Recorded result |
| --- | --- | --- |
| Do the two traces distinguish the reported loop signs from their reversals? | [plate.py](plate.py) | [Trace errors](plate.txt) |
| Can a third contact matter after every pair failed? | [triangle.py](triangle.py) | [Sign, timing and finite exits](triangle.txt) |
| Can probe bits recover complex amplitudes? | [static.py](static.py) | [Inversion and conditioning](static.txt) |
| Can a moving clock execute a gate while the target changes? | [clock.py](clock.py) | [Packet and order errors](clock.txt) |
| Can local couplings transfer an excitation? | [exchange.py](exchange.py) | [Finite register tests](exchange.txt) |
| Can an energy threshold determine a clock metric? | [threshold.py](threshold.py) | [Minimizations and failures](threshold.txt) |
| Can the probes infer their own scales? | [calibrate.py](calibrate.py) | [Unknown timing and rare clicks](calibrate.txt) |
| What does a delay reveal about a hidden network? | [example.py](example.py) | [Spectral recovery](example.txt) |

## Two laboratory traces

Using four separately measured magnitudes per device, the ideal Hamiltonian gives root mean square errors of **4.56 and 2.04 percentage points**. Reversing the sign gives **50.16 and 46.87 points**. The largest individual miss with the reported signs is 11.62 points. [Source and extraction](LoopData.md) explain the 284 plotted values, the calibration and the model's limitations. This checks an established interference effect. The original experiment did not test R208.

## A measurement that can disappear

[Three contacts](Triangle.md) compares two instruments. The timed instrument reads the sign perfectly, then loses it. All 402 full 108-state calculations agree with the reduced system. Shift the middle energy by one model unit and the nominal decision rule falls to 47.08% at the original peak. A different apparatus writes to a spin while an excitation leaves. Across 642 spin-branch comparisons a 512-site exit agrees with the half-line calculation to numerical precision. With an eight-site exit the worst sampled late success falls to 55.59%.

## What weak probes cost

In [the static protocol](Static.md), 16 phase inversions check the joint parity rule. Reducing the coupling from 0.1 to 0.0125 cuts the error in an extracted leading coefficient from about 0.00261 to 0.000041. But dividing clock gaps by 16 raises a condition number from about 475 to 2.14 million. An illustrative polynomial interpolation reaches $1.72\times10^{11}$. Equal scale factors merge ten distinct rates into four. Exact identification can coexist with a poor instrument.

## Independent checks on the apparatus

* [Clock](Clock.md) tests two drift strengths. The larger drift gives a worst sampled late bit error of 0.00349 at clock scale 128. A single-site launch loses direction. With two staggered clocks at scale 42 the state error is 0.0818 against the intended gate order and 1.076 against its reversal.
* [Exchange](Exchange.md) tests detuned and resonant leakage, finite oscillator cutoffs and time ordering. Increasing pulse duration from 8 to 2048 reduces detuned error from 0.146 to 0.000641. An extra resonant mode defeats the filter. The finite oscillator tests do not establish a continuum limit.
* [One extra site](Example.md) compares 36 finite graph probabilities with the integral solution. Five limiting probabilities recover three energies and their contact weights. In another case a shift of the last site is invisible through the fourth delay and changes the fifth by only 0.000235. The inversion uses exact limiting data.

## When an observer must learn the instrument too

[Calibration](Calibration.md) allows unknown positive geometric scales. The [simulation](calibrate.py) uses a two-level target with a complex, non-Hermitian port, an unknown stopping law with mass at zero and three other possible times, and exact probabilities. The estimates use the square roots of dark-click rates, with the incoming reading subtracted from the finished reading to remove the common bias. At slot 16 they give 0.5000001 and 0.6666668 for true ratios $1/2$ and $2/3$.

There is a finite estimate behind this check. Write $m=g$ on incoming and $m=g+\omega/2$ on finished. Let $V$ denote the evolution without the test slot, and let $D$ be the amplitude of projection onto the dark outcome. Keeping the diagonal shift exactly gives

```math
 \left\|D-\frac{1-e^{-2imT}}2 V\right\|\le \frac{(gT)^2}4 .
```

Indeed the single flip is orthogonal to the measured level. The second-order Duhamel remainder has norm at most $(gT)^2/2$ before the two preparation and projection factors. For $\sigma^2=\mathbb E T^2$, a Taylor bound on the scalar shift and the reverse triangle inequality in the space of square-integrable state vectors give

$$
 |\sqrt{p}-m\sigma|
 \le \left(m^2+g^2/4\right)\sqrt{\mathbb E T^4}.
$$

This estimate needs a finite fourth moment. It does not require knowing the target spectrum.

For two additional weak slots 8 and 9 the weighted bit estimate is $-0.3754214$ against the limiting $-0.3754047$. The joint event has probability $7.12\times10^{-11}$, about one in 14 billion trials. The estimate divides a joint expectation by a product of separate marginals. It is not a success probability. The next block tests just one complex mean at a known support point using the true gaps. The sampled real equations become ill-conditioned as the slots weaken. This is a check of individual steps, not a full inversion from noisy unlabelled data.

### Recovering two unknown times

A separate run assumes exactly two stopping times of unknown size and weight. Put $Z=(T/\sigma)^2$ with moments $m_j$ and $m_0=m_1=1$. If the support points are the roots of $z^2+wz+v$, then

$$
 v+w=-m_2,\qquad v+m_2w=-m_3.
$$

The determinant is the variance of $Z$. For two different times of positive weight it is strictly positive. The roots, in increasing order, give the two squared times. The weights follow from the first two moments. Solve the same two-by-two system with the unconditional and time-weighted readings as right-hand side to recover the two weights times their conditional scores.

The last block of [the test](calibrate.py) feeds this inversion only the four estimated moments and readings. At slot 6 it recovers normalized times 0.54781 and 1.44749, against true values 0.54750 and 1.44750. The first weight is 0.61011 against 0.61. The two conditional readings have opposite signs, +0.02796 and −0.21207. Averaging alone obscures the positive response. At this setting the triple coincidence has probability about $3.16\times10^{-13}$. This is a deterministic probability calculation, with no claim of adequate shot count in practice.

## Testing the measured shape

[The threshold test](Threshold.md) uses three synthetic laws. The control with two speeds takes the lower of two squared edges, $t^2-|x|^2$ and $1.15^2(t^2-2.1|x|^2)$, where both are positive on every tested direction. At the ten fitted directions its matrix has one positive and three negative eigenvalues. Yet the separate seven-reading residual has magnitude 0.07479, exceeding the 0.02302 allowance if each reported edge has error at most 0.001. A single linear reading passes the residual but fails the rank check. Two different second masses both pass. This separates three questions about a model, namely consistency, dimension and uniqueness.
