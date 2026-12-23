# Directly following the wave around the circle

**R69 · Daniel John Murray · Bounded Observer programme**  
[Contact intervals](../Contact/README.md) · [Homogeneous feedback](../Stress/README.md) · [Direct propagation](check.py) · [Transcript](results.txt)

The [contact calculation](../Contact/README.md) follows a moving wave profile and bounds what dispersion can change. Here we independently evolve the four complex amplitudes on the circle using the square-root energy of each periodic mode. The Hamiltonian and the stress change with the calculated metric. The pointer couples at departure as well as on return.

**Numerical result.** The minus probability is about 0.526625 when the contact strength follows the central speed and about 0.526385 when it stays fixed. Both agree with the analytical enclosures. Reversing the sign of the interaction gives a more sensitive test. A symmetry makes that change invisible to linear transport on the same geometry. Full dispersion appears to break the symmetry at about three parts per billion in absolute probability. We derive the first variation and check its scale separately below. The sign difference remains a numerical lead.

## 1. What was evolved

Use [the source equations](../Stress/README.md) and [the contact launch](../Contact/README.md) with periodic relative position $\xi$, dimensionless time $s$, $P=2^{34}$, $w=1/64$, $d=1/128$ and excitation and pointer both prepared in $|+\rangle$. The contact generator is $u(a)b_w(\xi)\pi S/2$, with $S$ the interchange of the two qubits. We advance from launch through $s=1$, including intervals far from contact.

Choose the integer $n_0$ nearest to $P/(2\pi)$. Remove only the periodic carrier $\exp(2\pi i n_0\xi)$. Compute $2\pi n_0-P$ in high precision and keep the residual launch phase. The envelope grid then carries momenta $q=2\pi(n_0+k)$ near $P$ even though $P$ itself is not a Fourier eigenvalue. Subtract the scalar central energy $E_c$ and rationalize each energy difference before forming phases. For the free stress use the same subtraction of $K_c$ and the exact difference of $q^2/(a^2 h)$ for each mass. Restore the central contributions for the metric.

Each step uses a midstep scale estimate, half a free evolution in momentum space, the full position-space contact and another half free step. The contact exponential is $`\cos\theta\,I-i\sin\theta\,S`$. The code uses unitary Fourier transforms. Position sampling of the potential introduces aliasing at finite resolution. The pressure includes $-\partial_{\log a}u$ times the expectation of the common contact operator. That expectation is unchanged during the contact substep. For the remaining source terms use the average of the incoming and outgoing Fourier populations and advance the metric by a second-order midpoint update. We integrate both directional expansion rates, without projecting the numerical solution onto the Einstein constraint.

The readout is the squared norm of the difference of pointer amplitudes divided by two, summed over both excitation labels and all modes. No localization or successful transfer is required to count a run. The script uses no reference trajectory or target probability in the primary solver. It compares with the separately supplied enclosures only after completing the runs.

## 2. Refinement and controls

| Fourier modes | Time steps | Speed-weighted | Fixed strength |
|---:|---:|---:|---:|
| 512 | 2,048 | 0.526622325 | 0.526383098 |
| 1,024 | 2,048 | 0.526623025 | 0.526383776 |
| 2,048 | 2,048 | 0.526623027 | 0.526383778 |
| 4,096 | 2,048 | 0.526623027 | 0.526383778 |
| 2,048 | 4,096 | 0.526624220 | 0.526384957 |
| 2,048 | 8,192 | 0.526624518 | 0.526385251 |

At 2,048 modes, doubling the step count reduces the successive changes by a factor near four. Cancelling an assumed leading squared-step error gives estimates 0.526624617 and 0.526385349. Those extra digits help diagnose the solver. They are not rigorous precision claims. The pointer is already slightly disturbed on departure. In the speed-weighted run it reads about 0.00000914 at $s=1/4$, 0.428773 at $s=7/8$ and 0.526625 at $s=15/16$.

All time-grid samples in $0.91\le s\le1$ fall in their respective analytical intervals. At 2,048 modes their spread is below $10^{-11}$. This small spread measures stability after the interaction and says little about the time-step bias accumulated **during** the interaction. With the mass gap set to zero or with the coupling turned off, the minus probability vanishes to numerical precision.

The script checks the norm, high-mode population, Einstein constraint and work identity at 128 times per run. In particular it compares the change in $\langle H-E_c\rangle$ with the midpoint integral of $-A\langle K-K_c\rangle$. The largest sampled discrepancy for the speed-weighted case falls from 0.1573 to 0.002453 in dimensionless energy as the step count increases from 1,024 to 8,192. The constraint alone would have been a weak check because the two large central energies dominate the source.

## 3. A sign reversal that separates transport from dispersion

Consider the two signs $\sigma=\pm1$ of the **entire** contact, including departure. For this argument hold the geometry common to both. Strip the carrier $e^{iP\xi}$ analytically, retaining its twisted envelope boundary condition, and translate to $`y=\xi-\int_0^s v(a(r))\,dr`$. Let $Z$ act on the excitation qubit with eigenvalues $1,-1$, let $F$ exchange the basis vectors of a single qubit and let $\mathcal C$ be complex conjugation followed by $F\otimes F$. In this frame the transport Hamiltonian consists of a real coefficient times $Z$ and the real contact $\sigma u b_w\pi S/2$. The conjugation sends $Z$ to $-Z$ and leaves $S$ invariant. Because it also reverses $i$, it sends the positive-sign transport equation to the negative-sign equation. The initial envelope and the minus pointer projector are invariant. Hence the transport probabilities agree exactly. This comparison acts on the compactly supported envelope within its moving chart.

For the next term set $\lambda=1/P$, $D_y=-i\partial_y$ and $r=a^{-2}$. The kinetic correction to transport is $\lambda R_1+o(\lambda)$ on twice differentiable packets, where
$$
 R_1=\frac r2\left[
 \frac{(D_y-5Z)^2}{(1+r)^{3/2}}+
 \frac{(2D_y+5Z)^2}{(4+r)^{3/2}}\right].
$$
This follows by taking the second directional derivative of $\sqrt{m^2+r q^2}$ at $(m,q)=(1,1),(2,1)$ with mass increments $5Z,-5Z$ and momentum increment $D_y$. Both $D_y$ and $Z$ reverse under $\mathcal C$, so $R_1$ is **even**. For transport state $\psi_\sigma$ and its first variation $\eta_\sigma$,
$$
 i\partial_s\eta_\sigma=H_{{\rm tr},\sigma}\eta_\sigma+R_1\psi_\sigma,\qquad
 \eta_\sigma(0)=0.
$$
The same conjugation now gives $\eta_-=-\mathcal C\eta_+$. Thus, with $\Pi$ the minus pointer projector, the difference of positive and negative coupling probabilities at $s=1$ has first term

```math
 4\lambda\,\mathrm{Re}\langle\Pi\psi_+(1),\Pi\eta_+(1)\rangle .
```

For clarity, the expansion can be taken along a sequence increasing $P$ by integer multiples of $2\pi$ at fixed metric, preserving the envelope boundary twist. After subtracting the linear translation, the rescaled kinetic remainder divided by $\lambda$ converges mode by mode to $R_1$ and is bounded by a constant times $1+|D_y|^2$ by the mass Hessian bound. Transport preserves $H^2$ since the contact has bounded weak second spatial derivative. Dominated convergence and the integrated residual therefore give strong convergence of the propagators on $H^2$ and by density on $L^2$. Applying the same integral formula to the difference quotient gives the variation equation. Transport and its first variation preserve the original compact support in the moving chart, so complex conjugation of the boundary twist poses no problem at those two orders. No exact conjugation symmetry of the dispersed finite-$`P`$ packet is assumed.

## 4. A second numerical route to the small difference

The [script](check.py) separately solves the cold metric and the inhomogeneous variation equation for the speed-weighted contact. This calculation uses centred spatial differences on the moving launch window and the same transport rotation for the wave and its variation, with a midpoint insertion of $R_1\psi$. It never subtracts two nearly equal probabilities. At 128, 256 and 512 spatial subdivisions, with eight times as many time steps, the estimated coefficient of $1/P$ is 49.77170, 49.75400 and 49.74960. At the specified $P$ the last gives **$2.8958\times10^{-9}$**.

Direct sign reversal on the common cold metric at 2,048 modes and steps gives about $2.90\times10^{-9}$ with square-root dispersion and a residual of $5.37\times10^{-13}$ with linear transport. With feedback restored, the direct difference moves from $5.23\times10^{-8}$ at 512 modes to about $2.90\times10^{-9}$ at 2,048 and 4,096 modes. This is an example where a coarse simulation retains a convincing main answer and misstates a smaller effect by more than a factor of ten.

The comparison suggests a way to suppress the common transport response. The small signed result is well inside the error budget of the separate analytical enclosures. Neither the nonzero coefficient nor the finite-$`P`$ sign difference has a rigorous numerical lower bound here. The simulations and the variation equation are checks of a model. They contain no measured data.

Run **python -B check.py** with NumPy and SciPy. [The transcript](results.txt) records the deterministic checks and diagnostics.
