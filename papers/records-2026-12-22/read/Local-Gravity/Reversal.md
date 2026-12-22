[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Reversal.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reverse the signal before looking at the clock

[Guide](README.md) · [Competing channel](Receiver.md) · [Clock response](Linear.md) · [Test calculations](../../collection/Local-Gravity/checks.txt)

Two physically different constructions give the same impressive fourth-moment contrast. The most useful control is to stop processing both outputs in the same way.

## 1. A symmetry with a zero prediction

Replace the number preparations by the two displaced vacua with $\langle Q\rangle=\pm a$, $\langle P\rangle=0$, $a>0$, and vacuum covariance. Take the same centred Gaussian complement in both, independent of the selected pair. Leave the idle field in a common parity-invariant state. The two preparations have identical uncentred second moments, including all gradient and velocity terms. They have equal input energy and differ by simultaneous inversion of the signal and probes. At $a=\sqrt2$ the selected mean occupation is one. Matching here is between the two displaced inputs. It need not match the earlier two-quantum total.

The gravity construction has an exact sign symmetry. Invert $\psi,\chi_1,\chi_2$ together. The quadratic potential, kinetic stress, controller forces and the initial reference are invariant. The clock variables, rods and metric are unchanged. So are the Wick ordered operators in [Linear](Linear.md) and their time-ordered controlled evolutions. In particular if the readout depends only on these invariant observables, for every outcome event $E$,
$$
 \boxed{\Pr(E|+a)-\Pr(E|-a)=0.} \tag{1}
$$
In operator terms the two states are related by parity and each readout effect commutes with it. This result does not require small $H$, a precision assumption or saturation of a variance bound. It extends to any completion retaining the same symmetry and the readout restriction. An apparatus that probes the sign of $\psi$ independently is outside the restriction.

## 2. An exact alternative

The reciprocal receiver has the same simultaneous parity when $B$ is also inverted. Its **raw receiving field is odd**. The squared output discarded this distinction. For the raw linear port of [Receiver](Receiver.md) the two normalized position laws are Gaussian, with means $\pm a$ and common variance $\sigma^2=1/2+w_N$. Read the sine quadrature of the register, with click law $(1+\sin(\lambda X_{\rm out}))/2$ conditional on the position. Equivalently use a direct opposite-arm pulse with no memory variance. The gap is
$$
 \Delta_{\rm odd}=e^{-\lambda^2\sigma^2/2}\sin(\lambda a).
$$
Choose the area in advance as $\lambda=\pi/(2a)$ using an independent gain calibration. This gives
$$
 \boxed{\Delta_{\rm odd}=\exp[-\pi^2(1+2w_N)/(16a^2)].} \tag{2}
$$
For $a=\sqrt2$ and negligible added noise the difference is about 73.46 percentage points. Even with $w_N=1/2$ it exceeds 53 percentage points. This setting gives a simple formula. It is not required to maximize the contrast.

## 3. Eliminate the unknown Gaussian noise

Use the same pointer channel and the same independently calibrated gain on both tests. Define $C$ as the middle-minus-mixture **positive sign** contrast with the vacuum mean square subtracted, and $C_0=1/\sqrt{2\pi e}$. The linear Gaussian alternative requires $C=C_0/(1+2w_N)^2$. Eliminating $w_N$ gives a direct equality with no fitted variance,

```math
 \boxed{\displaystyle
 -\sqrt{C/C_0}\,\log\Delta_{\rm odd}=\frac{\pi^2}{16a^2},\qquad 0<C\le C_0 .} \tag{3}
```

Use the same added noise on both ports. For example take both decisions on the same type of memory. Do not combine a noisy memory test and a memory-free register without correcting for that change. Equation (3) also applies with $C$ the quadratic Ramsey contrast and $C_0=3/(2\cdot5^{5/4})$ if the quadratic phase is set from independent calibration. A lower bound $C\ge C_{\min}>0$ yields $\Delta_{\rm odd}\ge\exp[-\pi^2\sqrt{C_0/C_{\min}}/(16a^2)]$ under these assumptions. The linear alternative cannot hide the odd signal in arbitrarily large common Gaussian noise while retaining that even contrast.

## 4. What can be decided

Define the port by its physical role, the receiving degree of freedom **before any downstream squaring**. Use a fixed gain in each calibrated device and blind the decoder to the input label. Randomize input order and source sign. Check the zero-drive baseline, phase offset and sign convention with an independent reference. Verify that an intentional displacement reaches a known linear reference channel. Test for unintended direct pickup, preparation-dependent gain, selection of successful trials and drift. For an unknown constant phase offset, two register phases separated by $\pi/2$ estimate the two components of the characteristic-function difference. Their vector magnitude divided by two recovers the sine gap at the proposed area. Account for that two-component test in any statistical design.

* A verified nonzero odd effect contradicts the parity-preserving clock-only explanation under those controls.
* A positive even effect and an odd upper bound below the corresponding lower bound from (3) contradict the specified direct linear Gaussian alternative.
* If the only accessible output has already been squared, both sign reversals can be invisible. An even nonlinear channel or two interfering direct paths can also evade the comparison. Passing (1) does not establish that gravity caused the signal.

These are distinct mechanisms and distinct raw observables. It would be invalid to fit an arbitrary response transformation separately to each input. Equations (1)–(3) specify what must be identifiable to use this test. The [200-per-group calculation](Power.md) concerns the ideal even Ramsey bit only. It is not a power calculation for this joint comparison.

## 5. A joint finite-trial rule for the two specified models

Here is a separate design, using the **sign** contrast $C$ and a fixed phase for the odd decision. Fix $a=\sqrt2$. Use 400 independent trials in each of four groups, middle, independently redrawn endpoint mixture, positive displacement and negative displacement. Retain every trial. Freeze calibration, vacuum subtraction, switch settings and the sign of the register phase before the four groups. This plan presumes both raw ports are accessible in the sense above. In the clock case the raw port is the normalized clock difference and the sign test is on that difference itself. In the direct case the raw port is the field pointer, and the sign test follows squaring and vacuum subtraction. The two transduction hypotheses must be specified in advance. There must be one accessible final sign channel and an independent tap on its physical input. The experimentalist always reads the same two ports. Identity versus squaring describes proposed internal hardware, never a choice of how to process the same data after seeing them.

Let $\widehat C,\widehat D$ be the two differences of sample proportions. The following inference uses independent Bernoulli trials with fixed probabilities per group and no systematic error. Each difference averages $2N$ signed terms of range $1/N$. Hoeffding's inequality bounds either tail at radius $r$ by $\exp(-Nr^2)$. With $N=400,r=0.123$, the probability that either interval misses the true difference is at most $4e^{-400r^2}<0.01$.

* Reject the clock-only parity prediction if $|\widehat D|>r$.
* For the specified direct channel, intersect the interval for $C$ with $(0,C_0]$. Reject if empty. Otherwise compare the interval for $D$ to the range from (3) over the intersection, allowing zero as a limiting lower endpoint. Reject if disjoint. One can use only the lower bound for a more conservative rejection.

For example, if $\widehat C\ge0.15$ and $|\widehat D|\le0.12$, the lower bound on $C$ is at least $0.027$. The direct channel would require $D>0.39$, while the observed upper bound is at most $0.243$. The clock-only zero remains inside its interval. With the ideal sign contrast $C_0$ and exact parity, the probability of this sufficient outcome is at least
$$
 1-e^{-400(C_0-0.15)^2}-2e^{-400(0.12)^2}>0.95 .
$$
See [checks](../../collection/Local-Gravity/checks.txt). The bound applies to this preselected comparison only. It does not budget for calibrating a physical response, choosing among ports after seeing results, visibility loss, multiple designs or detecting a tiny gravitational signal. There are no collected trials in this report.
