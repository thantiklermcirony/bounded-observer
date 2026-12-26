# Can a sharp moving branch outrun its own radiation?

**R213 · A spectral argument at arbitrary nonzero coupling · Analytical draft for review · [Guide](README.md)**

Suppose a charged body could travel faster than its radiation while keeping an exactly sharp energy. A small sideways recoil can then let a wave carry away just the right energy. Energy balance alone allows the exit. It takes a second argument to show that the body actually couples to it.

Here the same Hamiltonian supplies both the velocity and the coupling. In the transverse model the source contains the **actual velocity operator**, including its field-dependent term. The proof keeps every boson number and projects an exact identity between two interacting eigenstates. It never inverts an operator on its continuous spectrum.

## 1 · Statement and scope

Use three continuous momentum coordinates, in units where the emitted waves have energy $|k|$. At fixed total momentum $P$ let $H(P)$ act on a common Fock space with a possible finite internal factor. A sharp line means a normalizable eigenvector of this fibre Hamiltonian. It can be embedded, degenerate or excited. For a unit eigenvector $\psi$ define

$$
V(P)=\nabla_P H(P),\qquad v(P,\psi)=\langle\psi,V(P)\psi\rangle.
$$

For either Hamiltonian in §2, at **almost every** momentum $P$, every such eigenvector satisfies

$$
|v(P,\psi)|\le1. \tag{1}
$$

In the scalar model with internal coupling matrix $B$, apply (1) to the states with $\langle\psi,B\psi\rangle\ne0$. Taking $B=I$ includes all states. In the transverse electromagnetic model there is no separate matrix-element hypothesis.

If a proposed real $C^1$ function $`E_*(P)`$ on an open region is an eigenvalue on any subset, then at almost every momentum of agreement **all** its normalized eigenvectors have $`v=\nabla E_*`$. Thus the eligible poles on the graph where $`|\nabla E_*|>1`$ occupy a set of Lebesgue measure zero. If a qualifying line follows this graph almost everywhere on an open region, continuity bounds its gradient **everywhere** there. Neither the first assertion nor its proof assumes a continuous family of eigenvectors, a spectral gap or even a chosen eigenvalue function.

A null set of momenta carries no normalizable wave packet in the direct integral with measure $d^3P$. Individual exceptional fibres, a measurement on a single ideal ray, resonances of finite width and states in different infrared representations are separate questions. This is an exclusion of a type of stable motion. It gives no dynamical rate of slowing down.

## 2 · Two Hamiltonians

Write $P_f=d\Gamma(k)$ and $H_f=d\Gamma(|k|)$ for the sums of momenta and energies of the waves. Let $g\ne0$ be any real coupling. In both examples assume the scalar factor $f$ has a positive essential lower bound in modulus on each closed annulus $`0<r_1\le |k|\le r_2<r_0`$ for some $r_0>0$. The bound can tend to zero arbitrarily fast as the annulus shrinks. The proof only needs one sufficiently small annulus within each momentum patch.

**Scalar radiation.** Take one polarization and

```math
H(P)=T(P-P_f)+H_f+g B\,[a^\dagger(f)+a(f)] .
```

Here $T(p)$ is a nonnegative Hermitian matrix of fixed finite size, twice continuously differentiable with bounded second derivatives. $B$ is a constant Hermitian matrix on the same internal space. No commutation with $T$ is required. Take $f,f/\sqrt{|k|}\in L^2$. Examples include the ordinary quadratic kinetic energy and a positive massive square root with anisotropic coefficients. The latter is a choice for the bare operator. The theorem tests the interacting energy.

The free multiplication domain $\mathcal D=D(T(-P_f)+H_f)$ is independent of $P$. Indeed $`\|T(p+P)-T(p)\|\le C_P(1+|p|)`$, $|P_f|\le H_f$ on free configurations, and each nonnegative free sum controls $H_f$. The annihilation bound $`\|a(f)\xi\|\le\|f/\sqrt{|k|}\|\,\|H_f^{1/2}\xi\|`$ follows from Cauchy–Schwarz on the particle sectors. Creation adds $`\|f\|^2\|\xi\|^2`$ to its square. Thus the interaction has relative bound zero and the Hamiltonian is self-adjoint there by Kato–Rellich. Finite particle tests with smooth compact momentum support form a common operator core by truncation and approximation. In the graph norm of the free sum at zero, $P\mapsto H(P)$ is continuously differentiable into bounded maps from $\mathcal D$ to the Hilbert space.

**Transverse radiation.** Use the translation-invariant Pauli–Fierz Hamiltonian with particle mass one, spin zero or one half, in its nonrelativistic regime. Put

```math
\begin{aligned}
A&=\sum_{\lambda=1}^2\int f(k)\varepsilon_\lambda(k)
     [a_\lambda(k)+a^\dagger_\lambda(k)]\,dk,\\
\mathcal B&=\sum_{\lambda=1}^2\int i f(k)(k\times\varepsilon_\lambda(k))
     [a_\lambda(k)-a^\dagger_\lambda(k)]\,dk,\\
V(P)&=P-P_f+gA,\qquad
H(P)=\tfrac12 V(P)^2+g S\cdot\mathcal B+H_f .
\end{aligned}
```

The two real polarization vectors give a measurable orthonormal basis of $k^\perp$. $S$ is zero or the vector of Pauli matrices in this convention. Take $f(k)=\rho(k)/\sqrt{2|k|}$ with real bounded compactly supported $\rho$, subject to the annulus condition. This includes a cutoff constant near zero. By [Hasler and Siebert, Theorem 3 and Appendix A](https://arxiv.org/pdf/2007.01250#page=8), the common self-adjoint domain is $\mathcal D=D(P_f^2)\cap D(H_f)$ for all $P,g$. The free graph norm gives the same common core as above by equivalence of graph norms on this domain. The polynomial dependence on $P$ and the field bounds give the same operator differentiability. In particular $\nabla_P H=V$ with the full $gA$ term.

These are specific translation-invariant quantum models. The transverse model uses nonrelativistic matter and an ultraviolet form factor. Neither example derives the particle Hamiltonian or a vacuum field theory from observer axioms.

## 3 · The exact source

Use inner products linear in the second slot. If $H(P)\psi=E\psi$ then for almost every $k$, with $Q=P-k$,

$$
[H(Q)+|k|-E]a_\lambda(k)\psi=-g f(k) J_\lambda(P,k)\psi, \tag{2}
$$

where the operator acting on the original state is

```math
J_\lambda(P,k)=
\begin{cases}
B & \text{scalar},\\
\varepsilon_\lambda(k)\cdot V(P)-i S\cdot(k\times\varepsilon_\lambda(k))
   & \text{transverse}.
\end{cases}
```

On finite sectors, removing a quantum replaces $P$ by $P-k$ in the remaining kinetic operator and adds $|k|$ in the free energy. Commutation with creation yields $f(k)$. For the square of $V$, the two terms give the average of $V(P)$ and $V(Q)$ contracted with $\varepsilon_\lambda$. Their difference is longitudinal and drops out. The magnetic creation term gives the stated sign.

Here is a domain justification, since no ground-state resolvent bound is available. The sector formula gives

```math
\sum_\lambda\int |k|\,\|a_\lambda(k)\psi\|^2\,dk
=\langle\psi,H_f\psi\rangle<\infty . \tag{3}
```

Test the eigenvalue equation against a wave created with a smooth packet away from zero on a finite-particle core vector $\eta$. Commute on that vector by the preceding identities. Equivalently compute $(H(P)-E)a^\dagger_\lambda(h)\eta$ sector by sector. The terms are creation of $(H(P-k)+|k|-E)\eta$ with coefficient $h(k)$ and the integral of the adjoint source with the same coefficient. The packet has compact support and (3) permits pairing against $\psi$. Vary $h$ to get (2) weakly against $\eta$. Use a countable graph-dense core to remove one null set of $k$, then extend by graph continuity at each remaining $k$. The right side is a Hilbert vector, so self-adjointness puts $a_\lambda(k)\psi$ in $D(H(Q))$. Compare the weak step of [Hasler and Siebert, Lemma 9, equations (17)–(18)](https://arxiv.org/pdf/2007.01250#page=12). Their ground-state inversion is unnecessary here.

For **any** normalized eigenpair $(E',\varphi)$ at $Q$ this yields

$$
(E'+|k|-E)\langle\varphi,a_\lambda(k)\psi\rangle
=-g f(k)\langle\varphi,J_\lambda(P,k)\psi\rangle . \tag{4}
$$

The exceptional set of $k$ for fixed $P,\psi$ is independent of $\varphi$. No scattering channel, residue of a bare state or free final matter energy has been inserted.

## 4 · A patch of eigenpairs without smooth eigenvectors

Suppose an eligible unit eigenvector at $P_0$ has velocity $v_0$ with $a=|v_0|>1$. Write $e=v_0/a$. Fix $0<\delta<\min(1/4,(a-1)/4)$ and define

$$
\gamma=a-1-\delta,\qquad L=a+1+\delta,\qquad M=3/\gamma .
$$

Use a small closed momentum ball about $P_0$, a bounded closed energy interval around its eigenvalue and a small closed **graph-norm** ball about its vector in $\mathcal D$. Include all solutions $H(P)\xi=E\xi$ in this product, without imposing normalization. Shrink the ball so that $`\|\xi\|\ge1/2`$. The set $S_0$ of momenta thus obtained is compact. Indeed the domain ball is weakly compact in its Hilbert graph norm and the equation is weakly closed there, by norm continuity of $H(P):\mathcal D\to\mathcal H$. This avoids assuming a measurable selection of eigenvectors.

After normalization the vectors remain close in graph norm. Choose the balls small enough that any two such vectors have overlap of modulus at least $1/2$. At one momentum their energies must coincide by orthogonality of distinct eigenspaces. Denote the resulting single-valued energy on $S_0$ by $E(P)$. For normalized vectors $\psi,\varphi$ at $P,Q$ the exact difference formula is

$$
[E(P)-E(Q)]\langle\varphi,\psi\rangle
=\langle\varphi,[H(P)-H(Q)]\psi\rangle .
$$

Integrate the operator derivative on the segment from $Q$ to $P$. Uniform closeness of the normalized vectors to the central vector and continuity of this derivative let us impose

$$
|E(P)-E(Q)-v_0\cdot(P-Q)|\le\delta|P-Q|. \tag{5}
$$

We can shrink the balls once more to obtain, for $k=z+t e$, $z\perp e$, $z\ne0$, $0\le t\le M|z|$ and $|k|$ sufficiently small,

$$
\left(\sum_\lambda |\langle\varphi,J_\lambda(P,k)\psi\rangle|^2\right)^{1/2}\ge j>0 . \tag{6}
$$

In the scalar case this follows from the nonzero diagonal value of $B$. In the transverse case the vector of matrix elements of $V(P)$ is uniformly close to $v_0$. The length of the projection of $v_0$ perpendicular to $k$ is at least $a/\sqrt{1+M^2}$. The spin term is bounded in norm by a constant times $|k|$. Thus a transverse source survives on the whole indicated angular region, independently of the polarization basis.

## 5 · Both momenta can be kept in the patch

Suppose $S_0$ has positive Lebesgue measure. Extend $F(P)=E(P)-v_0\cdot P$ from $S_0$ to a $\delta$-Lipschitz function everywhere by taking $\inf_{Y\in S_0}(F(Y)+\delta|P-Y|)$. Define the detuning

$$
D(P,k)=|k|-a t+F(P-k)-F(P),\qquad k=z+t e .
$$

For **fixed $P$**, increasing $t$ by $u>0$ decreases $D$ by between $\gamma u$ and $Lu$. The same bounds hold for **fixed $Q$**, varying $P=Q+k$, since then the difference of $F$ values is $F(Q)-F(Q+k)$. This second estimate prevents small holes in $S_0$ from removing all near-resonant recoils.

Take a density point of $S_0$ and balls $B_R,B_{R/2}$ about it. For sufficiently small fixed $R>0$,

$$
\frac{|S_0\cap B_{R/2}|}{L}-\frac{|B_R\setminus S_0|}{\gamma}>0 .
$$

Restrict $z$ to the planar annulus $Z_R$ with $\kappa=R/[8(1+M)]\le |z|\le 2\kappa$ and $0\le t\le M|z|$. Then $\kappa\le |k|\le R/4$. Choose $R$ small enough for (6) and the form-factor condition. At $t=0$ we have $D\ge(1-\delta)|z|$. At $t=M|z|$ we have $D\le(1+\delta-\gamma M)|z|<0$.

For $0<2h<(1-\delta)\kappa$ each fixed $P,z$ therefore has an interval with $`h<D<2h`$ of length at least $h/L$. Start with $P\in S_0\cap B_{R/2}$. Every $Q=P-k$ lies in $B_R$. The unwanted $Q\notin S_0$ cost at most $h/\gamma$ in length per $Q,z$ by the second estimate and the unit Jacobian of $(P,k)\mapsto(Q,k)$. Hence the set of pairs $(P,k)$ in this band with **both** momenta in $S_0$ has six-dimensional volume at least

$$
c_R h,\qquad
c_R=|Z_R|\left(\frac{|S_0\cap B_{R/2}|}{L}
-\frac{|B_R\setminus S_0|}{\gamma}\right)>0 . \tag{7}
$$

For each fixed $P$ in the inner set take any one corresponding normalized vector. For almost every allowed $k$ use any vector at $Q$ in (4). Equations (4) and (6) force

```math
\sum_\lambda\|a_\lambda(k)\psi\|^2\ge
\frac{|g|^2 f_R^2 j^2}{4 h^2},
\qquad f_R=\mathop{\rm ess\,inf}_{\kappa\le|k|\le R/4}|f(k)|>0 .
```

By (3) its integral over this annulus is uniformly bounded by $\sup\langle H_f\rangle/\kappa$ on the normalized graph ball. Thus the volume of the allowed $k$ at each $P$ is at most a fixed constant times $h^2$. Integrating **the measurable volume alone** over the inner set contradicts (7) as $h\downarrow0$. Neither the vectors nor their exceptional sets need joint measurability. The annulus stays away from zero throughout this last limit.

It follows that every such patch has a null momentum projection. The product of momentum, energy and the separable graph domain is second countable. The interiors of the chosen products cover the offending normalized eigenpairs, so a countable subcover proves (1).

For the assertion about a prescribed $C^1$ graph, take any eigenpair on it where $`v_0\ne\nabla E_*(P_0)`$. Repeat the patch construction with (5) and $\delta$ less than one third of that difference in norm. Restrict to $`E=E_*(P)`$, which preserves compactness of the projection. In a sufficiently small ball the directional derivative of $`E_*(P)-v_0\cdot P`$ along the normalized difference is greater than $2\delta$. Each line parallel to it contains at most one point of this projected patch by (5). Fubini and a countable subcover give the claim.

## 6 · A finite-width consequence with extra coherence information

One can also test approximate eigenvectors without assuming their errors have finite expected boson number. Use the same angular region and a fixed annulus $\mathcal A$ with $|k|\ge\kappa>0$. Suppose a normalized graph-measurable trial family $\psi_P\in\mathcal D$ has energy labels $E(P)$ and

```math
r_P=(H(P)-E(P))\psi_P,\qquad \|r_P\|\le\epsilon,\qquad
\langle N_{\mathcal A}\rangle_{\psi_P}\le N .
```

Here $N_{\mathcal A}$ counts only quanta in the annulus. For one fixed $P$ assume a measurable set of $k\in\mathcal A$ of volume at least $b h$ has $Q=P-k$ in the family, $|E(Q)+|k|-E(P)|\le2h$ and

$$
|g f(k)|\left(\sum_\lambda|\langle\psi_Q,J_\lambda(P,k)\psi_P\rangle|^2\right)^{1/2}\ge J_0>0.
$$

Then

$$
J_0\sqrt{b h}\ \le\ 2h\sqrt N+\epsilon(\sqrt{N+1}+\sqrt N). \tag{8}
$$

In fact (4) acquires the two error terms $\langle\psi_Q,a_\lambda(k)r_P\rangle$ and $-\langle r_Q,a_\lambda(k)\psi_P\rangle$. The second has annulus $L^2$ norm at most $\epsilon\sqrt N$ including polarizations. For the first, decompose both vectors by annulus occupation. Removing one quantum from the $n$-sector of $r_P$ contributes $\sqrt n$ times its wave function evaluated at $(k,\lambda)$ paired with the $(n-1)$-sector of $\psi_Q$. Cauchy–Schwarz in $n$ puts the weight $n$ on the latter squared norms, whose sum is bounded by $N+1$ at each $Q$. The integral of the remaining squared wave functions is at most $`\|r_P\|^2`$. This defines the pairing in $L^2$ even for $r_P$ outside the number form domain. The identity follows first on finite sectors and then by graph approximation at fixed $P$. Indeed $r_P$ converges in norm, $a_\lambda(k)\psi_P$ converges in annulus $L^2$, and $H(Q)\psi_Q$ is bounded on the tested set by the energy and residual bounds. The triangle inequality proves (8).

**An explicit spectral-window test.** Take scalar $B=I$ and a proposed continuous line $`E_*`$ obeying (5) on a whole ball $B_R$, with $a>1$. Use the centre for $P$ and the annulus of §5. A common unit reference vector $\chi$ in the fibre coordinates is part of the calibration. Suppose throughout the ball

```math
\|\mathbf 1_{[E_*(Q)-\epsilon,E_*(Q)+\epsilon]}(H(Q))\chi\|^2\ge w>1/2,\qquad 0<\epsilon\le\epsilon_0.
```

Normalize these projected vectors for the trial family. Their residuals have norm at most $\epsilon$ and resolving components parallel and orthogonal to $\chi$ gives $|\langle\psi_Q,\psi_P\rangle|\ge 2w-1$. The family is measurable in the graph norm. Indeed the resolvent is norm continuous from the Hilbert space into $\mathcal D$ by inversion of $H(Q)+i$. Continuous approximation of the interval indicator and of its product with energy gives measurable vectors and measurable Hamiltonian images. Applying the resolvent to the latter plus $i$ times the former gives the assertion.

The scalar annihilation estimate gives $`H(Q)\ge H_f/2-2g^2\|f/\sqrt{|k|}\|^2`$ as forms. Since $\kappa N_{\mathcal A}\le H_f$, one can use

```math
N=\frac{2}{\kappa}\left(\sup_{B_R} E_*+\epsilon_0+2g^2\|f/\sqrt{|k|}\|^2\right),\qquad
J_0=|g|f_R(2w-1),\qquad b=|Z_R|/L .
```

The last volume factor follows from the fixed-$`P`$ estimate in §5 without any missing momenta. Taking $h=\min((1-\delta)\kappa/4,J_0^2 b/[16(N+1)])$ in (8) gives

$$
\epsilon\ \ge\ \frac{J_0\sqrt{b h}}{2(\sqrt{N+1}+\sqrt N)}>0.
$$

This bounds the half-width of a window containing the stated weight across a momentum ball. It requires no smooth eigenvectors. Actual detector readings would have to give calibrated spectral weights for the same reference, with momentum coverage and errors controlled. There is no universal conversion to a decay time.

## 7 · Geometry, failures and prior results

**Choice of coordinates.** For scalar waves of energy $\omega(k)=d\cdot k+\sqrt{k^TCk}$ with $C>0$ and $d^TC^{-1}d<1$, use $\tilde k=C^{1/2}k$, $\tilde P=C^{1/2}P$ in the detuning and subtract $d\cdot P$ from the energy labels there. The change has constant nonzero Jacobian and $\omega$ is comparable to $|k|$. Use this $\omega$ in $H_f$ and the corresponding field bounds. The same proof gives

$$
(v-d)^TC^{-1}(v-d)\le1 .
$$

For an interacting candidate line $`E_*(P)=b\cdot P+\sqrt{m^2+P^T A P}`$ present throughout the large-momentum region, a unit direction $n$ therefore obeys

$$
b\cdot n+\sqrt{n^T A n}\le d\cdot n+\sqrt{n^TCn}.
$$

This follows by evaluating the derivative along $P=t n$ and taking $t\to\infty$, using continuity after the almost-everywhere result. It gives **one direction of comparison**. Reverse comparisons with their own gapless channels would turn inclusion into equality by applying both signs and polarizing. No reverse pair-creation process follows here. In particular this theorem alone does not supply the four matching contacts of R212.

**A coupled counterexample with the wrong soft support.** Take scalar $T(p)=|p|^2/2$, $B=1$ and a nonzero smooth form factor supported at $|k|>4$. In the sector with no waves of momentum below four the free vacuum line near $|P|=3/2$ has energy $|P|^2/2$ and all states orthogonal to it have energy at least four. For small nonzero $g$ an isolated simple eigenvalue persists with velocity close to $P$. To see this, fix a circle around the central free eigenvalue inside the gap. The resolvent on the circle has a norm-convergent perturbation series for nearby $P,g$ by the common graph estimates. The contour projection stays rank one and depends analytically on these parameters, as does the energy obtained by inserting the spectral parameter in the contour integral. Its derivative remains larger than one in norm on a smaller open ball.

The omitted low modes are present in the full Hamiltonian. Their vacuum sector is reducing because the coupling never creates or destroys one. The dressed fast eigenvalue remains exact. In the sector with one low wave the operator is a direct integral of the high-mode Hamiltonians at $P-k$ plus $|k|$. Their nearby eigenvalues pass through the original energy by the same sign change as in §5. The line survives inside this continuum. A nonzero interaction at other momenta is insufficient. An internal kernel of $B$ preserved by $T$ can likewise protect a fast state even with full soft support.

**Relation to previous work.** [De Roeck, Fröhlich and Pizzo](https://arxiv.org/abs/1001.0688) studied disappearance of an embedded mass shell at weak coupling under regularity hypotheses. [Duerinckx and Shirley](https://arxiv.org/abs/2204.00557) obtained spectral and metastability results in particular for massive radiation at small coupling. The argument here uses gapless recoil and excludes a velocity class on sets of positive momentum measure. It establishes neither absolute continuity nor absence of every embedded eigenvalue. The infrared distinction remains substantial. For an example of a changed representation see [Hasler and Siebert on infrared-renormalized fibres](https://arxiv.org/abs/2207.09559).

R195 compared branches with the energy floor. R196 studied cancellations in specified output channels. R197 used an analytic reduced description and a shared charged current to compare both directions from a low interval. Here the forward obstruction follows directly from an untruncated Hamiltonian at the tested momenta. It requires soft access and a genuine pole, and cannot extrapolate finite low-energy data to unmeasured momentum. Nothing in this calculation asserts that a durable human record must be such a pole.
