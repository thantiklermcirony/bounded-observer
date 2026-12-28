# Why separate rulers leave a residual

**Daniel John Murray · Bounded Observer · R314 · Mathematical argument for review**

[Guide](README.md) · [Detailed spectrum](Metric.md) · [Independent calculation](rods.py) · [Results](rods.txt) · [Algebra](Rods.lean)

One might try to fix the [clock and shape test](Null.md) by letting links and faces weight their clocks differently. There is a check that ignores the clock weights altogether. Hold every clock fixed and squeeze first along the modulation and then across it. The mixed response should vanish for a coordinate change. It is strictly positive in the whole class below.

## 1. Which freedoms remain?

Use the same free fixed lattice of light, physical mode space, homogeneous subtraction and axial profiles as [Metric](Metric.md). Each term of orientation $i$ has multiplier

```math
 N_*\, A_i^2/(A_1 A_2 A_3).
```

Each $A_j$ is a twice differentiable mean of the lengths in direction $j$ at that cell's vertices. It returns $a_j$ for constant inputs. Its first derivative at equal inputs weights each vertex equally. For example this follows from symmetry under the reflections of the cell, which act transitively on its vertices. Require that when all lapses are one, $`N_*`$ remains one throughout.

Links and faces can use different means. Parallel and transverse directions can use different means. The crucial restriction is that at fixed lapse each effective length depends on its own direction only. The Hamiltonian has no other variation. This class and that in [Null](Null.md) overlap but neither generally contains the other.

Relative to arithmetic averaging, changing these means leaves every first spatial variation fixed. In the direct second variation only a sum of separate squares in $q_j$ can change. The difference of the first derivatives is zero and each inner mean has zero mixed derivative between distinct directions. The outer multiplier consequently has identical mixed derivatives. The intermediate-state response is fixed by the common first spatial derivatives. Thus the coefficient of $xy$ for $x=q_1,y=q_2$ is exactly the same for all such means, even before taking the limit.

## 2. The sign without a numerical integral

Take $v=2\sin(p_1/2)$, $c=\cos(p_1/2)$, $r=4\sin^2(p_2/2)+4\sin^2(p_3/2)$, $u=\sqrt{v^2+r}$. Brackets are the normalized Brillouin-zone integral. Use $e=\langle u\rangle$ and the integrals $J,K,M$ in [Metric §4](Metric.md). By the exact polarization formula there, the limiting coefficient after division by squared wave number is

$$
 [xy]=\frac e{24}+\frac J8-\frac{K+10M}{16}.
$$

There is a cancellation hidden here. The periodic derivative of $v c r^2/u^5$ has zero average. The function is bounded near the origin, so the boundary contribution of a deleted small ball vanishes. Since $(vc)'=c^2-v^2/4$, this gives

$$
 5M=J-\tfrac14 Z,\qquad Z=\left\langle\frac{v^2 r^2}{u^5}\right\rangle .
$$

By cubic symmetry $\langle r/u\rangle=2e/3$, and $K=\langle r^2/u^3\rangle$. Hence

$$
 \boxed{[xy]=
 \left\langle\frac{v^2r}{16u^3}\left(1+\frac r{2u^2}\right)\right\rangle
 \ge\frac{1}{2(\sqrt{12})^3}>0 .}
$$

Indeed $u\le\sqrt{12}$ and $\langle v^2 r\rangle=2\cdot4=8$. Values at the zero mode can be assigned by continuity in the final integrand. The integral is about $0.034016$. The simple lower bound is about $0.012028$. Either value is incompatible with the required zero for every value and sign of the Einstein coefficient.

## 3. What a repair must change

At fixed flat dispersion and first derivatives, any added contribution must provide at least the opposite mixed term. A Hamiltonian modified solely through separate directional length means cannot do so. A coupling involving transverse lengths in a longitudinal readout, modified spatial sampling, a change in available modes or further sectors could change this argument. The calculation does not choose among them. In particular it does not license inserting a cancelling term and counting its coefficient as a prediction.

The [Lean file](Rods.lean) checks algebraic reductions under their integral relations. The [independent replay](rods.py) compares the nonnegative integrand with the original moment combination and checks how changes of the directional means affect the true finite oscillator energy.

**Numerical qualification.** The positive integral gives 0.034016868 on a 512-point grid per direction. Our initial guess that the difference between the two quadratures would be below $0.06/L^2$ failed. The measured coefficient is near 0.0702. The report retains that diagnostic and checks the convergence under grid doubling. The integration by parts is exact for the integral. It was never an identity of the two finite midpoint sums.
