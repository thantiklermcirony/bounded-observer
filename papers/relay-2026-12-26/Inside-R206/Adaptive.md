# How well can an observer distinguish two quantum laws?

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Scattering example](Energy.md) · [Numerical replay](adaptive.py) · [Results](adaptive.txt) · [Formal scope](Checks.md)

## 1 · A question independent of spatial dimension

Suppose an experiment can be repeated coherently. Each pass applies the same unknown member of a specified pair of unitaries $U_0,U_1$ on a common input space. Between passes we may use any **common** coherent control and memory, including an uncharged phase reference. A known unitary can be undone. The choice of control may depend on the two candidates and the protocol, never on which world is actual. The number of passes is finite for each protocol, with no common upper bound. A measured protocol can be purified by storing the outcomes, padding inactive passes with vacuum.

Charge only the mean incident cost $`h(x)=\|H^{1/2}x\|^2`$ of a query, with $H$ a nonnegative self-adjoint operator. For an entangled query use $H\otimes I$. Sum these expectations across calls. The sum must be at most $E$ **under either candidate**. There is a normalized vacuum $\Omega\in\ker H$ and the unitaries agree on the whole zero-cost subspace. Those assumptions fix the phase convention of the comparison. Access to a coherent bypass and to arbitrary inter-pass control is substantive.

Put $V=U_0^\dagger U_1$. Define the following efficiency from **one** comparison of the laws.

$$
 \kappa=\sup_{x,y}\frac{|\langle x,(I-V)y\rangle|}
 {\sqrt{h(x)h(y)}} .
$$

Use unit vectors of finite positive cost orthogonal to $\ker H$. An empty supremum is zero. Inner products are linear in the second entry. We allow different vectors in this expression. They are not an instruction to prepare an input conditional on an unknown answer.

**Theorem.** For $E>0$, equal priors and unrestricted final measurement, the supremum of $2P_{\rm correct}-1$ is

$$
 \boxed{D_{\rm seq}(E)=\sqrt{1-\max(0,1-\kappa E)^2}}.
$$

For $\kappa=\infty$ the value is one for every positive budget. At zero budget it is zero. For $0<\kappa<\infty$, $1/\kappa$ is the infimum total mean cost of perfect discrimination. Every strictly larger budget allows a finite protocol attaining zero error. At the infimum only a limit is guaranteed.

This statement needs no common eigenbasis, energy conservation by the unknown unitary, finite dimensionality, or prior spacetime geometry. The quantum state space, cost operator, common preparations, zero-cost state, Born probabilities and class of controls are **assumptions**. The objective is the cost of distinguishing two specified laws, not simultaneous estimation of an unknown continuum of laws.

## 2 · Why no protocol can do better

The fixed subspace of a unitary reduces it, so $I-V$ vanishes on the zero-cost space from either side. Homogeneity and projection therefore extend the defining inequality to all finite-cost vectors. With memory, expand both vectors in a common memory basis and sum the inequalities. Cauchy–Schwarz bounds the result by $\kappa$ times the geometric mean of the two total query costs. The form domain suffices. For infinite bases take limits of finite coordinate projections.

Let $z$ be the overlap of the two possible global pure states just before a call. The call changes it by $-\langle X,((I-V)\otimes I)Y\rangle$. Every interposed common isometry leaves the overlap invariant. If the costs at call $j$ are $e_{0j},e_{1j}$, a second Cauchy–Schwarz inequality gives

$$
 |1-z_{\rm final}|\le\kappa\sum_j\sqrt{e_{0j}e_{1j}}\le\kappa E.
$$

The initial states coincide. Thus $|z_{\rm final}|\ge\max(0,1-\kappa E)$. The optimal pure-pair score is $\sqrt{1-|z_{\rm final}|^2}$ by [Records §2](Records.md). If $\kappa=0$, density of the form domain and the kernel condition imply $V=I$.

## 3 · How a single common control attains the bound

Fix unit test vectors $x,y$ with positive finite costs $a,b$, and let $M=\langle x,(I-V)y\rangle\ne0$, $k=|M|/\sqrt{ab}$. Use the known inverse of $U_0$ after each pass to work with alternatives $I,V$.

**Starting.** An arbitrarily cheap initial call can make the overlap strictly smaller than one in magnitude. Choose a finite-cost unit vector $v$ perpendicular to the vacuum with $Vv\ne v$, for example $y$. Query $`\sqrt{1-\epsilon}\,\Omega+\sqrt\epsilon\,v`$. Its overlap after the call is $1-\epsilon+\epsilon\langle v,Vv\rangle$. For $0<\epsilon<1$ this lies strictly inside the disk, since $`\mathrm{Re}\,\langle v,Vv\rangle<1`$. Its cost is $\epsilon h(v)$.

**A step.** Given overlap $z$ with $`0<r=|z|<1`$, allocate cost $c$ under both alternatives. Write $p=c/a$, $q=c/b$, and choose a phase $\beta$ so $e^{i\beta}M=|M|z/r$. Seek the following pair of incident joint states, with $w$ a common unit memory and $u,v'$ two unit memories to be chosen.

```math
 X=\sqrt{1-p}\,\Omega\otimes u+\sqrt p\,x\otimes w,\qquad
 Y=\sqrt{1-q}\,\Omega\otimes v'+e^{i\beta}\sqrt q\,y\otimes w .
```

The necessary memory overlap is

$$
 \langle u,v'\rangle=
 \frac{z-e^{i\beta}\sqrt{pq}\langle x,y\rangle}
 {\sqrt{(1-p)(1-q)}} .
$$

If $c\le\min(a,b)(1-r)/2$, its modulus is at most one. Indeed the numerator has modulus at most $r+\max(p,q)$ and the denominator is at least $1-\max(p,q)$. Two memory dimensions suffice. The target pair has **exactly the same Gram matrix** as the two possible present states. Mapping one pair to the other defines an isometry of their spans, by equality of all linear-combination norms. Extend it to a common unitary in the ambient space. This is a single prescribed control, including when $x\ne y$. No decision about the actual world has been made.

The query changes $z$ to

```math
 z-e^{i\beta}\sqrt{pq}\,M=(r-kc)z/r .
```

Both costs are exactly $c$. Thus each unit of cost buys a decrease $k$ in overlap magnitude as long as $c\le r/k$.

**Finishing.** At every step use the minimum of remaining budget, $r/k$ and $\min(a,b)(1-r)/2$. The last quantity stays bounded below by its strictly positive value immediately after starting. Consequently finitely many calls suffice for the chosen seed and vectors. If the seed cost is $c_0$ and the overlap just after it has modulus $r_0$, the final modulus is $\max(0,r_0-k(E-c_0))$. Send $c_0$ to zero and take $k$ to the supremum. If $kE>1$, a positive sufficiently small seed already gives exact zero. This proves the theorem.

## 4 · Specialization to the scattering family

For a diagonal relative phase $V=e^{2iu}$ and multiplicative energy $H$, the efficiency is the essential supremum of $|1-e^{2iu}|/H$ off vacuum. The upper bound follows by weighted Cauchy–Schwarz. For the reverse inequality choose configurations on which the ratio is near its essential supremum, restrict to a finite positive energy band and align the phase of one vector pointwise. Normalized packets in these bands suffice. Equivalently, with a positive energy gap, $\kappa$ is the operator norm of $H^{-1/2}(I-V)H^{-1/2}$ on the positive subspace. This norm formula also holds for nondiagonal $V$ with a gap.

[Energy §1](Energy.md) gives $\sqrt u\le H/(m\sqrt A)$. Hence

```math
 m\sqrt A\,\kappa_A\le K=\max_{s>0}2|\sin s|/\sqrt s
 =1.702482134\ldots .
```

The maximum is in the first period at $s=1.165561185\ldots$, the first positive solution of $\tan s=2s$. Differentiating gives the equation, and all later periods have larger denominators. The opposite-moving groups in [Energy §4](Energy.md) approach equality at this $s$. Thus $`m\sqrt A\,\kappa_A\to K`$ and the required limiting scaled mean cost is $1/K=0.587377677\ldots$. The parallel cost is $\sqrt{\pi/8}=0.626657069\ldots$. Coherent reuse reduces that cost by about 6.27% under the specified accounting.

At any finite $A$ a positive trial ratio $L$ also gives a finite search region for $\kappa_A$. Energies above $2/L$ cannot improve it since a phase chord is at most two. There are at most $\lfloor 2/(mL)\rfloor$ particles and each $|u_j|\le\mathrm{arcosh}(2/(mL))$. On each remaining nonempty sector the ratio is continuous on the compact energy sublevel. Repeated rapidities at a boundary can be approached from unrestricted nearby packets. This reduces the supremum to finitely many compact optimizations. Their size can be large.

## 5 · Scope and checks

[Replay](adaptive.txt) tests common three-dimensional unitaries for the equal-cost phase case and perturbs the high branch to split its phase. The [general tests](family.py) also use unequal costs and nondiagonal unitary pairs. An initial numerical check incorrectly expected different costs in every trial. With only two excited modes all 60 cases gave equal costs. In the energy basis a two-by-two unitary has off-diagonal entries of equal modulus. Consequently the matrix $W=H^{-1/2}(I-V)H^{-1/2}$ has the same property on these modes. The matrices $`W^*W`$ and $`WW^*`$ then have equal diagonals and the same eigenvalues. For a simple largest eigenvalue their leading projections have equal diagonals, since each projection is an affine function of its matrix with the same coefficients. Left and right singular vectors therefore have equal squared components. Normalizing their images under $H^{-1/2}$ gives equal query costs. All 180 sampled cases in dimensions three, six and ten had unequal costs. Equal costs are thus a special case of the protocol. These are numerical examples. The result rests on the argument above. For related work see [Belovs and Yolcu on quantum query cost and adversary methods](https://arxiv.org/abs/2301.02003) and [Becker et al. on energy-constrained unitary discrimination](https://arxiv.org/abs/2006.06659). No priority claim is made.

Memory and control can store substantial energy outside the charged incident system. Time, memory size beyond the indicated logical subspace, reference preparation and controller dissipation are unpriced. [Local](Local.md) establishes a finite-code control statement in a specified field theory. It does not turn these inter-pass controls into an autonomous apparatus shared by both laws. The theorem is an ideal experimental limit and supplies an upper bound for more restricted protocols with the same access.
