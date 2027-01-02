# A clean register selected by the return channel

**Bounded Observer R570 · Conditional written proof for review**  
[Return channel](../Draft-R569/Decay.md) · [Midpoint](../Draft-R569/Cut.md) · [Finite comparison](Hand.md) · [Passive modes](Purity.md) · [Collective algebra](Scale.md) · [Checks](quiet.py) · [Output](quiet.txt)

At the finite midpoint, nearly stationary modes of the return channel have an almost certain occupation pattern. The channel itself selects a space large enough for at least $4\log_2 q-O(1)$ clean logical qubits in the collective algebra. One does not need to estimate a basis of the doors, separate close angular labels, know the rank in advance or single out a particular orbital. The ability to act on that spectral space still needs justification. Sections 4–5 give two conditional implementations of its collective rotations with quite different resource costs.

## 1. A spectral rule with no spacing hypothesis

Use the hypotheses of [Hand §§1–3](Hand.md), including the unmarked five-door ensemble, $b=3/4$, $\beta=q^{96}$ and $L=\lfloor(3/16)\log_{1/b}\beta\rfloor$. Write $A_i=V_i\otimes\overline{V_i}$ on the $q^2$ paired colors at site A, with $V_i=U_iU_5^\dagger$ and $A_5=I$. Use the actual one-particle matrices of [Decay §1](../Draft-R569/Decay.md),

$$
 X=\frac15\sum_i A_i,\qquad W=XX^\dagger,\qquad \Delta=I-W.
$$

For **any** threshold $a$ in $[q^{-40}/4,q^{-40}]$ take

```math
 R=1_{[0,a]}(\Delta),\qquad r=\mathrm{rank}\,R .
```

The upper end retains precisely the eigenvalues of $W$ at least $1-q^{-40}$. A frame change conjugates the rule. On the high probability approximation event, simultaneously for this entire interval,

* $q\le r=o(q^2)$,
* on $A$ restricted to the four internal components over $`\mathrm{ran}\,R`$, the probability that the two lower components are completely full and the two upper ones empty is at least $1-O(rq^{-4})$.

The probability in the second assertion is in the actual conditional wedge. It includes **every** orbital retained by the rule. There is no loss term for unresolved collisions.

**Proof of the rank statement.** Use the commuting approximation only in the proof. Superscript $0$ refers to that tuple. Its error on each one-particle door in operator norm is $O(\varepsilon)$ with $\varepsilon=q^{-21+o(1)}$. The same holds for paired doors by telescoping. The exact identity

```math
 \|\Delta^{1/2}y\|^2=\frac1{25}\sum_{i<j}
             \|(A_i^\dagger-A_j^\dagger)y\|^2
```

follows by expansion. A triangle inequality in this direct sum bounds the difference between the two square-root **norms** by $`C\varepsilon\|y\|`$. Estimating $\Delta-\Delta^0$ in operator norm and comparing to $a$ directly would lose the required precision.

The $q$-dimensional diagonal space of the commuting tuple has zero right side for its own paired doors. The actual Rayleigh quotient there is at most $C^2\varepsilon^2=o(q^{-40})$. The minimum-maximum principle gives $r\ge q$.

In the commuting phase-pair basis let $d_{uv}$ be the Euclidean length of the four wrapped phase differences in $[-\pi,\pi]^4$. The fifth phase is zero. Terms containing door five, and the lower bound for a chord of the unit circle, give

```math
 c\sum_{uv}d_{uv}^2 |y_{uv}|^2\le
   \|(\Delta^0)^{1/2}y\|^2
   \le (\sqrt a+C\varepsilon)^2\|y\|^2
   \qquad(y\in\mathrm{ran}\,R).
```

Here $y_{uv}$ denotes a coordinate of the test vector with color indices $u,v$. For each fixed $s>0$ the trace weight of $R$ outside $d_{uv}\le s$ is at most $C r q^{-40}/s^2$. Inside it is at most the number of such pairs. Their limiting fraction is the normalized four-torus volume of that ball by [Cut §2](../Draft-R569/Cut.md). Taking $s$ to zero last proves the upper assertion. The wrapped coordinates are a proof device on the parameter torus.

## 2. Why a slow return detects a nearly pure state

Write $Q$ for the actual midpoint occupied projector, $Q^0$ for its finite commuting counterpart, and $F$ for the projector onto the lower hand on both sites. In each commuting phase sector,

```math
 \|Q^0(\theta)-F\|_{\rm op}\le C b^{-L}d(\theta,0).
```

At coincidence the off-diagonal hand coupling vanishes by the zero sum of the spin tables, so the lower subspace stays exactly filled. For the displacement bound put $n=\lfloor L/2\rfloor$. In [Hand §3](Hand.md) the propagated subspace at $n$ is the graph of a block of the inverse of the $n$-layer open system. The coefficient displacement from coincidence is $O(d)$ uniformly in length. Each of the two inverses has norm at most $Cb^{-n}$ by [Window §2](../Draft-R566/Window.md). Their resolvent identity bounds graph displacement by $Cb^{-2n}d$. Retaining the lower component bounds the distance of each unit graph vector to the other subspace. This works in both directions. At odd height the additional square roots of the two transfers have uniformly bounded condition numbers and differ by $O(d)$ on the fixed positive spectral interval. Applying them preserves the bound up to a fixed factor. These estimates hold for arbitrarily small $d$ and require no gap between distinct labels. Substituting the infinite growing band at coincidence would give an incorrect occupation.

Let $J$ be the inclusion of the four site-A components over $`\mathrm{ran}\,R`$. The weighted estimate in §1 applies separately to each component. Since $Q^0$ is block diagonal, and [Hand §3](Hand.md) gives $`\|Q-Q^0\|_{\rm op}\le C b^{-L}\varepsilon`$,

```math
 \|(Q-F)J\|_{\rm op}\le C b^{-L}(\sqrt a+\varepsilon)=O(q^{-2})
```

using $b^{-L}\le q^{18}$. For a unit mode in the prescribed lower or upper subspaces its wrong-occupation probability is respectively $`\|(I-Q)u\|^2`$ or $`\|Qu\|^2`$. The sum over any adapted orthonormal basis equals $`\|(Q-F)J\|_F^2\le Cr q^{-4}`$. The expected number of errors bounds the probability of any error, regardless of correlations. This proves §1. The full pattern specifies a single vector up to phase. Projection onto it would change the normalized global state by at most $`O(\sqrt r\,q^{-2})`$ in trace distance. This comparison with a product state requires no actual projection or heralding.

## 3. Collective memory on the selected orbitals

Order the two lower components first. The ideal vector $\xi_r$ fills both of them over all $r$ orbitals. An orbital basis change acts on it by a determinant squared, hence only a phase. Its collective occupation weight $(r,r,0,0)$ has multiplicity one. Every raising operator annihilates it by full or empty occupancy. In the collective $U(4)$ representation of [Scale §2](Scale.md), it therefore generates one irreducible representation of dimension

```math
 D_r=\prod_{i<j}\frac{\lambda_i-\lambda_j+j-i}{j-i}
     =\frac{(r+1)(r+2)^2(r+3)}{12},\qquad
 \lambda=(r,r,0,0).
```

The full matrix algebra on this irreducible contains a code of $\lfloor\log_2 D_q\rfloor=4\log_2 q-O(1)$ logical qubits with this vector as zero. Choose the same logical dimension in every such block for $r\ge q$, with unused dimensions allowed as in [Scale §1](Scale.md). The central labels distinguish the blocks when the rank varies. No instruction needs the value of $r$ to define this direct-sum code. It loses at most $O(rq^{-4})$ in initial weight. This is a statement about a pure logical factor under the stated algebra. Synthesizing its arbitrary unitaries is a separate question. Ordinary internal rotations alone form a much smaller group.

**A use of the rotations alone for writing.** With a collective measurement, even single internal rotations can write at least $c_\epsilon D_q$ classical labels at any fixed error $0<\epsilon<1$ for large enough $q$. For two rotations the absolute overlap is $|\det B|^r$, with $B$ the upper-left two by two corner of their relative matrix in this ordering, by wedge expansion. It decreases with $r$. At $r=q$ two independent Haar rotations have mean squared overlap $1/D_q$ by irreducibility and averaging. The same holds with $SU(4)$ since the central phase cancels.

Take $M=\lfloor\epsilon D_q/8\rfloor$ such rotations. Some fixed table has average sum of off-diagonal squared overlaps per row at most $\epsilon/8$. Retain at least half its rows with each sum at most $\epsilon/4$. This persists for every $r\ge q$. For Gram matrix $G$ the square-root measurement has success $`((G^{1/2})_{ii})^2`$. Indeed the polar isometry of the matrix of columns gives the measurement vectors on the span, with arbitrary completion on its complement. The scalar inequality $\sqrt x\ge(3x-x^2)/2$ for $x\ge0$ gives $`(G^{1/2})_{ii}\ge1-\frac12\sum_{j\ne i}|G_{ij}|^2`$. The error bound follows, allowing also the vanishing trace distance in §2. The measurement can be defined blockwise. This is an existence argument for the table and decoder.

The selected subspace occupies a vanishing fraction of all modes. This explains compatibility with both the passive and energy restrictions of [Purity](Purity.md). Nothing here supplies an extensive passive yield. The fluctuation lower bound imposed in Scale for its converse would also fail for the ideal filled pattern.

## 4. Spectral access by passive routes without initialized path registers

The exact rule of §1 is meaningful even when an eigenvalue lies at the threshold. A uniform sharp circuit at that particular threshold would need spectral resolution information. For an implementation select one **public** threshold for the entire protocol, uniformly from $M=\lceil q^{2+\zeta}\rceil$ equally spaced midpoints of the interval in §1, with fixed $\zeta>0$. Write $h$ for one third of the spacing, of order $q^{-42-\zeta}$. For any fixed tuple, with probability at least $1-q^2/M$, no eigenvalue of $\Delta$ lies within $h$ of the chosen threshold. Each eigenvalue can spoil at most one midpoint. Every choice preserves the state and rank conclusions. This randomization uses classical program data.

Here is one sufficient hardware assumption. On the one-particle space of site A allow arbitrary internal rotations and a paired route $A_iA_j^\dagger$ or its inverse conditioned on an internal component, coherently lifted to the exterior space. Count each controlled paired route at constant cost. For every fixed $\xi>0$ one can approximate

$$
 U\otimes R + I_4\otimes(I-R),\qquad U\in SU(4),
$$

within $O(q^{-4})$ one-particle operator error with $O_\xi(q^{42+\xi})$ routes on the good threshold event, choosing $\zeta$ sufficiently small. On the actual $4q^2$-particle sector this gives $O(q^{-2})$ error by tensor telescoping. The construction uses the two internal levels being rotated as its control. It adds no initially blank modes. The cost bound is polynomial with a very large exponent.

**Building the phase step.** Work on any pair of internal levels. Let $\sigma_x,\sigma_z$ be the Pauli matrices, with these generators extended by zero elsewhere. Conjugating $\sigma_x\otimes I$ by $\mathrm{diag}(A_i A_j^\dagger,I)$ on the pair and averaging over $i,j$ gives $\sigma_x\otimes W$. Subtract from $\sigma_x\otimes I$ and rotate axes. Thus $Z=\sigma_z\otimes\Delta/2$ is a fixed-length real sum of generators whose exponentials use a constant number of routes. All coefficients are known.

**Selecting the band.** On the circle convolve the indicator of $[-a,a]$ with the normalized nonnegative kernel

$$
 \left|m^{-1}\sum_{u=0}^{m-1}e^{iux}\right|^{2l},
 \qquad m=\lceil 3\pi/h\rceil,\qquad l=\lceil c\log q\rceil .
$$

Its unnormalized mean is at least $1/(lm)$ by Cauchy–Schwarz on the coefficients of the $`l`$th power, which sum to one. Outside $`|x|<h`$ the kernel is at most $3^{-2l}$ by the geometric sum. Thus for large enough fixed $c$ the convolution $f$ agrees with the desired indicator to $O(q^{-4})$ on the spectrum. It is an even real polynomial $\sum_{j=-J}^J c_j e^{ijx}$ of degree $J=O(h^{-1}\log q)$. The coefficients have total absolute sum $O(1+\log J)$ by the indicator's Fourier coefficients and the unit mean of the normalized kernel. In particular

$$
 \sigma_x\otimes f(\Delta)=
 \sum_{j=-J}^J c_j e^{ij Z}(\sigma_x\otimes I)e^{-ij Z}.
$$

Exponentiating with any bounded rotation angle gives the desired selective two-level rotation to $O(q^{-4})$. A fixed number of these rotations, including internal changes of axis, generates $SU(4)$ by eliminating off-diagonal entries with two-level rotations and finishing with determinant-one diagonal phases.

**Cost of the sums.** For completeness, a symmetric product of even order $p$ for skew-Hermitian summands of total norm $A$ needs $O_p(1+A^{1+1/p}\delta^{-1/p})$ sweeps for error $\delta$. Start with the forward and reverse half-step products. Symmetry makes the analytic logarithm odd near zero, giving order two. From order $p$, compose steps of lengths $u,u,1-4u,u,u$ times the requested step, where $u=(4-4^{1/(p+1)})^{-1}$. The degree $p+1$ error cancels by $4u^{p+1}+(1-4u)^{p+1}=0$. Symmetry removes the next even term. At fixed order the absolute coefficient sum of the time lengths is bounded by a constant depending only on $p$. Expanding the exponentials bounds the single-step remainder by $C_p(A/n)^{p+1}$ for $n\ge C_p A$. Unitary telescoping over $n$ steps gives the stated count.

Take $\delta=q^{-4}$. In each sweep order the conjugations by increasing or decreasing $j$. Consecutive phase powers cancel to unit steps, including $O(J)$ steps for the two ends. The outer formula therefore costs $B=O_p(J(1+\log J)^{1+1/p}q^{4/p})$ phase steps. Implement each unit phase step with the same order formula at error $\delta/B$, costing in total $O_p(B(Bq^4)^{1/p})$ routes. Its exponent tends to $42+\zeta$ as $p$ increases. Choose $\zeta<\xi$ and then a fixed sufficiently large order. The argument assumes accurate internal gates, controlled routes and coherent time throughout. It does not compile arbitrary operations in the whole collective matrix algebra.

## 5. Faster spectral access with additional paths

Alternatively allow clean one-particle routing labels and controlled calls. A five-way uniform selector, conditional $A_i$ and inverse selector give a unitary $D$ with clean block $X$. Write $P$ for the clean path projector. The product of the two reflections about $P$ and $DPD^\dagger$ has eigenphases

$$
 \pm\theta,\qquad
 \theta=2\arccos\sqrt{\lambda}=2\arcsin\sqrt{1-\lambda}
$$

on the plane of a clean eigenvector of $XX^\dagger$ of eigenvalue $\lambda$. Indeed its projection into the second subspace has length $\sqrt\lambda$, and two reflections rotate by twice the angle. Endpoint vectors have phase zero or $\pi$.

Use the same threshold event. In the variable $\theta$ the margin is at least $c' q^{20}h$ since the derivative of $2\arcsin\sqrt x$ is $1/\sqrt{x(1-x)}$ near $x=a$. Monotonicity handles more distant eigenvalues. Coherent Fourier phase estimation at a large constant times the inverse margin in calls gives the correct absolute-phase comparison with probability at least $3/4$ on each eigenvector. The geometric-sum formula bounds the probability at a grid point $j$ bins from the nearest one by $C/j^2$ for $j\ge1$, giving this assertion by summation. Repeating on separate labels $O(\log q)$ times and taking a coherent majority makes the error probability at most $q^{-8}$ by the binomial tail. Apply the desired rotation conditionally and uncompute everything. Both phase signs call for the same rotation. Orthogonality of the phase subspaces and the norm bound two on a wrong branch give $O(q^{-4})$ one-particle isometry error on initialized paths.

This uses $O_\xi(q^{22+\xi})$ controlled calls for any fixed $\xi>0$ and $O(\log^2 q)$ binary **one-particle** path labels. Realizing these labels by extra rails can require a large initially vacant space. A coherent lift of this routing network can use the same exterior-power bound as §4. A single shared ancilla acting on the entire wedge would require a separate proof. The estimate counts paired calls and assumes the required path resources.

## 6. Scope of the checks

[The program](quiet.py) uses [purity.py](purity.py) for the transfer. Constructed finite doors include exact coincidences, nearby pairs and separated labels at even and odd height. It checks the Dirichlet identity, frame covariance, expected occupation errors and joint pattern probability at an illustrative threshold. Small tableau counts verify the dimension. Separate tests check the conjugated generators, a fourth-order product, the spectral convolution and selective rotation errors. The examples do not simulate the large equilibrium law or establish a practical run time. Spectral access and use of the blank are conditional operations within the model.
