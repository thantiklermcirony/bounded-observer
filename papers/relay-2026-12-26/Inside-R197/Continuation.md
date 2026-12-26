# What can an exact low-energy law say about an exit that has never opened?

**Daniel John Murray · The Bounded Observer · R197 · Main theorem · 26 December 2026**

[Guide](README.md) · [Formal inference](Continuation.lean) · [Sharp cases](Profiles.md) · [Finite test](Reading.md)

An earlier argument required sharp waves at arbitrarily high momentum. Here is a way to remove that requirement for an analytic class of matter models. It uses **one fixed Hamiltonian** and exact agreement of a measured branch with a proposed energy law on a small open set *below* the first emission threshold. The outgoing waves above that threshold then have to satisfy a cancellation condition. In a class where this is impossible, the threshold cannot exist.

This is a statement about an exact law. With finite precision, even a large collection of low-energy measurements can be mimicked. [Reading](Reading.md) gives a finite test and an explicit failure of unrestricted extrapolation.

## 1 · The calculation in one line

For one prepared state of bare energy $B(p)$ coupled by $v(p,k)$ to a continuum of energies $W(p,k)$, an exact line $E(p)$ below the continuum requires

```math
 B(p)-E(p)=\int\frac{|v(p,k)|^2}{W(p,k)-E(p)}\,dk .
```

The two sides are analytic there under the conditions below. When the channel opens, the continued right side develops an imaginary part proportional to the squared emission amplitude on the allowed surface. The left side stays real. Thus the emission amplitude has to vanish on that surface, even if the original line was only assumed at lower energies. This is a consistency test on the proposed formula $E$. It requires no assumption that the actual particle remains an eigenstate through the crossing.

Self-energy reductions and threshold singularities have established histories. See [Lonigro on Friedrichs–Lee self-energies](https://arxiv.org/abs/2109.02939) and [Jensen and Nenciu on threshold expansions](https://www.maphysto.dk/oldpages/publications/publ-236.html). The argument here varies total momentum along a prescribed candidate dispersion. It uses an augmented determinant to keep finite-dimensional repeated scattering without inverting a possibly singular scattering matrix.

## 2 · A precise version with internal levels

In each momentum sector use a finite space of internal components $X$, a continuum $L^2(dk)$ and a finite space $Y$ of interaction coefficients. Write

```math
 H(p)=
 \begin{pmatrix}
 B & V^\dagger U^\dagger\\
 UV & W+U C U^\dagger
 \end{pmatrix},\qquad
 A=B-E I,\qquad D(p,k)=W(p,k)-E(p).
```

The matrix $V$ maps $X$ to $Y$. Columns of $U$ are square-integrable source profiles. $B,C$ are Hermitian at real momenta. $W$ multiplies by a real energy. The same formulas apply to a finite direct sum of continua if the active crossings have the same orientation. Inactive profiles need separate treatment in the rank condition below.

Restrict first to a line in momentum space with scalar coordinate $p$. We require the following properties.

1. The proposed $E$, the bare matrices and the profiles are real analytic along the path, including a neighborhood of the opening. Complexify the adjoint of a matrix or profile by $`L^\#(z)=L(\bar z)^\dagger`$. The resulting products are holomorphic. We require locally uniform integrable majorants for the products and their first derivatives away from the crossing, and smooth dependence on $k$ near it. Square-root dispersions with positive masses and the rapidly decreasing polynomial profiles below satisfy these conditions.
2. At low momentum $D$ is strictly positive with positive infimum. The candidate $E$ is an eigenvalue at points accumulating inside this region. There is a path in the closed-channel region to a first contact $`p_*`$. At contact the minimum of $D$ is zero, isolated, with positive definite Hessian in $k$. The derivative $\partial_pD$ at this minimum is strictly negative for the chosen orientation. Away from a small neighborhood the denominator stays uniformly separated from zero on a small complex neighborhood of contact. On the preceding real path the corresponding local separation holds.
3. Just beyond contact the level set $D=0$ is compact and regular. There are no other singular thresholds along the chosen continuation. The bare block has no eigenvector at the trial energy that completely avoids the interaction, in the precise sense $`\ker A\cap\ker V=\{0\}`$ at the points used on the far side.

**Conclusion.** At every sufficiently close regular momentum just beyond contact meeting condition 3 there must be some $d\ne0$ such that $U d$ vanishes on the whole surface $D=0$. In particular, if the columns of $U$ restricted to that surface are independent, the initial exact dispersion is impossible under these hypotheses.

## 3 · Proof

In the closed region form $M=U^\dagger D^{-1}U$. Write an eigenvector as $(x,y)$ and let $d=Vx+C U^\dagger y$. Then $y=-D^{-1}Ud$ and

$$
 A x=V^\dagger M d,\qquad d+C M d=V x.
$$

Thus a nonzero eigenvector forces the following determinant to vanish.

```math
 f=\det\begin{pmatrix}A&-V^\dagger M\\-V&I+C M\end{pmatrix}.
```

Indeed $x=d=0$ would also force $y=0$. This determinant is analytic through the low region. The identity theorem makes it zero along the path. A zero of the separate factor $\det(I+C M)$ causes no difficulty.

**Continuing around the opening.** In the small neighborhood of the minimizing $k$, the derivative assumption gives $\partial_pD<-\gamma<0$. For $z=t+i\tau$ just above the real axis, $`\mathrm{Im}\,D(z,k)<-\gamma\tau/2`$ there by Taylor expansion. The remaining denominators are separated by assumption. Hence the same integral with $`U^\#`$ defines a holomorphic matrix on a connected upper half neighborhood joining the low side to points over the open side. The zeros of $f$ continue there. We do not cross a singular real integral by substitution.

Fix a regular real $t$ on the open side and let $\tau$ decrease to zero. In local coordinates $x=D(t,k)$ and tangential coordinates, the denominator is $x-i\tau h(k)+O(\tau^2)$ with $h>0$. The boundary value is

```math
 M_+=\mathrm{PV}\,\int\frac{U(k)^\dagger U(k)}{D(t,k)}\,dk+
 i\pi\int_{D=0} U(k)^\dagger U(k)\,\frac{d\sigma}{|\nabla_kD|}.
```

Here $U(k)$ is the row of profile values at $t$. For detail, subtract the value of the smooth density at $x=0$ in a symmetric local interval. The difference has an ordinary limit by domination. Replacing $h(k)$ by its value at $x=0$ changes the integral by at most a constant times $`\int \tau |x|/(x^2+\tau^2)\,dx`$, which tends to zero. The Taylor remainder costs $O(\tau)$ after integration, and replacing the numerator costs $O(\tau|\log\tau|)$. The constant part integrates to imaginary limit $\pi$ with zero principal value on the symmetric interval. Cover the compact surface by finitely many charts. This also proves existence of the matrix limit used in the determinant.

The limiting determinant is zero. Choose a nonzero kernel vector $(x,d)$ of that finite matrix. Put $r=M_+d$. Then

$$
 d^\dagger M_+d=(Vx-Cr)^\dagger r=x^\dagger A x-r^\dagger C r
$$

is real. The imaginary part on the left is $\pi$ times the nonnegative integral of $|U d|^2$ on the surface. It must vanish everywhere by continuity. If $d=0$, the two equations would give $A x=Vx=0$ and hence $x=0$ by visibility. This proves the result. [Lean](Continuation.lean) verifies the identity-theorem and limit inference together with the complex inner-product contradiction. The integral representation, path and boundary formula are analytical steps.

## 4 · From an opening to shared geometry

Suppose a family of massive species has candidate lines

$$
 E_i(P)=\ell_i(P)+\sqrt{M_i^2+Q_i(P)},\qquad M_i>0 ,
$$

with linear drift $\ell_i$, positive definite quadratic form $Q_i$ and positive limiting slope $s_i(v)=\ell_i(v)+\sqrt{Q_i(v)}$ for every nonzero direction. The forms can differ. Use the same additive momentum labels. No common spatial metric is supplied. The free-wave reconstruction of R195 is one conditional source of such laws.

On a directed comparison $i\to j$ assume the full tested sector has the structure above with outgoing energy

$$
 W(P,y,z)=E_i(P-y-z)+E_j(y)+E_j(z).
$$

The two outgoing members of species $j$ can be opposite charges with equal dispersion. The recoil uses the *same* candidate law as the incoming branch. This assignment of energies to actual asymptotic constituents is a physical assumption. In particular an arbitrary finite-channel truncation of a quantum field theory need not have this form.

Suppose the proposed line is exact on a nonempty open set of momenta below threshold. If $s_i(v)>s_j(v)$ for some $v$, take $P=3t v,y=z=t v$. Then $D/t\to 2(s_j(v)-s_i(v))<0$. This is a trial configuration of the postulated energy functions. No measurement at large momentum is assumed.

The strict convexity of the massive square roots and positivity of the slopes give a unique finite minimizing pair at each $P$ and a positive definite Hessian. In particular $\mu(P)=\min_{y,z}D$ is analytic by the implicit function theorem. At a threshold,

$$
 \nabla_P\mu=\nabla E_i(P-y-z)-\nabla E_i(P)\ne0 .
$$

Equality would force $y+z=0$ by strict convexity and then $D=E_j(y)+E_j(-y)>0$. Thus the first opening can always be approached transversely. In any auxiliary coordinate norm from an inner product, take a point in the measured open set and a nearest point of the nonempty closed set $`\{\mu\le0\}`$. The connecting segment has positive gap until its endpoint. The segment meets the smooth boundary normally, with strictly negative derivative in the forward direction. Only existence of such a segment is used, independent of that auxiliary metric.

We have therefore built the path needed in section 2. With no dark bare level and independent profiles on the first open shells, the conclusion is impossible. Hence $s_i(v)\le s_j(v)$ in **every** direction. The same implication holds for the restricted one-dimensional profiles in [the counting theorem](Profiles.md) below their required count, even without assuming shell independence beforehand.

If every species reaches every other along such directed comparisons, all $s_i$ agree. Taking sums and differences for $v,-v$ gives a common quadratic form and drift. No common clock gain can be inferred unless common energy and momentum units have been established. Each edge must describe the actual sector being tested. Merely isolating convenient terms of one larger interacting Hamiltonian would not justify this proof. With several real channels the boundary conditions have to be checked on the combined determinant.

## 5 · What is gained, and paid for?

The previous large-momentum requirement is replaced by exact agreement on a low open set, analytic structure of the **model** along a path and actual access to the first exit. It is not enough for a fitted function to be analytic. A new channel, a nonanalytic change of phase, extra bare levels or engineered cancellation can break the inference. The [five-profile example](Profiles.md) realizes such cancellation under a fixed Hamiltonian. The [local clock device](Device.md) also shows why reading a phase by itself does not rule it out.

The argument has ordinary models on the allowed side. For equal speeds, zero drift and equal positive rest energies in one dimension, the free three-body minimum is $\sqrt{9M^2+a^2P^2}>E(P)$. Choose any fixed nonzero rapidly decreasing scalar source and define the bare energy by the first equation. The integral is analytic locally at every finite real momentum. Completing the square gives $H\ge E(P)I$ and an eigenvector $(1,-D^{-1}v)$. This existence check requires a designed bare energy. It gives no selection law for the masses or for that energy.
