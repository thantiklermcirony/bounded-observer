[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Mask/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# An unknown pressure law can hide the entire density history

[R115](../README.md) · [Earlier inversion](../../Inside-R114/Replay/README.md) · [Clocks](../../Inside-R114/History/README.md) · [Matter and gravity](../../Inside-R113/Material/README.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R115/Mask/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R115/Mask/results.txt)

**Result.** Keep the clock mechanism, its mean gravitational load, the launch geometry and even the initial waves fixed. Allow a separate comoving material to have an unknown isotropic equation of state. For every coupling $0\le\eta\le12$ there is such a material giving the same proper-time history of density as the zero-coupling model throughout $0\le s\le0.115$. The spatially varying wave has strictly positive energy. The construction works uniformly for sufficiently small fractions of energy in that wave.

Consequently **all** readings of the form $`\int q(s(t))\,dt`$ on this interval agree, including the whole family of early thresholds, for a fixed total clock load. Even a perfect recording of $s(t)$ cannot distinguish the models. This does not cover a sensor that also measures pressure, composition, field amplitudes or directional stretches.

The additional material is a fixed density law with no prescribed time dependence. Its energy is $C^{3,1}$ across the clock cutoff, meaning its third derivative is Lipschitz. Its own pressure and sound speed are continuous there. If one insists on a $C^\infty$ additional material, **every preselected finite family** of density integrals can still be matched exactly. Section 5 explains the distinction.

## 1. A strictly stable starting material

Use proper time $t$, $V=abc=6e^s$, $\theta=\dot s=\sum H_i$, $H_a=\dot a/a$ and similarly for $b,c$. Primes denote $d/ds$. The common reference energy per coordinate volume is

$$
u_0(s)=d+g(s)+\mu\lambda B(f_1+f_2),\qquad
g(s)=c_g e^{-ws},\qquad d=\mu(1-2\lambda B)-c_g .
$$

Take $\mu=1/1000$, $\lambda=1/2$, $B=1/4096$, $c_g=\mu/2$, $w=1/3$ and $`f_j=(1-s/w_j)_+^2`$ at $w_1=1/20,\ w_2=23/200$. Part of the resting mass now supplies pressure. The launch energy remains $u_0(0)=\mu$. Both models use the same active clocks. Their rates can also be split as in R114 while preserving the total expectation and its density derivative.

For any comoving energy $u$ let $r=u/V$, $p=-u'/V$. Then $r'=-(r+p)$ and

$$
\frac p r=-\frac{u'}u,\qquad c_s^2=\frac{dp}{dr}=\frac{u''-u'}{u-u'} .
$$

For $g$ both ratios are $w$. For the total $u_0$, each is strictly between zero and one at every finite $s$, using both one-sided values of $c_s^2$ at a cutoff. Indeed $-u_0'>0$ and $u_0''-u_0'>0$. Put $J=w_1^{-2}+w_2^{-2}$. Completing squares gives $f_j+f_j'\ge-w_j^{-2}$, and $f_j''\le2w_j^{-2}$. Hence

$$
u_0+u_0'\ge d-\mu\lambda BJ>0,\qquad
u_0-u_0''\ge d-2\mu\lambda BJ>0.38\mu .
$$

These are strict local energy and sound-speed inequalities. They do not establish nonlinear stability of arbitrary inhomogeneous fluids.

## 2. Prescribe the history, solve for the material

Use the paired fields of R114 with $\kappa=3/2$, $C=1/5$, $q^2=1/96$, $F=e^{-\phi}$, $P=\dot\phi$, $L=a^{-2}$. Normalize each mode $x_j$ to zero position and unit velocity at launch. Its actual amplitude is $v_j x_j$. Set

$$
K=\sum v_j^2\dot x_j^2,\qquad W=b^{-2}\sum k_j^2 v_j^2 x_j^2,\qquad
D=\eta LW,\qquad m=(1+D)P .
$$

The scalar equations and the spatial Ricci sources are

```math
\begin{aligned}
\dot F&=-PF,\qquad \dot Y=q/(VF),\\
\dot m&=-\theta m-F(\dot Y^2+K-W-q^2L)/2,\\
\ddot x_j&=(P-\theta)\dot x_j-(1-\eta LP^2/F)(k_j/b)^2x_j,\\
(S_a,S_b,S_c)&=((C+Fq^2)L,\ FW,\ DP^2),\qquad S=\sum S_i,\\
\dot H_i+\theta H_i&=\kappa(S_i+G/2),\qquad G=r-p=(u+u')/V .
\end{aligned}
```

Fix $(a,b,c)=(2,\sqrt3,\sqrt3)$, $(H_a,H_b,H_c)=(607/1920,1/12,1/12)$, $F=1/3$, $P=3/20$ at launch. Take $K_0=89/6000$. These data satisfy the Hamiltonian constraint. Give fraction $\varepsilon>0$ of $K_0$ to $k=1$ and the rest to $k=0$. Superscript ref below denotes the evolution with $u_0,\eta=0$.

Prescribe $\theta(s)=\theta^{\rm ref}(s)$. Evolve the rival fields and rates with $d/ds=\theta^{-1}d/dt$ using

$$
G=G^{\rm ref}-\frac23(S-S^{\rm ref}),\qquad
u=u_0+e,\qquad e'+e=-\frac23 V(S-S^{\rm ref}),\qquad e(0)=0 .
$$

The first equation is the trace solved for the isotropic source. The last integrates that source into an energy law. Both are explicit since $S$ contains no material derivatives. Summing the rates gives $(\sum H_i-\theta)'=-(\sum H_i-\theta)$, so the prescribed expansion is exactly the geometrical expansion. Also

```math
e(s)=-\frac23 e^{-s}\int_0^s e^\sigma V(\sigma)
  [S(\sigma)-S^{\rm ref}(\sigma)]\,d\sigma .
```

This defines a function of the local density coordinate $`s=-\log(n/n_*)`$ along the monotone trajectory. After constructing it, supply $g+e$ as the rival's gas energy. In the ordinary forward equations no reference trajectory, timing rule or signal from the clocks is required. The gas can be a separate comoving species whose conserved density has the same fractional dilution. The law is tuned to this particular launch.

The momentum constraints vanish for the paired fields. The material obeys continuity identically. For

$$
\rho=\frac{u}{V}+\frac12\left[mP+F(\dot Y^2+K+W+q^2L)+CL\right],
$$

the Hamiltonian residual $H_aH_b+H_bH_c+H_cH_a-\kappa\rho$ has proper-time derivative $-2\theta$ times itself by the spatial equations and total energy conservation. It vanishes initially because $e(0)=0$. Thus the construction satisfies the remaining Einstein equation. Forward uniqueness gives the same $t(s)=\int_0^s d\sigma/\theta(\sigma)$, hence the same $s(t)$ on the full interval.

## 3. Why the inequalities persist throughout the interval

First take $\varepsilon=0$. Then $W=0$ identically. The normalized $k=1$ oscillator still has a regular equation but zero weight. Every $\eta$ has the reference background and $e=0$.

The zero-coupling reference remains regular up to $s=w_2$. All $VH_i$ are nondecreasing because $G>0$ and $S_i\ge0$, giving $\theta\ge\theta(0)e^{-s}$. Each scale is positive and bounded at bounded $s$. The time Ricci equation gives $\dot\theta\le-\theta^2/3$ since $P^2+F(\dot Y^2+K)+(r+3p)/2\ge0$. The constraint bounds the energy and $P$, keeping $F$ positive. The normalized oscillators have bounded linear coefficients on this finite time interval. These bounds also apply to the zero-weight reference used for continuation.

In the prescribed system all denominators stay away from zero near these solutions. The normalized vector field is locally Lipschitz in the states and smooth in the weight $\varepsilon$, including at zero. The two gate breakpoints are fixed in $s$. Continuous dependence on each closed subinterval, or the integral inequality on the whole interval, gives uniform proximity to the zero-weight family as $\varepsilon\to0$. Compactness of $[0,12]$ gives one sufficiently small positive range for **all** couplings. In particular $S-S^{\rm ref}$ and its first derivative are uniformly $O(\varepsilon)$, including the common limit at a cutoff. Therefore

$$
e=O(\varepsilon),\qquad e'=O(\varepsilon),\qquad
e''=e-\tfrac23 V(S-S^{\rm ref})'=O(\varepsilon).
$$

On the compact interval $g$ and $u_0$ have strict margins in all four tests $-u'>0$, $u+u'>0$, $u''-u'>0$, $u-u''>0$. Both $g+e$ and $u_0+e$ retain them, including both one-sided sound speeds of the total. This is a uniform existence argument. It gives no optimized excitation range.

## 4. Exactly where the material must differ

Use $\Delta$ for rival minus reference and put $E=LP^2$. Let $W_2=\ddot W(0)=2\sum k_j^2v_j^2/b_0^2>0$. The launches agree in $S$ and $\dot S$ because $W=\dot W=0$. The trace forces $e(0)=e'(0)=e''(0)=0$. At fixed waves $\Delta\ddot S=\eta E_0 W_2$, so the first necessary change is

$$
\boxed{e'''(0)=-\frac{2V_0}{3\theta_0^2}\eta E_0 W_2 .}
$$

If the spectral weights are unknown, the effect can be delayed one more order. Keep $K_0$ fixed but replace the rival's excited fraction by $\varepsilon F_0/(F_0+\eta E_0)$. This preserves $\ddot S$ and $e'''(0)=0$. The previous existence proof still works. The [launch calculation](../../Inside-R114/Replay/README.md) uses only matched lower material derivatives at this order. With all factors evaluated at launch it gives

$$
\mathcal D=F(3\dot E+Fq^2PL^2)+3FPE<0,\qquad
\Delta S_t^{(3)}=\frac{\eta\mathcal D W_2}{F+\eta E},
\qquad e^{(4)}(0)=-\frac{2V_0}{3\theta_0^3}\Delta S_t^{(3)} .
$$

Here $W_2$ is the reference value, $\dot P=-\theta P-FK/2$ and $\dot E=2LP(\dot P-H_aP)$. Indeed $\ddot S$ equality forces the stated ratio of the two $\ddot W$ values. With that ratio the third proper-time derivative differs for every $\eta>0$. Under these launch assumptions the fourth density derivative of the material cannot also agree.

## 5. Regularity and an exact result for smooth gas laws

The clock energies are $C^{1,1}$ and piecewise analytic. Thus $\theta$ is $C^{1,1}$. Subtract $\theta/3$ from each rate. The remaining variables $Z$ (shear, inverse squared scales, $F,m$, positions and velocities) obey

$$
Z'=\mathsf a(Z,s)+\mathsf b(Z,s)/\theta,\qquad S=\Psi(Z)
$$

with smooth functions. In particular $(H_i-\theta/3)'=-(H_i-\theta/3)+\kappa(S_i-S/3)/\theta$. Therefore $Z,S$ are $C^{2,1}$ and $e$ is $C^{3,1}$, piecewise analytic. Extend the two outer analytic branches a short distance past the endpoints, then use a smooth compactly supported cutoff equal to one on the observed interval. The extended correction remains $O(\varepsilon)$ in $C^2$ by the same continuation argument on fixed short collars. Outside the collars take $e=0$. This gives a separate gas law with strict margins at every finite density.

At the interior cutoff, brackets denoting right limit minus left limit, set $\mathcal B=\Psi_Z\mathsf b$. Differentiating the trace and the gas equation gives

```math
[\theta'']=\frac{3\kappa}{2V\theta}[u_0''],\qquad
[e^{(4)}]=\frac{2V}{3\theta^2}\Delta\mathcal B\,[\theta''] .
```

The clock switch can thus leave a higher-derivative feature in the inferred gas law even though its pressure and sound speed have no jump. The numerical examples below show a nonzero jump estimate. We do not infer an exact $C^\infty$ continuum match for the literal clock rates. With a smooth common aggregate clock law and the same strict margins the continuum construction itself is smooth.

### Arbitrary finite lists can still be matched exactly with a smooth additional gas

Fix any finite collection of bounded measurable kernels $q_i(s)$ on $[0,w_2]$ and readings $`\int q_i(s)\,dt`$. Remove linear dependencies up to equality almost everywhere. Hold the common clock load fixed. Consider the forward map from gas corrections to these readings near the exact match just constructed, keeping the launch unchanged.

Use the new state variable

$$
z=\theta^2-3\kappa u/V,\qquad z'=-2z+2\kappa S,\qquad
\theta=(z+3\kappa u/V)^{1/2}.
$$

The trace gives the second equation directly. Together with $Z$ this removes **all** derivatives of the material law from the forward equations. For an interior variation $v(s)$ of the gas energy, the linearized state starts from zero. Variation of constants gives the duration response

```math
\delta(1/\theta)(s)=A(s)v(s)+\int_0^s K(s,\sigma)v(\sigma)\,d\sigma,\qquad
A(s)=-\frac{3\kappa}{2V\theta^3}.
```

Here $K(s,\sigma)$ denotes a bounded response kernel, distinct from the wave kinetic energy. The absolute value of $A$ has a positive minimum. If a linear combination $q$ of the retained kernels annihilated the response for every smooth compactly supported interior $v$, changing integration order would give

```math
A(\sigma)q(\sigma)+\int_\sigma^{w_2}q(s)K(s,\sigma)\,ds=0
\quad\text{almost everywhere}.
```

Reverse Grönwall forces $q=0$. Thus the derivative onto the finite reading vector is surjective already on smooth interior variations. Select as many such directions as independent readings, giving an invertible square derivative.

Smooth the extended $e$ near its interior cutoff, leaving the launch and outer branches untouched. The approximants converge in $C^2$ by local mollification. The forward map is continuously differentiable in this norm on the fixed-launch subspace by the smooth state dependence above. Apply the implicit function theorem with the approximating law as parameter and the coefficients of the selected directions as unknowns. For every sufficiently close approximant, small coefficients restore the **exact** original readings. These corrections are smooth, can be taken to vanish near the launch, and preserve the strict margins. The final rival can depend on the chosen list. This argument does not replace an infinite family by a finite one.

## Replay

Run **python -B check.py** using the standard library. The exact checks cover the launch constraint, energy margins and both first mismatch orders. The numerical test puts one percent of $K_0$ in $k=1$, uses $\eta=1,6,12$ and tests both weight choices. A first pass constructs a table of $e,e'$ on the prescribed history. A second pass evolves the rival freely, using only cubic Hermite interpolation of that material table. It also runs without the correction. The transcript compares elapsed times and the $a$ expansion rate and estimates the fourth-derivative jump. These are floating-point mesh diagnostics, separate from the small-excitation and smooth finite-list proofs. No empirical calibration of an actual material is claimed.
