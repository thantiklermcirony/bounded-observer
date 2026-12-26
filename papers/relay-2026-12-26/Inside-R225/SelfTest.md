# Can the matter supply its own collision table?

**Daniel John Murray · The Bounded Observer · R225 · Analytical draft for independent review**

[Guide](README.md) · [Reproducible checks](selftest.py)

Two small bodies move almost together. Let them meet gently, without enough energy to break either one. Which outgoing directions actually occur? R223 *Exchange* and R224 *Matter* needed enough elastic records to constrain how an observer may relabel energy and momentum. Kinematic permission alone supplies no records.

Here are two ways of obtaining them from specified dynamics.

* **Quantum bound objects.** In the single open channel of section 1, a bounded repulsive encounter that acts on the incoming ground configurations gives nonzero scattering between **every two angular patches** sufficiently close to the two-body threshold. The proof includes virtual excitation of the objects, arbitrary fixed interaction strength and an example with four constituents and finite-range pair forces. A single mixed interaction can determine the two participating dispersion laws up to a common energy unit, a common linear tilt and separate origins of energy. It can also force the required form of a continuous comparison without observing any collisions of either species with itself.
* **Classical waves.** A local polynomial force and controlled phases give a measurement of every regular four-wave resonance. A further term gives five-wave conversion. The argument takes a weak-signal limit with a specified observation time. It uses no conjecture about the existence of a full nonlinear scattering operator.

The first result concerns actual packet transitions. The second concerns resonant coefficients of a coherent classical field. Neither establishes the observer comparison principle or the all-motion ground-state condition in R224. Both give explicit costs and ways to fail. Section 4 gives a direct distinction between the two R223 candidates. In specified units the limiting double ratio of four angular counts is one for every centred massive band and exceeds 2600 for the calibrated product example. These are conditional predictions, with no measured rates supplied.

## 1 · Two distinguishable bodies

Use $d\ge2$ dimensions, $\hbar=1$, and unitary spatial Fourier transforms. At conserved total momentum $P$, put

$$
 D_P(k)=E_A(k)+E_B(P-k).
$$

Each band is real, bounded below, $C^5$ and has positive definite Hessian. Work near momenta $`p_*,q_*`$ with $`\nabla E_A(p_*)=\nabla E_B(q_*)`$. Positive Hessians and the implicit function theorem give a unique minimizing split

$$
 p=p(P),\qquad q=P-p,\qquad
 e_0=D_P(p),\qquad H=D_P''(p)=H_A(p)+H_B(q)>0 ,
$$

for $P$ near $`p_*+q_*`$. Outside a small ball around $p$, the excess $D_P-e_0$ is bounded away from zero. It grows at least linearly at infinity by convexity and the positive radial slope on a sphere. These estimates are uniform after restricting $P$ to a small compact neighbourhood. For identical bands $p=P/2$ and this construction is available everywhere.

Let $x$ be conjugate to $k$. The fibre Hilbert space is $L^2(\mathbb R^d_x;\mathcal K)$ with internal degrees of freedom $\mathcal K$. Use the exact generators

$$
 H_0=D_P(-i\nabla_x)+K,\qquad H_{\rm full}=H_0+V .
$$

The internal operator $K\ge0$ is self-adjoint, has one normalized ground vector $\chi$ at zero and a gap $\Delta>0$ on its orthogonal complement. Above the gap an arbitrary spectrum is allowed. The interaction $V$ is bounded, self-adjoint and nonnegative, acting by a matrix or operator at $x$. Require

```math
 0<\int\|V(x)^{1/2}\chi\|^2\,dx,\qquad
 \int(1+|x|^4)\|V(x)^{1/2}\chi\|^2\,dx<\infty . \tag{1}
```

This measures the force on configurations occupied in the incoming channel. No compact support in centre separation is needed. In particular the force can couple the ground configurations to arbitrarily many excited states. For simplicity use the same $K,V$ on the nearby fibres. The two centres are distinguishable, including when the bands agree. The laboratory can prepare incoming packets and selectively read outgoing packets in this channel. Section 6 constructs the assumptions from constituent dynamics.

Use the following vectors in the full fibre space, writing $B=V^{1/2}$,

```math
 b_k=(2\pi)^{-d/2}B(x)e^{ik\cdot x}\chi,\qquad
 b=b_p,\qquad
 R(z)=B(H_0-z)^{-1}B,\quad \mathrm{Im}\,z>0.
```

The map $k\mapsto b_k$ has two continuous norm derivatives by (1), and $b\ne0$. Write $\epsilon>0$ for energy above $e_0$ and $d\sigma_\epsilon=dS/|\nabla D_P|$ on $D_P=e_0+\epsilon$. The auxiliary area and gradient norms are only a way to write the disintegration of Lebesgue momentum volume at fixed energy.

**Result.** Below a sufficiently small positive excess energy the nonidentity part of the elastic scattering operator at this energy is the integral operator on $L^2(d\sigma_\epsilon)$ with kernel $`-2\pi i\,T_\epsilon`$, where

$$
 T_\epsilon(k',k)
 =\langle b_{k'},(I+R(e_0+\epsilon+i0))^{-1} b_k\rangle . \tag{2}
$$

The real part of $T_\epsilon$ is strictly positive for all incoming and outgoing directions on the shell. The energy window can be chosen uniformly for nearby $P$. In particular disjoint nonempty angular patches communicate. The amplitude is not required to be large. In two dimensions it tends to zero.

## 2 · Resolvent proof at the bottom of the continuum

We give details of the threshold calculation. For established methods with Schrödinger operators see [Jensen and Nenciu, *A unified approach to resolvent expansions at thresholds*](https://www.maphysto.dk/oldpages/publications/publ-236.html). The estimates here need only a single smooth open channel, positivity and a gap to the rest.

Choose a small fixed energy cutoff $`0<a<\Delta`$ in the strictly convex neighbourhood. Spectral resolution of the free operator gives

```math
 R(e_0+z)=R_{\rm far}(z)+\int_0^a \frac{J(t)}{t-z}\,dt,
 \qquad J(t)=\int |b_k\rangle\langle b_k|\,d\sigma_t(k).
```

The far part includes every excited state and all remaining ground-channel momenta. It is norm analytic near zero and $R_{\rm far}(0)\ge0$ by the spectral gap on that part. There is no approximation that suppresses repeated excursions into those states.

Write $k=p+r\omega$ with $|\omega|=1$. On the small shell,

```math
 r=\frac{\sqrt{2t}}{\sqrt{\omega^T H\omega}}+O(t),
 \qquad
 d\sigma_t=
 \frac{(2t)^{d/2-1}}{(\omega^T H\omega)^{d/2}}\,(1+O(\sqrt t))\,d\omega . \tag{3}
```

Here $d\omega$ is ordinary area on the unit sphere. The second formula is $r^{d-1}/\partial_rD_P$ times $d\omega$. For regularity factor the excess as $r^2$ times a smooth positive function using the integrated Hessian. The implicit equation for $r/\sqrt t$ gives a continuously differentiable function of $\sqrt t$ right through zero. Consequently $J(t)$ is Hölder of exponent $1/2$ in operator norm at and near zero, and

```math
 J(0)=0\quad(d\ge3),\qquad
 J(0)=c\,|b\rangle\langle b|,\qquad
 c=\frac{2\pi}{\sqrt{\det H}}\quad(d=2).
```

The constant follows by computing the volume of the ellipsoid $x^THx\le1$ by radial integration and by a linear change of variables.

For $J_1(t)=J(t)-J(0)$ the boundary integral of $J_1(t)/(t-\epsilon-i0)$ tends in norm to $`\int_0^a J_1(t)\,dt/t`$. To see this, on $[0,2\epsilon]$ subtract $J_1(\epsilon)$ in the principal value. The remainder costs $O(\sqrt\epsilon)$ by the Hölder estimate. The constant has zero principal value and imaginary term $i\pi J_1(\epsilon)$. On $[2\epsilon,a]$ the difference of the denominators costs at most $2\epsilon/t^2$, again giving $O(\sqrt\epsilon)$ after weighting. The same subtraction around any positive energy inside the interval proves norm convergence from the upper half-plane, uniformly on compact subintervals. The constant part integrates exactly to $J(0)[\log((a-\epsilon)/\epsilon)+i\pi]$.

**For $d\ge3$**, $R$ therefore tends to a bounded positive operator $`R_*`$ and

```math
 T_\epsilon(k',k)\longrightarrow
 A_*=\langle b,(I+R_*)^{-1}b\rangle
 \ge \frac{\|b\|^2}{1+\|R_*\|}>0 . \tag{4}
```

Convergence is uniform over the shell. **For $d=2$**, put $L=\log(a/\epsilon)$. We have

```math
 I+R= c(L+i\pi)|b\rangle\langle b|+M+o(1),
 \quad M=I+R_{\rm far}(0)+\int_0^a J_1(t)\,\frac{dt}{t}.
```

On $b^\perp$ the compression of $M$ is at least identity, since the subtracted term compresses to zero. In the orthogonal decomposition into $\mathbb C b$ and $b^\perp$, the complementary block stays invertible with uniformly bounded inverse. The off-diagonal blocks remain bounded. Eliminating the complement leaves the scalar $`c\|b\|^2 L+O(1)`$ in the unit direction of $b$. Thus the whole inverse stays bounded and

$$
 A_\epsilon=\langle b,(I+R)^{-1}b\rangle
   =\frac{1+O(1/L)}{cL},\qquad
 T_\epsilon(k',k)=A_\epsilon+O(\sqrt\epsilon). \tag{5}
$$

The last difference follows from $b_k-b=O(\sqrt\epsilon)$ and holds in higher dimensions too, with $`A_\epsilon\to A_*`$. In two dimensions $\sqrt\epsilon L\to0$. This proves the strict sign in every direction in both cases. All constants can be taken uniformly for $P$ near the chosen split by the uniform Hessian bounds, gap, bounded $`\|V\|`$ and the fixed positive norm in (1). The window can become very small when the coupling is weak.

## 3 · Deriving (2) from packet transitions

For a ground-channel input with smooth compact momentum amplitude $f$ in a small energy annulus strictly above the minimum, write $f_t=e^{-itH_0}f$. Then

```math
 B f_t=\int e^{-itD_P(k)} b_k f(k)\,dk .
```

Two integrations by parts along the nonzero phase gradient give $O((1+|t|)^{-2})$ in norm. Hence $`\|V f_t\|`$ is integrable. Integrating the derivative of $e^{itH_{\rm full}}f_t$ gives both incoming and outgoing limits $\Omega_\pm f$ as $t\to\pm\infty$. Only this channel is needed. No assumption of asymptotic completeness is used.

Put $\Psi(t)=e^{-itH_{\rm full}}\Omega_- f$. Variation of constants gives

```math
 \Psi(t)=f_t-i\int_{-\infty}^t e^{-i(t-s)H_{\rm full}}V f_s\,ds .
```

Insert a convergence factor $e^{-\eta(t-s)}$ in the integral, $\eta>0$. The result tends to $\Psi(t)$ by absolute convergence. For the regularized expression, Fourier expansion of $B f_s$ and the elementary Laplace integral give, after multiplying by $B$,

```math
 \int e^{-itD_P(k)}
 [I-B(H_{\rm full}-D_P(k)-i\eta)^{-1}B] b_k f(k)\,dk .
```

The bracket equals $(I+R(D_P(k)+i\eta))^{-1}$ by the resolvent identity. The uniform boundary estimates on the annulus justify passing to the limit under this integral. For an outgoing packet $g$ of the same type, differentiate $\langle g_t,\Psi(t)\rangle$ and integrate from $-\infty$ to $+\infty$ to obtain

```math
 \langle g,(\Omega_+^\dagger\Omega_--I)f\rangle
 =-i\int_{\mathbb R}\langle B g_t,B\Psi(t)\rangle\,dt .
```

Disintegrate each momentum integral by $D_P$ and apply Plancherel in time. Both vector densities are bounded on compact energy intervals away from the threshold. Equal energies pair and the Fourier factor is $2\pi$, proving (2). For sharply localized incoming and outgoing packets with disjoint angular supports the identity term is absent. Nonnegative packet amplitudes then give nonzero transitions wherever their energy windows overlap. One can also localize total momentum in a small common window and integrate the fibre matrix elements. The uniform real-part sign prevents cancellation. Exactly fixed total momentum or a delta function in incident energy is unnecessary.

### Finite preparation and read times

The incoming limit can be replaced by a free preparation at time $-T$ and the outgoing projection by a free packet at $T$. Take normalized profiles $f_\epsilon(k)=\epsilon^{-d/4}f((k-p)/\sqrt\epsilon)$ and similarly for $g_\epsilon$. Use smooth nonnegative compact profiles in disjoint directions, bounded away from the origin, with overlapping open ranges of $\tfrac12 z^THz$ on which they are positive. In the scaled variable $z$ the phase $(D_P(p+\sqrt\epsilon z)-e_0)/\epsilon$ tends in $C^2$ on compact sets to $\tfrac12 z^THz$ and has bounded third derivatives. Its gradient is uniformly nonzero on the supports. The same two integrations by parts now give

```math
 \|B(f_\epsilon)_t\|\le C\epsilon^{d/4}(1+\epsilon |t|)^{-2}.
```

Integrate the two time tails with $`\|V f_t\|\le\|B\|\|B f_t\|`$. The finite-run transition amplitude differs from the scattering limit by at most $C'\epsilon^{d/4-1}/(1+\epsilon T)$. In (2) the limiting amplitude for these packets has size comparable to $\epsilon^{d/2-1}|A_\epsilon|$. Indeed the two momentum volumes supply $\epsilon^d$, the packet normalizations $\epsilon^{-d/2}$ and the equality of the two energies $\epsilon^{-1}$. The remaining integral converges after dividing by $A_\epsilon$ since the scaled energy gradients stay nonzero and the normalized kernel tends uniformly to one on the scaled annulus. Positivity and overlap give a nonzero limiting coefficient. Thus a sufficient time condition for small relative amplitude error is

$$
 T\epsilon^{1+d/4}|A_\epsilon|\longrightarrow\infty .
$$

In three dimensions this asks for $T\gg\epsilon^{-7/4}$ and in two dimensions $T\gg\epsilon^{-3/2}\log(a/\epsilon)$ in fixed units. These are sufficient scales, not optimal rates. Incoming and outgoing packets can be superposed over a compact range of total momenta with common overlapping profiles in each fibre. This calculation controls the encounter error. It does not model the work of the sources or the momentum readout.

### Moving internal configurations

The product formula $H_0=D_P+K$ is sufficient but stronger than the proof needs. One may use a free internal operator $h_P(k)$ at each momentum with a simple branch $D_P(k)$ and normalized ground vector $\chi_P(k)$ on the low-energy region. Require that everything outside that branch on $`D_P-e_0<a`$ has energy at least $e_0+a$, including all states at the other momenta. Require the vectors $b_k=(2\pi)^{-d/2}B(x)e^{ik\cdot x}\chi_P(k)$ to be twice continuously differentiable in norm with uniform bounds there and $`\|b_p\|`$ uniformly positive. In this local phase convention the low part of $R$ has exactly the same representation by $J$, and the far part still has the gap. The time integral uses just those same $b_k$. The result therefore allows internal states that depend on motion. Establishing these spectral and access conditions for a given composite is extra work.

## 4 · What a laboratory can recover from angles

Let $M_\epsilon=\int d\sigma_\epsilon$. Formula (3) gives

```math
 M_\epsilon=\frac{|\mathbb S^{d-1}|(2\epsilon)^{d/2-1}}
 {\sqrt{\det H}}\,(1+O(\sqrt\epsilon)),
 \qquad
 w_H(\omega)=\frac{\sqrt{\det H}}
 {|\mathbb S^{d-1}|\,(\omega^TH\omega)^{d/2}} . \tag{6}
```

The normalized angular measure tends to $`w_H\,d\omega`$. Use polar directions in **momentum transfer from the minimizing split**, not outgoing velocity angles. Let $I,O$ be disjoint fixed angular patches of positive area. For the unit incident shell amplitude constant on $I$ and zero outside it the probability into $O$ is

```math
 4\pi^2 |A_\epsilon|^2 M_\epsilon^2
 \left(\int_I w_H\,d\omega\right)\!
 \left(\int_O w_H\,d\omega\right)
 \left(1+O\!\left(\sqrt\epsilon+\frac{\sqrt\epsilon}{|A_\epsilon|}\right)\right). \tag{7}
```

Indeed integrate the almost constant kernel in (5) against the normalized incident amplitude, take the squared norm on $O$, and use (6). Indicator packets are limits of smooth packets on an annulus. These probabilities are fibre expressions or limits of normalized narrow energy packets. They are not a plane-wave cross section with an unspecified flux factor. In $d\ge3$ the scale is $\epsilon^{d-2}$, while in $d=2$ it is $4\pi^2/L^2$ times the two angular fractions to leading order. Strict positivity and easy detection are different issues.

Ratios of probabilities into disjoint outgoing apertures from the same incident patch cancel the unknown interaction strength. Any pair of small outgoing cones can be compared by choosing an incident cone disjoint from both. By shrinking the apertures one obtains the ratios of the density in (6), after correcting for area and detector efficiency. This requires angular resolution, direction-independent calibration of channel weights and enough counts. No reading of an absolute scattering phase is required. The method also works with a smooth nonnegative incident profile of known support since its common integral cancels in the ratios.

**Recovering two free laws from mixed collisions.** Suppose for a connected open set of $P$ the laboratory records the limiting momentum split $p(P)$ and those angular ratios, with calibrated momentum axes. The split is the point to which the two-body momentum shell contracts. Singular cases where the laboratory cannot locate that point are excluded. The ratios on $d$ coordinate axes and the $d(d-1)/2$ normalized pairwise sums determine $H$ up to an overall factor at each $P$, since $w_H^{-2/d}$ is proportional to its quadratic form. The coordinate sphere here only specifies angular bins. By differentiating the equal-velocity condition, with $J=Dp(P)$,

$$
 H_A(p)J=H_B(q)(I-J),\qquad
 \boxed{H_B(q)=HJ,\qquad H_A(p)=H(I-J).} \tag{8}
$$

Both $J$ and $I-J$ are invertible because all three Hessians are positive definite. In particular $HJ$ and $H(I-J)$ must be symmetric positive definite. A nonsymmetric result after calibration challenges this model or the reconstruction. In general $J$ itself need not be symmetric.

If another pair of bands gives the same data then its two Hessians are those in (8) multiplied by a common $c(P)>0$. On the open image of $p(P)$ the ratio is a smooth function of $p$, as can be seen by tracing relative to $H_A$. For a Hessian $c H_A$ the commutation of third derivatives implies

```math
 (\partial_i c)(H_A)_{jk}=(\partial_j c)(H_A)_{ik}.
```

Since $d\ge2$ and $H_A$ has full rank, $c$ is constant. Connectedness and (8) give the same constant for both. Integrating and using equal velocities at each split yields on the sampled images

$$
 \widetilde E_A(k)=c E_A(k)+v\cdot k+b_A,\qquad
 \widetilde E_B(k)=c E_B(k)+v\cdot k+b_B . \tag{9}
$$

Conversely within the stated class these freedoms leave the split and limiting angular ratios unchanged. Other measurements such as calibrated time of flight can remove some of them. This is uniqueness for the *specified data*. It assumes neither a round velocity space nor prior knowledge of a mass formula. A laboratory that measures the full shape of shrinking shells instead can obtain the same quadratic form directly from their radii in (3). The additional content of (7) is that the dynamics actually populates all of them with a predictable limiting distribution.

### A two-setting distinction between the R223 candidates

Use two distinguishable copies of one band. In three calibrated momentum coordinates take centre momenta $p=(h,0,0)$ and $-p$, total momenta $2p$ and $-2p$. Use the same small incident cone near the first axis in relative momenta. Count the outgoing events in two equal circular cones $O_+,O_-$ about

$$
 n_+=(0,1,1)/\sqrt2,\qquad n_-=(0,1,-1)/\sqrt2.
$$

These are two different diagonals, not opposite rays. At each setting take the count ratio $R(p)$ of $O_+$ to $O_-$ in the limit of many trials and small positive excess. Compare $R(p)/R(-p)$. Fixed scalar efficiencies for the two bins cancel if they are unchanged under reversal. The profile within each bin must be calibrated, or uniform up to that scalar.

* For **every** $E(p)=\alpha\cdot p+\sqrt{m^2+p^TGp}$, even with unknown $G$, the Hessian is even. The double ratio is **one** for any fixed common apertures. An uncalibrated shift of momentum origin would invalidate this prediction.
* For the mass-one R223 product use the four rows $u_i$ of signs with positive product and $\prod_i(E+u_i\cdot p)=1$ on the positive sheet. On this axis $E=e=\sqrt{1+h^2}$. The axial energy curve itself is identical to the unit massive example. Nevertheless the three Hessian eigenvalues in the first axis and $n_+,n_-$ directions are

$$
 e^{-3},\qquad (e-h)^2/e,\qquad (e+h)^2/e .
$$

Indeed the two pairs of denominators $E+u_i\cdot p$ are $e+h,e-h$. Twice differentiating the sum of their logs over all four rows gives $E_{yy}=E_{zz}=(1+2h^2)/e$, $E_{yz}=-2h$, and zero axial mixed entries. In (6) the relative Hessian is twice the displayed one, a factor which cancels. In the narrow-bin limit $R(p)=[(e+h)/(e-h)]^3$. At $h=3/4$ this gives $64$ in one setting and $1/64$ in the other. The double ratio is **4096**.

There is a finite-aperture distinction. For $h=3/4$ the eigenvalues are $0.512,0.2,3.2$. Within half-angle $\arcsin(0.1)$ of $n_+$ the quadratic reading is at most $0.23$ and near $n_-$ it is at least $3.17$. The inequalities reverse between the bins at $-p$. Equal areas therefore give a limiting double ratio at least $(3.17/0.23)^3>2600$ by (6). A small unknown excess does not give this bound exactly. The approach in (7) is for each fixed material and no universal excess or count time has been derived.

Numerical integration of the limiting density over these caps gives about $3593.88$ for the double ratio. These settings specify one representative of the alternative in its stated axes and units. They do not predict a particular existing material will have this response. More generally if the full limiting angular profile is even in centre momentum on a ball about zero, then $E''(-p)=c(p)E''(p)$. Both sides are Hessians, so the argument leading to (9) gives $c=1$. The odd part of $E$ would be linear there. The product has a nonzero cubic at zero, $D^3E(0)[k,k,k]=-12k_1k_2k_3$ by expansion of the logs. No invertible linear reorientation of the momentum axes or linear energy tilt can erase it. A test only on a few poorly chosen directions can miss the discrepancy.

## 5 · Why one mixed link can replace two self-collision assumptions

For two separate copies of one band, the minimum is at $P/2$. Given a momentum $p_0$, all four participants in an elastic equality sufficiently near $p_0$ therefore lie in the window proved above, except for the zero excess at which the equality is trivial. Disjoint incoming and outgoing angle patches can approach every nontrivial pair. This supplies the local density used in R223 and R224 at **each** $p_0$, even if large-angle collisions at high relative energies are prohibited.

More generally consider a continuous scalar component $u_A,u_B$ of a species-preserving comparison of the additive records. Suppose observed mixed elastic equalities preserve the corresponding totals of $u_A,u_B$. By sections 1–3 this applies in a product neighbourhood of each velocity-matched pair to every equality there. The conclusion is

$$
 u_A(k)=\lambda E_A(k)+b\cdot k+a_A,\qquad
 u_B(k)=\lambda E_B(k)+b\cdot k+a_B , \tag{10}
$$

with the **same** slope and momentum coefficients. This follows even when there are no interactions within either pure species.

To verify it, use velocities $v_i=\nabla E_i$. Off $v_A(k)=v_B(l)$ the map to $(k+l,E_A(k)+E_B(l))$ is a submersion. The continuous sum $u_A(k)+u_B(l)$ is a function of these totals locally by the established coverage. Approximate that function smoothly in the totals chart and differentiate tangentially in the weak sense. As in R223 *Exchange* this gives

$$
 [v_A(k)-v_B(l)]\wedge[\nabla u_A(k)-\nabla u_B(l)]=0 .
$$

Here the wedge collects antisymmetric component pairs. For a small ball in $k$ average in $l$ over smooth bumps with integral one whose velocity supports avoid that ball's velocities. Differences of these averages give the wedges of $\nabla u_A$ with fixed vectors as affine functions of $v_A$. The vectors can span because $v_B$ maps open sets onto open sets. In dimension at least two the combined wedge maps are injective. Thus $\nabla u_A=M_A v_A+b_A'$ is continuous locally. Reverse the argument for $u_B$. Both velocity neighbourhoods contain a common ball at the matched pair. Let $v_A$ approach $v_B$ along arbitrary lines there. The two gradients as functions of velocity must agree at equal velocities, since their difference must be parallel to every line of approach. Hence the affine maps coincide. Their common linear part sends each small difference to a parallel vector and is therefore scalar. Integration proves (10).

If each momentum of each species has some such matched partner, the local formulas glue throughout each connected momentum chart by uniqueness on overlaps. The common linear coefficients propagate on connected graphs of these interactions. Otherwise the result is local. Equalities of **unobserved** self-collision totals now follow algebraically from (10) where the same coefficients hold. This does not assert the missing physical rates are positive. Existence of a comparison, preservation of totals by it, and richness of its possible motions are separate assumptions.

For the separate R224 *Current* argument take each scalar component of $E_i\nabla E_i$ as $u_i$, **if** the total current is conserved in these collisions and no current is missed. Formula (10) gives a common matrix $G$ and vector $b$ with $E_i\nabla E_i=G k+bE_i+c_i$. Symmetry of the derivative forces $b=0$ and $G=G^T$ by varying velocity on an open set. If $E_i>0$, the derivative is positive definite. Integration gives

$$
 E_i(k)^2=(k-k_i)^TG(k-k_i)+\gamma_i .
$$

On whole charts positivity gives $\gamma_i=E_i(k_i)^2=m_i^2>0$. Thus one interacting family can be sufficient for a common geometry under the current premise. The proof does not derive conservation of that current from the interaction. In fact the example below is a useful control where the collision coverage succeeds without the massive law.

## 6 · Four constituents, with a genuine breakup threshold

Here is an explicit realization of all the quantum assumptions with ordinary short-range pair potentials. Take two distinguishable dimers of unit-mass constituents, in $d\ge2$. For each pair use its mean position $R$ and separation $z$. The pair kinetic operator is $-\Delta_R/4-\Delta_z$. To bind the pair choose a nonnegative nonzero smooth compact bump $a(z)$ and put

$$
 h=(1-\Delta)^{-1}a,\qquad W=-a/h,\qquad K_1=1-\Delta+W .
$$

The inverse is the integral of the heat kernel against $e^{-t}dt$, so $h$ is strictly positive. Its Fourier transform is a Schwartz function since the transform of $a$ is divided by $1+|\xi|^2$. Thus $W$ is bounded, smooth, compactly supported and attractive. We have $K_1 h=0$. For compact smooth $f$, integration by parts gives

$$
 \langle f,K_1 f\rangle=\int h^2|\nabla(f/h)|^2 .
$$

Hence $K_1\ge0$ and the ground state is unique up to scale. For a form-domain zero vector, approximate by compact smooth functions and use the displayed identity on compact subsets where $h$ is bounded below. There is a positive gap above the ground state. Otherwise normalized perpendicular states of energy tending to zero are bounded in $H^1$. Take a weakly converging subsequence, strongly converging on the support of $W$ by local compactness. Lower semicontinuity makes the limit a perpendicular zero vector and therefore zero. But then the potential term tends to zero and the free term is at least one, impossible. Translated large supported cutoffs of plane waves outside the well give approximate spectral states at every $1+|\xi|^2$, with derivative errors tending to zero. Thus there is also a continuum of unbound energies. Lower excited bound levels are allowed.

Use $K=K_1\otimes I+I\otimes K_1$, $\chi$ the product of the two normalized copies of $h$, and centre bands $E_i(k)=m_i+|k|^2/4$ with fixed constants. The separation of the centres is $x=R_A-R_B$, conjugate to the first momentum in a fixed-total fibre. Add **only** the repulsive interaction of one constituent from each pair,

```math
 V(x,z_A,z_B)=\lambda\,g\!\left(x+(z_A-z_B)/2\right),
 \qquad \lambda>0,\qquad 0\le g\in C_c^\infty,\qquad g\ne0 .
```

It is a finite-range force in the actual constituent separation. Condition (1) follows by translating the $x$ integral and using the finite fourth moments of the bound states. Its first integral is exactly $\lambda\int g$. The force generally excites virtual internal modes. Freezing them in the interaction would change (2). All interactions are now supplied by local pair terms. No preprogrammed operation acts on two distant centres. The constituents have designated binding partners and there is no imposed bosonic or fermionic projection on their labels.

This construction uses a quadratic nonrelativistic kinetic energy. It establishes the collision mechanism in real bound matter **within the model**, without establishing a finite speed or a relativistic construction of the same matter. For the general theorem, local analyticity of $E$ is unnecessary and a nonpolynomial Fourier multiplier in the centre coordinate need not be spatially local. The proof works also for the massive and alternative product bands when assigned to centres, but the corresponding microscopic binding dynamics is a further question.

## 7 · A second route through weak nonlinear waves

This is an independent way to make the kinematic relation measurable. For related work on extracting nonlinear coefficients from scattering derivatives see [Hironobu Sasaki, *On inverse scattering for the two-dimensional nonlinear Klein–Gordon equation*](https://arxiv.org/abs/2406.06362). Here the observable is a selected resonance of a known polynomial force, with a finite time and amplitude prescription.

Take a real scalar field with positive even $C^5$ band $E(k)\ge m>0$ of positive Hessian. Use the equation

$$
 u_{tt}+E(-i\nabla)^2 u+U'(u)=0,\qquad
 U(u)=u^4/4+u^5/5+u^6/6 .
$$

The potential is nonnegative by the negative discriminant of $1/4+u/5+u^2/6$. The interaction is pointwise. The linear equation is spatially differential when $E(k)^2$ is polynomial, for example $m^2+k^TGk$ or $m^2+|k|^2+|k|^4$. The latter band is strictly convex, by differentiating its radial profile, and has unbounded speed. A spatial differential equation alone does not guarantee a finite signal velocity. Evenness is an input of this real-field version. It is absent from sections 1–5.

At $-T$ use the value and derivative of the free real solution

$$
 u_0(x,t)=\rho\sum_{\nu=1}^n
 \left[e^{i\phi_\nu}\mathcal F^{-1}(f_\nu(k)e^{-itE(k)})(x)
 +\text{complex conjugate}\right]
$$

with smooth nonnegative compact momentum packets $f_\nu$. Use $n=3$ or $4$. At $T$ read the positive-frequency amplitude in an outgoing test $g\ge0$,

```math
 \int \overline{g(r)}\,\tfrac12 e^{iTE(r)}
 \left(\widehat u(r,T)+i\widehat{u_t}(r,T)/E(r)\right)dr .
```

Choose signs $\sigma=(+,+,-)$ or $(+,+,-,-)$. Take the Fourier coefficient in the phases at that signed list, dividing by $\rho^n$. The laboratory version uses seven equally spaced phases for each independent source. Both quadratures of the output are needed. With

$$
 r=\sum_\nu \sigma_\nu k_\nu,\qquad
 \Phi=E(r)-\sum_\nu\sigma_\nu E(k_\nu)
$$

the result, to leading order, is

```math
 \frac{-i n!}{2(2\pi)^{(n-1)d/2}}
 \int \frac{\overline{g(r)}}{E(r)}
 \left(\prod_\nu f_\nu(k_\nu)\right)
 \left(\int_{-T}^{T} e^{it\Phi}\,dt\right)\prod_\nu dk_\nu . \tag{11}
```

For three inputs this is the two-in, two-out relation. For four inputs this is two in and three out, because the two conjugate seeds and the measured wave are on the outgoing side of the equality. The seeds are physically present. This is stimulated conversion in a classical field, **not a quantum particle production probability**.

### Error and support

In a Sobolev algebra $H^s$, $s>d/2$, measure the two state components by $`\|u\|_{H^s}+\|E^{-1}u_t\|_{H^s}`$. The free evolution is uniformly bounded in this norm and the retarded integral of a force costs at most $C T$ times its supremum norm in $H^s$ since $E\ge m$. For $T\ge1$ and $T\rho^2$ sufficiently small, the integral equation is a contraction in a ball of size $C'\rho$ on the entire interval. This follows from the cubic start and the product bound in $H^s$. The free input also has finite energy. The formula for $E u$ and $u_t$ with sine and cosine propagators keeps the energy finite at each finite $T$.

Write $\mathcal D$ for the retarded free solution operator with zero initial data. Put $u_3=-\mathcal D u_0^3$, $u_4=-\mathcal D u_0^4$, and $u_5=-\mathcal D(u_0^5+3u_0^2u_3)$. In the preceding norm,

$$
 u=u_0+u_3+u_4+u_5+O(T^2\rho^6+T^3\rho^7).
$$

Indeed $w=u-u_0$ is $O(T\rho^3)$ and $w-u_3$ is $O(T\rho^4+T^2\rho^5)$. Substitute in each power. The leftover cubic terms cost at most $`CT(\rho^2\|w-u_3\|+\rho\|w\|^2+\|w\|^3)`$, the higher powers at most $`CT\rho^3\|w\|`$. These give the stated bound. In phase variables all retained terms have their indicated homogeneous degrees. Seven phases resolve the chosen coefficient exactly through degree five, since the difference of any component from the target sign is at most six. The desired cubic or quartic gives (11) by the positive-frequency projection of Duhamel's formula. For the quartic choice degree five has wrong parity. For the cubic choice the degree-five contamination after normalization is $O(T^2\rho^2)$. Thus $\rho=T^{-3/2}$ gives error $O(T^{-1})$ for either choice, uniformly in the phases for fixed packet shapes.

At an exact regular equality choose supports sufficiently small that $\nabla\Phi\ne0$ there. The integral over momenta disintegrates into a compact $C^2$ density of $\Phi$ using local submersion coordinates, so the Fourier integral in (11) differs from $2\pi$ times that density at zero by $O(T^{-1})$ by two integrations by parts in the density variable. At a resonance where the profiles are positive this coefficient is nonzero. Away from the zero set the limit is zero. Gradient components are $\sigma_\nu(\nabla E(r)-\nabla E(k_\nu))$. Thus the only possible singularity has every momentum equal. This is trivial for the elastic test and impossible for the unequal-count equality since $E>0$.

A concrete unequal-count equality is $(k,-k)$ on the input and three zero momenta on the output with $2E(k)=3E(0)$. Along any ray the even strictly convex band rises from its positive minimum to infinity, so such a $k$ exists. Consequently this wave model produces the entire elastic relation and an unequal-count resonance of the type used to remove the affine offset in R223, **if** comparisons preserve the measured resonance incidence. With just an even potential the equation is odd under $u\mapsto-u$ and the even-degree response disappears. The extra interaction is doing real work.

Finite pulse length broadens resonances. The raw projected signals scale as $\rho^3$ and $\rho^4$ for these fixed packets. Calibration and subtraction errors at that scale are demanding. The incoming and readout profiles are prescribed free packets with spatial tails. Their preparation from a small laboratory has not been proved here.

## 8 · Exceptions, resources and tests

* Without (1), a strong interaction on excited configurations alone can give exactly free ground-channel motion. For example take $V(x)=g(x)(I-|\chi\rangle\langle\chi|)$ with bounded positive $g$. The incoming subspace is untouched.
* Even a local change to a generator need not scatter. For a free quadratic band choose a nonconstant real smooth compact phase $\theta(x)$ in the relative coordinate and take $H'=e^{i\theta}H_0e^{-i\theta}$. Its derivative interactions are localized. For the packets in section 3, $(e^{-i\theta}-1)f_t\to0$ by local nonstationary phase. Both wave operators therefore equal multiplication by $e^{i\theta}$, making the scattering identity. This example falls outside the positive multiplicative perturbation theorem.
* At a simultaneous open threshold, with a long-range interaction, in a projected antisymmetric channel or for a bound ground state invisible to the force, the single-channel sign proof is unavailable. In one dimension the wedge argument fails and the elastic relation of equal strictly convex bands may consist solely of permutation and transmission.
* The apparatus must access outgoing momenta, distinguish the channels used and control incoming relative motion. In the quantum result the smallest energies can have the least signal. The angular ratios have a systematic error $O(\sqrt\epsilon)$ above two dimensions and $O(\sqrt\epsilon\log(a/\epsilon))$ in two dimensions for fixed nonempty apertures. These bounds concern the ideal model, before sampling and calibration. Narrower energy packets require longer runs. Interactions with the detector must be separated from the encounter whose totals it records.

## 9 · Numerical controls

[The script](selftest.py) integrates the angular caps by Gauss quadrature in the cosine of the opening angle and equally spaced azimuths. It also tests (8) on two quadratic bands with noncommuting positive Hessians, and checks a solvable scattering problem. For that last control use $D(k)=k^THk/2$ and the bounded separable operator $g|f\rangle\langle f|$ in momentum representation with

```math
 f(k)=\mathbf{1}_{D(k)<1}\,(1+\beta(H^{1/2}k)_1).
```

This operator is nonlocal. It allows an exact normalization check without solving the four-body problem. Only the direction $f$ scatters on each shell. Its squared norm there is $C t^\alpha(1+\nu t)$, $\alpha=d/2-1$, $\nu=2\beta^2/d$, $C=|\mathbb S^{d-1}|2^\alpha/\sqrt{\det H}$. The rank-one resolvent formula gives the transition kernel $f(k')f(k)$ times

```math
 \frac{g}{1+g C\int_0^1 t^\alpha (1+\nu t)(t-\epsilon-i0)^{-1}\,dt}.
```

The code evaluates the integrals by logarithms for $d=2,3$ and checks the one nontrivial scattering eigenvalue has unit modulus. It compares the transfer between hemispheres in $H^{1/2}k$ coordinates to (7). At excess $10^{-9}$ the ratio of actual to leading probability is still only about $0.907$ in the two-dimensional control, illustrating the slow logarithmic convergence. The limiting angular reconstruction is more accurate because the coupling strength cancels.

The periodic real-field calculation uses three independent input phases, reusing a zero mode for the two outgoing seeds in the quartic test. Its combinatorial coefficient is $4!/2$ and nine phases per input suffice. The mass is $2/\sqrt5$. For elastic conversion send $(1,0),(-1,0)$ into $(0,1),(0,-1)$. For the other resonance the same incident pair balances three zero momenta. Fourier series use normalized volume on the torus, and the time interval has length one. Free evolution alternates with midpoint nonlinear kicks. The leading resonant phase is constant and hence integrated exactly by that time rule. The full complex response errors decrease by about four on each halving of the amplitude in the reported runs. This discrete experiment does not verify a continuum limit or provide physical data.

**Scope.** The calculations provide sufficient dynamical conditions for local collision coverage, an inverse result for limiting mixed angular data and a controlled wave analogue of an unequal-count record. They do not force all possible matter to have an active low-energy interaction, require all observers to agree on the comparison principle, or derive the full dynamics of the apparatus.
