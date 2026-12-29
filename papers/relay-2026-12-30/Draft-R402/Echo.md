# A forward experiment for the hidden clock

**Daniel John Murray · Bounded Observer R402 · 30 December 2026 · Written proof and experimental design**

[Clock theorem](Route.md) · [Preparation](Price.md) · [Script](echo.py) · [Log](echo.txt)

Counting every frequency in a laboratory is unrealistic. Here is a different way to establish the product law of the two local returns. It requires no upper bound on frequency or dimension, no derivative estimate and no reversal of the free motion. It uses a blank tracial ensemble, ordinary waits and one extra read whose outcome can be discarded. A single scalar difference over a time interval tests whether one direction carries all the influence seen by these questions. Exact equality is an ideal limit. We give error bars and a finite obstruction as well.

## 1. A third reading

Use the signs and common unitary flow of [Route](Route.md). The initial state for these calibrations is the normalized identity. Each test uses a new preparation. Let $P A=(A-XAX)/2$ be the orthogonal projection on the part of a question reversed by conjugation with $X$. Write $`q(t)=\|P B(t)\|_2^2`$.

Read $B$, wait $s\ge0$, read $X$ with the usual projective update, wait $t\ge0$, and read $B$ again. Discard the middle outcome. Subtract the mean product of the two outer outcomes from the two-read control over the same total time. The difference is
$$
 W(s,t)=\langle B(-s),P B(t)\rangle,\qquad
 \langle A,D\rangle=\tau(AD)
$$
on Hermitian matrices. Indeed the signed first read leaves $B$ divided by dimension. The unread middle operation maps an input to $(A+XAX)/2$. Moving both endpoints into the middle frame gives the formula. The negative sign in the argument describes an earlier record. All elapsed times in the experiment are positive or zero. Keep the Hamiltonian, preparation and delays the same when omitting the middle read.

Choose $T>0$ and a sign $\sigma=\pm1$ in advance. If $C_B(2T)=\sigma$ then $B(2T)=\sigma B$ by unit norm. Consequently throughout $0\le t\le2T$,
$$
 m(t):=\sigma W(2T-t,t)=q(t).
$$
This return condition is automatic in the minimum-frequency case of Route. The zero of order $d$ at $T$ means the $d+1$ numbers $\mu_j e^{i\omega_j T}$ annihilate the first $d$ powers of the frequencies. By Vandermonde interpolation they are proportional to $1/\prod_{k\ne j}(\omega_j-\omega_k)$. As $\mu_j>0$, their phases alternate between two opposite values. Thus $e^{2i\omega_jT}$ is constant, necessarily real by symmetry, and the return is a sign.

## 2. One average can replace the frequency count

Assume the exact signed return and $m(T)=1$. Set $D=B(T)$ and $u(t)=C_B(t-T)$. Then $P D=D$. For any $t$ we have

```math
 m(t)-u(t)^2=\|P B(t)-u(t)D\|_2^2
```

within the observation window. This identity follows simply by taking the component along $D$. In particular the difference cannot be negative.

Draw $t$ uniformly on $[0,2T]$. The mean of $m(t)$ needs a fixed-duration control read and a middle read placed at a random time. The mean of $u(t)^2$ uses the product of two independent two-read scores, both with delay $|t-T|$ for the same random $t$. The two repetitions within the product must be independent given the delay. Squaring a single binary score would always give one.

**If the two averages agree**, continuity makes the squared error zero throughout the interval. Analyticity of finite unitary motion extends $P B(t)=u(t)D$ to all real times. The odd part of the orbit is exactly one-dimensional. The derivation in Route from this decomposition onward applies. In particular

```math
 \{B(t),B(s)\}=2C_B(t-s)I,\qquad
 C_X(a)=C_B(a)C_Y(a),\qquad Y=iX B(T).
```

This gives a second set of sufficient premises for the forced Hamiltonian on the measured orbit. With more than $d+1$ frequencies, the last vector of the derivative basis need not be $D$. The Clifford recurrence still holds on the full span, with as many basis vectors as distinct frequencies. The identification of the last vector and the associated dimension argument in Route used the minimum frequency count.

There is no need to measure the preparation entropy in this route. The midpoint condition independently establishes full influence, and comparison with [the entropy result](Price.md) can check a separate prediction about preparation. None of the three exact conditions can be certified to infinite precision by finite counts.

## 3. Approximate return with no spectral ceiling

Now drop all exact return, economy and influence assumptions. Keep ideal signs, tracial preparation, the specified instruments and a common continuous unitary group on the finite system. Define
$$
 e=\sqrt{2(1-\sigma C_B(2T))},\qquad
 h=\sqrt{\min(1,1-m(T)+e)} .
$$
The difference between $B(t)$ and $\sigma B(t-2T)$ has norm $e$. Thus $|q(t)-m(t)|\le e$ and $`\eta=\|(I-P)D\|_2\le h`$. For $a=t-T$, set

```math
 V=iX D,\qquad K(a)=\mathrm{Re}\,\tau(V^\dagger V(a)).
```

Even when $V$ is not Hermitian, it is unitary. Thus $K$ is a real, even, positive semidefinite correlation function with $K(0)=1$. Each matrix of values at time differences is a Gram matrix in the real trace inner product. Then
$$
 \boxed{\quad
 |C_X(a)-C_B(a)K(a)|
 \le h+\sqrt{m(t)+e-u(t)^2+2|u(t)|h}.\quad} \tag{1}
$$

To prove this, let $D'=D(a)=B(t)$ and $X'=X(a)$. Resolve the inner product $\tau X X'$ into its even and odd components under conjugation by $D'$. The even component of $X'$ has norm $\eta$ by time translation. The odd component of $X$ is exactly $X(PD')D'$. This gives

```math
 |C_X(a)-\mathrm{Re}\,\tau(X(PD')D' X')|\le\eta .
```

Replacing $PD'$ by $uD$ in the trace costs at most $`\|PD'-uD\|_2`$. The resulting real trace divided by $u$ when nonzero is $K(a)$ by cyclicity and conjugation. Finally,

```math
 \|PD'-uD\|_2^2=q(t)-u^2+2u\langle (I-P)D,D'\rangle
 \le m(t)+e-u^2+2|u|h .
```

These identities also work at zeros of $u$. This proves (1). Taking the root mean square of the error over the whole window gives a bound of $h+\sqrt{\overline m+e-\overline{u^2}+2h}$ by the triangle inequality for functions. This is an interval guarantee. We do not extend a small error to arbitrary later times.

## 4. A finite obstruction invisible in every single absolute value

At any finite list of times whose differences lie in $[-T,T]$, the same unknown correlation matrix has to work in all entries of (1). It must have unit diagonal and be positive semidefinite. This gives a consistency check without estimating a missing frequency. One can use only a subset of entries and intervals covering the measured means. Infeasibility of the **noisy** bound (1) challenges the instrument, sampling and common-motion premises or the uncertainty allowances themselves. Failure of the exact product with (1) still feasible only excludes the exact idealization.

Consider the following two proposed local returns in common time units,

```math
 C_B(t)=(1+\cos t)/2,\quad
 C_X(t)=C_B(t)\,[0.45+0.50\cos t-0.05\cos 2t+0.10\cos3t].
```

Each is separately a valid return. The cosine coefficients of $C_X$, starting with the constant, are $0.35,0.4625,0.125,0.0375,0.025$. They are nonnegative and sum to one. As a polynomial in $x=\cos t$ the bracket has derivative $0.2-0.2x+1.2x^2>0$ and ranges from $-0.2$ to one. It follows that $|C_X(t)|\le|C_B(t)|$ **at all times**. Even the two perfect return periods agree.

Now take the seven phases $2\pi k/7$, $0\le k<7$. All ratios of the proposed returns at their differences are defined. The matrix of the ratios has eigenvalue $-7(0.05)/2=-0.175$ at Fourier index two by the geometric sum. It cannot be a correlation matrix. This example tests the exact product for all times without needing the echo experiment. For the error bound with $T=\pi$ one can instead use seven phases in a shorter interval with the same obstruction to exact positivity, since the seven Fourier columns at indices $-3,\dots,3$ form an invertible Vandermonde matrix at any seven distinct phases modulo $2\pi$. The negative weight then gives a negative direction by congruence.

More directly, take the seven evenly spaced phases above. Each off-diagonal ratio error less than $0.175/6$ in absolute value would perturb that eigenvalue by less than $0.175$ by the maximum absolute row sum bound. Thus small enough simultaneous measurement uncertainty on the ratios still excludes every exact product. Determining those intervals is a statistical and apparatus problem. A small denominator can make them very wide. No laboratory outcome has been assumed.

## 5. One finite contrast with no period premise

There is a useful way to falsify the proposed motion **without assuming a recurrence**. Whenever $PB(t)=C_B(t-T)D$ for all $t$ and $D=B(T)$, one must have
$
 W(s,t)=C_B(s+T) C_B(t-T). \tag{2}
$
Indeed the inner product in section 1 can be taken after projecting both arguments. Conversely, suppose (2) holds on any open rectangle of positive waits for one specified $T$. Finite exponential sums extend the equality to all real arguments, first in one variable and then in the other. Putting $s=-T,t=T$ gives $`\|PD\|_2=1`$. Putting $s=-t$ gives $q(t)=u(t)^2$. Projection on $D$ proves $PB(t)=u(t)D$ everywhere. The same conclusion follows if the mean squared discrepancy over that rectangle vanishes. It can be estimated by multiplying **two independent** discrepancy estimates with the same pair of randomly selected delays. No stability of analytic continuation from a small nonzero discrepancy is assumed.

Here is a simpler fixed-setting decision for **rejecting** (2). Use $s=3T/2,t=T/2$. In each of $n=512$ groups prepare four independent tracial copies or repetitions. Each read score below is the product of the two outer signs.

| Score | Schedule |
|---|---|
| $A$ | Two reads of $B$ separated by $2T$ |
| $G$ | Same, with an unread $X$ measurement after $3T/2$ |
| $L$ | Two reads of $B$ separated by $5T/2$ |
| $R$ | Two reads of $B$ separated by $T/2$ |

The mean of $A-G-LR$ must be zero by (2). Use the above settings and the following decision fixed before data collection, without optional stopping. Reject if the absolute sample mean is at least $1/4$. There are $3n$ independent bounded scores $A,-G,-LR$ of range length two before division by $n$. The exponential bound for a deviation $z$ is $2\exp(-nz^2/6)$, since the log moment-generating function for each centered score has second derivative at most one under any exponential tilt. The two-sided false rejection probability is therefore at most $2e^{-512/96}<0.01$.

For the two-sector counterexample in [Route](Route.md), $T=\pi/2$ gives $W=-1/2$ while the proposed product vanishes. The probability of failing to reject is at most $e^{-512/96}<0.005$ by the one-sided calculation in this ideal model. The repetitions, calibrated measurement update and common time law matter. Systematic errors and dependence require their own bounds. A pass at one setting does not prove the whole curve. This is a design calculation for 2,048 preparations, with no actual trials claimed.

## 6. Costs that remain

The two arms must differ only in the unread measurement, with delays measured under the same law. Independent preparations, control over the read schedule, tracial calibration and a trusted projection update are physical requirements. An uncontrolled reset can imitate a disturbance. [The contact probe](Paths.md) needs additional operations but targets an underlying graph. This echo tests whether a single reversed direction accounts for the relation between two local histories. The [earlier chronological tests](../Draft-R397/Order.md) concern a broader algebra and do not assume this particular signed return.
