# A stationary detector for the internal bit

**Daniel John Murray · The Bounded Observer · R189 · Main operational result**

[Guide](README.md) · [The bit](Selector.md) · [Energy threshold](Budget.md) · [Checks](budget.py)

A bare interference measurement could inject the very energy that distinguishes two models. Here a **single fixed positive detector** reads the bit by reflection. All incident energy is accounted for. The result is a sign stored in a degenerate memory. The detector needs neither a phase axis between matter labels nor an operator built from the unknown clock's spectral projections.

| Probability of a flipped memory, all outgoing flux counted | Bound |
|---|---:|
| Specified stationary ring input | Above 0.960 |
| Specified density packet projected into the allowed window | Above 0.955 |
| Any input of the positive comparison within the stated window | Below 0.875 |

These are predictions for a supplied scattering apparatus. The energy calibration, incident state, controlled load and boundary interaction are physical assumptions. An exact auxiliary scattering model does not establish that the universe furnishes those resources.

## 1. Supply a moving read head

Write $G=\mathbb H-E$ or $\mathbb C$ as in [Selector](Selector.md). The selected internal amplitude has spectral support in $[-\epsilon,\epsilon]$ for $G$, with $\epsilon=1/4096$ and $`\|u\|=1`$. The memory starts in $|0\rangle$. Use $u$ also for the product with that blank. A coordinate $y\ge0$ carries the read head. In units with kinetic coefficient one, use the **time-independent** total operator

$$
 G-\partial_y^2,\qquad \partial_y\psi(0)=L\psi(0),\qquad
 L=\ell_0 I+(\ell_1-\ell_0)D,\quad
 \ell_0=16/5,\quad \ell_1=320,\quad
 D=S\otimes (I-X_{\rm mem})/2.
$$

$X_{\rm mem}$ flips the memory. $S$ is the plus-bit projection. $D$ is a projection, independent of $h$. The contact cost is positive. Indeed the half-line kinetic form is $`\int\|\psi'\|^2dy+\langle\psi(0),L\psi(0)\rangle`$. For self-adjointness, first omit the bounded selector load. The remaining internal operator acts on different factors from the Robin head, bit and memory. Their strongly commuting sum is self-adjoint by joint spectral calculus even for the unbounded negative kinetic term. Add the bounded selector load. There is no time switch.

Use total energy $\kappa^2$, $32\le\kappa\le34$. Before subtracting the comparison budget $E$, this is $E+\kappa^2$. For a system energy deviation $z$ in the window the incoming head has energy $\kappa^2-z$. This is a **joint** incoming channel at fixed total energy. It requires a correlation when the internal amplitude has a spread. The exact ring state needs none. The wall uses a phase axis on the selector bit. Its hardware is independent of $h$, but preparing the incident window can require knowledge of $h$. The cap applies to the internal energy before contact. The head itself brings at least 1024 units at nominal incidence. Total energy alone cannot certify the cap. All energy transfers on reflection are allowed. No outgoing channel is selected by its momentum. If the head can lend its entire incident energy to the clock before launch, the preparation has changed.

## 2. Stationary reflection

Let $k=(\kappa^2-G)^{1/2}$ by spectral calculus, using the nonnegative real root on open channels and the positive imaginary root on closed ones. Put $`k_o=\mathrm{Re}\,k`$. The boundary equation is

$$
 \psi(y)=e^{-iky}u+e^{iky}v,\qquad
 (L-ik)v=-(L+ik)u. \tag{1}
$$

The incoming amplitude lives only on open channels. The real part of $L-ik$ is bounded below by $\ell_0 I$. The same holds for its adjoint since $L$ is bounded self-adjoint and $k$ is normal. The operator is closed on the domain of $k$, has closed range by the bound and has dense range by the adjoint bound. Thus (1) has a unique solution. This is a generalized stationary wave, with the differential equation understood weakly by testing against vectors of bounded spectral support for $G$. Modes at threshold are taken bounded and carry no flux.

Take the imaginary part of the boundary form. Incident and outgoing cross terms cancel because $k^\dagger u=ku$. Therefore $\langle v,k_o v\rangle=\langle u,k_o u\rangle$. With $J=(k_o/\kappa)^{1/2}$ the probability of a flipped memory is

```math
 \Pr({\rm flip})=\|P_{\rm flip}Jv\|^2/\|Ju\|^2 .
```

$P_{\rm flip}$ projects onto memory 1 and commutes with $G$. The formula weights every propagating mode by its velocity. Evanescent modes store no flux at infinity.

## 3. A uniform finite-resolution estimate

Replace $k$ by $\kappa$ temporarily in both terms of (1). The auxiliary vector is

$$
 v_0=[r_0 I+(r_1-r_0)D]u,\qquad
 r_j=-\frac{\ell_j+i\kappa}{\ell_j-i\kappa}.
$$

Only the selector load fails to commute with $S$. The norm of $[|1\rangle\langle1|,S]\otimes Q/2$ is $1/4$. In particular $D$ preserves the domain and $`\|Gv_0\|\le\epsilon+1/2`$, since the bracket in the expression for $v_0$ is unitary and $|r_1-r_0|\le2$. At every spectral value $z$, including closed channels,

$$
 |k(z)-\kappa|\le |z|/\kappa,\qquad
 |J(z)-1|\le |z|/\kappa^2.
$$

Factor the difference of squares and of fourth powers respectively on open channels. On closed channels $z\ge\kappa^2$ and $|k(z)-\kappa|=\sqrt z$. Thus $`|\|Ju\|-1|\le\epsilon/\kappa^2<10^{-6}`$. For $e=v-v_0$ we have

```math
 (L-ik)e=i(k-\kappa)(u+v_0),\qquad
 \|(L-ik)e\|\le(1/2+2\epsilon)/\kappa = R .
```

The real part bounds $`\|e\|\le R/\ell_0`$. The negative imaginary part bounds $`\langle e,k_o e\rangle\le R\|e\|`$. To compare flux amplitudes one must also include the velocity error on $v_0$. We obtain

```math
 \|Jv-v_0\|\le\frac{R}{\sqrt{\kappa\ell_0}}+\frac{1/2+\epsilon}{\kappa^2}<0.0021 . \tag{2}
```

This uses no gap or bandwidth of $h$. The memory-flip amplitude norm of $v_0$ is $d\sqrt{\langle S\rangle}$, with

```math
 d=\frac{|r_1-r_0|}{2}
 =\left[1+\left(\frac{\kappa+1024/\kappa}{1584/5}\right)^2\right]^{-1/2},
 \qquad 0.980<d\le99/101 .
```

The bounds use $64\le\kappa+1024/\kappa\le34+1024/34$.

## 4. What the detector sees

For the ring target the plus state is exact. Both $u$ and $Du$ belong to the zero eigenspace, so $Gv_0=0$ and the reflection is exact. The flip probability is $d^2>0.960$.

The [selector theorem](Selector.md) supplies a [density input](Density.md) with $\langle S\rangle>0.99998$ in its physical coordinate's **kinematic spectral window**. For every comparison input supported in its corresponding window, $\langle S\rangle<0.901$. Substitution into (2) gives

$$
 \Pr_{\rm density}({\rm flip})\ge
 \left(\frac{0.980\sqrt{0.99998}-0.0021}{1+10^{-6}}\right)^2>0.955,
 \qquad
 \Pr_{\rm positive}({\rm flip})\le
 \left(\frac{(99/101)\sqrt{0.901}+0.0021}{1-10^{-6}}\right)^2<0.875.
$$

The bounds persist for mixtures with incident flux weights. The incident window condition must hold for each component. The output is inclusive even if energy leaves the initial band.

## 5. What remains open

The bit and the wall are inside one conserved-energy scattering calculation. The detector reads a label of the outgoing memory without knowing the hidden clock. The terminal label commutes with free propagation. This supplies an explicit stationary alternative to the abstract compression of a bit effect.

The read head, joint launch and availability of asymptotic records are specified. We have changed the total constraint by adding the head. We have not obtained the incident channel by preparing a zero mode of the original density problem. A physical source of that channel, a finite laboratory version of the boundary interaction, a repeatable record and a universal gravitational coupling for all detector components remain open. The result is a stationary flux calculation. It makes no assumption of an asymptotically complete wave-packet scattering theory.

At system budget 5 on the ring the positive clock can give the same ideal reflection. Unrestricted interactions that depend on the bit outside the stated contact can also invalidate the estimate. The [finite scan](Scan.md) offers a separate launch test with a single bare label but assumes a spectral filter.
