[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Root/Matter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A conserved generator, a stored answer and the difference between them

[Question and reader](README.md) · [Minimum spread](Price.md) · [Replay](../../../../papers/records-2026-12-25/Inside-R125/Root/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R125/Root/check.txt)

There are two ways to use the same internal operator $K$. A constant positive Hamiltonian in the scale coordinate carries a bit through a readable stage and then undoes it. A smooth density response turns the interaction off and leaves the bit in place. The second device exchanges pressure work with the expanding cell. It conserves the constraint and the spectral label, while the generator per unit scale changes.

## 1. A single homogeneous matter source

Use $c=\hbar=1$, signature $(-,+,+,+)$, a flat homogeneous cell of unit coordinate volume and physical volume $a^3$. Let $J^\mu$ be a conserved comoving vector density carrying one unit of number, with rest density $\nu=\sqrt{-g_{\mu\nu}J^\mu J^\nu}/\sqrt{-g}=a^{-3}$. An internal column $z$ has norm one. A homogeneous reduction of the material action uses

```math
 S_{\rm mat}=\int d^4x\left[J^\mu\left(\partial_\mu T+
   \frac i2 z^\dagger\overleftrightarrow{\partial_\mu}z\right)
   -\sqrt{-g}\,z^\dagger R(\nu)z\right].
```

Here $T$ enforces number conservation and the internal term uses the difference of right and left derivatives. Restrict the internal variation to unit norm, or impose it with a multiplier. Use a one-occupation quantization in which the integrated internal form is canonical and the normal-ordered bilinear $z^\dagger Rz$ acts by the matrix $R$. On comoving homogeneous data the first-order term has no explicit metric dependence. Metric variation of the last term gives the density and isotropic pressure operators
$$
 \rho=R,\qquad p=\nu R_\nu-R.
$$
This derives the stress to check for a proposed internal equation of state. The tensor factorization into a kinetic register, the logical pair, the helper and the pointers is part of the model.

In the variable $v=3\log a$ use the Einstein lapse constraint multiplied by twice the volume,
$$
 -3\kappa p_v^2/2+2a^6 R=0.
$$
Set $P_0=2^{40}$ and $\kappa=3/P_0$. Write $R=P_0a^{-4}G(a)$. On the expanding branch $p_v<0$ the reduced positive matrix root in scale time gives

```math
 i\partial_a\Psi=H_a\Psi,\qquad
 H_a=2\sqrt{P_0}\,a^2\sqrt{\rho}=2P_0\sqrt G .
```

In classical notation $p_a=3p_v/a$ and $-p_a=H_a$ on this branch. The first-order reduced quantization uses the root of the operator. Taking the root of a mean energy would remove the controlled phases. The lapse choice, one-occupation reduction, sign and homogeneous geometry are physical inputs.

Let $\widehat P$ have any finite set of positive kinetic lines with $|P-P_0|\le2^{20}$, and set $u=I+\widehat P/P_0$. One line suffices. A finite internal radiation coefficient supplies no canonical time operator. A narrow band of gravitating lines can be coherent. The bare logical pair has fixed total excitation on the code, included in the common background. The pointer and helper are bare degenerate. The chosen $K$ acts on the logical and record factors and commutes with $\widehat P$. Give $K$ a zero extension on unused logical sectors. We do not model their preparation.

## 2. An exact, deliberate calibration

Take $K$ from [the reader](README.md), with $K^2=\Pi$. Denote by $w$ the initial population of $\Pi$ for the intended blank. On $2\le a\le3$ use
$$
 t=a-2,\qquad f(a)=140t^3(1-t)^3,\qquad
 \beta=\pi/(4P_0),\qquad x(a)=\beta f(a).
$$
Extend $f$ by zero outside the interval. It joins with two continuous derivatives and has integral one. The matter law is
$$
 B(a)=\sqrt{u-\lambda_0 w x(a)^2},\qquad
 G(a)=(B(a)+x(a)K)^2,\qquad \lambda_0=0\ \text{or}\ 1.
$$
The optional scalar compensation uses a fixed design number $w$. The Hamiltonian is linear in the quantum state. It does not recalculate $w$ from the evolving state. Changing a blank without recalibration can change the mean. For odd $N$, $w=1$ independently of polarization. The uncompensated choice $\lambda_0=0$ needs no population calibration at all.

The dependence on $\sqrt u$ for several kinetic lines is an engineered coupling to that internal coefficient. It cannot be inferred from the common gravitational constraint alone. For a single kinetic line this factor is just a number. This example embeds a specified interaction in gravitating matter. It is not an entangling gate forced solely by gravity.

The positive square-root argument below gives
$$
 H_a=2P_0 B(a)+\frac{\pi}{2}f(a)K .
$$
All terms at different densities commute, hence $\widehat P$, $L$, $K$ and total bare excitation are conserved. Between scales 2 and $A$ the internal angle is $`g=(\pi/2)\int_2^A f\,da`$. The common factor on each kinetic line can change phase across lines but does not affect the internal answer. At every $A\ge3$ the comparison is complete and the pointers no longer evolve. Their persistence depends on having no other later internal interaction. Reset, further use and environmental stability are separate issues.

In a counterfactual family changing the gravitational coupling to $\kappa'$ while holding the material law, the expansion interval and the units fixed, $g$ is multiplied by $\sqrt{\kappa/\kappa'}$. For the fully enabled comparator with an equiprobable logical sign the success at and after scale 3 becomes
$$
 \frac12+\frac r2\sin^2\left(\frac\pi2\sqrt{\kappa/\kappa'}\right).
$$
For example at $\kappa'=4\kappa$ the advantage halves. An unknown internal gain confounds this test. At one line for the uncompensated law, linearizing the root in the material perturbation about $u$ gives the same coefficient of $K$ plus a term proportional to $\Pi$. The extra phase on that projector has no effect on the diagonal blanks here. Thus these record probabilities alone cannot verify the nonlinear root.

## 3. Why work and fluctuations have to be counted separately

The only switching variable in the action is the density. No external clock supplies coordinate-time work. The pressure formula and commutation with $\rho$ give
$$
 p=\frac{P_0}{3a^4}(G-aG'),\qquad
 \frac{d}{da}\langle a^3\rho\rangle=-3a^2\langle p\rangle .
$$
The pulse is generally not free of pressure work. The net endpoint comparison with an otherwise identical radiation background has zero extra energy after the pulse. During it, the matter in the two devices can have the same stress law even with opposite capacities to record a sign.

At a fixed kinetic line $u$, write $\Delta$ for standard deviation in the evolving state. For all values of the control setting $\theta$ one has

```math
 \begin{aligned}
 \langle G\rangle &= u+(1-\lambda_0)w x^2,\\
 (\Delta G)^2 &=4 B^2 x^2 w + x^4 w(1-w),\\
 \Delta H_a &= 2P_0 x\sqrt w,\qquad
 \int_2^3 \Delta H_a\,da = \frac{\pi}{2}\sqrt w .
 \end{aligned}
```

These follow from $\langle K\rangle=\langle K^3\rangle=0$ and $\langle K^2\rangle=\langle K^4\rangle=w$. The pressure spread follows the same rule. In $G-aG'$ the coefficient of $K$ is $2[Bx-a(Bx)']$ and that of $K^2$ is $x^2-2axx'$. Multiply their squares by $w$ and $w(1-w)$, respectively, add and restore the pressure prefactor squared. No mean substitution was made in the generator.

At $\lambda_0=1$ the **mean density and mean pressure equal those of the uncoupled radiation background at every scale**. The fluctuations generally differ from that background. They agree between the enabled and blind devices, including their full time correlations. Compensation can shift the mean generator relative to the radiation background because expectation and the square root do not commute. The common shift is the same in both devices.

For an initial superposition of kinetic lines, the unconditional generator variance adds the variance of $2P_0 B(a)$ over the prepared kinetic probabilities. The sharp minimum in [the cost result](Price.md) refers to the conditional variance at a line. An unresolved kinetic spread must be separated by calibration to compare with that minimum.

## 4. Pressure and positive-root certificate

The following bounds also work for the simultaneous independent interactions below with norm at most $N$, using $\lambda_0=0$ in that case. For the collective interaction the norm is at most one regardless of the pointer count. Write $M$ for either norm bound. On an eigenline $k$ put $q=B+x k$. For $M\ge1$ define

```math
 X=\beta M\,140/64,\qquad Y=\beta M\,3\cdot420,\qquad
 Z=\beta M\,9\cdot2520.
```

These follow from the maximum of $f$, the elementary derivative bounds $|f'|\le420$, $|f''|\le2520$ and $a\le3$. For the certified cases $X\le1/4$ and $2-2^{-20}\le u\le2+2^{-20}$. Thus $`1<q<3`$ since $u>25/16+1/16$ and $B\ge\sqrt{u-X^2}$. In particular taking the positive matrix root really returns $q$.

Differentiating $B^2=u-\lambda_0 w x^2$ gives $a|B'|\le XY$ and $a^2|B''|\le 2Y^2+XZ$, using $B>1$. It follows that
$$
 |G-u|\le5X,\qquad |aG'|\le12Y,\qquad
 |a^2G''|\le20Y^2+12Z.
$$
For the first inequality expand $q^2=u+2Bxk+x^2(k^2-\lambda_0w)$. For the last two use $|a q'|\le2Y$ and $|a^2q''|\le2Y^2+2Z$. The [rational calculation](../../../../papers/records-2026-12-25/Inside-R125/Root/check.py) checks that all three bounds are below $1/32$ through $M=1000$. The same conservative test fails at $10^6$. A failed sufficient estimate is not a physical instability proof.

On each eigenbranch $J=4G-aG'$, $B_1=4G-4aG'+a^2G''$ and $dp/d\rho=B_1/(3J)$. The bounds give $`0<G-aG'<3G`$ and $`0<B_1<3J`$ with $G,J>0$. This ensures positive density, $`0<p<\rho`$ and a positive subluminal barotropic derivative there. It does not analyze the full perturbation equations of an inhomogeneous quantum fluid. The large density and controlled phases are assumed realizable only within this model.

## 5. Three alternative restrictions

### No access to the kinetic register during writing

For the collective comparison take the simpler load

```math
 G=u+2\sqrt2\,x(a)K .
```

This law uses one constant coupling, with no squared interaction, compensation or kinetic dependence in that coupling. The bounds of Section 4 still hold, since the change and its first two scaled derivatives are bounded by $3X,3Y,3Z$. The proof of external indistinguishability is unchanged. The mean density and pressure again equal the uncoupled means. Calibration is now approximate.

On the active sector the rotation angle at completion is half the difference of the two phases,

```math
 \tilde g=P_0\int_2^3\big(\sqrt{u+2\sqrt2x}-\sqrt{u-2\sqrt2x}\big)\,da .
```

The accompanying scalar phase relative to the inactive sector does not change the pointer probabilities because there are initially no coherences between those sectors. By the mean value theorem the integrand including $P_0$ equals $(\pi/2)f(a)\sqrt{2}/\sqrt{u+\xi}$ with $`|\xi|\le2\sqrt2\,x<10^{-11}`$. For $v\ge1$, rationalization gives $|\sqrt2/\sqrt v-1|\le|2-v|/2$. Consequently
$$
 |\tilde g-\pi/2|\le\frac\pi4(2^{-20}+10^{-11})<7.5\times10^{-7}.
$$
The deficit in reversal probability on minus is below $5.625\times10^{-13}$ across the entire band. This illustrates that the device comparison survives a change of the matter law. The exact sharp-action construction still uses the calibrated root.

### A truly constant scale generator

Instead of a switched pulse, set $f=1$ throughout, including during the preparation and after the read. Initial data are specified at $a=2$. Then $G$ and the positive $H_a$ are strictly constant as operators. The conformal radiation energy $a^4\rho$ is conserved, and pressure is one third of density. Physical energy in the expanding cell still redshifts. The logical sign and the total Hamiltonian of this reduced evolution commute. A unit increase of scale completes the operation. After two units the active sector has acquired only a common minus sign and the pointers are back at their initial density matrices. The helper and pointer state has no coherence across the active boundary on these inputs.

This distinction is unavoidable in any finite, time-independent unitary model if the comparison must remain readable forever. Simultaneous approximation of its finitely many eigenphases returns the propagator arbitrarily close to the identity at arbitrarily late times. For example divide the torus of relative phases into smaller boxes and subtract two integer times in one box. Either the differences are unbounded along a sequence or some fixed difference is an exact period. A fixed late effect on initially sign-blind pointers then has worst-case success at most one half. Adding a density schedule changes the dynamics. The switched version conserves the constraint and obeys the work identity. It is not a counterexample for a constant generator.

### Bounded interaction order on the internal graph

Give each pointer an independent maximally mixed helper. Use the one-pointer $K_i$ of the main construction with a separate choice $\theta_i$ and set $K=\sum_i K_i$. For one pointer the active projector is identity. The terms commute because they are diagonal in the same logical sign and act on distinct remaining factors. Conditional on the sign, the outcome is a product of the corresponding individual operations. At full area each enabled pointer reverses on minus. Each disabled pointer stays unchanged. Any subset can be chosen.

Under partial expectation over the ready helpers and pointers the joint spectral probabilities are $2^{-N}$ times identity on the code. Thus the sum has the centered binomial law, with variance $N$. The entire external-process argument of the main text applies with that spectrum. With $\lambda_0=0$ the action spread is $\pi\sqrt N/2$. The physical density contains the square of the sum, including cross terms between pairs of comparisons. Interaction order per term is bounded independently of $N$ but the graph is not restricted to near neighbors. The corresponding norm bound grows as $N$. No claim of a fixed-range, fixed-capacity spatial implementation is implied.
