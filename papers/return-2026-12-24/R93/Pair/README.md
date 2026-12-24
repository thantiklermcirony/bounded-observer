# Two clock readings from one particle

[Overview](../README.md) · [Why this metric?](../Metric/README.md) · [Photon test](../Escape/README.md) · [Lean](Pair.lean) · [Log](Lean-log.txt) · [Code](check.py) · [Results](results.txt)

A material element carries two internal orientations. An observer can compare them without knowing the reference orientation. In a free quantum realization the comparison produces two proper frequencies. Their ratio remembers which of the [R91 calibration systems](../../R91/Frame/README.md) supplied the kinetic energy.

## 1. State the bridge

R91 examines infinitesimal calibrations that commute with a completed transfer. It assumes a single central reference, interchangeable complementary directions and a joint probe. With its control hypotheses the real four-mode and complex three-mode cases survive. This construction concerns internal states. It does not count physical space dimensions.

Take two distinguishable identical free rotors on one material element, with the R91 return cost as their kinetic metric. Write the coordinate on the cover as $U=e^{i\theta}S$ with $S\in SU(2)$. For $`S=\cos\beta+i\sin\beta\,\widehat d\cdot\sigma`$ use the unit three-sphere metric $d\Omega_3^2=\tfrac12\mathrm{tr}(dS^\dagger dS)$. The real embedding has trace cost $d\theta^2+d\Omega_3^2$. The complex embedding sends $U$ to $[U\oplus1]$ in the projective unitary group on three modes. Centering its generator gives $2d\theta^2/9+2d\Omega_3^2/3$. Absorb the overall coefficient into the inertia. Thus

$$
ds^2_{\rm int}=d\theta^2/\lambda+d\Omega_3^2,\qquad
\lambda_{\rm real}=1,\quad\lambda_{\rm complex}=3.
$$

For a metric and material current as in [Pressure](../Pressure/README.md), use the action

```math
\int\sqrt{-g}\left[-\Lambda+n\left(-m_0+\frac I2\sum_{r=1}^2
(\dot\theta_r^2/\lambda+\|\dot S_r\|^2)\right)\right]d^4x .
```

A dot is the derivative along the unit velocity $U^\mu$ of the current. The common use of the letter $U$ for a group element and the spacetime velocity has no physical significance. We assume $m_0\ge0$, fixed $I>0$, $\hbar=c=1$, and no spatial gradient energy, potential or cross inertia. Particle number has a microscopic normalization. Independent label-dependent changes of the zero of either rotor are symmetries of the free action. A comparison couples the two and needs its own physical implementation.

This action is an explicit choice. [Dilution](../Dilution/README.md) motivates the absence of spatial transport in the scalar fluid class. It does not classify media with several rotors. The [mechanical cost assumption](../Metric/README.md) and the existence of this particle are independent of that theorem.

Each element moves on a geodesic of its internal metric in proper time. Varying the spacetime metric gives the free stress $`n(m_0+I\sum_r\|\dot U_r\|^2_{\rm int}/2)U_\mu U_\nu-\Lambda g_{\mu\nu}`$. The coefficient per element is constant, so this is geodesic dust up to caustics. The quantum use here is an internal spectral quantization followed by a single-stream approximation to the motion of free massive particles in a supplied geometry. We have no quantum theory of their metric.

## 2. Quantize the relative observation

Assume single-valued scalar wavefunctions and the free Hamiltonian $m_0-(\Delta_1+\Delta_2)/(2I)$ with the indicated Laplace–Beltrami operators. A common left calibration leaves $V=U_1^\dagger U_2$ fixed. A common right calibration conjugates $V$. Restrict to wavefunctions invariant under both, hence class functions of $V=e^{i\theta}S$. For a function of $V$, varying either rotor at fixed other one gives the same Laplacian on $V$ because translation and inversion are isometries. This gives the factor of two in the sum.

The coordinates $(\theta+\pi,-S)$ and $(\theta,S)$ agree. In the complex case the embedding is faithful. If real endpoint signs are identified, also require invariance under $V\mapsto -V$. For a mode $e^{ik\theta}\chi_\ell(S)$ with $\chi_\ell=\sin((\ell+1)\beta)/\sin\beta$, integer $k$ and $\ell\ge0$, the first identification requires $k+\ell$ even, the second requires even $k$. The radial Laplacian $`\partial_\beta^2+2\cot\beta\,\partial_\beta`$ has eigenvalue $-\ell(\ell+2)$ by differentiating the sine quotient with its regular pole limits. See also [three-sphere eigenmodes](https://arxiv.org/abs/math/0401153). The free relative masses are

$$
M_{k,\ell}=m_0+I^{-1}[\lambda k^2+\ell(\ell+2)] .
$$

Work in the sector common to both cases, even $k,\ell$ and odd under exchange $V\mapsto V^{-1}$. Such a preparation and the preservation of these symmetries are assumptions. They prevent a change of the chosen ground under the probes below. With $k=2j$ take

$$
\psi_{j,\ell}=\sqrt2\sin(2j\theta)\chi_\ell,\qquad j=1,2,\ldots,\quad \ell=0,2,\ldots.
$$

These are orthonormal with $d\theta/(2\pi)$ on a full turn and $`2\sin^2\beta\,d\beta/\pi`$ on $[0,\pi]$. In particular the ground $G=(j,\ell)=(1,0)$ of this sector has mass $m=m_0+4\lambda/I$. The full rotor space also contains a constant mode of mass $m_0$.

## 3. Two ways of looking at the same comparison

Use the invariant scalar observables

```math
O_A=\Re\det V=\cos(2\theta),\qquad
O_B=|\mathrm{tr}\, V|^2-1=4\cos^2\beta-1=\chi_2(S).
```

Exactly $O_A G=A/2$ and $O_B G=B$, with $A=(2,0)$ and $B=(1,2)$ in the $(j,\ell)$ notation. Multiplication in the other direction follows from $\cos 2\theta\sin 2j\theta=(\sin 2(j+1)\theta+\sin 2(j-1)\theta)/2$ and $\chi_2^2=\chi_0+\chi_2+\chi_4$. Thus the only lower state reached in one application from either preparation is $G$. The accessible gaps are

$$
a=M_A-m=12\lambda/I,\qquad b=M_B-m=8/I,\qquad
\boxed{a/b=3\lambda/2},\qquad m\ge a/3.
$$

Prepare $(G+A)/\sqrt2$ and measure $O_A$, or $(G+B)/\sqrt2$ and measure $O_B$. Their expectations at proper time $\tau$ are $\cos(a\tau)/2$ and $1/2+\cos(b\tau)$ respectively. Pure eigenstates alone do not show this oscillation. In an expanding geometry the rate is local and constant, unlike the [earlier conformally locked case](../../R92/Rotor/README.md). The frequencies are genuine energy differences. The scale $I^{-1}$ remains free.

The [checks](results.txt) integrate 42 modes on the cover, test both selection rules and evolve both superpositions. Giving the central motion an independent inertia can produce a ratio of 3, outside both proposed values. This counterexample preserves the group. Replacing $N$ independent elements by a single rigid unit with inertia $NI$ would divide all gaps by $N$. The product of independent clocks instead keeps each local gap. A microscopic choice of element matters.

## 4. Scope

The group index is internal. All three levels here are **spacetime scalars**. The [emission calculation](../Escape/README.md) adds a weak scalar transition and propagating photons. Interactions can shift levels, prepare mixtures or disturb the stream. Coherent superpositions of masses can also entangle the internal and motional states. Exact oscillations use one prescribed trajectory and negligible backreaction, as distinct from a full [relativistic quantum clock calculation](https://arxiv.org/abs/2209.07638).

Lean checks the assumed spectrum's sector minimum, gaps, two trigonometric identities and a combined mean-energy test importing the recoil bounds. The reconstruction of the group, quantization, phase space and tracer identification are separate.
