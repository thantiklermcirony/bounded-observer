# The particle the apparatus supplies

**Daniel John Murray · The Bounded Observer · R210 · Research draft**

[Guide](README.md) · [Localization bound](Locality.md) · [Clock and return cost](Clock.md) · [An even pair measurement](Pair.md)

A restriction on the total charge of a closed experiment is different from imposing that restriction independently on each piece of equipment. Here is a model in which that difference can be computed, including the motion of the source.

**Result.** A neutral apparatus made of four incoming massive scalar quanta can register an outgoing three-quantum state while preparing exactly one quantum of the target field. The total sign is unchanged. The transaction conserves energy and all three components of momentum. Its success block can be made Poincaré covariant, with localization errors at every rate admitted in [Locality §4](Locality.md) for the weight class specified there. The construction includes the failures in the unitary and never renormalizes away their probability.

The two fields have the same mass and distinct labels. The initial apparatus packet, its continuous energy range, and a joint interaction are supplied. No theorem of boundedness has selected this interaction. We distinguish a covariant unitary transition from a scattering theory derived from a local Lagrangian. An [autonomous realization](Clock.md) gives a Hamiltonian in the apparatus frame, with explicit limitations.

## 1 · Where the device lives

Take two independent real scalar fields of mass $M>0$ in 3+1 dimensions. Call them target and device. Allow the simultaneous-even algebra of the two fields and work in its even vacuum sector. A spectator massless field can be included as in R209 and left untouched. Let $U(x)=e^{ix\cdot P_F}$ be target translations, $`\alpha_x(A)=U(x)AU(x)^*`$ and $x\cdot P=x^0P^0-\mathbf x\cdot\mathbf P$. Use the full target space when taking partial matrix elements.

Use the device four-particle space for the blank register and the three-particle space for the recorded outcome. Each contains a scalar representation with wave functions of total four-momentum $Q$,

```math
 \mathcal K_n=L^2(\mathcal C_n,d^4Q),\qquad
 \mathcal C_n=\{Q:Q^0>0,\ Q^2>(nM)^2\}.
```

Here $n=4,3$. To see this, use the product of the invariant mass-shell measures $d^3q/(2\omega_q)$ and disintegrate by the sum $Q$. Away from equal velocities the sum has rank four. In the rest frame fix the sum of spatial momenta and integrate over the surface of fixed total energy. Above threshold it is nonempty, regular and compact, so its induced phase-space volume $\rho_n(Q)$ is finite and positive. Lorentz invariance makes it a function of $Q^2$. A symmetric packet $f(Q)/\sqrt{\rho_n(Q)}$ has squared norm $\int |f(Q)|^2d^4Q$ with the matching normalization of the product measure. These packets transform by translation phases and Lorentz pullback. The subrepresentations reduce the free motion. Use the identity on unused degrees of freedom.

This is a continuous battery built from material motion. Energy and the record are correlated. The sign of the device is positive before the transition and negative afterwards. Reading the particle count is a sector measurement. A rule for a finite pointer is discussed in [Clock](Clock.md).

## 2 · A translation-conserving element

Let $A$ be a local odd contraction of the target. Later we take the sine of a real smeared field. Extend device wave functions by zero to all of $\mathbb R^4$ and use the unitary transform

```math
 (\mathcal F f)(x)=(2\pi)^{-2}\int e^{-ix\cdot Q} f(Q)\,d^4Q.
```

On the target-valued space define $Z(A)=\mathcal F^{-1}M_{\alpha_x(A)}\mathcal F$, where $M$ means pointwise multiplication. Its norm is at most one. Let $g_0,g_1$ be real filters between zero and one supported in compact neighborhoods of $(4.4M,\mathbf0)$ and $(3.4M,\mathbf0)$ respectively. Choose the neighborhoods within the invariant mass ranges $(4.3,4.5)M$ and $(3.3,3.5)M$. An elementary transition is

$$
 K=g_1 Z(A)g_0:\mathcal H_F\otimes\mathcal K_4\longrightarrow
                   \mathcal H_F\otimes\mathcal K_3 .
$$

The device part of translations in the $x$ representation takes $f(x)$ to $f(x-a)$. Conjugating $\alpha_{x-a}(A)$ by the target translation $U(a)$ gives back $\alpha_x(A)$. The filters commute with device translations. Thus $K$ intertwines the total translations exactly. It changes both parities, preserving their product. Its use of compact frame-dependent filters makes this first version a design in one specified frame.

For a vacuum target and an incident packet $f$, the one-target-particle component of the output at momentum $p$ and device momentum $Q$ is

```math
 g_1(Q)\, g_0(Q+p) f(Q+p)\, (A\Omega)_1(p).
```

Here $p^0=\sqrt{M^2+|\mathbf p|^2}$. This follows directly by Fourier transformation of the translation phase on the outgoing one-particle wave. The device recoils by precisely $-p$. Take $A=\sin\phi(h)$ for a real smooth rotationally symmetric spacetime test even in time and supported close enough to zero that the positive-shell transform is real and positive near rest. Its one-particle wave is that of $\phi(h)$ times $`\exp(-\|\phi(h)\Omega\|^2/2)`$. Nonnegative filters and a nonnegative normalized packet positive near their respective centres give strictly positive success weight on an open set.

For **any** accepted output on vacuum the target has odd particle count. The reverse triangle inequality for future momenta bounds its invariant mass by the incoming total mass minus the outgoing device mass, less than $1.2M$. Three target particles would require at least $3M$. Thus success means **exactly one**. The conclusion concerns the target subsystem alone. The complete laboratory has no one-particle pole at $M$ in this experiment.

## 3 · Removing the fixed frame from the transition

The following variant makes the unitary commute also with the proper orthochronous Lorentz action. Use its Haar measure $d\Lambda$ with the rotation factor normalized to volume one in the boost and rotation decomposition. For $j=0,1$ let

```math
 (T_j f)(\Lambda,Q)=g_j(\Lambda^{-1}Q)\, f(Q).
```

Scale each filter by a positive constant at most one to have $`\|T_j\|\le1`$. Indeed the integral of $|g_j(\Lambda^{-1}Q)|^2$ is constant along each massive shell and uniformly bounded on the indicated bands. Bring $Q$ to rest. Only a bounded range of boosts and a compact rotation group can meet the compact rest neighborhoods, uniformly since the masses are bounded away from zero.

Write $`A_\Lambda=U_F(\Lambda) A U_F(\Lambda)^*`$ with $U_F$ the target Lorentz representation. Replace the elementary block by

```math
 K=T_1^*\left(\int^\oplus Z(A_\Lambda)\,d\Lambda\right)T_0 .
```

This contraction is well defined as a composition of bounded maps. Under a common Lorentz transformation $L$, the family labelled by $\Lambda$ goes to that labelled by $L\Lambda$, by covariance of translations and the unit Jacobian of $L$. Left invariance of Haar measure gives the desired intertwining. Translation conservation and the invariant mass restrictions are unchanged.

The one-particle formula in §2 is now integrated over $\Lambda$, replacing the two filter arguments by their inverse transforms and the target wave by its Lorentz transform. At $Q$ near $(3.4M,\mathbf0)$ and $p$ near $(M,\mathbf0)$ the allowed boosts stay near rest if the filter neighborhoods are small. The one-particle wave is then real positive throughout their support and both filters are positive for a subset of positive Haar measure. No cancellation can remove success. An outgoing nonnegative device packet in a small neighborhood of $(3.4M,\mathbf0)$ gives a nonzero **single matrix element** with positive target energy and bounded forward and reverse energy distributions as in [Locality](Locality.md).

## 4 · Unitarity including failed preparations

For either $K$ take $0<\lambda<1$ and set $C=\lambda K$. On the two device spaces use

```math
 S=\begin{pmatrix}
 (I-C^*C)^{1/2} & -C^* \\
 C & (I-CC^*)^{1/2}
 \end{pmatrix}.
```

The polynomial identity $`C(C^*C)^n=(CC^*)^n C`$ extends to continuous functions on the unit interval. Multiplication gives $`S^*S=SS^*=I`$. This operator preserves every symmetry intertwined by $K$, including total parity. On blank input the weight of the recorded transition is $`\lambda^2\|K(\Omega\otimes f)\|^2>0`$. The square-root branch retains the missing probability. The invariant mass bound actually forces the blank output on these inputs to have target vacuum. Any nonzero even target sector would cost at least $2M$ beyond a blank device of mass at least $4M$.

This unitary is one admissible rule on the asymptotic state spaces. Translation invariance, covariance and unitarity alone do not show it obeys the dynamical requirements of a local scattering theory, including separation of distant experiments, or that an apparatus in nature can implement it. In particular $\lambda$ remains free, and setting it to zero leaves the kinematics unchanged.

## 5 · How close the recorded transition is to a local one

We give details because a small error on one outgoing state does not prove a small error as an operation. Let $\omega$ be an increasing continuous subadditive weight, $\omega(0)=0$, with

$$
 \int_1^\infty \omega(r)\frac{dr}{r^2}<\infty .
$$

We construct a **single** design and incoming packet with the following property for some $C,c>0$. The column $\xi\mapsto K(\xi\otimes f)$ can be approximated in operator norm with error at most $C e^{-c\omega(R)}$ by contraction columns whose matrix elements are local to radius $R$. Thus the same holds for each recorded matrix element against a normalized outgoing packet. Here localization refers to the **full target field algebra**. An odd transition cannot be approximated in norm by even target operators. The joint charge is preserved by including the device. No spatial localization of the device sector readout follows. The initial packet is fixed. A column norm controls the entire distribution of success records, including arbitrarily many components.

### Filters small in both descriptions

Here is an elementary construction in the spirit of the [Ingham criterion](https://arxiv.org/pdf/1605.09616#page=2). For each sufficiently large integer $j$ take

$$
 N_j=\left\lceil\frac{4\omega(2^{j+1})+j^2}{\log 2}\right\rceil
$$

independent uniform intervals of half-width $2^{1-j}$ centred at zero. Convolve their probability measures for all $j\ge j_0$. The sum of their half-widths is finite by dyadic comparison with the integral and becomes arbitrarily small as $j_0$ increases. The resulting probability law has compact support. For $2^j\le |t|\le2^{j+1}$ each factor at level $j$ contributes at most $1/2$ in modulus to its characteristic function, since it is a sinc. All other factors have modulus at most one. The transform is at most $\exp(-4\omega(|t|)-j^2)$ there. Fourier inversion therefore gives a smooth density. Convolving once more with a short interval indicator produces a nonnegative smooth filter with a flat central region equal to one. Scaling the height down is allowed.

Take products in the four coordinates and translate to the desired momentum neighbourhoods. Use such functions for $g_0,g_1,f$ with normalization as required, taking $f$ supported in the plateau of $g_0$ for the fixed-frame construction. Write $`|x|_1=\sum_{\mu=0}^3|x^\mu|`$ in these auxiliary coordinates. The Fourier transforms have finite weighted $L^1$ and $L^2$ norms with weight $`\exp(c\omega(|x|_1))`$ for some $c>0$, by subadditivity. For a bounded set of boosts the same estimates hold uniformly for transformed filters, with a smaller $c$ if necessary. This follows from the bounded coordinate norms of the maps and $\omega(nr)\le n\omega(r)$. Multiplying filters in momentum preserves the estimates by weighted convolution. The auxiliary box norm bounds the required radius and carries no claim about physical distances.

### The recorded column

In the fixed-frame construction truncate multiplication by $\alpha_x(A)$ to $`|x|_1\le T`$ and put it equal to zero outside. The incoming wave there is $\mathcal F(g_0f)(x)\xi$. Plancherel and the filter bound give an operator error bounded by the $L^2$ tail of that scalar wave, hence at most $C e^{-c\omega(T)}$. Each matrix element of the truncated column is a weak integral of bounded operators in a common double cone of radius at most $T+r_0$, where $r_0$ is the original radius. This proves algebra membership by weak closure. The resulting column is contractive. No energy conservation is claimed for the local truncation.

For the covariant construction, $g_0(\Lambda^{-1}Q) f(Q)$ vanishes outside a compact set of $\Lambda$ because the input and filter supports are compact timelike sets away from the light cone. This bounds the radii of all $A_\Lambda$ in the room frame and gives uniform weighted Fourier estimates. Apply the same truncation to the direct integral and use $`\|T_1^*\|\le1`$. Absorb the fixed radius enlargement into $C$ by subadditivity. Thus a recorded matrix element with nonzero particle probability has the required rate. [Locality](Locality.md) proves that a divergent integral would preclude it. This matches the criterion on both sides, up to multiplicative constants in the envelope and exponent.

### Including the unrecorded branch

For the fixed-frame version the whole output column has the same property for sufficiently small fixed nonzero $\lambda$. Here are norm details. Extend the two device spaces into the full Fourier space. In the spacetime variables, each momentum filter acts by convolution with a scalar kernel of finite weighted $L^1$ norm. Multiplication by the translated contraction, cut off or uncut, costs at most one on the weighted $L^2$ space. Thus both $K$ and $`K^*`$ have weighted norm at most some common $D\ge1$. Each replacement by its truncated counterpart costs at most $D e^{-c\omega(T)}$ from weighted norm to ordinary norm. This follows by taking the tail after the first convolution and using the remaining ordinary norm bound. The endpoint filters keep the output in the correct device subspace.

A word of length $n$ in these blocks acting on $\xi\otimes f$ changes by at most $`nD^n e^{-c\omega(T)}\|\mathcal F f\|_{\rm weighted}\|\xi\|`$ by telescoping, using ordinary contractivity after the first changed factor. Expand the square root of §4 in its power series. Choosing $\lambda D<1$ allows the error bounds to be summed. The truncated block with its own square root is again a unitary. All its device matrix elements are local to the enlarged cone by closure under products and limits. This proves a bound even on the coherent success and failure column. For the covariant design the argument above establishes the recorded column. Uniform control of arbitrary boost histories of the square-root branch is not assumed.

## 6 · What the experiment would establish

The exact sharp line of the target subsystem is compatible with an even total algebra once the device may change parity. R209 constrained a different resource, in which each field operation was itself required to preserve the simultaneous sign of the target and its light companion. With a neutral device and that restriction, its bound remains applicable up to the approximation error in [Clock](Clock.md).

There is no experiment here that distinguishes the same globally even experiment described in a field net or its even vacuum restriction. All allowed records coincide there. The operational difference is **which exchanges the apparatus can make**. Even an arbitrarily detailed account of the vacuum stress correlations of the uncoupled fields does not choose the exchange strength. A derivation of these operations and of the initial low-entropy packet from a common local dynamics remains open.
