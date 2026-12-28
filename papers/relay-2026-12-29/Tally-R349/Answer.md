# One bit about the wiring, with the signal restored

**Daniel John Murray · Bounded Observer · R349 supplement · 29 December 2026 · Research draft**

[PDF](Answer.pdf) · [Underlying model](../Inside-R349/Local.md) · [Counter alternative](README.md) · [Formal scope](Checks.md)

## 1. A different question needs a different experiment

A detector is attached to a network of four sites. Its operator knows there are two possible ways to mark three of the six connections. In one the marked bonds form a star. In the other they form a triangle. The physical question is which one is present.

If we want the greatest difference between the two return probabilities after two sign flips, one optimal choice of waits is 2, 3 and 2 ticks. If we want to settle the question in one ideal reading and leave the signal ready again, a different choice of waits permits a simple solution.

**Construction.** Wait 2, 2 and 3 ticks instead. One layout is exactly silent. For the other, the probability is large enough to amplify to one with two applications of a single extra phase. Copy the resulting bit at tick 25. Continue to tick 54 and the signal and clock have returned to their initial states. The bit is still there.

**Restriction.** No finite sequence of sign flips and quarter turns at the bonds can make the same exact binary separation by a final return test in this model. The two probabilities can nevertheless come as close to zero and one as desired. The obstruction is a property of the available operations. It depends on neither an assumed spatial distance between the labels nor a conjecture about consciousness.

Both results assume an ideal step, an exact promise of two devices and a prepared input. No hardware measurement is reported.

## 2. The device and its two possible answers

Let $B$ be the oriented incidence matrix of the complete graph on four vertices, with rows in order $01,02,03,12,13,23$ for the star. Exchange rows three and four for the triangle. The first three rows are always the addressed bonds $e,f,g$. Use the ten-dimensional scalar wave step

```math
H=\begin{pmatrix}0&B^\top\\ B&0\end{pmatrix},
\qquad U=\exp(-i\pi H/6)=I-i\frac{\sqrt3}{4}H-\frac18 H^2 .
```

The nonzero singular values of $B$ are two, so $U^6=I$. Put $P=|e\rangle\langle e|$ and write $R_j$ for a sign flip at bond $j$. For waits $a,b,c$ set $W=U^c R_g U^b R_f U^a$. With $d_t=1-\cos(\pi t/3)$ and $\Pi=BB^\top/4$, the bond block of $U^t$ is $I-d_t\Pi$. Expanding the two flips gives

```math
\begin{aligned}
\langle e|W|e\rangle
={}&1-\frac{d_{a+b+c}}2-\frac{d_a d_{b+c}+d_c d_{a+b}}8\\
&-4d_a d_b d_c\Pi_{ef}\Pi_{fg}\Pi_{ge}.
\end{aligned}
```

The product is $1/64$ on the star and $-1/64$ on the triangle. With $(a,b,c)=(2,2,3)$ the amplitudes are zero and $9/16$. A complete check over the 216 timing triples modulo six gives four choices with one probability zero and the other at least $1/4$. They are $(2,2,3),(3,2,2),(3,4,4),(4,4,3)$. All four give the same two probabilities.

That threshold comes from the next step. It is the point at which a single round with equal phases can remove the entire unwanted component for a known nontrivial probability.

## 3. A calibrated phase and a retained record

For a unit complex number $z$ let $D=I+(z-1)P$. Apply the word

```math
V=W D W^* D W .
```

Put $\mu=\langle e|W|e\rangle$ and $p=|\mu|^2$. Expansion gives

$$
V e=[z+(z-1)^2p]We+(z-1)\mu e .
$$

The probability outside $e$ is therefore

```math
(1-p)[1-2p(1-\mathrm{Re}\,z)]^2.
```

For $p=0$ the return remains zero. For $`0<p<1`$ the unwanted part vanishes precisely if $`\mathrm{Re}\,z=1-1/(2p)`$, possible exactly for $p\ge1/4$. At the triangle value $q=81/256$ take

$$
z=\frac{-47+16i\sqrt{17}}{81}.
$$

The same plate is used in both layouts. This is a specific use of amplitude amplification [1,2]. It pays for the one-shot decision with more control and a calibrated alternative.

**Copy and restore.** Toggle an initially blank bit on $P$ and apply $`V^*`$ to the signal. Since $Ve$ is entirely outside or entirely inside the return space, the copy puts no superposition of different answers into the notebook for either fixed layout. The final states are $e\otimes|0\rangle$ and $e\otimes|1\rangle$ respectively.

The reverse word $`W^*`$ uses waits $3,4,4$ and flips $g,f$. Hence $V$ takes $7+11+7=25$ ticks. Its adjoint takes $11+7+11=29$ more with conjugate phases. The network always moves forward. A 54-position cyclic clock can specify the operations after each tick. With a ten-dimensional signal and one bit this implementation has 1,080 dimensions. Timing, initial alignment, the blank and the calibrated operations are supplied.

## 4. Why the original four phases cannot do this

Now allow any predetermined sequence of individual bond phases drawn from $1,-1,i,-i$, even addressing all six positions, with the same choices for both layouts. Begin on $e$ and read the return probability after $t$ ticks. There is no extra path, intermediate readout or auxiliary gate in this restriction.

Write the physical bond amplitudes as $x_t/8^t$ and the site amplitudes as $`-i\sqrt3\,y_t/8^t`$. Both numerator vectors have Gaussian integer entries. Just before the next chosen plates the update is

```math
\begin{aligned}
x_{t+1}&=(8I-BB^\top)x_t-6B y_t,\\
y_{t+1}&=2 B^\top x_t+(8I-B^\top B)y_t .
\end{aligned}
```

Write $K=8I-BB^\top$ with subscripts $S,T$ for the two devices. Direct incidence multiplication gives, for $J=\mathrm{diag}(1,-1,1,1,-1,1)$,

$$
K_T+J K_S J=12I .
$$

Reduce real and imaginary integer coefficients modulo three. The site contribution to the bonds disappears. Every allowed plate commutes with $J$. The initial bond vector is fixed by $J$. Induction gives

$$
x_t^{T}\equiv(-1)^t J x_t^{S}\pmod{3}.
$$

Thus the two squared return numerators agree modulo three. Perfect separation would give numerators zero and $64^t$, impossible since $64^t\equiv1$ modulo three.

The arithmetic concerns this choice of tick, access and final measurement. It is no general ban on exact discrimination. The new plate is outside the permitted alphabet. In particular its real part has denominator 81, so the same reduction cannot simply be applied.

## 5. Arbitrarily close can still be observable

Use waits $2,2,3$ again and replace the extra phase with the ordinary sign flip $D=I-2P$. Start with $W$ and repeat $`W D W^* D`$ a further $k$ times, with the rightmost operator acting first. This is the usual two-reflection rotation [1]. Writing $\sin\theta=9/16$, the star stays silent and the triangle returns with probability

$$
\sin^2((2k+1)\theta).
$$

Indeed the two reflecting normals are $e$ and $We$. Their span contains the input after $W$. In coordinates along $e$ and the normalized residual, $We$ has entries $(\sin\theta,\cos\theta)$. Multiplying the reflections advances the angle by $2\theta$ up to an overall sign.

Here $2\cos(2\theta)=47/64$. If $\theta/\pi$ were rational, $e^{2i\theta}$ would be a root of unity and its sum with its inverse would be a rational algebraic integer, hence an integer. It follows that rotating by $2\theta$ modulo $\pi$ has dense orbit. The triangle probability approaches one along a subsequence. The preceding obstruction guarantees it never reaches one at a finite step.

**A check with integers.** At $k=35$, after 637 ticks, the triangle miss probability is approximately $0.000018964$. This calculation can be verified with fractions alone by using $s_0=9/16$, $s_1=(3-4q)s_0$ and $s_{k+1}=(47/64)s_k-s_{k-1}$. The direct network calculation agrees.

This difference between a finite exact decision and a limiting success probability is mathematically real. A finite-precision experiment cannot in general tell an exact zero from a sufficiently small residual.

## 6. What the experiment would test

**Plate error.** Suppose both plates use $z e^{i\delta}$ and the reverse uses their actual adjoints. The star remains silent. The triangle miss probability is at most $4q^2(1-q)\delta^2$, since the change in real part is at most $|\delta|$. For a phase offset of 0.05 radians the direct simulation gives triangle success $0.999562446$ and signal recovery $0.999125275$. Errors of the wave generator, loss and timing drift are additional.

**A check before a claim.** Hide which layout is connected. Calibrate the step independently. Fix the waits and plate before reading the concealed layout. Test the bare, sign-only and calibrated procedures on the same apparatus. Record failures to restore as well as incorrect bits. The ideal calculation provides no measured error rate.

**A physical boundary.** A binary record can survive a perfect reversal here because the two candidate layouts produce deterministic answers before copying. With an uncertain outcome, copying generally changes the signal recovered by this reversal. A coherent superposition of the two wirings would correlate the wiring itself with the bit. There is no unrestricted rule for reading arbitrary quantum states without disturbance.

**What has been verified.** The accompanying Lean files check the matched phase, the two copy-and-return implications, the incidence identity, propagation of the reduced sign relation and the final integer obstruction as separate statements. The full circuit reduction and interpretation are paper arguments. The calculations are synthetic.

[1] G. Brassard, P. Høyer, M. Mosca and A. Tapp. [Quantum Amplitude Amplification and Estimation](https://arxiv.org/abs/quant-ph/0005055).

[2] P. Høyer. [On Arbitrary Phases in Quantum Amplitude Amplification](https://arxiv.org/abs/quant-ph/0006031).
