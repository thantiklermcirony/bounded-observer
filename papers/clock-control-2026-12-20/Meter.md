# What four readings can settle

[Driven response](Pulse.md) · [Short shift](Shift.md) · [Reader with output ports](Reader.md) · [Exact checks](Meter.py)

A delay in recording a wave can move every entry in the log by one tick. A change in the equation can alter how one reading follows another. In this model four consecutive readings tell these effects apart even when the meter has some memory.

## 1. Prepare one spatial pattern

Use the calibrated cubic family in [the short-shift calculation](Shift.md), with coefficient $\varepsilon$ between $-1/16$ and $1/16$. Use a periodic box whose first axis has length divisible by four. Sum the curvature $K_{12,13}$ over the two transverse directions. Along the first axis take the Fourier coefficient with forward spatial multiplier $X=i$. This needs just two real sums. Group the cells by index modulo four. Subtract group 2 from group 0 for the real part and group 1 from group 3 for the imaginary part. Use sums without normalization and the same spatial origin throughout. Denote this complex record by $C_n$.

Use the compact pulse $W^{ij}=H_{i0,j0}(f)$ with a unit impulse in the symmetric entry $f_{23}$ at tick zero, its own transverse origin and axial cell zero. For this pattern the spatial difference $D=X+X^{-1}-2$ is $-2$. Write $E$ for the same projection of $K_{02,03}$. The [plane identities](Pulse.md) give $d_0^2 C=D E$ and $W^{23}=-E-B C$ after projection, where $B=-1+\varepsilon(2-S-S^{-1})$ and $S$ multiplies by $X$ and advances one tick. Thus $(d_0^2+B D)C=-D W^{23}$. The projected source is $D$ times the impulse. Substituting $X=i$ gives

```math
 (P+\varepsilon Q)C_n=-4\,\mathbf 1_{n=0},\qquad
 P y_n=4y_{n+1}-6y_n+4y_{n-1},\qquad
 Q y_n=2i y_{n+1}-4y_n-2i y_{n-1}.
```

Use zero past when comparing the first responses. Only the homogeneous equation will matter for the four-sample test.

## 2. After the detector transient

Suppose the baseline-subtracted detector at this spatial frequency has a fixed linear response
$$
 Y_n=\sum_{r=0}^L g_r C_{n-d-r}.
$$
The taps may be complex. This includes arbitrary finite translation-invariant spatial filtering at each lag. The meter can hand earlier records out through a port. Its retained state need not be reversible. Assume no feedback to the field, no mixing with other modes, one known sampling cadence and a fixed frame. The common integer delay $d$ and the taps can be unknown.

The detector commutes with $P$ and $Q$. The only drive in the measured equation is the pulse convolved with the taps. For the specified pulse, centres $n>d+L$ have zero drive. For a longer preparation, add the final driven tick to this bound.

**[P]** Once both interior centres are free of drive, four consecutive complex samples, at least one nonzero, admit at most one real coefficient. With the samples numbered 0 to 3, the four rows for $P_1,P_2,Q_1,Q_2$ form the matrix

```math
 \begin{pmatrix}
 4&-6&4&0\\
 0&4&-6&4\\
 -2i&-4&2i&0\\
 0&-2i&-4&2i
 \end{pmatrix}
```

with determinant 144. Two different coefficients would force both $Q$ rows to vanish by subtraction and both $P$ rows to vanish by substitution. This would force all four samples to zero. For consistent nonzero data, compute $-P Y_n/Q Y_n$ at a centre with nonzero denominator. Require a real value in range and verify both equations. A fixed change of stamps does not change this inference. Absolute source latency still needs a separate reference.

**Three can fail.** The triple $(3+4i,4,3-4i)$ obeys both single rows. For the pulse, $C_0=0$ and $C_1=-4/(4+2i\varepsilon)$ is nonzero. Choose two detector taps to match the first two samples at ticks 1 and 2 in succession. The homogeneous equation at tick 2 forces the third. Thus the same three reports are attainable for each coefficient with an uncalibrated two-tap detector.

## 3. Calibration and a loss condition

Before the trial, bound the end of the input and the longest detector path, including any common wait. Inject separately timed reference pulses through the same detector entrance in both spatial quadratures. Check linear superposition, translation, cadence, reset and repeatability. A finite run of quiet readings by itself cannot bound all later echoes. The hardware needs a support bound or an independent allowance for residual drive. Choose the four-sample window before inspecting the trial. Keep every randomized source setting and all detector outcomes.

With complex absolute error at most $\eta$ per report and residual drive bounded by $\rho$ per centre, retain a trial coefficient $e$ only if
$$
 |(P+e Q)Y_n|\le (14+8|e|)\eta+\rho,\qquad n=1,2 .
$$
This follows from the row sums of absolute coefficients. If zero and $e$ both pass, subtraction gives
$$
 |e|\max_{n=1,2}|QY_n|\le (28+8|e|)\eta+2\rho .
$$
Exceeding this bound separates the pair provided one is correct. If neither passes, the pair or the experimental assumptions fail. A null window need not indicate a missing wave. A detector with taps $(4+2ie,-6-4e,4-2ie)$ applied to its matching wave transmits only the delayed drive.

**A trap in the first two readings.** For $e=-1/24$ the bare ratio $C_2/C_1$ is $(672+14i)/461$. An unshifted law with a detector
$$
 G(X)=\frac{2304+24(X-X^{-1})}{2305},\qquad
 Y_n=G(X)\left(C_n+\left(-\frac{39}{922}+\frac{7}{461}(X-X^{-1})\right)C_{n-1}\right)
$$
matches both initial readings of the shifted law exactly at $X=i$. These are real spatial taps with finite reach. A common reporting delay can provide time to gather them. [Exact arithmetic](Meter.py) verifies the match, the disagreement at the third sample and the different coefficients recovered from four. This test assumes access to the specified source and curvature. No physical instrument is claimed.

## 4. Why the full record matters

A source and a distant meter share a fair bit $R$ prepared before the trial. The distant meter gives $R$ as its answer. The source chooses an independent setting $s$ and releases a local success flag when $R=s$. At either setting half the trials pass. Among successes the distant answer equals the fresh setting every time. In the full record the distant probability of one remains one half at either setting. This is an exact example of apparent remote influence created by selecting records. Even equal acceptance rates cannot rule it out.

**Further test.** [The return route](Relay.md) constructs the driven tensor solution and compares closed paths with unknown station delays. [Finite filters](Ray.md) and [a moving array](Array.md) address two ways the signal could be misread.
