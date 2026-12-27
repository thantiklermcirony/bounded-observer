# When do ordered operations give one clock?

Daniel John Murray · Bounded Observer · R296 · 27 December 2026 UTC

[Guide](README.md) · [Lean](Record.lean) · [Dependencies](Record-log.txt) · [Examples](timing.py) · [Output](timing.txt)

Suppose we can compare the lengths of two reversible operations, repeat them and place either inside the same longer procedure without reversing the comparison. What else is required before equal elapsed time guarantees equal action?

**Answer.** A cofinal reference gives a unique monotone additive scale, even for noncommuting words. A uniform bound on the real trace loss of short operations makes the reconstructed quantum action depend continuously on that scale alone. At the sharp universal threshold a three-cycle can survive at zero elapsed time.

In R191 the real parameter and continuity were supplied. Here order, reversibility, a reference and a short-interval bound do substantive work. A finite state space can carry infinitely many operations. A finite totally ordered group with invariant order has only the identity, since any nonidentity element or its inverse is positive and has strictly increasing powers.

## 1. What must be supplied

Take a group $G$ of words, a total order preserved by multiplication on either side, and $a>1$ such that each $x$ lies in some interval $`a^k\le x<a^{k+1}`$ with integer $k$. This is cofinality. The inverse is a reversible operation. It need not represent going backwards in physical time. Generic control gates need not belong to this ordered family of waits.

For a complex weight $W$ on the words, require the project's [one law](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) and $\mathrm{star}(x)=x^{-1}$. The imported equivalence gives a finite representation $U$, with $U_{xy}=U_x U_y$, $U_{x^{-1}}=U_x^\dagger$, $`W(x)=\mathrm{tr}\,U_x`$ and $W(1)=d$. Physical examples assume $d>0$. Impose

$$
 \Delta(x)=d-\Re W(x)\le c<3/2
 \qquad(1\le x\le a).
$$

The trace is **unnormalized**. For a normalized trace replace $c$ by $c/d$. The real part depends on a phase reference. Section 5 treats relative phases. A single return detector cannot generally certify the bound.

## 2. The scale and its kernel

Set

```math
 \tau(x)=\sup\{k/n:n\ge1,\ k\in\mathbb Z,\ a^k\le x^n\}.
```

A bracket $`a^j\le x^n<a^{j+1}`$ confines $\tau(x)$ to $[j/n,(j+1)/n]$. For any lower comparison $a^i\le x^m$, raising it to $n$ and the upper comparison to $m$ gives $in<(j+1)m$. Powers preserve order by two-sided invariance. This proves the upper bound. The lower bound and monotonicity follow from the definition.

If $xy\le yx$, sorting adjacent letters puts $(xy)^n$ between $x^ny^n$ and $y^nx^n$. The opposite comparison reverses those bounds. If $x^n,y^n$ have bracket indices $j,k$, the product power is between $a^{j+k}$ and $a^{j+k+2}$, strictly below the latter. The discrepancy between $\tau(xy)$ and $\tau(x)+\tau(y)$ is at most $2/n$ for every $n$. It vanishes.

We have $\tau(a)=1$. Any other monotone additive function with that normalization lies in the same brackets and therefore coincides with $\tau$. All commutators have reading zero. Positive words with reading zero are precisely those for which no positive repeat reaches $a$.

The passage to an ordered real quotient is classical. Compare [Clay, Navas and Rivas, Theorem 1.13 and Corollary 1.14](https://arxiv.org/pdf/0901.0880#page=8) on Conrad's theorem and the Archimedean quotient. We give a direct proof for the stronger two-sided premise. The physical question is whether the quantum action still sees the kernel.

## 3. A sharp trace criterion

For $U=U_x$ put $A=(I-U)^\dagger(I-U)$. Then $`\mathrm{tr}\,A=2\Delta(x)`$, so zero loss implies identity. Also

$$
 A^2=4A-(I-U^2)^\dagger(I-U^2).
$$

The nonnegative eigenvalues give $`\mathrm{tr}(A^2)\le(\mathrm{tr}\,A)^2`$. Hence

$$
 \Delta(x^2)\ge (4-2\Delta(x))\Delta(x).
$$

If $1\le g$ and $g^{2^k}\le a$, each successive square stays inside the interval. With $L=4-2c>1$ this gives $0\le\Delta(g)\le c L^{-k}$.

For $|\tau(x)|<2^{-k}$ choose the positive one of $x,x^{-1}$, allowing identity. Its $2^k$-th power lies below $a$ by monotonicity and the strict inequality of readings. Inversion preserves loss. Thus continuity at zero follows, and at reading zero the action is identity. Apply this to $x^{-1}y$. **Equal readings imply equal matrices**, and therefore $U_{xy}=U_{yx}$. The squared Hilbert–Schmidt distance is $2\Delta(x^{-1}y)$.

The [formal proof](Record.lean) checks the cut, sorting, uniqueness, trace argument and conclusion with the imported reconstruction. Search for `unique_time` and `ordered_law`. The rest of the paper is analytic.

**Sharp failure.** Use lexicographic $\mathbb Z^2$ with $a=(1,0)$. Then $\tau(m,n)=m$. On two levels take $U_{m,n}=\mathrm{diag}(1,e^{2\pi i n/3})$. The maximum loss on the entire interval is $3/2$. The positive word $(0,1)$ is visible on a superposition despite zero time. Its trace representation satisfies the one law by the reverse implication.

**Failure on a dense scale.** Order $(m,n)$ by $m+n\sqrt2$ and keep the same action. Here the kernel is trivial. Arbitrarily short positive words with $n=1\bmod 3$ exist by density of multiples of $3\sqrt2$ modulo one. The action is discontinuous. Simply excluding infinitesimal words misses this obstruction.

## 4. From comparisons to dynamics

The image of $\tau$ is either dense in $\mathbb R$ or $(1/m)\mathbb Z$ for a positive integer $m$. Indeed, arbitrarily small positive steps give density. Otherwise the positive infimum is attained by subtracting nearly minimal steps, and division with remainder gives the claim since the image contains one.

In the dense case, the distance identity above gives a unique extension to all reals by completeness of the unitary group in finite dimension. Multiplication passes to the limit. Simultaneously diagonalize the commuting unitaries. Each diagonal entry is a continuous character, hence $e^{-itE_j}$ for real $E_j$ by taking a continuous argument near zero, using local additivity and subdividing. Thus

$$
 U_x=\exp(-i\tau(x)H),\qquad H=H^\dagger.
$$

The derivative at zero fixes $H$ in the chosen realization. Continuity at zero also implies a quiet interval for every finite such flow if we may choose a sufficiently short positive reference. The criterion is then reversible up to the choice of standard.

Write $\beta=\arccos(1-c)<2\pi/3$. Every individual principal phase between times zero and one has magnitude at most $\beta$. The continuous phases cannot wind without first violating this. In the discrete case consider the primitive step with principal phases $\theta_j$. For each $k\le m$, all $k\theta_j$ are within $\beta$ of multiples of $2\pi$. Induction keeps them in the central interval since $2\beta<2\pi-\beta$. Thus $m|\theta_j|\le\beta$. The principal logarithm at the reference supplies the continuous interpolation. The total loss along this interpolation grows monotonically up to time one. Other logarithms fit the discrete observations but violate the interval bound between steps.

For either case the width $B$ of the resulting generator obeys

$$
 B\le 2\arccos(1-c/2)<\pi.
$$

If the extrema are distinct, the sum of their cosines is at least $2-c>0$. The mean angle lies in $(-\pi/2,\pi/2)$ because the sum of cosines is positive and both angles lie in $(-2\pi/3,2\pi/3)$ (if their mean has magnitude at least $\pi/2$, their separation is below $\pi$). The sum is therefore at most $2\cos(B/2)$, with $B<\pi$. A pair of opposite phases attains equality.

## 5. Removing the common phase

Suppose $d\ge2$ and replace the cap by the phase-independent bound

$$
 d^2-|W(x)|^2\le C<3(d-1)\qquad(1\le x\le a).
$$

**Then conjugation of density matrices factors continuously through the same clock.** The constant is sharp. In the example above put the third root of unity on one eigenline and identity on the others.

To see this, if every positive power of a fixed unitary satisfies the bound, it must be scalar. For two distinct eigenvalues with multiplicities $r,d-r$, some multiple of their relative angle has cosine at most $-1/2$. Indeed, start with its unsigned principal angle in $(0,\pi]$. If below $2\pi/3$, the first multiple reaching $2\pi/3$ is below $4\pi/3$. The deficit is then at least $3r(d-r)\ge3(d-1)$. For at least three distinct eigenvalues the average deficit over successive powers tends to $d^2-\sum_j r_j^2$, by summing geometric series. This is at least $4d-6\ge3(d-1)$, maximising the sum of squares at multiplicities $(d-2,1,1)$.

This proves the claim for the kernel. For any sequence of readings tending to zero, a convergent subsequence of matrices has a limit whose every fixed positive power satisfies the cap. This follows by inversion when necessary and by eventual shortness of each fixed multiple. All such limits are scalar. Compactness thus gives continuity of the conjugations.

For dense readings extend to the real line as before. Two lifts of commuting projective actions commute up to a scalar whose $d$-th power is one by determinants. Their commutator is independent of the chosen lifts and varies continuously on the product of projective unitary groups where the classes commute (the quotient from compact matrices is closed). Along $\mathbb R^2$ it is therefore constant, equal to identity. Simultaneously diagonalize and take ratios to the first eigenvalue. The ratios are continuous characters, giving a Hermitian generator up to a scalar. For discrete readings lift a primitive step and take powers. There is no conclusion about continuity of the discarded phase.

## 6. What a finite experiment could check

R295 uses one generator of width at most $2\pi$ for a unit delay. Take that delay to be **two** reference waits in Section 4. The resulting width is $2B<2\pi$. Four distinct procedures with readings $2,3,4,6$ can replace the exact powers of the reference even if their words differ. A fresh state, a fixed detector and private choices with the weights in [Ready](Ready.md) now give the corresponding return bound. This uses the phase-sensitive cap of Section 1.

There is also a finite certificate that requires no assumption about all possible words. Check $\Delta(a)\le c$ and for each actual word $y_j$ put $g_j=(a^j)^{-1}y_j$. Verify $\Delta(g_j^k)\le c$ for $1\le k\le N$. The principal logarithm of $U_a$ suffices for the ideal powers, and the no-winding induction in Section 4 gives

```math
 \|U_{y_j}-U_a^j\|_{\rm op}\le b_N=2\sin(\beta/(2N)).
```

Apply the detector to a purification and stack the four output vectors with square-root sampling weights. The triangle inequality gives a lower bound on the actual pooled probability of

$$
 \big[\max(0,\sqrt{p_{\rm ideal}}-b_N)\big]^2,
$$

where $p_{\rm ideal}$ is the sharp floor at the stated preparation quality from [Ready](Ready.md). If the same guarantee holds conditionally on the private portion, multiply this bound by its guaranteed fraction. The combined bound can be conservative. The phase bound for a single residual is attained on one eigenline. A direct bench implementation requires reversible repeatable residuals, a phase reference and independent trace bounds with uncertainty accounted for. Exact group composition is still assumed.

Checking the phase of $U_a$ alone cannot exclude a high-frequency alias. A finite number of comparisons cannot certify a dense ordering. The result selects the mathematical form of a shared clock **within the specified family**. It leaves the spectrum, couplings, choice of order and physical realization of that family open. No experiment is reported here.
