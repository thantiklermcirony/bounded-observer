[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Ninth.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The ninth tick

**Bounded Observer · A proposed 80-run test of whether a passing signal changes a later response · 20 December 2026**

On two equal four-tick paths, measure the chance of escape on the first return. Repeat with the launch delayed by five ticks. Now lengthen just the second path by one tick and measure the chance of escape **on tick nine only**. Can this last probability exceed the average of the first two?

If every arm has a phase already specified for each tick, independent of the path taken and unchanged by the traveller or the setting, the answer is no. This remains true for arbitrarily correlated random phase histories. If the traveller can change one internal bit, the two early probabilities can both be zero while the ninth-tick probability is **one quarter**. A positive result would challenge the specified model of unresponsive phases. A classical wave system can also reproduce these amplitudes.

[Return law](Lifetime.md) · [Exact decision and circuit checks](../../collection/The-Ninth-Tick/ninth.py) · [Power](../../collection/The-Ninth-Tick/ninth.json) · [More precise calibration under stronger premises](../../collection/The-Ninth-Tick/returntest.py)

## 1. A path inequality

Use the balanced junction and launch $u$ in [Lifetime §1](Lifetime.md). The lead has no incoming amplitude until after the test. Each loop has a fixed minus sign per completed lap. Treat one trial as beginning at an agreed time 0. At tick interval $j$ every occupied slot of arm A acquires a unit factor $a_j$ and every slot of B a factor $b_j$. These are shared by all positions of that arm at that time. Their joint law is allowed to vary arbitrarily within a trial. For a given history it is unchanged when we change the launch time, select a different arm, or change the number of slots. This is the nonresponsive model. A delay element with its own extra phase, loss, dispersion or which-position marking requires a different calibration.

For general lengths $n,n+1$ with $n\ge2$ set

$$
U=\prod_{j=0}^{n-1}a_j\bar b_j,\qquad
V=\prod_{j=n+1}^{2n}a_j\bar b_j .
$$

For equal arms of length $n$, a first return at clock time $n$ for launch 0 has escape probability $q_0=|1-U|^2/4$. The same setup launched at $n+1$ has first-return escape probability $q_1=|1-V|^2/4$. Each path contributes amplitude of modulus $1/2$ with opposite signs at the outward port.

For unequal arms the only ways to a return at $2n+1$ are A then B or B then A. Indeed $kn+\ell(n+1)=2n+1$ for nonnegative integers requires $k=\ell=1$. Each contributes amplitude of modulus $1/4$ at that port. The projected amplitudes have opposite signs. Both histories occupy B during the middle interval $n$, so that factor cancels. The probability of **exit at this specified time**, unconditioned on earlier detections, is $p=|U-V|^2/16$. By the squared triangle inequality,

$$
\boxed{p\le(q_0+q_1)/2.}
$$

Average over the exogenous history to obtain the same inequality for the three observable rates. No independence between time blocks has been invoked. The inequality becomes sharp in the small-error limit $U=e^{i\epsilon}, V=e^{-i\epsilon}$. It can be loose when both phases carry the same bias.

## 2. A reversible example that breaks it

Take a single side bit initially zero at time 0. It is unaffected by an empty device. When the excitation is in A apply $L=\mathrm{diag}(1,e^{i\pi/4})$ to the bit. In B apply $R=X$ to toggle it. Use this rule on **each occupied tick**, then shift and scatter. The slot labels can be internal delay states in a common local device with a shared controller. Widely separated arms would need a physical route for the shared bit and an amended time model. The bit is a supplied additional degree of freedom.

On either four-step calibration $L^4|0\rangle=R^4|0\rangle=|0\rangle$. The late calibration starts from the same preparation because the device has been empty. Thus $q_0=q_1=0$. In the unequal case

$$
R^5L^4|0\rangle=|1\rangle,\qquad L^4R^5|0\rangle=-|1\rangle .
$$

The two amplitudes now add at the exit. Their total modulus is $1/2$, giving $p=1/4$. The two components of an ordinary classical wave, acted on by a phase shifter and a component exchange, obey the same linear equations. Along simultaneous paths the state of the side register in the quantum version may be entangled with the path. Treating it as an ordinary measured path flag would generally spoil interference. The test alone cannot establish quantum behaviour of the memory, a unique implementation, conscious experience or a coupling to gravitational stress.

## 3. Decision rule before data

1. Use 40 independent fresh probe trials of the four-and-five circuit, recording whether the excitation exits on tick 9. Count successes $X$. Earlier exits count as zeros. Also keep all exit times, missing detections and activity after the designated window as diagnostics.
2. Use 40 independent fresh control trials. For each choose early or late by an independent fair coin. Keep the arms four and four and count exits on the first return after that launch, at clock time 4 or 9 respectively. Let $C$ be the total. Randomly interleave controls and probes. Conceal the branch from any external phase scheduler until the trial conditions have been fixed.
3. Predefine event bins, independent preparations, completeness checks and an error model before running. Do not condition on a photon surviving to the selected bin. This plan assumes a tagged excitation with calibrated event classification and identical trial populations. Missing event histories or setting-dependent detection errors require an amended test. No run or external registration has taken place.
4. Under the scalar-phase model $X\sim\mathrm{Bin}(40,p)$ and $C\sim\mathrm{Bin}(40,q)$ independently with $p\le q$. For $k=X+C$, flag a discrepancy if

$$
\frac{\sum_{j=X}^{\min(40,k)}\binom{40}j\binom{40}{k-j}}{\binom{80}k}\le0.05 .
$$

At equality of probabilities the conditional distribution given $k$ is hypergeometric, by multiplying the two binomial probabilities. For $`p<q`$ the weights acquire an extra factor $[p(1-q)/(q(1-p))]^j$, decreasing in $j$. The upper tail can only shrink. Endpoints follow directly or by continuity. This proves the one-sided size bound without estimating a common probability.

If $C=0$, five or more probe exits trigger the test. Five give a conditional tail about 0.02737. Under the ideal reversible example the probability of flagging is $\Pr[\mathrm{Bin}(40,1/4)\ge5]=0.98395776\ldots$. With independent symmetric event-label flips in both arms, exact powers at error rates 1%, 2%, 5% and 10% are 95.61%, 92.77%, 82.93% and 65.54%. These calculations exclude setting-dependent calibration errors and correlations across trials. The model assumptions, not the nominal count of 80, determine whether the error guarantee applies.

[ninth.py](../../collection/The-Ninth-Tick/ninth.py) independently propagates every occupied slot through the junction and the two-dimensional side register. It checks both calibrations, the ninth exit, 500 arbitrary phase histories including other path lengths, all 81 conditional totals and exact rational binomial probabilities. These are synthetic predictions. [Ninth.lean](../../collection/The-Ninth-Tick/Ninth.lean) checks the two-lap count, the phase inequality, the order contrast and the boundary decisions with no control exits. The separate [intervention test](Carrier.md) measures residence for an initially written flag. Here the passing excitation acts back on a phase controller.

## 4. An additional prediction under independent damping

This secondary design is separate from the 80-run test. Assume static arm phases and a real inter-arm coherence multiplier $\eta$ per tick, shared by every slot pair on distinct arms. Coherence within an arm is unchanged. At equal length $n$, measure first-return survival signs, positive for remaining and negative for leaving. Take one setting with the original phases and one with a calibrated extra $\pi/2$ phase on one return. The two means $c,s$ have squared sum $\eta^{2n}$ regardless of the original phase difference.

On the unequal paths the two histories differ in arm membership for $2n$ intervals, occupying B together for one interval. Each accumulates one of each static return phase. The selected exit probability is therefore

$$
8p+c^2+s^2=1.
$$

To avoid squaring noisy sample means, for each calibration draw randomly choose one quadrature and measure two independent fresh signs in it. Their disagreement probability is $f=1/2-(c^2+s^2)/4=1/4+2p$. Use 2,048 such pairs and 2,048 independent unequal-path trials. If $F,X$ are the disagreement and selected-exit counts, flag $|F-512-2X|\ge138$. The independent bounded sum inequality gives a two-sided error bound $2\exp[-2(138)^2/(5\cdot2048)]<0.04850$ since the squared ranges are 1 and 4 per pair of contributions. [returntest.py](../../collection/The-Ninth-Tick/returntest.py) verifies 384 propagation cases and exact example binomial powers in [returntest.json](../../collection/The-Ninth-Tick/returntest.json).

A randomly changing phase that is fixed throughout each trial can add incoherence to the calibration averages while still canceling on the two-lap paths. It may violate this stronger equality and obey §1 perfectly. That is why the two tests have different interpretations.
