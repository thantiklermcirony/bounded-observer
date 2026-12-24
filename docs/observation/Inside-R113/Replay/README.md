[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R113/Replay/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two good fits can disagree about the interaction

[R113](../README.md) · [Underlying field equations](../../Inside-R112/Equations/README.md) · [Independent solver](../../../../papers/observation-2026-12-24/Inside-R113/Replay/check.py) · [Run transcript](../../../../papers/observation-2026-12-24/Inside-R113/Replay/results.txt)

**A synthetic failure of the dust approximation.** Suppose the two stored numbers are $0.03481088736$ and $0.08094212038$, each with absolute tolerance $10^{-10}$ in model units. These launches both reproduce them to within $4\times10^{-12}$ in the proper-time integration.

| Gravitating material | Coupling $\eta$ | Initial offset $\xi$ | Early register $J_1$ | Late register $J_2$ |
|---|---:|---:|---:|---:|
| Active fluid | 0.07593 | 0 | 0.034810887357931 | 0.080942120377005 |
| Dust approximation | 0 | −0.00000010374 | 0.034810887358002 | 0.080942120377155 |

The two calculations start with the same material energy. Dust keeps that energy constant per comoving volume and treats the readings as passive sums. This comparison isolates the effect of omitting the energy release and its pressure. It does not construct a powered dust detector or establish equality of the two solutions at infinite precision.

## What was integrated

Keep the seven physical wave amplitudes $u_n$ and velocities of R112 with $\nu=0.1$. Evolve proper time $t$, three logarithmic stretch ratios, the three rates, $\phi$ and $P=\dot\phi$ directly. Use the R112 positive launch root, shifted to maintain the Hamiltonian constraint,

$$
H_c(0)=1/12+\xi,\qquad
P(0)^2=217/9000+\tfrac43(607/1920+1/12)\xi .
$$

All other launches are fixed, with $0\le\eta\le12$ and $|\xi|\le0.00005$. The scalar equation uses

$$
\dot P=-\theta P-\frac{P\dot D+F(\dot Y^2+K-W-q^2/a^2)/2}{1+D}.
$$

Let $s=\log(V/6)$, $w_1=0.05$, $w_2=0.115$, $`f_j=(1-s/w_j)_+^2`$ and $u=\mu[1+B(f_1+f_2-2)]$, with $\mu=0.001$. The active calculation uses $B=1/4096$. Setting $B=0$ defines the dust calculation. The material satisfies

$$
\rho_m=u/V,\qquad p_m=-u_s/V,\qquad
\dot\rho_m=-\theta(\rho_m+p_m).
$$

Each spatial Ricci source acquires $\kappa(\rho_m-p_m)/2=3(u+u_s)/(4V)$ in place of the old dust term. On expansion $p_m/\rho_m\le 2B(1/w_1+1/w_2)/(1-2B)<0.015$. The total fraction released is only $2B=1/2048$ in the active calculation. Pressure contributes immediately even though the starting energies coincide.

The solver accumulates $\dot J_j=f_j$, $J_j(0)=0$, stopping and restarting at each $s=w_j$. It continues the sampled launches to $t=0.32$ to check that both registers stay fixed. The fit uses only the two registers. The crossing times in the transcript are diagnostics.

## Three ways to test the inference

**Lose the early register.** With the active fluid, the late reading at $(\eta,\xi)=(12,0)$ can be matched numerically at $(0,0.0000179584362)$, where the offset is rounded. The late residual at the computed root is below $2\times10^{-14}$. The early reading there is lower by $1.1453\times10^{-6}$.

**Keep both registers but change the material law.** At the active launch $(6,0)$ the readings exceed the passive calculation at the same parameters by about 83 and 341 tolerance units. Allow both parameters to move. Four Newton steps from $(5,0)$ give the following fits. Offsets are added to the active readings in units of $10^{-10}$.

| Added offsets | Active fit $\eta$ | Active fit $\xi$ | Dust fit $\eta$ | Dust fit $\xi$ |
|---|---:|---:|---:|---:|
| $(0,0)$ | 6.000000 | 0 | 5.931005 | $-1.04510\times10^{-7}$ |
| $(1,-1)$ | 6.001506 | $-1.642\times10^{-9}$ | 5.932513 | $-1.06153\times10^{-7}$ |
| $(-1,1)$ | 5.998494 | $1.642\times10^{-9}$ | 5.929497 | $-1.02868\times10^{-7}$ |

The script checks all four sign corners and the centre. Before rounding, both fits at each target leave residuals below $10^{-13}$ on a finer integration. A small residual alone misses the systematic error.

**Allow uncertain calibration.** Write $\lambda=4096B$, let $J=(J_1,J_2)$ and $M=\partial J/\partial(\eta,\xi)$. At any interior launch where $M$ is invertible, the implicit function theorem gives an exact local curve of parameters preserving both readings as the calibration varies,

$$
\frac{d}{d\lambda}\binom{\eta}{\xi}=-M^{-1}\partial_\lambda J.
$$

The smooth branch flows and transverse crossing times make the parameter map differentiable. This formula treats $\lambda$ as an additional adjustable parameter. At $(6,0,1)$ the numerical slope is approximately $(0.068956,1.04515\times10^{-7})$. The local result is conditional on nonsingularity. It makes no claim of continuation to $\lambda=0$.

## Independent numerical checks

Run **python -B check.py** with NumPy and SciPy. The solver uses DOP853 in proper time with separate smooth equations on each side of a trigger. For first derivatives it applies a complex step to the parameters and keeps the unperturbed crossing times fixed. The omitted first-order change at an internal crossing is the difference of the two vector fields times the crossing-time change, which vanishes because both $f_j$ and its first derivative vanish at cutoff. At the final event the terminal contribution to each register is also zero. Direct central differences with events recomputed agree within $10^{-5}$ relative at three interior launches.

Across 15 sampled launches the determinant ranges from about $-1.73\times10^{-8}$ to $-1.42\times10^{-8}$. The checks sample the Hamiltonian residual below $10^{-12}$, compare the stored integrals with separate quadrature to $2\times10^{-14}$, and reduce the maximum time step from 0.006 to 0.0025. These are floating-point diagnostics. They cannot certify the full parameter rectangle. The tolerance is a synthetic error budget, with no claim of experimental attainability.
