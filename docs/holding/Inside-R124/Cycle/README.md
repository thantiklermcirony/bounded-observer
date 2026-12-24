[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Cycle/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A clock that goes round, sends once and returns the payload

**Daniel John Murray · Bounded Observer R124 · Research draft · 25 December 2026**

[Research map](../README.md) · [Identifiability and exact state return](Return.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R124/Cycle/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R124/Cycle/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean) · [Axioms](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Cycle-log.txt)

What changes if the material clock has no absolute lap number? The short answer is that its gates can change the allowed radiation energies. The operator left after a lap determines the boundary condition of the dressed clock. A finite memory can distinguish a finite number of turns. There is also an exact way to reverse a whole spatial crossing with local interactions, provided the tag can turn around.

| Question in the specified model | Result |
|---|---|
| Can a compact clock have a nontrivial gate after a full turn? | Yes. A cyclic shift of $L$ internal labels makes the effective clock circumference $L$. |
| Can it enable exactly one active pass per $L$ laps? | Yes in the material schedule. Exact silence on the intervening laps costs at least $L$ orthogonal states in the control space. |
| Can the receiver distinguish two histories during that pass? | A finite positive-frequency example gives a probability difference greater than **0.98008**. |
| Can both histories then agree exactly? | Yes on the entire dressed space. The source recovers full interference. |
| Does that restore the whole initial clock state? | This stronger requirement can be met on any specified finite spectral code with a further tuned positive load. See [Return](Return.md). |
| Does a finite packet give a perfectly sharp isolated event in expansion time? | No. The timing bounds below include clock tails and later repetitions. |

These are conditional results in a homogeneous gravity model with spatial internal fields. The return construction extends the original one-way carrier by a prescribed reversible velocity. An observer keeping a separate durable record of the midpoint changes the experiment.

## 1. The compact boundary is part of the Hamiltonian

Take a spatial three-torus of coordinate side one, flat expanding Einstein geometry, $a$ the scale factor, $\kappa>0$ and $\hbar=c=1$. Let the material phase $T$ be periodic with period one, advancing classically by conformal time $dT=dt_{\rm proper}/a$. The common kinetic radiation load is $P$ with density $P/a^4$ and pressure $P/(3a^4)$. One realization uses three comoving labels $X,Y,Z$ and six balanced null currents along the coordinate axes. Given the conserved vector density

```math
 J^\mu[A,B,C]=\widetilde\epsilon^{\mu\nu\rho\sigma}
 \partial_\nu A\,\partial_\rho B\,\partial_\sigma C ,
```

use $N=J[X,Y,Z]$ and $J[X\mp T,Y,Z]$ with cyclic permutations. The host action density is

```math
 -\sqrt{-g}\,\rho(\nu)+\sum_j \frac{e_j g(J_j,J_j)}{2\sqrt{-g}},
 \qquad \nu=\sqrt{-g(N,N)}/\sqrt{-g}.
```

Positive multipliers enforce nullity. With lapse $n$, comoving labels, equal beam weights $e_j=a^2P/6$ and the positive branch $\dot T=n/a$, the common free phase term reduces to $P\dot T-nP/a$. Gradients of the circle-valued labels are globally defined. All interactions will be single-valued in $T$.

Use tag coordinates constant under free advection. A metric-independent action contributes $`-\dot T\,h(T)`$ in addition to the internal symplectic term. On a sector of tag space $\mathcal H$ take $h(T)$ bounded self-adjoint, periodic, strongly measurable, with support away from the seam for the example. Thus
$$
 \Pi=-i\partial_T+h(T),\qquad iU'=hU,\quad U(0)=I,\quad W=U(1).
$$
Specify a unitary boundary condition $\Psi(1)=B\Psi(0)$ on $H^1([0,1],\mathcal H)$. The default for periodic tags is $B=I$. A distinct twist is an added physical prescription. Multiplication by $U$ sends $f$ to $\Psi=Uf$ and cancels the interaction in $\Pi$, but the new domain obeys
$$
 f(1)=D f(0),\qquad D=W^\dagger B .
$$
This order matters when the two unitaries do not commute. With $D=e^{i\Theta}$ and $0\le\Theta<2\pi$ in the spectral representation, write $f(T)=e^{iT\Theta}g(T)$ for periodic $g$. The self-adjoint operator on the periodic representation is $-i\partial_T+\Theta$. It is the direct sum of $2\pi n I+\Theta$, $n\in\mathbb Z$. For an eigenphase $\theta$ this gives
$$
 P_{n,\theta}=2\pi n+\theta,\qquad
 \Psi_{n,v}(T)=U(T)e^{iP_{n,\theta}T}v,\quad Dv=e^{i\theta}v .
$$
For continuous spectral parts use the direct integral, with the spectrum given by the closure of the bands. A compact coordinate alone does not imply pure point spectrum on an infinite tag space. The physical restriction is $\Pi>0$. In this convention it keeps all $n\ge1$ and also $n=0$ for strictly positive $\theta$. It removes the entire zero mode. Cutting the bare Fourier series of $\Psi$ instead can give a different answer.

The twist $B=W$ restores the integer ladder. Such an identification can mix distant tag modes, and prescribing it to cancel an arbitrary device is a new boundary interaction. Under periodic changes of tag basis the boundary data change by conjugation at the base point, leaving the spectrum invariant. A repeated passage has $U(T+1)=U(T)W$. On the periodic physical domain free transport in the dressed variable through one positive lap sends a wave moving toward increasing $T$ through the factor $D^{-1}=W$. This is a translation statement. Evolution in volume below is dispersive.

Put $u=3\log a$, $\mu(a)=a^4\rho(a^{-3})$ and take the homogeneous constraint
$$
 -\tfrac{3\kappa}{2}p_u^2+2a^2(\Pi+\mu(a))=0 .
$$
Solving for negative $p_u$ and quantizing by the positive matrix or spectral root gives, from $a=1$ to $A$,

```math
 \exp[-i\Phi_\mu(\Pi,A)],\qquad
 \Phi_\mu(P,A)=2\sqrt{3/\kappa}\int_1^A\sqrt{P+\mu(a)}\,da.
```

This reduced quantization, the positive subspace and the fixed spatial factorization are assumptions. The material momentum spectrum contributes to gravity even when the tag interaction has zero metric variation. Two packets with different twist-sector weights need not source the same stress. All comparisons below use the same kinetic distribution.

## 2. A reversible local crossing

A generic reversed list of coupling signs fails when the carrier keeps moving forward. The same pairs of material points have to meet in **reverse order**. Here is an explicit solution with bounded local couplings.

Let $F(T)$ be the periodic triangular path $T$ on $[0,0.4]$, $0.8-T$ on $[0.4,0.8]$ and zero thereafter. Smooth by convolution on the circle with an even nonnegative unit-mass kernel of radius less than $0.002$. This preserves the linear pieces outside the corners, keeps $|F'|\le1$ and leaves a flat interval near $0.9$. The tag current
$$
 J_F=J[X-F(T),Y,Z]=\tfrac{1+F'}2 J_+ + \tfrac{1-F'}2 J_-
$$
is identically conserved and causal on the chosen host. It is a new internal transport law on the same six beams. The host radiation itself does not reflect. The travelling label $w=F(T)-X$ is constant on this current. During the two linear passages it moves at opposite light speeds, and it slows during the turn.

In one rail let $\alpha(X)$ denote a stationary complex amplitude and $\beta(w)$ a travelling one. Add $L$ flavors to each. Use first-order kinetic terms $`i\bar\alpha\overleftrightarrow{\partial_\mu}\alpha\,N^\mu/2`$ and $`i\bar\beta\overleftrightarrow{\partial_\mu}\beta\,J_F^\mu/2`$ summed over flavors. The interaction density is
$$
 -(N^\mu\partial_\mu T)\left[
 F'(T)i(g(X,w)\bar\beta_0\alpha_0-\bar g(X,w)\bar\alpha_0\beta_0)
 +\chi(T)(\alpha^\dagger G\alpha+\beta^\dagger G\beta)\right].
$$
Here $\chi$ is nonnegative, smooth, supported inside $(0.85,0.95)$ with unit integral. $G$ is a Hermitian logarithm with $e^{-iG}=S$ the cyclic flavor shift $S|k\rangle=|k+1\bmod L\rangle$. Couplings are pointwise in material spacetime. The common flavor rotation is applied at every location through the same scalar material phase, without spatial mixing. It needs a calibrated local matrix with $`\|G\|\le\pi`$ and peak rotation rate at least $`10\|G\|`$ on the stated time budget. These are additional controls.

The terms have no metric dependence. On each nonsingular material chart they change variables to $(T,X,Y,Z)$ with no remaining embedding dependence. On shell for the tags, the diffeomorphism identity for their action makes the four embedding variations vanish because those four label gradients are independent. Thus the homogeneous solution and host conservation equations still hold. This construction would not by itself account for the stress of ordinary material mirrors or of a microscopic device realizing the prescribed velocity law.

In one-excitation space, advection is removed by the label $w$. In flavor zero the local generator before the flavor pulse is $F'(T)h_0(F(T))$, where the ordinary directed generator $h_0(s)$ couples $X$ to $w=s-X$ with matrix entries $ig,-i\bar g$. It is bounded by $\sup|g|$ by measure-preserving coordinate reflection. Other flavors are idle. If $iV'(s)=h_0(s)V(s)$ with $V=I$ before the first interaction, then the active propagator is exactly $V(F(T))$ by the chain rule. The return traverses the path backwards, including every partial crossing. There is no assumption that generators at two times commute. When $F$ returns below the first gate the entire scattering operator has unwound on **every** input. The final pulse gives
$$
 W=I_{\rm spatial,rail}\otimes S .
$$
This reset restores the original amplitudes. It does not make a second independent copy of an unknown qubit.

## 3. How many turns can one passage be isolated for?

With $B=I$, $D=S^{-1}$. The boundary $f_k(1)=f_{k+1}(0)$ unfolds exactly to a periodic coordinate of length $L$ by $f_k(T)=f(T+k)$. There is one ladder $P_n=2\pi n/L$, $n=1,2,\dots$, per spectator mode. A normalized payload $\psi$ fixed in the dressed spatial and rail coordinates can be represented by

```math
 \Psi_A(T)=U(T)\sum_{k=0}^{L-1}|k\rangle\otimes\psi\, f_A(T+k),\qquad
 f_A(t)=\frac1{\sqrt L}\sum_{n>0}c_n e^{iP_n t-i\Phi_\mu(P_n,A)} .
```

Tensor order is implicit. During scattering only the sheet $k=0$ is active. During the shift there is no scattering left. A spatial receiver effect summed over all flavors therefore has the ordinary active probability weighted by $|f_A(T)|^2$ on the active sheet and zero on the others for an initially empty receiver. This follows directly by summing orthogonal flavor outcomes. All effects on the physical subspace are compressions of these full-space effects. The spectral projection can obstruct their repeated application.

**Memory lower bound.** Suppose a finite unitary lap operation $W$ advances a normalized internal state $v$ and a fixed effect $0\le E\le I$ enables the gate with certainty on $v$. Thus $Ev=v$. If it is exactly silent on $W^j v$ for $`1\le j<L`$, then $\langle v,W^jv\rangle=0$ throughout that range. Unitarity makes all $L$ orbit states mutually orthogonal. The cyclic construction attains this dimension. If each unwanted probability is at most $\epsilon$, Cauchy–Schwarz with $\sqrt E$ gives squared overlaps at most $\epsilon$. The Gram matrix has trace $L$ and squared Hilbert–Schmidt norm $\mathrm{tr}(G^2)\le L+L(L-1)\epsilon$. Hence the required dimension is at least
$$
 \frac{L}{1+(L-1)\epsilon}.
$$
An infinite exact one-shot schedule cannot live in finite closed memory under a repeated unitary. Even uniform silence below a fixed probability less than one forever fails by simultaneous approximation of the finite eigenphases, which brings a subsequence of powers arbitrarily close to identity. This argument concerns turns of the material schedule. A cosmology with only a finite future conformal distance need never encounter those later turns.

There is also a spectral cost to resetting the *entire* gate in finite time. On the periodic physical domain a universal return after $L$ ideal translations requires $W^L=I$ up to a common phase, equivalently a spectrum in a rotated set of $`L`$th roots of unity. Scalar phase equivalence is optional if the state vector itself must return. A unitary on infinite-dimensional tags with a continuous spectral component cannot satisfy this criterion.

## 4. Sharp resolution of a finite positive clock

Write $\Delta=2\pi/L$. Suppose the state uses $n$ consecutive Fourier lines and let $x_i$ be their nonnegative coefficient magnitudes, $i=1,\ldots,n$, normalized in squared sum. Put $x_0=x_{n+1}=0$. For any chosen center $c$, the mean of $4\sin^2(\pi(t-c)/L)$ is at least
$$
 2-2\sum_{i=0}^n x_i x_{i+1}\ \ge\ 2-2\cos\frac{\pi}{n+1}.
$$
The first inequality is the nearest-neighbor Fourier identity and real-part bound. The second is sharp. Set $\theta=\pi/(n+1)$, $w_i=\sin(i\theta)$ and $x_i=w_i z_i$, choosing arbitrary finite endpoint $z$ values. Expanding squares and using $`w_{i-1}+w_{i+1}=2\cos\theta\,w_i`$ gives
$$
 2\cos\theta\sum_{i=1}^n x_i^2-2\sum_{i=0}^n x_i x_{i+1}
 =\sum_{i=0}^n w_iw_{i+1}(z_i-z_{i+1})^2.
$$
Constant $z$ saturates the bound when the phases are aligned. The first-moment cost is the one being optimized. A packet with holes can be decomposed into consecutive runs. The longest run then controls the bound. The finite identity and inequality are proved in [Lean](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean).

Use $n=2M-1$ lines centered at $n_0>M$, with

```math
 c_{n_0+j}=\frac1{\sqrt M}\cos\!\left(\frac{\pi j}{2M}\right)e^{-iP_{n_0+j}\tau},
 \qquad |j|\le M,
```

and zero elsewhere. The endpoints vanish and the cosine squares sum to $M$. These are exactly the positive sine weights above. At $A$ choose the reference center $c=\tau+\partial_P\Phi_\mu(P_0,A)$ where $P_0=\Delta n_0$. Let $D$ bound the variation from that central displacement over $|P-P_0|\le M\Delta$. Each adjacent phase difference after centering has absolute value at most $\Delta D$ by integration. The extra mean chord cost is at most $(\Delta D)^2$ by $1-\cos z\le z^2/2$ and the neighboring overlap at most one.

If $d$ is shortest circular distance to $c$, then $4d/L\le2\sin(\pi d/L)$. Consequently
$$
 \Pr(d\ge m)\le \frac{L^2}{16m^2}
 \left[\left(\frac{\pi}{2M}\right)^2+(\Delta D)^2\right].
$$
This uses no unwrapping approximation to the tails. For finite positive Fourier support the scalar packet is a nonzero trigonometric polynomial and cannot vanish on an open interval. Thus the local gate schedule can have exact idle intervals while an expanding quantum clock has a nonzero chance of sampling the active window elsewhere. For the receiver below, integrating its strictly positive response on an active interval proves strictly positive arrival probability even at nominally silent volumes.

There is a second cost for a specified confidence level. With any $n$ occupied lines, Cauchy–Schwarz gives $|f_A(t)|^2\le n/L$. Concentrating probability $1-\epsilon$ within a circular margin $`m<L/2`$ thus requires $n\ge (1-\epsilon)L/(2m)$. The linear dependence on the number of remembered turns is achievable under the tunable energy and gravity scaling of section 5. Keep $P_0=\Delta M^2$, $\kappa=3/P_0$ and increase $M$ proportionally to $L$. Then the displayed tail bound stays controlled on a fixed interval in $A$, and the central radiation load grows proportionally to $L$. This compares different material designs.

## 5. A complete active pass, three silent turns, and a return

The example uses $L=4$, $M=2^{20}$, $n_0=M^2$, $\tau=0.04$, $P_0=(\pi/2)2^{40}$ and $\kappa=3/P_0$. It uses 2,097,151 positive clock levels. Changing the common scale from the noncompact design puts the center exactly on a spectral site.

**Finite-width transmitter.** Work on one ray and duplicate the construction for the two rails of the input qubit. Give the sender and receiver width $\ell=0.0001$ at $X=0$ and $X=0.2934$ respectively, and the common travelling pulse width $b=0.0002$ at $w_0=0.10$. Each coordinate is a local lift on the relevant patch. Use normalized constant profiles $f=1/\sqrt\ell$, $h=1/\sqrt b$, and cumulative fractions $R=x/\ell$, $Q=(w-w_0)/b$ within a device at local stationary position $x$. For one-stage efficiency $`t_*=0.99`$ choose

```math
 g_{\rm send}=\frac{\sqrt{t_*}fh}{1-t_*(1-R)Q},\qquad
 g_{\rm receive}=\frac{-\sqrt{t_*}fh}{1-t_*(1-Q)R}.
```

Both vanish outside the specified rectangles. On the outgoing leg the equations on each rectangle are $\partial_w\alpha=-\bar g\beta$ and $\partial_x\beta=g\alpha$. With stationary input $f$ and travelling blank, the first gives

```math
 \alpha=f-\frac{t_*Q f R}{1-t_*(1-R)Q},\qquad
 \beta=\frac{\sqrt{t_*}hR}{1-t_*(1-R)Q}.
```

Substitution verifies both equations. Thus the outgoing travelling pulse is $`\sqrt{t_*}h`$. Swapping the two axes and reversing the sign gives the receiving solution with final stationary amplitude $`t_* f`$. Arrival probability is zero before the receiver starts, $`t_*^2`$ after completion and at most $`t_*^2`$ during transfer. For the last claim the receiving amplitude relative to its final value is $`Q/[1-t_*(1-Q)R]\le1`$. It retraces these same values on the return. The peak coupling per rail is $`\sqrt{t_*}/[(1-t_*)\sqrt{\ell b}]`$, about $704000$ in material units. Each rectangle spends $`\int |g|^2dx\,dw=-\log(1-t_*)`$ by direct integration. Sending, receiving and unwinding both cost $4\log100$ in total per rail over one active lap, exclusive of the flavor shift. Integrating the full interaction over all flavors is a different convention. The jumps at rectangle edges define bounded piecewise generators. A strict peak below this design's requirement needs different widths or profiles.

The receiver operates on $T\in[0.3934,0.3937]$, remains fully loaded until $T=0.4063$, and empties by $0.4066$. Both devices have unwound by $T=0.70$. The sender is restored in all flavors until the next activation. A projective interrogation during transfer is not part of this reversible protocol.

**Two material histories.** Use
$$
 \mu_j(a)=P_0[1+4j q(a)],\quad j=\pm1,\qquad
 q(a)=(a-1)^3(2-a)^3(2a-3)
$$
on $1\le a\le2$, extended with $q=0$ outside. These laws can also be conditional on a conserved two-state source. For $M_j=\mu_j/P_0$, define $J=4M_j-aM_j'$, $B=J-aJ'$. Number density is $\nu=a^{-3}$, $\rho=P_0a^{-4}M_j$, $p=\nu\rho_\nu-\rho$ and $dp/d\rho=B/(3J)$. The [rational test](../../../../papers/records-2026-12-25/Inside-R124/Cycle/check.py) verifies positivity of $M_j$, $M_j-aM_j'$, $3M_j-(M_j-aM_j')$, $J$, $B$, $3J-B$ by degree-seven Bernstein coefficients on 16 equal subintervals. The density and its first two derivatives match at the edges. The test gives nonnegative pressure below the energy density and a frozen sound speed below one. It is no stability argument for the full inhomogeneous quantum model.

Since $|q|\le1/64$, $P/P_0+M_j>1$ throughout the packet. The reference displacement and an allowed derivative error are
$$
 d_j(A)=\int_1^A\frac{da}{\sqrt{2+4j q(a)}},\qquad
 D\le\frac{A-1}{2M}.
$$
The latter follows by differentiating the displacement with respect to $P/P_0$ across its interval of radius $1/M$. At $A=1.5$ the centers $\tau+d_j$ are $0.39424688331$ and $0.39286578472$. These lie in the completed and unstarted regions with margins above $0.0005$. The calculation integrates the binomial expansion of $(1+2j q)^{-1/2}$ through degree 12 in $q$ by exact polynomial moments. The residual is bounded by $(1/32)^{13}(32/31)$ since $|2q|\le1/32$. Integer square roots bracket the remaining factor.

With $\eta<9.6\times10^{-6}$ from the circular tail bound, the receiver probabilities obey

```math
 p_+\ge t_*^2(1-\eta),\qquad p_-\le t_*^2\eta,
 \qquad p_+-p_->0.98008.
```

The erasure flag alone then gives success above $0.99004$ for equal priors. In a successful transmission the rails retain their relative amplitudes, including entanglement with an untouched reference.

**Exact revival.** Reflection $a\mapsto3-a$ interchanges the two material laws. Thus $\Phi_+(P,2)=\Phi_-(P,2)$ for every spectral value, irrespective of the boundary twist. If the initial source and the clock-plus-gates are independent, a superposed source factors out again exactly. This is true even in the clock tails. The common final center is $0.74711266803$, giving spatial restoration of the payload except with probability below $3.2\times10^{-9}$ using margin $0.03$. Restoration of the clock packet itself is a separate, stronger problem solved on finite spectral codes in [Return](Return.md).

To check later laps, choose $A_k=2+\sqrt2(k+0.396-0.74711266803\ldots)$ for $k=1,\ldots,4$, using the exact terminal center. All are below 8. Their centers lie at the same phase on the original unit circle. On the length-four cover the first three are idle, the fourth is active. A common margin $0.002$ gives tail probability below $7.5\times10^{-6}$. Thus each of the first three receiver probabilities is below $7.5\times10^{-6}$ while the fourth exceeds $0.98009$. All figures concern alternative single final queries.

## 6. Scope and verification

The spatial fields remain continuous. The occupied dressed code is finite for the specified rail modes, flavor count and Fourier support. It does not model a finite lattice of all possible matter fields. An exactly repeatable schedule requires prescribed interactions and an initially prepared coherent packet. A receiver that actually keeps the midpoint qubit or an independent sign record changes the return operation. No per-lap entropy sink, unknown-register deletion or universal preferred basis has been derived.

[Cycle.lean](../../../../papers/records-2026-12-25/Inside-R124/Cycle/Cycle.lean) checks the boundary and reversal algebra, chain inequality and saturation identity, deformed phase estimate, chord inequality, positivity and selected scalar bounds. The local action, spectral representation, Fourier identities, physical calibration and smooth finite-code reconstruction are written proofs. Run **lean -j4 -DwarningAsError=true Cycle.lean** with the project mathlib toolchain. [check.py](../../../../papers/records-2026-12-25/Inside-R124/Cycle/check.py) uses Python 3.12 and NumPy. Run **python -B check.py**. It uses exact rationals for the large-clock certificates and floating point for a small independent unitary reversal, boundary matching and Fourier replay. Neither calculation supplies experimental evidence.
