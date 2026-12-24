[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Relay/Action.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Do the signals and memories gravitate consistently?

[Protocol](README.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R122/Relay/check.py)

Here is an action for the relay including the interactions. The purpose is to verify that changing the sign need not change the metric or require an external clock. The internal labels are degenerate by design. The matter carrying them is not massless by fiat in the case of the receiver, and the null streams have strictly positive energy.

## Conserved material currents

Use signature $(-,+,+,+)$ and an oriented chart. For three material coordinates define the contravariant density
$$
 J^\mu[A,B,C]=\widetilde\epsilon^{\mu\nu\rho\sigma}
 (\partial_\nu A)(\partial_\rho B)(\partial_\sigma C),\qquad
 \widetilde\epsilon^{0123}=1 .
$$
It has identically zero coordinate divergence. It annihilates the three gradients. Use independent material triples for each stream. Dust has $N=J[X,Y,Z]$. For the two longitudinal beams use $J_\sigma=-\sigma J[W_\sigma,B_\sigma,C_\sigma]$ with $\sigma=\pm1$. Use cyclic permutations for the remaining four. On the proposed conformal solution the labels are $(x,y,z)$ and $(\eta-\sigma x,y,z)$ respectively. Thus $N=(1,0,0,0)$ and $J_\sigma=(1,\sigma,0,0)$. Circle-valued material coordinates and smooth periodic extensions of masks suffice since the experiment fits within one chart on the covering space.

The action contains Einstein gravity with the specified cosmological term, and the coordinate densities
$$
 \mathcal L_{\rm mass}=-m\sqrt{-g_{\mu\nu}N^\mu N^\nu},\qquad
 \mathcal L_{\rm beam}=\sum_\ell\frac{k e_\ell}{2\sqrt{-g}}g_{\mu\nu}J_\ell^\mu J_\ell^\nu .
$$
Here $k=r/6$ and $e_\ell$ is a Lagrange multiplier. Its equation imposes nullity. Work on the positive-energy branch. Variation with respect to $g_{\mu\nu}$ gives
$$
 T_{\rm mass}^{\mu\nu}=\frac{m N^\mu N^\nu}{\sqrt{-g}\sqrt{-g(N,N)}},\qquad
 T_\ell^{\mu\nu}=\frac{k e_\ell J_\ell^\mu J_\ell^\nu}{-g}.
$$
For $e_\ell=a^2$, the orthonormal-frame densities are $m/a^3$ and $k/a^4$ per beam. The sum has pressure $2k/a^4$ in each direction. The stress satisfies positive density and causal energy flow. The individual beam stresses are covariantly conserved since each conformal null tangent becomes affine on division by $a^2$, with the expansion dilution supplied by the current. The dust lines are comoving geodesics. Equivalently the free beam variation involves the constant covector $e_\ell g_{\mu\nu}J_\ell^\nu/\sqrt{-g}$, so it vanishes after integrating the current variation by parts. The dust covector is proportional to $`a\,d\eta`$, also closed. The lapse and spatial Einstein equations then reduce to the Friedmann equation in the protocol and its derivative.

The use of material-coordinate currents is related to [Brown's fluid variational principles](https://arxiv.org/abs/gr-qc/9407008). For a different canonical description of gravitating null dust see [Bičák and Kuchař](https://arxiv.org/abs/gr-qc/9704053). The multiplier, tag couplings and relay below are specified here.

## The four local interactions

Give the dust three real canonical pairs $(c_i,p_i)$ for source, receiver and confirmation. Each longitudinal beam has $(q_\sigma,P_\sigma)$. Use periodic functions of the coordinates for the readout. The additional density is

```math
 \mathcal L_{\rm tag}=
 N^\mu\sum_i p_i\partial_\mu c_i+
 k\sum_\sigma J_\sigma^\mu P_\sigma\partial_\mu q_\sigma
 -k\sum_\sigma \sigma J_\sigma^\mu\partial_\mu X\,H_\sigma .
```

Number the four local material masks of the [protocol](README.md) by $f_i$, in the order they act. Each depends on the corresponding beam label and the dust coordinate $X$. In a transverse patch it may also depend smoothly on $Y,Z$. Define

```math
 \begin{aligned}
 H_+ &=g(f_1\sin c_1\sin P_+ + f_2\sin q_+\sin p_2),\\
 H_- &=g(f_3\sin c_2\sin P_- + f_4\sin q_-\sin p_3).
 \end{aligned}
```

No metric occurs in this density. The matter coordinates in it are varied. A vanishing metric variation alone would therefore be insufficient to prove consistency. On the proposed material paths $\sigma J_\sigma^\mu\partial_\mu X=1$. With $D_\sigma=\partial_\eta+\sigma\partial_x$, the internal equations are
$$
 \partial_\eta c_i=k\sum_\sigma\partial_{p_i}H_\sigma,\quad
 \partial_\eta p_i=-k\sum_\sigma\partial_{c_i}H_\sigma,\qquad
 D_\sigma q_\sigma=\partial_{P_\sigma}H_\sigma,\quad
 D_\sigma P_\sigma=-\partial_{q_\sigma}H_\sigma .
$$
These directly give the stated bounds. The target has constant momentum during a gate and the control has constant angular coordinate. A general control feels a conjugate reaction. Material masks and periodic observables specify what counts as a register, so a label-only renaming leaves the relative result unchanged.

## Force audit in two regimes

**Compact transverse patch.** Set all conjugate momenta to zero initially. The equations keep them zero and allow the nonzero angle shifts. Every term in the variation of the tag action with respect to material labels then vanishes, including terms from varying the currents. All terms contain a zero momentum or its sine before integration by parts. Thus compact smooth transverse control masks are allowed on this invariant sector. The source and receiver can each occupy a finite patch with a uniform central region and a smooth rim. Only that central region is promised the full rotation. The collimated beams carry the sign at fixed transverse coordinates. The initial sign may be prepared locally with smooth edges. Nothing in this construction requires a simultaneous late operation over a whole spatial slice.

**Planar layers with nonzero internal momenta.** Take all fields and gates of the tag system independent of $y,z$ except the transverse material coordinates themselves. Use disjoint gate interiors with smooth edges. During any one gate only one beam interacts at an event. The transverse Euler variations vanish by integration by parts in the transverse coordinates. More explicitly, in a density $J^\mu[A,B,C]\partial_\mu f$ the $B$ variation is proportional to $dA\wedge dC\wedge d(\text{coefficient})\wedge df$ as a four-form after integration by parts. Three of these one-forms have only $\eta,x$ components, so the form is zero. The same holds for $C$. This includes the canonical terms and the interaction.

For a beam not interacting at the event both tag variables are locally advected, so $dP_\sigma\wedge dq_\sigma=0$ there. Its canonical term has zero longitudinal material variation. For the remaining dust and active beam, use coordinate invariance of the tag action alone. With no metric in this action the Noether identity for its scalar variables is $`\sum_\phi E_\phi\,d\phi=0`$, where $E_\phi$ is the Euler variation. This follows by varying all scalars by their Lie derivatives along a compactly supported vector field. On the internal equations only

```math
 E_X\,dX+E_{W_\sigma}\,dW_\sigma=0
```

remains. These two one-forms are independent, so both variations vanish. The same reasoning works between gates. At contact endpoints use the smooth limit. This proves consistency on the plane even for the momentum errors in the protocol's tolerance bound. It does not prove the corresponding cancellation for arbitrary transverse gradients and nonzero momenta together.

## Accounting and scope

Radiation filling the torus, all three dust registers per material element, prior masks and prepared low-entropy blanks are resources of this model. The initial integrated material and radiation energies on the comoving slice are $8^3 m$ and $8^3 r$. At later scale $a$ they are $8^3m$ and $8^3 r/a$. There is no conserved global static energy assumed for the expanding spacetime. The tag action is first order and metric independent, and the exact branches have no force on the material trajectories. This is a way to separate changing a message from changing the cost of the channel.

No physical device with these exact degeneracies has been demonstrated. The bounded rate $g$, low dispersion and collimation are stipulated. There is no derivation of the resource cost of preparing the masks, creating the initial sign, supporting local self-gravitating laboratories through general perturbations or resetting a memory. The background uses a spatially flat torus by choice. It is an explicit witness within Einstein gravity, with no inference that an observer requires that topology or curvature.
