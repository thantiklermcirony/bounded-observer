# When can a message reach the fastest possible front?

**Daniel John Murray · Bounded Observer · R248 · 27 December 2026 UTC · Research draft for independent review**

[Short guide](README.md) · [Finite example](Walk.md) · [Calibration](Phase.md) · [Verification](Checks.md)

Fix a sender and let the trip grow. Alternatively, enlarge the sender while its width divided by travel distance tends to zero. Can the two experiments yield different reliable speeds? Yes. We first give a criterion for the second experiment in a class of unitary walks. We then construct a model in which these tests disagree.

## 1 · Set-up

Take a translation invariant unitary step on a two-dimensional integer array with finitely many internal components at each site and finitely many shifts. Write $x$ for the direction tested and $y$ for the transverse index. One excitation carries an independent unknown qubit on which the walk acts as the identity. Launch at $x=0$ in a normalized spatial and internal state independent of the message. Other sites are blank. There are no intermediate operations.

Let $b>0$ be the largest advance in $x$ of any nonzero term in the step. Represent each shift of $h$ transverse sites by $e^{ihk}$. Write the step as

$$
 U(z,k)=\sum_{\ell\le b}z^\ell K_\ell(k),\qquad K(k)=K_b(k),\qquad |z|=1.
$$

Each $K(k)$ is a contraction. In that transverse Fourier component launch at a single longitudinal site and retain only the part advancing by $b$. The coefficient at $x=bt$ in $t$ steps is exactly $K(k)^t$. No subsequent step can repair a loss of ground.

A receiver with access to a region gets either the intact qubit there or a blank, with erasure independent of its value. The arrival probability $p$ gives the probability of recovering the label exactly with a success flag, including when entangled with a reference. For two equally likely orthogonal messages the optimal guessing probability is $(1+p)/2$. The receiver may measure whether the region is occupied and discard the position degree of freedom. A controlled local collection process, a clock and phase calibration require separate resources.

## 2 · The front criterion

**Theorem.** The following alternatives exhaust this class.

* If no real $k$ gives an eigenvalue of modulus one for $K(k)$, then for some $\epsilon,\gamma>0$ the probability in the entire region $x\ge(b-\epsilon)t$ is $O(e^{-\gamma t})$, uniformly over launches of arbitrary transverse width.
* If such a $k$ exists, a sender and receiver each controlling $W$ consecutive transverse sites can achieve probability tending to one at exactly $x=bt$ whenever $W/\sqrt t\to\infty$. The receiver may be displaced transversely by an amount proportional to $t$. In particular $W=o(t)$ is possible.

The statement uses the continuous transverse Fourier parameter of the infinite array. A sufficiently large periodic array reproduces any finite experiment with bounded support before wraparound. There need be no exactly transmitting mode on any given finite ring. The sufficient width is sharp for the [example](Walk.md). Some rules allow smaller instruments.

### Proof when all modes lose amplitude

For each $k$, the powers of $K(k)$ tend to zero by finite-dimensional spectral theory. Their norms are nonincreasing. Cover the circle by neighborhoods with a power of norm below one half in each. A finite subcover and the largest of these powers give a common block length $q$ with $`\sup_k\|K(k)^q\|\le a<1`$.

Split $U^q$ into its maximal-advance term and the remainder. The first has norm at most $a$. The second has norm at most $1+a\le2$ and loses at least one step. Write $p_{m,j}$ for the norm of the state at or ahead of $bqm-j$ after $m$ blocks. The two terms need only inputs at or ahead of $bqm-j$ and $bqm-(j-1)$ respectively. The triangle inequality gives

$$
 p_{m+1,j}\le a p_{m,j}+2p_{m,j-1},\qquad p_{m,-1}=0 .
$$

These are amplitudes. For $`0<r<1`$, induction gives $p_{m,j}r^j\le(a+2r)^m$. [Lean](Record.lean) checks this implication. Fewer than $q$ remaining steps have norm one and cannot recover any lag. Thus the amplitude within $A$ sites of the front is at most

$$
 r^{-A}(a+2r)^{\lfloor t/q\rfloor}.
$$

Take $r$ with $a+2r<1$, then $A=\lfloor\epsilon t\rfloor$ with $\epsilon$ sufficiently small. Squaring proves the claim.

### Proof when one mode survives, including repeated eigenvalues

Write $K_0=K(k_0)$ and let $E$ be its full eigenspace for $|\lambda|=1$. For $v\in E$, equality in the contraction inequality implies $`K_0^*K_0v=v`$, so $`K_0^*v=\bar\lambda v`$. Thus $E$ reduces $K_0$, and $K_0-\lambda I$ is invertible on $E^\perp$. Let $P$ project orthogonally onto $E$ and write $D=K'(k_0)$.

For every $v\in E$, the derivative of $`\|K(k)v\|^2`$ vanishes at $k_0$. Polarizing shows that $`\bar\lambda P D|_E`$ is skew-Hermitian. Choose a unit eigenvector $v$ of this compression for $i\alpha$, $\alpha$ real. There is a unique $w\in E^\perp$ solving

$$
 (K_0-\lambda I)w=i\alpha\lambda v-Dv .
$$

The right side has zero projection onto $E$. For $s=k-k_0$ wrapped to $[-\pi,\pi]$, the linear terms now cancel in

$$
 K(k)(v+s w)-\lambda e^{i\alpha s}(v+s w)=O(s^2).
$$

Finite range bounds the second derivatives. By contractivity the error on this corrected vector after $t$ steps is at most $Ct s^2$. Replacing the vector at both ends by $v$ adds at most $`2\|w\||s|`$. Replacing $\alpha t$ by its nearest integer $h$ adds at most $|s|/2$. Thus the error against a translated copy, up to a global phase, is bounded by $\min(2,C'(|s|+ts^2))$. No smooth choice of exact eigenvectors across a crossing was required.

Choose the normalized transverse profile proportional to $e^{-ik_0 j}\sin(\pi j/(W+1))$ on $1\le j\le W$ and zero elsewhere. Under its Fourier power the expectation of $4\sin^2(s/2)$ is $2-2\cos(\pi/(W+1))$, by summing squared differences of the demodulated profile with zero endpoints. Since $s^2\le\pi^2\sin^2(s/2)$, its second moment is $O(W^{-2})$. Using $\min(2,x)^2\le2x$ gives integrated squared discrepancy $O(1/W+t/W^2)$. The comparison packet occupies just the translated $W$ sites at $x=bt$ and has norm one. Projection there proves the claim.

## 3 · Scope and precedents

The example adds a slow channel in an extra coordinate, a finite delay line for each experiment. Its leading coefficient acts as the displayed scalar filter on the fast plane and zero on the slow channel. The direct calculation needs no fixed size for this extra coordinate. The theorem above is stated for fixed finite matrices.

[R168](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-25/Inside-R168) compared particular wirings. [R196](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R196) exhibited exact persistent carriers. [R213](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R213) puts conditions on sharp spectral lines in other physical models. Here the distinction is between loss for each fixed launch and uniform loss over growing launch regions.

[Osborne and Linden](https://arxiv.org/abs/quant-ph/0312141) study high-fidelity transmission from sublinear control regions in a spin ring. [Haselgrove](https://arxiv.org/abs/quant-ph/0404152) gives the projected singular-value method for single-excitation transfer. [Rudner, Levin and Levitov](https://arxiv.org/abs/1605.07652) study dark modes in lossy transport. These are precedents for the questions and techniques. We make no priority claim.

The tick, geometry of the array, unitary law, initial blank channels and control over the endpoints are supplied. The criterion tells us when a bound on displacement becomes usable for communication. It leaves the origin of spacetime open.