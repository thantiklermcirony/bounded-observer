# Which answers can a finite instrument leave behind?

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Main written theorem for review**

[Guide](README.md) · [Clock construction](Record.md) · [Synthetic checks](window.py) · [Output](window.txt)

An observer can read a pointer at an exact instant or arrive during a window when the answer is supposed to be ready. Does this difference change what can be learned? In the following model it determines an entire class of possible responses.

## 1. The classification

The unknown number $d$ enters a finite system through a time-independent Hermitian generator $G_d=A+dB$. The launch state and reported event are fixed independently of $d$ and inspection time. The probability of that event at time $t$ is

```math
 p(d,t)=\mathrm{tr}\!\left(E e^{-itG_d}\rho e^{itG_d}\right),
 \qquad 0\le E\le I .
```

Arbitrary finite ancillary systems, mixed states and controls encoded in $A,B$ are allowed. There is no external gate between launch and inspection. A target $f:\mathbb R\to[0,1]$ is readable if for every $\epsilon>0$ there is such a device with

$$
 \sup_{d\in\mathbb R,\ 1.5\le t\le 2}|p(d,t)-f(d)|\le\epsilon .
$$

**Theorem.** A target is readable exactly when it is continuous and has the same limit at $+\infty$ and $-\infty$.

The equivalent description is continuity on the one-point compactification of the line, a circle. The circle describes the possible records of this instrument class. No spatial geometry of the universe has been assumed or inferred. The device can depend on the error tolerance. The duration of the read window, the signal coupling and the precision of preparation are physical resources.

* A resonance $1/(1+d^2)$ is possible. So is the probability $1/2+d/(1+d^2)$. The two sides can differ at every nonzero finite pair $\pm d$.
* A smooth sign detector $(1+\tanh d)/2$ is impossible uniformly. The sharp worst-case error is $1/2$.
* A single qubit can give $(1+\cos d)/2$ at one chosen instant. Uniformly across the window the sharp worst-case error is again $1/2$.
* A known bound on $|d|$ removes the two tail restrictions on that interval. Any continuous probability there can be extended to a common value at both ends of the whole line. Discontinuities inside a continuous domain remain an obstruction.

## 2. Necessity and an exact error floor

Take the average of $p$ over the read window. Uniform performance implies the same error for this simpler observation. The average is continuous. We show it has a common limit at both ends for every finite device.

Write $B=\sum_j b_jP_j$ over distinct eigenvalues and $A_0=\sum_j P_j A P_j$. With $U(t)=e^{-itG_d}$ and $V(t)=e^{-it(dB+A_0)}$, let $W=V^\dagger U$. Its derivative is $-iK(t)W$ where

$$
 K(t)=\sum_{j\ne k} e^{idt(b_j-b_k)}
 e^{itA_0}P_j A P_k e^{-itA_0}.
$$

Integrate each summand of $K(t)W(t)$ by parts against its scalar exponential. On $[0,2]$ the remaining matrix factor and its derivative are bounded independently of $d$, since $`\|W\|=1`$ and $`\|W'\|\le\|A-A_0\|`$. Hence $`\|U(t)-V(t)\|=O(1/|d|)`$ uniformly on that interval. Constants may depend on the device. This is the familiar strong-coupling separation into spectral subspaces. The calculation above supplies the needed finite version. See also [Burgarth et al. on strong-coupling limits](https://arxiv.org/abs/1807.02036).

Replacing $U$ by $V$ changes a probability by at most twice this norm. In the window average all terms with distinct $b_j,b_k$ now vanish in the limit by the same integration by parts. The terms with matching eigenvalue contain no $d$. The limits at both ends therefore agree. Uniform limits of these averaged responses retain continuity and the common limit, by extending to the compactified line or the Cauchy criterion.

For any continuous target in $[0,1]$ the infimum worst-case error is exactly

$$
 \frac12\left(\limsup_{|d|\to\infty} f(d)-\liminf_{|d|\to\infty} f(d)\right).
$$

A common tail value gives the lower bound. For the upper bound, beyond a sufficiently large compact interval interpolate continuously from the target to the midpoint of the two tail extrema, using a cutoff between 0 and 1. The error is at most the displayed amount plus an arbitrary tolerance. Apply sufficiency below.

## 3. Sufficiency with an actual record

A small set of measurements gives coordinates for the whole compactified line. Pick any scale $g>0$ and set

$$
 h=\frac{g^2}{g^2+d^2},\qquad j=\frac{gd}{g^2+d^2}.
$$

Then $(h-1/2)^2+j^2=1/4$. Each point on this circle other than $(0,0)$ gives one finite value $d=gj/h$. The missing point belongs to both tails. Thus $f$ defines a continuous function $F$ on this circle. Choose its modulus of continuity $\omega_F(\delta)$ using chord distance.

**Get the coordinates.** In the ideal calculation use $2m$ independent [Record](Record.md) probes, all launched in $+Z$, at the **same** value of $d$, with auxiliary rate and drive both $g/\sqrt2$. They need access to the same commuting quantity. This is different from drawing $2m$ unrelated offsets from the population. The means are $1-h/2$ for $Z$ and $j/\sqrt2$ for $X$. Take $m$ signs of each and estimate

$$
 \widehat h=2(1-\bar Z),\qquad \widehat j=\sqrt2\bar X .
$$

For the finite selector of size $M$ in Record, either population sign mean differs from the ideal one by at most $2/M$. Independent selectors and probe launches give conditional variances at most $1/m$ for each sample mean. Hence, with $x=(h,j)$ and $\widehat x=(\widehat h,\widehat j)$,

```math
 \mathbb E\|\widehat x-x\|^2\le V=6/m+24/M^2 .
```

**Write a sign.** For each finite count pair choose a closest circle point $y$ to $\widehat x$, breaking a central tie arbitrarily. A continuous choice throughout the disk is unnecessary. Then $`\|y-x\|\le2\|\widehat x-x\|`$. Preserve the count labels and conditionally rotate an initially blank sign register to give positive probability $F(y)$. Keep a copy of the result in an orthogonal environment label so the reduced register is diagonal. This is a fixed finite unitary after completion on unused inputs. The resulting error in probability is at most

$$
 \omega_F(\delta)+4V/\delta^2
$$

by the second moment bound. For a Lipschitz function of constant $L$, the simpler bound $2L\sqrt V$ follows directly. This is synthesis with knowledge of the desired response. The values of $F$ encoded in the gates are supplied by the constructor.

**Make it autonomous.** Use one common transfer chain of odd length parameter $n$ from Record with $`t_*=1`$. In its left-half drift substitute the sum over probes of the shifted generators, each with its own selector. In the right-half conjugation use the one unitary that writes each probe label in its chosen axis and processes the labels as above. It is a single fixed gate on the central link. The resulting Hamiltonian is exactly affine in $d$. No timing signal triggers the computation.

In the comparison evolution the ideal probes evolve separately until the midpoint. On the launch product each shifted generator has zero expectation and squared norm on that state at most $1/2$, since the selector has $\mathbb E\tau^2\le 2/r_{\rm aux}^2$ and $l_{\rm aux}=r_{\rm aux}$. Cross terms therefore vanish. The sum has norm on the launch state at most $\sqrt m$, conserved under that sum. The [clock estimate](Record.md) now gives an additional total variation cost at most

```math
 e_{n,m}=4\sqrt{\frac{m}{\pi n}}+e^{-n\pi^2/64}
 +\frac{\sqrt2\,\pi(n+1)}{16}e^{-(n-1)\pi^2/64}.
```

The projected right-half argument in Record applies to any finite list of inspections of the final label in the window. Its reference at time 2 has the same sign in every copy. Blanks are counted as a fixed sign with no discards. First choose $\delta$, then $m,M$, then $n$. Each cost can be made as small as required. This proves sufficiency even for a stored record, a stronger implementation than the one-inspection definition.

The clock and controllers grow. The probes and selectors alone occupy $(2M)^{2m}$ dimensions before labels. A single effective gate may act jointly on all these registers. There is no bound on locality, total coupling, precision or the supply of blank registers in this theorem.

## 4. The clock failure that motivated the construction

The single-probe uniform estimate in Record depends on the launch. Change it to the negative $Z$ state. Before the writing conjugation, on a branch of positive speed $\alpha$ the Hamiltonian takes the form $-\alpha dP+R_0$, with $P$ the left-clock projection times the negative $Z$ projection, and $R_0$ independent of $d$. Initially $P\psi=\psi$. Conservation of the norm of $(G_d+\alpha d I)\psi(t)$ bounds the component outside $P$ by $`2\|R_0\|/|\alpha d|`$. Such a branch remains blank with probability tending to one. The zero-delay branch reaches the far end at time 2. The total blank probability there tends to $(1-1/M)^2$. The shift which protected the positive state can trap the negative one.

With a known bound $|d|\le D$, using the unshifted generator and replacing the numerator drive in the bounds of Record by $\sqrt{D^2+l^2}$ works for all initial states. The proof uses the full operator norm. For all real $d$ the multi-probe construction takes a different route.

## 5. An arbitrary input and a retained reference

The [exponential pointer channel](Distance.md) at desired drive $l$ and programmed rate $r$ has, for $g=\sqrt{r^2+l^2}$, moment matrix in the plane spanned by $(r,l,0)/g$ and $(0,0,1)$ equal to

```math
 \begin{pmatrix} h&j\\j&1-h\end{pmatrix}.
```

Project the observed $\widehat x$ onto the **closed disk** bounded by the circle. Projection onto this convex set never increases distance to $x$. The new block is positive semidefinite of trace one. Use its eigenvectors as unitary controls with their eigenvalue probabilities in the half-identity construction of Distance. The construction works at the disk boundary as well, even for a limiting direction. This is a finite unitary with a retained coin register. Apply it to a fresh input and write any requested sign as part of the same gate. An untouched reference may accompany the input. The input and reference must be independent of the probe preparation at each fixed $d$.

The norm of the difference of the two blocks equals the coordinate error. By the [norm identity](Distance.md), convexity and Cauchy–Schwarz, the ideal count-controlled channel differs from the target by at most $\sqrt V$ in unhalved diamond norm. The half-trace distance error including any reference and sign copies in the physical construction is at most $e_{n,m}+\sqrt V/2$. The clock comparison is unchanged by the spectator input, even after purifying a mixed state. One can also inspect just the output qubit at a single time in the window by omitting the sign-writing operation. In that case the full ideal clock comparison up to inspection suffices, with the left tail charged once.

This simulates a **programmed** response. It gives neither a spontaneous interruption law nor evidence that an unknown naturally stopped source is independent of the energy. It reproduces the reduced response conditional on a classical offset. Off-diagonal coherence between distinct source sectors is outside the claim.

## 6. Checks and scope

[Two fixed drives](Drives.md) remove the programmed waits for the probability theorem and give a smaller symmetric-space construction.

The [replay](window.txt) checks time averaging for a generator with degenerate slopes, the stalled writer, conditional count enumeration, disk projection and a sample resource budget. The infinite-range proof is analytic. The resolved question is what kind of record a specified finite linear coupling permits. The existence of that coupling, a common parameter, unitary dynamics and the launch conditions are physical inputs.
