[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The cost of making the observer local

[Guide](README.md) · [Action](Geometry.md) · [Record](Test.md) · [Mode check](../../collection/Local-Clock/recoil.py)

There are two distinct costs. The classical model needs material support. Its quantum point-probe realization has finite energy but a divergent bare momentum variance during a pulse. A finite neighbourhood removes the latter divergence for a particular composite momentum observable. It does not supply a quantum spacetime metric.

## 1. Classical stress in the marked geometry

Use smooth classical multiplets on the compact time collar of [Geometry](Geometry.md). Their norm is conserved pointwise. For the indicated linear field couplings the classical force on each wave is bounded by the multiplet density times bounded functions of area. The wave integral on characteristics therefore bounds the fields and first derivatives throughout a finite collar. Differentiating the internal equation gives a linear inhomogeneous equation for the first spatial derivatives, with bounded coefficients and source. Higher regularity propagates by repetition up to the smoothness of the prescribed pulses. This reasoning concerns smooth data, with no claim of a bound uniform in compression to a delta function.

For the apparatus sector alone $T_{tt}=T_{xx}=0$ while $T_{tx}=j_x$ on the base. The two null contractions are $\pm2j_x$. One is negative wherever momentum density is nonzero. The symmetry-reduced equations remain consistent, but the apparatus alone violates the null energy condition there.

One can ask a more modest existence question. Can a complete **classical** support material obey the dominant energy condition on the whole specified history without changing the measured wave equations? In the marked ansatz let $E_R,E_P$ denote the matter variation densities per unit base volume. For the apparatus the $R$ variation is

```math
 \nabla_a j^a-2\nabla_a(V_m\nabla^aR)+(\nabla R)^2\partial_R V_m
 =e^{-2\sigma}\big(\partial_x j_x+\partial_P V_m\,P_t+
 \partial_\chi V_m\,\chi_t\big).
```

Here $\partial_R V_m$ holds the fields fixed and the internal equation cancels the time derivatives of $\psi$ in $\partial_t V_m$. The $P$ variation gives $-e^{-2\sigma}\partial_P V_m$. A variation of the two transverse lengths gives $p_y+p_z=2E_R$ and $p_y-p_z=2E_P/R$ for physical orthonormal transverse stresses before the common rescaling below.

Include the scalar $\chi$. Multiply all orthonormal four-dimensional components by the same positive factor $e^{2\sigma}$. Call the rescaled base energy, longitudinal pressure and cross component $\epsilon,p_x,F$. Then
$$
 \epsilon=p_x=(\chi_t^2+\chi_x^2)/2,\quad F=\chi_t\chi_x+j_x/R,
$$
$$
 p_{y,z}=(\chi_t^2-\chi_x^2)/2+\partial_x j_x+
  \partial_P V_m P_t+\partial_\chi V_m\chi_t\mp\partial_P V_m/R.
$$
As a separate option add a base scalar with action $-\frac12\int\sqrt{-\gamma}(\nabla\xi)^2$. Use the same projected lift and volume convention as for the apparatus, with no factor of $R$ in the base action. The homogeneous solution $`\xi=\sqrt{2D}\,t`$ adds $D/R$ to $\epsilon,p_x$ and zero to the other displayed components. It preserves the base trace equation, adds $D/2$ to $\sigma_t$ and leaves $\sigma_x$ unchanged. Its reduced energy is independent of the other fields. It changes proper times. There is no assumption that its gravitational cost is small.

Take $D>\sup R(|F|+\max(|p_y|,|p_z|))$ over the entire collar. This is finite for the fixed classical preparation. Then $\epsilon_{\rm new}>|F|$, and a longitudinal boost diagonalizes the base block to equal energy and longitudinal pressure $\sqrt{\epsilon_{\rm new}^2-F^2}$, at least the absolute transverse pressures. Thus the **total** classical matter satisfies the dominant energy condition there. This adds material, does not make the original apparatus ordinary matter, and gives no quantum energy inequality. The scalar is optional and absent from the quantum calculation.

## 2. Finite energy, infinite bare second moment

Consider a single nonzero control branch with smooth real drive $h(t)$, initially and finally flat to first order. Let $q_n(t)$ be the driven classical displacement of field mode $n$, $p_n=\dot q_n$. At fixed detector position $d$,
$$
 \ddot q_n+(n^2+\mu^2)q_n=h(t)e^{-ind}/\sqrt{2\pi}.
$$
It has zero initial data. The mode equations or integration by parts in the retarded integral give

```math
 q_n=\frac{h(t)e^{-ind}}{\sqrt{2\pi}\,n^2}+O(|n|^{-3}),\qquad p_n=O(|n|^{-2}).
```

For instance subtract the displayed leading term. The new drive is $-(h''+\mu^2 h)e^{-ind}/(\sqrt{2\pi}n^2)$ and the data remain zero. Integrating it against the sine kernel costs another $1/|n|$, while the cosine kernel is bounded. The bounded potential term can be absorbed by the same integral estimate as in Test §3 for large $|n|$.

The coherent excitation energy $\frac12\sum_n (|p_n|^2+(n^2+\mu^2)|q_n|^2)$ is finite even mid-pulse. At finite cutoff the lower bound from completing the square for the instantaneous interaction is the free ground energy shifted down by at most
$$
 \frac{h(t)^2}{4\pi}\sum_{n\in\mathbb Z}\frac{1}{n^2+\mu^2(t)} .
$$
This shift is finite including the zero mode, which may be costly. For several simultaneous forces use the sum of absolute drive strengths in place of $|h|$. This is a relative energy statement. Vacuum energy subtraction and the existence of a propagator do not make the equal-time point field a bounded operator.

For positive and negative frequencies use the complex amplitudes $(|n|q_n+i p_n)/\sqrt{2|n|}$. Free evolution back to the initial Gaussian frame is a rotation plus a uniformly $O(|n|^{-1})$ correction on these amplitudes. Translating the position differentiates its phase by $-in$. The squared norm of the differentiated coherent label, summed through cutoff $N$, is consequently
$$
 \frac{h(t)^2}{2\pi}\sum_{n=1}^N\frac1n+O(1).
$$
This is the coherent state's momentum variance contribution (equivalently the squared derivative perpendicular to its ray). It also obstructs a finite bare detector momentum variance in the position representation. Smooth relative position probability does not remove the divergence. It disappears once the pulse ends. Total translations are preserved exactly as a symmetry of the propagator.

## 3. Include a finite patch of field in the momentum reading

Fix any radius $`0<r<\pi`$. Take a smooth even cutoff equal to one near zero and vanishing outside $(-r,r)$. Multiply it by $-|x|/2$ to define a periodic function $K$, so $-K''=\delta_0+g$ with smooth $g$ away from the origin and zero near it. Define fluctuation variables in a control branch by
$$
 Z_{\rm rem}=Z-h(t)K(x-d),\qquad
 \Pi_{\rm rem}=\Pi-h'(t)K(x-d).
$$
This is a time-dependent Weyl change of variables at fixed $d$. The difference is supported in the patch. Both shifts have finite one-particle norm since $K_n=1/(\sqrt{2\pi}n^2)+O(|n|^{-k})$ for every fixed $k$ as $|n|\to\infty$. The remaining source is precisely

```math
 - (h''+\mu^2h)K(x-d)-h\,g(x-d).
```

The delta force cancels. The remaining displacement has $q_n^{\rm rem}=O(|n|^{-3})$, $p_n^{\rm rem}=O(|n|^{-2})$, giving a summable differentiated label of squared size $O(|n|^{-3})$ per mode. The phase derivative of the change of variables is also finite on this branch. Its products of shifted labels with one differentiated label decay as $O(n^{-2})$ or faster. At the pulse endpoints the transform is the identity. It commutes with simultaneous translations and can be controlled on the diagonal internal labels.

Precisely, if $U$ subtracts these displacements from states, assign the probe the self-adjoint observable $U^\dagger i\partial_d U$ on the pulled-back domain. Acting on the driven preparation it has finite second moment for any fixed nonzero patch, including the smooth packet derivative. One must conjugate the whole operator, since differentiating the patch displacement by itself fails in the limit. At finite cutoff the extra term is the derivative of a Weyl displacement, an integral of field variables with the translated patch derivatives and a scalar phase. The definition in the limit is by unitary conjugation. Other pulses can be treated by summing the patch shifts on each commuting branch. Completed pulses have summable derivatives and the finite internal gates form finite superpositions. Total momentum is unchanged. This is a choice of how to include near-field momentum in a subsystem. The bare variance still diverges. No instantaneous joint measurement of an extended patch or pointwise quantum stress tensor has been built.

[The check](../../collection/Local-Clock/recoil.txt) uses a massless example with $h(t)=1-\cos t$ over $[0,2\pi]$ at time $\pi$. Suppressing the common spatial phase and $1/\sqrt{2\pi}$ gives $q_n=2/n^2$ for odd $n$ and $2/(n^2-1)$ for even $n>0$. Only the resonant pair has nonzero velocity, $p_1=\pi/2$. At $2\pi$ only the resonant velocity $-\pi$ remains for nonzero frequencies. The compact patch is $`K=(r-|x|)_+^3/(6r^2)`$ with $`-K''=\delta_0-(r-|x|)_+/r^2`$. Its Fourier coefficient is $(1-\mathrm{sinc}^2(nr/2))/(\sqrt{2\pi}n^2)$ for $n\ne0$. This patch has lower smoothness than the general construction but the Fourier error is still $O(n^{-4})$. Zero modes do not contribute to spatial derivatives. The logged energies omit their finite contribution.
