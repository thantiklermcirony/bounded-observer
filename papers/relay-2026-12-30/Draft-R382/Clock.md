# One bit that a slower clock can never recover

**Daniel John Murray · Bounded Observer · R382 · local mathematical draft**

[Calculation](clock.py) · [Checks](clock.txt)

Take two chains of $n\ge2$ spins. The only change lies at the far end. They have the same ground state, the same static linear response throughout the first $n-1$ sites, and the same readings there after a small step at **every** integer multiple of a time $T$. Yet a single pulse at the first spin followed by one binary reading there at $T$ identifies the chain perfectly in the ideal model.

If the observer can act only at multiples of $2T$, even unlimited repetition with arbitrary quantum memory cannot distinguish these two chains by their free evolution. The full propagators then coincide. The apparatus and clock determine which differences are facts the observer can establish.

This is a constructed comparison, with a sharp time bound for a specified readout. Section 5 extends it to an inverse-Laplacian susceptibility. Section 6 gives a different test for uncertain spectra.

## 1. What the two readings mean

Set $\hbar=1$. Take a ground state $|0\rangle$ with energy zero and a Hermitian involution $A$ with $\langle A\rangle_0=0$. Assume $A|0\rangle$ has weight only at positive frequencies $\omega$. Write $`w_\omega=\|\Pi_\omega A|0\rangle\|^2`$, so $\sum w_\omega=1$. Under a drive $H-f A$ switched on at zero the derivative of the mean of $A$ at $f=0$ is

$$
 D(t)=2\sum_\omega \frac{w_\omega}{\omega}(1-\cos\omega t),\qquad
 \chi=2\sum_\omega w_\omega/\omega .
$$

Indeed integrating $i\langle[A(s),A]\rangle_0$ from zero to $t$ gives the formula by spectral expansion. Here $\chi$ is the static susceptibility for a nondegenerate ground state, also the infinite-time mean of this derivative. A finite isolated device need never settle to it. Define the probability weights $\nu_\omega=2w_\omega/(\chi\omega)$.

A second reading uses a calibrated finite pulse. Choose a fair sign $\sigma=\pm1$, apply $e^{i\sigma\pi A/4}$, wait $t$, and measure $A$ with outcome $b=\pm1$. Retain $Y=\sigma b$. Expanding the pulse as $(I+i\sigma A)/\sqrt2$ gives exactly

$$
 \mathbb E Y=\tfrac i2\langle[A(t),A]\rangle_0
 =\sum_\omega w_\omega\sin(\omega t)=\tfrac12 D'(t).
$$

The sign cancels the even terms. There is no weak-pulse extrapolation. The controlled angle, observed operator and ground preparation are resources. A step reading measures the accumulated response. The pulse measures its slope. They can carry different information.

## 2. Two positive spectra with shared moments

For $j=0,\ldots,2n-1$ set

$$
 x_j=\frac{2j+1}{2n},\qquad
 \nu_j=\binom{2n-1}{j}/2^{2n-2},\qquad w_j=x_j\nu_j .
$$

Use just the even indices for one device and just the odd indices for the other. On each parity the $\nu$ weights sum to one and have mean frequency one. In fact the two $\nu$ measures have equal moments through degree $2n-2$, since the alternating sum is a finite difference of order $2n-1$ of a polynomial of lower degree. Thus $w$ on each parity sums to one. Their moments agree for powers $-1,0,\ldots,2n-3$, including $\chi=2$. In particular the initial slope of the pulse signal is identical.

At $T=\pi n$ all phases $e^{-ix_j T}$ are $-i$ on even indices and $+i$ on odd ones. At every integer multiple $kT$ the step response is $2[1-\cos(k\pi/2)]$ on both. The pulse yields $+1$ with certainty on the even device and $-1$ with certainty on the odd one at $T$.

The approach to that distinction can be very delayed. Put $z=t/(2n)$. Subtract the two probabilities of $Y=+1$. Differentiating $e^{iz}(1-e^{2iz})^{2n-1}$ and taking the relevant quadrature gives

$$
 P_{\rm even}-P_{\rm odd}
 =\frac{(-1)^{n-1}\sin^{2n-2}z}{4n}
  [\sin((2n-1)z)-(4n-1)\sin((2n+1)z)] .
$$

Its magnitude is at most $|\sin z|^{2n-2}$. At any fixed fraction of the first perfect reading strictly between zero and one, this particular contrast tends to zero exponentially with chain length.

## 3. A local quantum realization

On the $n$ positive nodes of one parity, orthonormalize $1,x,\ldots,x^{n-1}$ in the weights $w$ with positive leading coefficients. The matrix $J$ of multiplication by $x$ is real symmetric positive definite, with spectrum the chosen nodes. It is tridiagonal because multiplying a lower-degree polynomial by $x$ raises degree by at most one. Neighbouring entries are positive by the leading coefficients. The first basis vector has precisely the spectral weights $w$.

The first $n-1$ polynomials are the same in both systems. Their Gram matrices need moments only through $2n-4$. Inserting $x$ into those inner products needs moments through $2n-3$. Inserting $1/x$ needs the shared inverse moment as well. Hence **both** $J$ and $J^{-1}$ agree on the principal block of the first $n-1$ sites. The final diagonal and final bond are allowed to change. For $n=4$ the first three diagonal entries are $71/64,1339/1216,1321/1216$. The first two bond squares are $399/4096,60/361$. The hidden end has

| Chain | Last diagonal | Last bond squared |
|---|---:|---:|
| Even | $13/64$ | $247/4096$ |
| Odd | $77/64$ | $1463/4096$ |

Let $c_i=|0\rangle\langle1|$ at site $i$, $X_i=c_i+c_i^\dagger$, and

$$
 H=\sum_{i,j}J_{ij}c_i^\dagger c_j .
$$

This is a hopping chain with on-site energies. Since $H\ge\lambda_{\min}(J)\sum_i c_i^\dagger c_i$, its unique ground state is the empty chain. On the one-excitation sector $H=J$. The static derivative of $\langle X_i\rangle$ with respect to a drive $-f X_j$ is $`2(J^{-1})_{ij}`$. At $kT$ the whole step derivative matrix is $2[1-\cos(k\pi/2)]J^{-1}$. The projected matrices agree on the visible block. This statement concerns the indicated linear probes. It makes no claim about every observable or every source strength.

For the pulse put $A=X_1$. Here the sign can be fixed at $+1$. Starting from the vacuum, the state after the wait is

$$
 \frac{|\mathrm{vac}\rangle\pm |1\text{ at site }1\rangle}{\sqrt 2}.
$$

The rest of the chain is empty. Measuring just $X_1$ reads the answer. One preparation and one read suffice. There is no supply of fresh baths.

**Why a coarser clock loses everything in this example.** Identify each configuration of $r$ occupied sites in increasing order with the corresponding exterior product of one-site vectors. The action of $H$ is the sum of $J$ acting on each factor. An occupied target gives zero, and nearest-neighbour hops cannot cross another occupied site, so no exchange sign appears. Exponentiation therefore gives the exterior power of $e^{-iJt}$. At $2T$ both one-excitation propagators are $-I$, so on every sector both full propagators are $(-1)^r I$. Arbitrary common interventions, even adaptive ones, interleaved only with integer numbers of these free intervals, give identical records by induction. Access to continuously modified Hamiltonians between reads breaks that premise.

## 4. Sharp time bound, errors and controller

Suppose two finite positive spectra in $(0,\Omega]$ have moments of $w$ equal for powers $-1$ through $2n-3$, and the signed pulse at one time $t$ gives opposite deterministic answers. Their supports must be disjoint, with every active sine $+1$ or $-1$ as appropriate. The signed difference of their measures divided by frequency annihilates polynomials through degree $2n-2$. It needs at least $2n$ distinct nodes. Otherwise interpolating on those nodes forces each weight difference to vanish. The permitted phases are odd positive multiples of $\pi/2$. Packing the nodes implies

$$
 \Omega t\ge(4n-1)\pi/2 .
$$

Equality forces consecutive phases and fixes the divided weights up to a scale by the one-dimensional null space of the Vandermonde system. Normalization leaves exactly the alternating binomial construction above after a time rescaling. This optimality concerns the signed pulse and the stated moment constraints. Other interventions require separate bounds.

Even at fixed error $0\le\epsilon<1/2$ one needs a time of at least linear order in $n$ at fixed bandwidth for this moment-matched readout. Put $d=2n-2$. Subtract the degree $d-1$ Taylor polynomial of $\sin(\omega t)$ about $\Omega/2$ from both expectations. Its averages agree. The remainder is at most $(\Omega t/2)^d/d!$ on the interval. Two success probabilities at least $1-\epsilon$ for opposite signs require the two sine means to differ by at least $2(1-2\epsilon)$. Thus $\Omega t\ge2[(1-2\epsilon)d!]^{1/d}$, a weaker but robust lower bound.

Let the angle have error $\alpha$ and the wait error $\delta$. For the chains, the error probability at the intended perfect answer is

$$
 \tfrac12[1-\cos(2\alpha)\sum_j w_j\cos(x_j\delta)]
 \le \alpha^2+\Omega^2\delta^2/4 .
$$

If the free Hamiltonian also changes by an operator of norm at most $\eta$, the output vector changes by at most $\eta |T+\delta|$ by integrating the difference of the two unitary evolutions. Apply the triangle inequality to its projection onto the wrong outcome. Including a separate bound $\epsilon$ on total preparation and readout probability errors gives

$$
 P_{\rm wrong}\le
 \left(\sqrt{\alpha^2+\Omega^2\delta^2/4}+\eta|T+\delta|\right)^2+\epsilon .
$$

For $|\alpha|\le0.05$, $\Omega|\delta|\le0.2$, $\eta|T+\delta|\le0.05$ and $\epsilon\le0.02$ this is below $0.047$. These are budgets to be demonstrated by a physical apparatus. The relative timing tolerance shrinks with $n$.

A finite reversible program can start in a prepared clock state, apply the known pulse, count $4n-1$ free ticks of duration $\pi/(2\Omega)$ at the sharp bound, and copy the measured $X_1$ eigenvalue into one clean bit by a controlled permutation in the $X$ basis. A cycle of length $4n+2$ suffices for one pulse, those free ticks, one copy operation and one idle step. Given these gates $G_a$, the time-independent step $\sum_a |a+1\bmod(4n+2)\rangle\langle a|\otimes G_a$ is unitary. Read the bit during the idle interval. This charges clock positions, an initial state, a controlled measurement and an agreed stopping time. It does not derive the rate of the clock or the ability to switch interactions.

## 5. The same inverse-Laplacian response across a graph

Let $B$ be a positive definite pinned graph Laplacian or a graph Laplacian plus $\mu I$ with $\mu>0$. Place $n$ spins at each vertex and use $K=B\otimes J$ in the hopping Hamiltonian above. All nonzero couplings are within a vertex or along an edge, with layer separation at most one. Multiple layers, their couplings and the graph are physical inputs. One-excitation evolution is sufficient throughout this section. No exterior-product reduction on a general graph is assumed.

For either chain, the static susceptibility matrix on layer one is **exactly** $2B^{-1}$ since $`(J^{-1})_{11}=1`$. All static $X$ responses on the visible layers agree. For a normalized real graph eigenvector $v$ with eigenvalue $\lambda>0$, the first-layer spectral weights are $w_j$ at frequencies $\lambda x_j$. This gives

$$
 \chi_v=2/\lambda,\qquad T_v=\pi n/\lambda .
$$

Both step derivatives at $T_v$ are $2/\lambda$ and the pulse answers are opposite. A real normalized source $\sum_s v_s X_{s,1}$ creates exactly the mode from vacuum. For an exact finite pulse use an involution with the same vacuum action. A sequence of two-site rotations $G$ on the first layer preserves the vacuum and takes that one-excitation mode to one chosen site. Eliminate amplitudes leaf by leaf on a rooted spanning tree, with at most one real rotation per tree edge and a possible sign correction. Use $A=G^\dagger X_{\rm root}G$. Its linear ground response is unchanged. The finite gate requires the rotations, the pulse and their inverse. Read with another $G$ and a local measurement. The field must be controllable during those operations. The time and precision of mode preparation are additional to $T_v$.

For an unpinned connected graph the positive-mode formulas survive with the empty state specified, and the uniform mode excluded. The vacuum can then be degenerate. The inverse refers to the positive subspace and the response to the dynamic spectral derivative, with no claim of a unique perturbed ground state. A static inverse-square dependence when $\lambda$ scales like squared wave number does not select either hidden Hamiltonian. This construction measures a spin flip. A conserved density would require its own argument.

## 6. A finite test when the frequencies are uncertain

Exact commensurability is unnecessary for a different discrimination problem. Assume the normalized probe of section 1, all active frequencies in $(0,\pi]$ and $\chi=5/2$ in the chosen clock units. Thus $\mathbb E_\nu \omega=4/5$. Consider two promises.

- At least $3/4$ of $\nu$ lies at or below $1/8$.
- At least $19/20$ of $\nu$ lies in $[\pi/4,\pi/2]$.

The first can hold with frequencies $1/10,29/10$ and weights $\nu=3/4,1/4$. The second holds at a single frequency $4/5$. Both have unit transition weight. Choose the pulse sign and one of two waits $1/2,3/2$ using two private fair bits. Record one hit when the measured sign agrees with the pulse sign. The mean hit probability is

```math
 p=\tfrac12+\tfrac58\,\mathbb E_\nu h(\omega),\qquad
 h(x)=x\sin x\cos(x/2).
```

This follows by averaging the two sines in section 1. The kernel is nonnegative on the promised interval. On the second band, $x\ge2\sin(x/2)$ implies $h(x)\ge\sin^2 x\ge1/2$. Hence $p\ge51/64$. For the first promise write $l$ for the low fraction. Use $h(x)\le x^2$ there. Above the low band use $h(x)\le(\pi/2)(\pi-x)$ from $\cos(x/2)\le(\pi-x)/2$. The known first moment gives

$$
 \mathbb E_\nu h\le l/64+\tfrac\pi2[(1-l)\pi-4/5+l/8]
 \le 3/256+\tfrac{11}{7}(11/14-4/5+3/32).
$$

The expression decreases in $l$. The last bound uses $\pi<22/7$. Thus $p\le58743/100352$. Without bandwidth control the sign guarantee fails because the clock can alias higher frequencies.

| Conditional hit probability error allowed per trial | Trials | Choose second promise at hits of at least | False second | Missed second |
|---|---:|---:|---:|---:|
| 0 | 52 | 37 | 0.042009 | 0.049342 |
| 0.01 | 64 | 45 | 0.049792 | 0.041160 |

The table rounds upper bounds upward to six decimals. Each trial requires a prepared ground state or a justified reset. If the rate bounds hold given every earlier history, coupling each bit to a new uniform variate gives the same binomial tail bounds without independent outcomes. The error budget covers the entire conditional trial including settings, preparation, pulse, timing and readout. An angle error $\alpha$ common to both sign choices multiplies the mean sign by $\cos(2\alpha)$, costing at most $\alpha^2$ in hit probability. A uniform timing error bounded by $\delta$ independent of sign costs at most $\pi |\delta|/2$.

For 64 trials, a direct design uses 64 prepared systems, 128 setting bits, 64 retained outcomes, a seven-bit tally and one comparison bit. A reversible clock can delay a copy to tick one or three, pad to three half-unit ticks and isolate records already made. Serial free evolution costs at most 96 time units. Add pulse, preparation, copying and clock costs. Coherent uniform setting registers whose labels never recombine reproduce the same mixture. Reusing a disturbed ground state would need a separate justification.

## 7. Scope, prior work and checks

Spin-chain construction via orthogonal polynomials has a substantial history. See [Vinet and Zhedanov](https://arxiv.org/abs/1110.6474). [Yung](https://arxiv.org/abs/quant-ph/0603179) studies speed limits for end-to-end transfer under a maximum coupling constraint. The time bound above instead concerns distinguishing two possible return spectra. [Knap et al.](https://arxiv.org/abs/1307.0006) describe Ramsey measurements of spin correlations and retarded response. The finite difference identity and polynomial construction here are elementary. No priority claim is made.

Run **python -B clock.py** with NumPy. The checks include exact rational moment and recurrence certificates for $n=2,\ldots,20$, full spin evolution on a six-spin graph, full propagators for four spins, timing and pulse perturbations, finite contrasts and exact binomial comparisons. The large-$`n`$ proofs are written arguments. All tests concern designed systems. There are no laboratory results.
