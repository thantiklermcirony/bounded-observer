# How a world with no energy gap can have many mass thresholds

**Daniel John Murray · The Bounded Observer · R209 · 26 December 2026 · Research draft**

[Guide](README.md) · [Measuring a threshold](Clock.md) · [Which lists can occur?](Realization.md) · [Scope of the proofs](Checks.md)

An instrument that only records whether an energy and a momentum are possible can miss a particle completely. Once arbitrarily soft radiation is present, two waves travelling in opposite directions can supply any total rest energy. A different question survives. **What is the cheapest excitation that changes in a specified way when we transform the apparatus?**

We derive the complete momentum support in each such class under stated assumptions. The answer may be a continuum right down to a strictly positive threshold. There need be no isolated particle at that threshold.

## 1 · Which transformations count?

Use a nontrivial accessible vacuum theory in $d\ge3$ spacetime dimensions with the following properties. The assumptions are strong enough to state this result independently of R208.

* Strongly continuous additive translations $T(x)$ fix a unit vector $\Omega$. The only invariant vectors are multiples of $\Omega$. The closed joint spectral support is **the whole** future dual Lorentz cone. Use $p(x)=Et-k\cdot y$ for $x=(t,y)$ and $\rho(p)=\sqrt{E^2-|k|^2}$. These coordinates may be those recovered in R208. We use no particle spectrum or scattering assumption.
* Every bounded open room $O$ has a von Neumann algebra of bounded operators $\mathcal A(O)$. The net is isotone and covariant under translations $\alpha_x$. Local vacuum vectors span densely. For any two bounded local operators, translates commute at sufficiently large separation uniformly over each compact patch of strictly spacelike directions. The required distance can depend on the operators and patch. R208 obtains this from frame comparisons and exact distant commutation on one plane.
* A compact group $K$ acts faithfully, strongly continuously and unitarily, fixes the vacuum, commutes with translations and carries every room algebra onto itself. It may be the entire internal group or a specified subgroup. Assume connected Lorentz transformations are implemented on translations by unitaries preserving the vacuum and commuting with $K$. Implementation on a dense subgroup suffices for invariance of closed supports. [The clock argument](Clock.md) explains how to obtain the needed commutation in the full internal group case.
* For the comparison with conjugate labels assume one **standard wedge** as in §4, or directly assume the conjugate spectral equivalence proved there. Section 6 gives a finite group version without the wedge. Neither a frame dictionary nor a standard wedge follows from finite memory alone.

Each irreducible complex unitary representation $\lambda$ of $K$ describes a way a family of amplitudes can transform. Write $\mathcal H_\lambda$ for the closed sum of its copies, $\Sigma_\lambda$ for the joint translation support there, and $m_\lambda$ for the infimum of $\rho$ on that support. The trivial label $1$ includes the vacuum, so $m_1=0$. If $\nu$ occurs in the ordinary tensor product of $\lambda$ and $\eta$, write $\nu\prec\lambda\otimes\eta$.

**Theorem.** Every irreducible occurs. For each one,

```math
 \Sigma_\lambda=\{p\in P^*:\rho(p)\ge m_\lambda\},\qquad
 m_{\bar\lambda}=m_\lambda,\qquad
 m_\nu\le m_\lambda+m_\eta\quad(\nu\prec\lambda\otimes\eta).
```

Here $`P^*`$ denotes the future dual cone. In particular every positive threshold gives the same clock shape up to scale. [Realization](Realization.md) proves that for a specified finite group there are no further restrictions on this list within these assumptions.

These labels are representations on the **accessible Hilbert space**. In a gauge theory the algebra available inside a laboratory may be invariant under a gauge group that acts trivially on every accessible vector. The theorem then sees none of its nontrivial charges. An extension to charged fields or to representations outside the vacuum sector needs separate physical input. Compare [Doplicher and Roberts on the field algebra](https://iris.uniroma1.it/handle/11573/9955) and [Buchholz and Roberts on infrared charge classes](https://arxiv.org/abs/1304.2794).

## 2 · A local way to separate the labels

For a compact group the projection onto the $\lambda$ part is

```math
 P_\lambda=d_\lambda\int_K\overline{\chi_\lambda(k)}\,U(k)\,dk
```

with normalized Haar measure, character $\chi_\lambda$ and dimension $d_\lambda$. This is character orthogonality on each finite-dimensional irreducible. Completeness follows from the unitary decomposition for compact groups. One proof averages a rank-one projection of any nonzero vector in the complement of the finite-dimensional invariant spaces. The resulting positive compact operator is nonzero, commutes with the group and has a nonzero finite-dimensional invariant eigenspace, a contradiction.

On a vacuum vector $A\Omega$, the integral can be taken on $`U(k)AU(k)^*`$ in the original room, in the weak operator sense. The same is true for matrix coefficient integrals. Consequently, at any point of $\Sigma_\lambda$ and in any neighborhood of it we can choose local operators $A_i$ transforming as a column basis of $\lambda$ with a nonzero spectral response there. In detail take a local vector with nonzero projected weight, which exists by density, and use the matrix units

```math
 A_i=d_\lambda\int_K\overline{\lambda_{ij}(k)}\,U(k)AU(k)^*\,dk.
```

Some diagonal choice $j$ works since the diagonal sum gives $P_\lambda A\Omega$. Then $`U(h)A_iU(h)^*=\sum_r\lambda_{ri}(h)A_r`$. As the joint spectral projections commute with $K$, Schur's lemma gives

$$
 \langle A_i\Omega,T(x)A_j\Omega\rangle=\delta_{ij}\widehat\mu_A(x)
$$

for a common finite positive measure, with transform convention $e^{ip(x)}$. The response includes all copies without choosing a preferred basis of the multiplicity space.

## 3 · Why every allowed product really occurs

Choose multiplets $A_i,B_j$ for $\lambda,\eta$ as above and a norm-one coefficient vector $c$ in one irreducible copy of $\nu$ inside their tensor product. Form

$$
 C_y=\sum_{ij} c_{ij} A_i\alpha_y(B_j).
$$

For finite $y$ this is local in a sufficiently large room. The map from coefficients to $C_y\Omega$ intertwines $K$, so the vector belongs to $\mathcal H_\nu$ or is zero. Even an antisymmetric combination will be accounted for.

Average its spectral transform over $y=Rz$, with $z$ uniform on a small full-dimensional ball whose closure is strictly spacelike. At fixed $x$ the term with indices $ij,rs$ equals, for sufficiently large $R$,

```math
 \langle\Omega,A_i^*\alpha_x(A_r)
      \alpha_y(B_j^*\alpha_x(B_s))\Omega\rangle .
```

We used distant commutation to move $`\alpha_y(B_j^*)`$ across the first pair. The average of $T(Rz)$ tends strongly to the vacuum projection. Its spectral multiplier is one at zero, bounded by one everywhere and tends to zero at each nonzero covector by Fourier decay for the ball. Vacuum uniqueness identifies the limit. The expression averages to a limit of $\delta_{ir}\delta_{js}\widehat\mu_A(x)\widehat\mu_B(x)$. Summing with $\bar c_{ij}c_{rs}$ leaves precisely $\widehat\mu_A(x)\widehat\mu_B(x)$.

Every averaged measure before taking the limit lives on $\Sigma_\nu$. Smooth compactly supported test functions off that set have integrable Fourier transforms. Fourier inversion and dominated convergence using the uniform operator bounds show that $`\mu_A*\mu_B`$ is supported there too. This convolution is nonzero. Both original measures can give positive weight in arbitrarily small prescribed neighborhoods of their respective spectral points. Hence

$$
 \Sigma_\lambda+\Sigma_\eta\subseteq\Sigma_\nu
 \quad\text{for every constituent } \nu\prec\lambda\otimes\eta .
$$

Averaging is a proof of support. There is no assumption of exact statistical independence of two finite rooms. Projecting onto the constituent before the average is essential.

**Why no irreducible is missing.** The vacuum separates every bounded room algebra. If local $A\Omega=0$, then $A T(y)B\Omega=0$ on a nonempty open set of sufficiently distant spacelike shifts for any fixed local $B$. Each matrix element extends from this set to zero everywhere. Use a basis of timelike future vectors, a small product of open intervals in that basis and one complex parameter at a time. Positive energy gives an analytic continuation to the upper half-plane with continuous boundary, so a zero interval suffices by reflection. Density gives $A=0$. Taking adjoints of a nonzero local multiplet therefore supplies its conjugate on vacuum.

The occurring irreducibles include the identity and are closed under duals and tensor constituents. Their matrix coefficients separate points by faithfulness and form a self-adjoint algebra containing constants. Stone–Weierstrass gives uniform density in $C(K)$. Orthogonality would make a missing character perpendicular to a dense subspace, an impossibility.

## 4 · When opposite labels have the same threshold

Take one right wedge $`W=\{x:x_1>|t|\}`$ whose algebra generated by its bounded rooms has cyclic and separating vacuum. Translation covariance and isotony give the two lightlike half-sided inclusions at its boundary, using the commutant for the second. Edge translations preserve it. Import the vacuum [Borchers relations as stated by Mund, equations (3)–(5)](https://arxiv.org/pdf/0806.1940#page=3). Its modular conjugation $J$ satisfies

$$
 J T(x) J=T(jx),\qquad j(t,x_1,x_\perp)=(-t,-x_1,x_\perp).
$$

Every internal unitary fixes the vacuum and preserves this wedge algebra, so commutes with the closed Tomita map $`A\Omega\mapsto A^*\Omega`$ and its polar factors. The antiunitary $J$ takes the $\lambda$ space onto the $\bar\lambda$ space. On spectral covectors its action is $`-j^*`$ because it conjugates $i$ to $-i$. This preserves future orientation and mass. Lorentz invariance of the supports gives $\Sigma_{\bar\lambda}=\Sigma_\lambda$. No geometric interpretation of $J$ on all local operators is needed.

The wedge assumption is stronger than distant commutation along strictly spacelike directions. Ordinary spacelike locality suffices here with global cyclicity and positive energy. A bounded room can be translated strictly inside either wedge on an open set. The analytic continuation of §3 gives cyclicity of both wedges, and commutation gives separation.

## 5 · The soft continuum goes into every class

Each label support is closed and invariant under connected Lorentz transformations. Its mass infimum therefore gives the rest point $(m_\lambda,0)$ by passing to the limit along rest points. If only null points occur away from zero, boost one towards zero. Adding two rest points gives the inequality for every constituent.

The total support is the closure of the union of label supports. At a fixed nonzero future null vector take approximating points in this union. Their masses tend to zero. If a nonzero null point already occurs, use it and the opposite spatial direction in the conjugate support. Their sum can be any positive rest energy and appears in the trivial representation. Otherwise there are arbitrarily small positive masses $a$ in matched conjugate supports. For any $M>0$ use $`2a<M`$, energies $M/2$ and opposite momenta of magnitude $\sqrt{M^2/4-a^2}$. Again the invariant constituent contains $(M,0)$. Thus the neutral support is the entire future cone by boosts and closedness.

Adding the neutral support to $(m_\lambda,0)$ produces every higher rest energy in the same label. Lorentz invariance and closure finish the proof. A continuous background can fill the entire support above a threshold without erasing the threshold itself.

**Further implication.** The labels of zero cost are precisely the irreducibles trivial on $N_0=\bigcap_{m_\lambda=0}\ker\lambda$. They are closed under products, constituents and conjugation, and their coefficients separate the points of $K/N_0$. Apply the same density argument as in §3 on that quotient. This gives an intrinsic group of operations invisible to all zero-cost labels. It need not be the group invisible below one fixed positive cutoff.

## 6 · Without the wedge for finite groups

For finite $K$ the finite union of the supports is closed. Some label contains a nonzero null vector and thus its whole future null orbit. If that representation has dimension $h$, its determinant occurs in its $`h`$th tensor power and has finite order. A further power therefore contains the trivial representation. Take a multiple of this power of size at least two. By §3 the neutral support contains every sum of that many future null points, including zero by closure. Two opposite null directions suffice to generate every positive rest energy. The entire support conclusion and the inequalities survive. This argument alone does not give equality for conjugate labels.

R203 also studied charge sectors without implemented boosts, using other hypotheses. Distinguishing those settings matters whenever access to charged fields is restricted.
