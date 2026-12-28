# Light on a fixed number of links

**Daniel John Murray · Bounded Observer · R312 · Local derivation for review**

[Guide](README.md) · [Calculation](light.py) · [Results](light.txt)

**Keeping the places fixed is insufficient.** In a free lattice Maxwell model, averaging the local clock-to-length ratio gives exactly zero at two derivatives. A finite wavelength still produces a small response. Two other positive averaging rules on the identical links give opposite nonzero coefficients with the Einstein ratio on the clock and isotropic squeeze probes. All three agree on uniform fields and on every linear perturbation of the Hamiltonian. The distinction is entirely in the second variation.

## 1. A test before choosing a lattice

Write the lapse $N=1+P$ and spatial length factor $a=1-Q$. Measure the quadratic vacuum energy per coordinate volume for a real Fourier mode of mean square one, with $P,Q$ also denoting its amplitudes. Subtract the response at zero wave number. With unit lattice spacing the proposed static Einstein term on these probes is

$$
 B |k|^2 (PQ-Q^2/2),\qquad B=1/(4\pi G).
$$

If the energy is unchanged whenever $N=a$ pointwise, the direction $P=-Q$ is exactly silent. The proposed term gives $-3B|k|^2Q^2/2$ there. Hence **exact conformal silence and this two-derivative form force $B=0$**. This applies to any number of states. With a uniform quadratic error bound $\eta |k|^2(P^2+Q^2)$ around the proposed term, exact silence implies $|B|\le4\eta/3$.

In a continuum metric $ds^2=N^2dt^2-a^2d\mathbf x^2$, the Maxwell Lagrangian density is $a|\dot A-\nabla A_0|^2/(2N)-N|\nabla\times A|^2/(2a)$. Taking the conjugate momentum gives the same multiplier $N/a$ on electric and magnetic energies, plus the Gauss constraint. A lattice may preserve that ratio pointwise before averaging or may first assign a lapse and a length to each cell. Those operations need not commute.

## 2. Fixed physical modes and a specified coupling

Take a periodic $L^3=V$ cubic lattice. Use real link potentials $A$, conjugate electric momenta $E$, and oriented face curls $C A$. With no charges impose zero divergence of $E$, remove gradients and omit harmonic modes by fixing zero flux and reducing the constant shifts. The resulting phase space uses the row space of $C$ for both coordinates and momenta. Take

```math
 H=\tfrac12\sum_{\rm links} w_c E_c^2+
   \tfrac12\sum_{\rm faces} w_c(CA)_c^2 .
```

For comparison, [Aoki, Kikukawa and Takemoto, equations (2.3), (2.4) and (2.9)](https://arxiv.org/pdf/2607.25332#page=6) give the link momentum, face field strength and Gauss constraint of a Villain theory. Here the model is the noncompact quadratic oscillator system just specified. No integer sectors, charges or changes in the number of links enter.

Average over the two vertices of a link or the four vertices of a face, writing the average as a bar. Use the same rule on every cell,

$$
 w_c(r,s)=
 \frac{\overline{Na^r}}{\overline{a^r}}
 \frac{1}{(\overline{a^s})^{1/s}},\qquad s\ne0.
$$

The first factor is a positively weighted lapse, the denominator of the second is a power mean of lengths. Every weight is positive for positive lengths and lapses, linear in the lapse and equal to $N/a$ on uniform fields. At $r=s=-1$ this is simply $\overline{N/a}$. At $r=0,s=1$ it is $\bar N/\bar a$. Both are exactly silent for $N=a$.

Let $`\mathrm{cov}_c(f,g)=\overline{fg}-\bar f\bar g`$. Expansion through quadratic order gives

```math
 \begin{aligned}
 w_c={}&1+\overline{P+Q}+\overline{PQ+Q^2}\\
      &-(r+1)\mathrm{cov}_c(P,Q)
       -\tfrac{s+1}{2}\mathrm{cov}_c(Q,Q)+O(3).
 \end{aligned}
```

The first-order coupling is identical even at nonzero wave number. The two covariances are direct source terms in the Hamiltonian, also called contact terms.

## 3. What the finite oscillator spectrum gives

Use phases at the centers of edges and faces. The curl is $i d(p)\times$ with $d_i(p)=2\sin(p_i/2)$, by differencing opposite edges. Thus $\omega_p=|d(p)|$ and there are two transverse oscillators for each nonzero reciprocal lattice momentum. The flat vacuum energy per site is $e_L=V^{-1}\sum_p\omega_p$. By cubic symmetry and oscillator equipartition each of the six terms per site contributes $e_L/6$.

Put $c_i=\cos(k_i/2)$. The link and face averages of a Fourier mode have diagonal multipliers $U_{ii}=c_i$ and $W_{ii}=c_jc_l$ for the other two directions $j,l$. The average within-cell variance is

$$
 D(k)=1-\tfrac16\mathrm{tr}(U^2+W^2)
     =|k|^2/8+O(|k|^4).
$$

Use a nonzero mode distinct from its negative. With the uniform quadratic energy $e_L(PQ+Q^2)$ removed, the exact second-order result per site is

$$
 \Delta E_2(k)=
 -R_L(k)(P+Q)^2
 -e_LD(k)\left((r+1)PQ+\tfrac{s+1}{2}Q^2\right).
$$

The second term follows immediately from the covariance expansion. To compute the first, let $q=k-p$ and skip zero frequencies. Write $n=d(p)/\omega_p$, $m=d(q)/\omega_q$, $\Pi_n=I-nn^\top$, $J_nv=n\times v$. Then

```math
 R_L(k)=\frac1{8V}\sum_p
 \frac{\omega_p\omega_q}{\omega_p+\omega_q}
 \left\|\Pi_n U\Pi_m+J_n^\top W J_m\right\|_F^2 .
```

Keep the lift $q=k-p$ in the sines. Moving a momentum by a reciprocal period also changes the center phases of the link and face components. Using the lift incorporates these signs without a separate boundary correction.

To verify the factors, in transverse polarizations $v,w$ the electric and magnetic creation coefficients at momentum $p$ are $i\sqrt{\omega_p/(2V)}v$ and $-i\sqrt{\omega_p/(2V)}J_nv$, respectively, with the center plane wave understood. The ordered pair coefficient per source Fourier amplitude is $-\sqrt{\omega_p\omega_q}/4$ times $v^\top Uw+(J_nv)^\top WJ_mw$. Summing the two bosonic contractions, including coincident modes, gives the factor $1/8$. The denominator is the excitation energy. The two opposite Fourier amplitudes of a normalized real mode have squared magnitudes summing to one. Neither the physical subspace nor the number of modes varies with the sources.

This is a fixed **mode** count. One can also compress the entire Hamiltonian to the vacuum, one-photon and two-photon sectors of the flat theory. This finite matrix has the same vacuum expansion through order two since the linear coupling creates at most two photons. The compression is global and does not furnish exact local canonical commutation relations in finite dimension.

## 4. The finite remainder and the limit

For the first axial mode $k=(2\pi/L,0,0)$ with $L>2$, the pair sum is strictly positive. For example take $p=(0,2\pi/L,0)$ and both polarizations in the third direction. The matrix element in parentheses above is $1-1/\sqrt2$.

Nevertheless, writing $\kappa=|k|$, along nonzero allowed modes tending to zero one has

$$
 R_L(k)=\frac{\kappa^4}{120\pi^2}\log(1/\kappa)+O(\kappa^4).
$$

Here are details of the estimate. With $U=W=I$ the transverse matrix has two diagonal entries $1+n\cdot m$ in frames formed from a common perpendicular and its cross products with $n,m$. Also $|d(p)+d(k-p)|\le\kappa$, so $1+n\cdot m=|n+m|^2/2$ is bounded by $2\kappa^2/\max(\omega_p,\omega_q)^2$. The averaging matrices differ from identity by $O(\kappa^2)$. In a centered momentum cube the region $|p|\le 4\kappa$ contributes $O(\kappa^4)$ by counting modes and using the frequency factor. The region away from the origin contributes $O(\kappa^4)$ by the preceding bounds.

In the intervening annulus put $u=|p|$ and $\mu=\hat p\cdot\hat k$. Taylor expansion of the unit vector $d(p)/|d(p)|$ gives

$$
 n+m=(I-\hat p\hat p^\top)k/u+O(\kappa u+\kappa^2/u^2).
$$

Thus the summand including $1/8$ but excluding $1/V$ equals

$$
 \frac{\kappa^4}{32u^3}(1-\mu^2)^2
 +O\left(\frac{\kappa^4}{u^3}(u^2+\kappa/u)\right).
$$

The error sums to $O(\kappa^4)$ by dyadic shells. Replacing the leading sum by its integral has the same error. On shells of radius $u$ its gradient is $O(\kappa^4/u^4)$, the mesh is $2\pi/L\le\kappa$, and boundary cells at the inner and outer radii also cost $O(\kappa^4)$. The angular mean is $8/15$ and the integration measure is $d^3p/(2\pi)^3$, giving the stated logarithm. This limit only uses weak sources, after taking the quadratic coefficient at each finite size.

## 5. Three different outcomes on the same fixed places

Let $e_\infty$ be the Brillouin-zone average of $\omega_p$, about $2.38760$. The rows give the limiting coefficients after dividing by $\kappa^2$.

| Rule $(r,s)$ | $P^2$ | $PQ$ | $Q^2$ | Interpretation on these probes |
|---|---:|---:|---:|---|
| $(-1,-1)$ | 0 | 0 | 0 | Average the ratio. No two-derivative response |
| $(0,1)$ | 0 | $-e_\infty/8$ | $-e_\infty/8$ | Ratio of averages. Conformal silence, wrong ratio |
| $(-3,1)$ | 0 | $+e_\infty/4$ | $-e_\infty/8$ | Inverse-volume weighted lapse, attractive sign |
| $(1,-3)$ | 0 | $-e_\infty/4$ | $+e_\infty/8$ | Opposite sign |

In fact $s=-r-2$ gives the Einstein ratio whenever the mixed coefficient is nonzero and the mean is defined. Both nonzero examples sacrifice exact conformal silence. They fit only two scalar controls. No coordinate symmetry or gravitational dynamics follows. A different subtraction that removes the full cell-dependent vacuum expectation of the quadratic coupling also removes both contact slopes. The table consistently subtracts only the homogeneous response.

The [replay](light.txt) compares the formula with 48 evaluations using a separate computation by diagonalizing the weighted electric and curl matrices on their physical subspace. At $L=256$ the mixed coefficient at the first axial mode is about $-0.0000062$ for the averaged ratio and $+0.59686$ for inverse-volume weighting. The result singles out a missing assumption about how a clock and a length are assigned to each link and face. Counting places alone cannot supply that assumption.
