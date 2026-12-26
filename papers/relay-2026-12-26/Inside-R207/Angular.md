# What the third particle makes measurable in three spatial dimensions

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md)

A collision can carry a phase that no invariant measurement on the isolated pair can reveal. A tagged third particle supplies two internal comparisons. The pair can carry different shares of the same total energy. Its relative motion can also make different angles with the third particle. Both comparisons work at **total angular momentum zero**.

## 1 · The experiment and its boundary

Assume positive-energy massive spinless particles, Poincaré symmetry in $3+1$ dimensions and a single elastic two-body channel in an open interval of pair masses. Use units $c=\hbar=1$ and signature $(+,-,-,-)$. The pair has equal constituent masses $m>0$. A third scalar of the same mass has a distinct conserved tag. The tag fixes which particle serves as spectator and is the same under both hypotheses. It never encodes the answer.

Compare two candidate unitary scatterings $S^{(0)}$ and $S^{(1)}$ in a common asymptotic calibration. In the tagged experiment take the dynamics to be the pair scattering tensored with the identity on the third particle. This holds in a decoupled spectator channel. It needs a separate dynamical justification if that particle also interacts. Pair Bose symmetry is imposed when appropriate. Full permutation symmetry of all three particles is a different problem.

An allowed final effect commutes with the simultaneous proper orthochronous Poincaré action. A memory in the trivial representation is harmless. There is no additional system carrying orientation, momentum or a coherent bypass. In the constructive parts, allow arbitrary common control of the *internal* alternatives within a given total four-momentum and total spin representation. Here common means the same device in both candidate worlds. This assumption permits a mathematical description of an analyser. It does not derive the analyser from a local Hamiltonian.

## 2 · Why the isolated pair fails this test

At fixed timelike total momentum of the pair, its rest frame fixes the magnitude of either particle's momentum. The remaining variable is a direction on the sphere. Rotations act on its square-integrable functions with a single copy of each angular momentum $\ell$ via the spherical harmonics. For identical spinless bosons exchange reverses the direction, leaving only even $\ell$. The general massive two-particle coupling is given in [Harshman and Licata, §III and Eqs. 17–20](https://arxiv.org/pdf/hep-ph/0407299#page=8).

Translations prevent an invariant effect from mixing different total four-momenta. At a fixed total the rotations that preserve it act as ordinary spatial rotations in the rest frame. Hence an invariant effect is scalar on each irreducible angular sector by Schur's lemma. The elastic scattering on that sector is also scalar, with eigenvalue

```math
 S^{(b)}_\ell(w)=\exp(2i\delta^{(b)}_\ell(w)),\qquad b=0,1 ,
```

where $w$ is the pair mass. It follows that $S^{(b)\dagger} F S^{(b)}=F$ for every such effect $F$. With a trivial memory the effect can be a matrix on memory in each sector. The same cancellation holds. Even an arbitrary incident state cannot overcome this restriction on the final effects.

This is a statement about a single pass on the isolated pair. A detector that keeps the incoming direction as a reference can measure a scattering angle. That reference transforms under rotations. Spin, additional channels, a bypass, a reference carrying momentum or a detector that supplies axes can all change the conclusion. If one requires only conservation of four-momentum, the angular obstruction need not hold.

## 3 · The invariant angle and the measure

Write $P=p_1+p_2+p_3$, $P^2=W^2$, $s_{ij}=(p_i+p_j)^2$ and $s=s_{12}=w^2$. Work inside $`2m<w<W-m`$ in the elastic interval. Let $q$ be the magnitude of the spectator momentum in the total rest frame, $k$ the magnitude of particle one's momentum in the pair rest frame, and $q_\star$ the magnitude of the spectator momentum in the pair rest frame. Then

$$
 q=\frac{\sqrt{(W^2-(w+m)^2)(W^2-(w-m)^2)}}{2W},
 \qquad k=\frac{\sqrt{w^2-4m^2}}2,\qquad q_\star =\frac{Wq}{w}.
$$

In the pair rest frame let $\mathbf n$ point along particle one and $\mathbf d$ along the spectator. Subtraction of the two crossed pair masses gives

$$
 x=\mathbf n\cdot\mathbf d=\frac{s_{23}-s_{13}}{4kq_\star},
 \qquad s_{23}=\frac{W^2+3m^2-s}{2}+2kq_\star x .
$$

The cosine $x$ can therefore be read using Lorentz scalars. Our axis points **toward** the spectator, reversing the helicity axis of [Jackura and Briceño, Fig. 4 and Eqs. 11–12](https://arxiv.org/pdf/2312.00625#page=11). The reversal contributes $(-1)^\ell$ to a Legendre wave. It drops out for even waves. No direction is imported from the laboratory. The endpoints $kq_\star =0$ are excluded, since the relative axis or the pair direction disappears there.

Use the ordered momentum measure

```math
 d\Phi_n(P)=(2\pi)^4\delta^4\!\left(P-\sum_i p_i\right)
 \prod_i\frac{d^3\mathbf p_i}{(2\pi)^3\,2E_i}.
```

For two particles of total mass $M$ and common rest-frame momentum magnitude $p$, integrating the energy delta function uses the radial derivative $pM/(E_1 E_2)$. This gives $`d\Phi_2=p\,d\Omega/(16\pi^2 M)`$. The conventional incident flux for two plane waves in the interacting pair is $4\sqrt{(p_1\cdot p_2)^2-m^4}=4wk$. Flux converts squared transition amplitudes to cross sections. Here we apply the unitary scattering operator to normalized states, including the unscattered component, so no extra flux weight enters a probability.

Insert the pair four-momentum and its mass constraint to obtain the disintegration

```math
 d\Phi_3(P)=\frac{ds}{2\pi}\,d\Phi_2(P;p_1+p_2,p_3)\,d\Phi_2(p_1+p_2;p_1,p_2).
```

At fixed $s$ the two solid angles can be integrated with uniform measures. For a function invariant under joint rotations the average over directions reduces to $dx/2$. The reduced measure is

```math
 d\mu_W(s,x)=\rho_W(s)\,ds\,\frac{dx}{2},
 \qquad \rho_W(s)=\frac{qk}{32\pi^3 Ww},
 \qquad d\mu_W=\frac{ds\,ds_{23}}{128\pi^3 W^2}.
```

Indeed $`ds_{23}=2kq_\star \,dx`$ along a fixed $s$ slice. For a comparison of invariant mass variables see [Yu, Li and Wu, Eq. 3 and Table 1](https://hepnp.ihep.ac.cn/article/doi/10.1088/1674-1137/ac6666), with our extra overall $(2\pi)^4$ in the definition. For identical particles 1 and 2 use symmetric wave functions on the ordered space. Equivalently fold the normalized even angular probability onto $|x|\in[0,1]$. No second identical-particle factor is then needed for the state norm.

## 4 · The zero-spin alternatives

In the total rest frame there are two directions at fixed internal mass. A rotation acts simultaneously on both, using a rotation-free boost along the pair momentum to define the pair rest frame. Their dot product labels joint rotation orbits. The normalized angular functions

```math
 \phi_\ell(x)=\sqrt{2\ell+1}\,P_\ell(x),
 \qquad \int_{-1}^1\phi_\ell(x)\phi_j(x)\,\frac{dx}{2}=\delta_{\ell j}
```

form an orthonormal basis of this scalar angular space, with $P_\ell$ the Legendre polynomials. For identical bosons keep the even functions. The addition theorem expresses $P_\ell(\mathbf n\cdot\mathbf d)$ as $4\pi/(2\ell+1)$ times the sum of $Y_{\ell a}(\mathbf n)\overline{Y_{\ell a}(\mathbf d)}$ over $a=-\ell,\ldots,\ell$. This couples equal orbital angular momenta to total $J=0$. The pair can thus change $\ell$ between the prepared alternatives while the whole system retains the same angular momentum and, for fixed intrinsic parities, the same parity.

The scalar space at given $W$ consists of sums $\sum_\ell h_\ell(s)\phi_\ell(x)$ with norm squared $\sum_\ell\int\rho_W(s)|h_\ell(s)|^2ds$. For the assumed spectator dynamics the term of index $\ell$ acquires $`S^{(b)}_\ell(w)`$, since the spectator momentum is unchanged and the pair operation is scalar on every magnetic component of that wave. The coherent internal alternatives are different copies of the **same total representation**. A unitary or projection mixing them can commute with translations and rotations. Apply the same internal operation in every boosted frame using only $W,s,x$ to obtain a Poincaré invariant operation. This restriction excludes arbitrary dependence on the total velocity.

A normalizable state does not have exactly one total four-momentum. Choose a square-integrable envelope $g(P)$ with $\int |g(P)|^2d^4P/(2\pi)^4=1$, compactly supported in the future timelike region. At each $P$ use a normalized internal state in the measure above. The product has unit norm by integrating $d\Phi_3(P)$ against $d^4P/(2\pi)^4$. The packet does not have to be invariant under boosts. All probabilities below are averages of internal probabilities over these totals. No interference between different totals is used.

## 5 · What ideal internal comparisons can recover

At fixed $W$ write

```math
 R_\ell(w)=\overline{S^{(0)}_\ell(w)}\,S^{(1)}_\ell(w).
```

Let $C_W$ be the closed convex hull of the essential ranges of all allowed $R_\ell$ on the accessible pair masses. If all internal preparations and binary effects are available in the scalar space, the supremum of the equal-prior decision score is

$$
 \boxed{2P_{\rm correct}-1=\sqrt{1-\mathrm{dist}(0,C_W)^2}}
$$

where the optimum denotes a supremum. This conditional formula is for the total mass fiber. A packet across totals averages the attainable scores. It cannot use cancellation of phases between different $W$.

For a pure input the output overlap is the integral of $R_\ell(w)$ with weights $\rho_W(s)|h_\ell(s)|^2$. These weights form a probability measure. Conversely, for any finite set of distinct target values in the essential ranges, choose disjoint positive-measure neighborhoods in the angular and radial variables on which the values are approximated. The angular variable here is the discrete index $\ell$. Place the required squared norms on the selected alternatives. This realizes any convex combination to arbitrary accuracy. The two output projectors differ by a rank-at-most-two Hermitian matrix with nonzero eigenvalues $\pm\sqrt{1-|z|^2}$ when the overlap $z$ has modulus below one. Its positive eigenspace is an allowed internal test. Mixing inputs cannot improve the score, and a trivial memory only changes the probability weights. This proves the formula.

In particular, indistinguishability in this class occurs precisely when $R_\ell(w)$ is one constant phase almost everywhere across the allowed indices and masses within a fiber. If the available $W$ range gives nested overlapping intervals of $w$ and the pair law depends only on $w,\ell$, the constants agree on those overlaps. A calibrated coherent comparison of two alternatives recovers their complex relative phase by projecting the output onto the normalized sum and the normalized sum with relative coefficient $i$ in separate trials. An absolute phase common to every alternative cancels.

**Finite version.** Choose two central alternatives $(w_i,\ell_i)$, $i=1,2$, lying strictly inside the allowed region throughout the total packet. Let $e_i=h_{i,W}(s)\phi_{\ell_i}(x)$ be unit vectors in each fiber with disjoint radial bands or distinct angular indices. Use $(e_1+e_2)/\sqrt2$ as input. Put $`d_{bi}=S^{(b)}_{\ell_i}(w_i)`$ and let $\eta_b$ bound the largest chord difference $`|S^{(b)}_{\ell_i}(w)-d_{bi}|`$ on either band. Define

$$
 D_{\rm center}=\frac{|R_{\ell_1}(w_1)-R_{\ell_2}(w_2)|}{2}.
$$

The ideal vectors $(d_{b1}e_1+d_{b2}e_2)/\sqrt2$ have discrimination score $D_{\rm center}$. Orthogonality is maintained under radial multiplication, so the actual output differs in norm by at most $\eta_b$. For unit vectors $v,u$ any binary probability changes by at most $`\sqrt{1-|\langle v,u\rangle|^2}\le\|v-u\|`$. Using the ideal positive-eigenspace test, the actual score therefore differs from $D_{\rm center}$ by at most $\eta_0+\eta_1$. Uniformly small bands suffice at continuity points. A further norm error per candidate from imperfect preparation or spectator separation can be added in exactly the same way. If the elastic channel leaks, this estimate must include the missing output component. Renormalizing only successful collisions can distort the decision problem.

## 6 · Two finite examples with different readout requirements

These examples specify synthetic unitary eigenvalues on the tested bands. They make no claim that a local field theory realizes the exact functions chosen.

**A radial comparison.** Set $m=1$, $`4.5<W<5.5`$, $w_0=2.3$, $w_1=3.1$ and $h=0.1$. In $\ell=0$ define $e_j$ by

```math
 h_{j,W}(s)=\frac{a(w-w_j)}{\sqrt{2w\rho_W(s)}},\qquad
 a(t)=\sqrt{\frac{15}{16h}}\left(1-\frac{t^2}{h^2}\right)\mathbf{1}_{|t|<h}.
```

The change $`ds=2w\,dw`$ gives equal normalized offset distributions in the two disjoint bands. Compare identity with the phase $\exp(i\pi(w-w_0)/(w_1-w_0))$ in this wave. Corresponding offsets acquire opposite signs, so the output overlap for the balanced input is exactly zero in every fiber, even at this nonzero width. Projection onto the original internal state separates the laws. Every outgoing momentum probability for this particular input is identical in the two cases. Measuring which band arrived loses the signal.

**An angular comparison.** Use one normalized radial envelope in both $\ell=0$ and $\ell=2$. Compare identity with a sign change on $\ell=2$. The output angular functions for the balanced input are $`(1\pm\sqrt5\,P_2(x))/\sqrt2`$. They are orthogonal. Even a single symmetric bin of outgoing momenta, $|x|>1/\sqrt3$, has probability difference

```math
 2\sqrt5\int_{1/\sqrt3}^1 P_2(x)\,dx=\frac{2\sqrt5}{3\sqrt3}.
```

Guessing identity in that bin and the sign change outside gives $P_{\rm correct}=1/2+\sqrt5/(3\sqrt3)\approx0.930331483$ with equal priors. The bin can be computed from the two crossed invariant masses by §3. No operation that recombines the outgoing alternatives is needed for this score. The definite incoming phase relation is still a resource. An incoherent mixture of the two angular waves produces no difference at all.

## 7 · A controller with a time-independent mass operator

Can one prepare the angular state in §6 from an isotropic source? There is a concrete construction in relativistic channel quantum mechanics. It replaces a prescribed rotation by the scattering of a specified positive mass operator. It still requires an engineered coupling and a source channel.

Take a scalar source channel $A$ with a single state at each total mass and momentum in a band $`a<W<b`$, $`3m<a<b`$. An example is a two-particle channel restricted to its $J=0$ wave with a threshold below $a$. Choose its conserved internal charges and parity to match the tagged triple. Let $B_W$ be a prescribed normalized scalar triple wave at the same total mass, for example the common radial envelope times $(\phi_0+\phi_2)/\sqrt2$. Assume that particle number may change in the source interaction. Choose exactly the same source for both candidate pair laws.

Write the free mass operator as $M_0=W$ in the direct integral over this band. Absorb the positive mass and momentum densities into the wave functions so the measure is $`d^3\mathbf P\,dW`$. The two internal lines $A,B_W$ carry identical scalar Poincaré representations, since each has the same total mass and spin. All other channels will be untouched. Define the active line

$$
 v_W=(A-B_W)/\sqrt2 .
$$

At each fixed total spatial momentum use $W=c+d\cos\theta$, with $c=(a+b)/2$, $d=(b-a)/2$ and $0<\theta<\pi$. Multiply the line coefficient by $\sqrt{d\sin\theta}$ in passing to $L^2((0,\pi),d\theta)$. Here $\theta$ is a coordinate for total mass, independent of the angle in §3. Let

$$
 C_n=\sqrt{2/\pi}\cos((n+1/2)\theta),\qquad
 T_n=\sqrt{2/\pi}\sin((n+1/2)\theta),\qquad n=0,1,\ldots
$$

These are two orthonormal bases, by even or odd extension to $(-\pi,\pi)$ and the completeness of the shifted Fourier basis. Define the unitary $D C_n=T_n$ on the active line and $D=I$ on its orthogonal complement. The mass interaction is especially simple in these coordinates,

```math
 M=M_0+d\,|T_0\rangle\langle T_0|=D M_0 D^\dagger .
```

The rank-one term acts only on the active line at each $\mathbf P$. To check the identity, multiplication by $\cos\theta$ maps either basis element of index $n\ge1$ to the half-sum of its neighbors. At index zero the cosine recurrence has diagonal $+1/2$, while the sine recurrence has $-1/2$. Their difference gives the displayed operator. It is positive and preserves total spatial momentum and rotations. More fully, $D$ commutes with rotations and spatial translations, so conjugating the entire free Poincaré representation by $D$ gives a unitary representation with unchanged rotations and spatial translations and Hamiltonian

$$
 H=\sqrt{M^2+\mathbf P^2}=D H_0 D^\dagger,\qquad H_0=\sqrt{M_0^2+\mathbf P^2}.
$$

**Scattering calculation.** The relevant point is that $D$ acts differently at early and late times in the fixed free calibration. On the active line,

```math
 \lim_{t\to\pm\infty}\left\|(D^\dagger\mp iI)e^{-itH_0} f\right\|=0 .
```

For fixed $\mathbf P$ take $f$ smooth with compact support inside the $\theta$ interval. The free energy $E(\theta)=\sqrt{(c+d\cos\theta)^2+\mathbf P^2}$ has strictly negative derivative there. For $t>0$ the $C_n$ coefficient of $(D^\dagger-iI)e^{-itH_0}f$ is the integral of $(T_n-iC_n)e^{-itE}f$. The factor $T_n-iC_n$ is $-i\sqrt{2/\pi}\exp(i(n+1/2)\theta)$. The full phase derivative is bounded below by $n+1/2+\epsilon t$ with some $\epsilon>0$ on the support. One integration by parts bounds the coefficient by a fixed multiple of $(1+n+t)^{-1}$, since the second derivative is $O(t)$. Squaring and summing proves convergence. For $t<0$ use $T_n+iC_n$ and the opposite frequency. Density and the uniform operator bound two extend the result to all line vectors. Dominated convergence handles the momentum integral.

Consequently the wave operators $\Omega_\pm=\lim_{t\to\pm\infty}e^{itH}e^{-itH_0}$ in the strong sense are $\pm iD$ on the active line and identity elsewhere. They are complete. Their product $\Omega_+^\dagger\Omega_-$ equals $-I$ there and $+I$ elsewhere. Restoring the two internal alternatives gives

$$
 S_{\rm source}(W)= I-2|v_W\rangle\langle v_W|,\qquad
 S_{\rm source}(W) A=B_W,\qquad S_{\rm source}(W) B_W=A.
$$

This exact exchange holds throughout the open mass band. Every normalizable incident $A$ packet supported inside it converts with unit probability in the scattering limit. There is no time-dependent pulse, angular reference, knowledge of the actual candidate, or conditioning on successful conversion in this model. The inverse conversion could read out projection onto the chosen triple as a source-channel count. In the angular example, the scalar bin alone already gives the stated success rate.

Rank-one scattering models have a substantial history, including [Richard and Tiedra de Aldecoa on the Friedrichs model](https://web.ma.utexas.edu/mp_arc/mp_arc/c/09/09-34.pdf). The explicit calculation above avoids assuming smooth form factors at the band edges. The choice of $B_W$ is encoded in the interaction. The comparison uses the same free channel identification at both time infinities. The unitary equivalence of $H$ and $H_0$ by itself would not establish any transition in that calibration.

**Finite duration.** For a normalized active-line packet $f$ denote the two residual norms in the limit above at $t=\pm L$ by $\epsilon_\pm$. Before taking the scattering limit the active evolution in the free calibration is $U_L=e^{iH_0L}e^{-2iHL}e^{iH_0L}$. Write $V_\pm=e^{\pm iHL}e^{\mp iH_0L}$. Then $U_L=V_+^\dagger V_-$, and

```math
 \|U_L f+f\|=\|V_-f+V_+f\|\le\epsilon_-+\epsilon_+ .
```

The component that stays in $A$ from an incident $A$ packet with profile $f$ is $(f+U_L f)/2$. The conversion failure is bounded by $(\epsilon_-+\epsilon_+)^2/4$. In a finite quadrature with $c=5,d=0.5$, at zero total spatial momentum, the synthetic conversion probability was about $0.99548$ at $L=20$ and above $0.99999$ at $L=100$. These are numerical examples. Truncated Fourier tails do not certify a continuum error bound.

A narrow conversion band has a time cost. For total momenta bounded by $p_{\max}$ on the band, both $`\|H-M\|`$ and $`\|H_0-M_0\|`$ restricted there are at most $p_{\max}^2/(2a)$. Subtract $dI/2$ from the interaction-picture generator by a common phase. Its norm on the band is then at most $G=d/2+p_{\max}^2/a$. With $p$ the probability in the triple channel, the commutator with its projector involves only the off-diagonal blocks. Thus $|\dot p|\le 2G\sqrt{p(1-p)}$ by Cauchy–Schwarz. Integration from the source gives

```math
 2\arcsin\sqrt{p}\le (d+2p_{\max}^2/a)\,\Delta t .
```

In the rest fiber, complete conversion takes at least $\pi/d$ in elapsed time. The norm $d$ of the mass perturbation itself does not price the complexity of selecting $B_W$. That omission matters if very high angular waves are prescribed.

**A spatial diagnostic.** In a fixed total rest frame let $\mathbf k=k\mathbf n$ be the relative momentum in the pair rest frame with spectator direction fixed in the angular parametrization. Absorb the radial density into the amplitude so that the norm uses $d^3\mathbf k$ and normalized spectator angles. This rescales all magnetic components at given $k$ equally. For a normalized target in one wave $\ell$, supported on $k\le k_{\max}$, the coordinate $\mathbf r$ Fourier conjugate to $\mathbf k$ satisfies

$$
 \langle|\mathbf r|^2\rangle
 =\int |\nabla_{\mathbf k}\psi|^2
 \ \ge\ \int\frac{\ell(\ell+1)}{k^2}|\psi|^2
 \ \ge\ \frac{\ell(\ell+1)}{k_{\max}^2}.
$$

Both integrals include the spectator angles. Extend the amplitude by zero outside its allowed domain. If its gradient is not square integrable the second moment is infinite. Otherwise Parseval's identity and integration by parts on the sphere give the inequalities, since the angular Laplacian has eigenvalue $-\ell(\ell+1)$. Thus bounded momentum and arbitrarily high orbital waves demand growing extent in this chosen conjugate coordinate. This diagnostic does not identify a covariant position observable or a lower bound on the size of a local detector.

**Scope.** The source and the unknown pair collision are separate scattering stages. The construction does not establish that their composition is generated by one local field theory. Spatial locality, cluster separability and routing remain open. It demonstrates that energy conservation and Poincaré covariance alone permit an explicit source dynamics for the required coherent input. These symmetries permit many other couplings too.

## 8 · What has been assumed

The change from two to three here depends both on the allowed measurement algebra and on the dynamics. The isolated pair lacks copies of the same spin and mass representation in its single channel. The tagged triple supplies such copies. The Poincaré group, the particle masses, the scalar representations, the elastic window and the spectator dynamics are explicit inputs. This argument does not deduce them from finite observation. It shows, conditionally, how a third body can replace an externally supplied axis and allow the interaction to change an observable count.

The accompanying files `angular.py` and `angular.txt` check the boosted four-vectors, masses, flux, phase-space normalization, angular basis, finite examples, error bound and mass-operator calculation. The checks use synthetic states. Constructing the incoming state and a persistent detector from the same interacting dynamics remains a separate physical problem.
