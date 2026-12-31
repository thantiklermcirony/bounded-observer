# What if the preparation and symmetry are imperfect?

**R496 · [Main result](Uniform.md) · [Synthetic test](window.py) · [Transcript](window.txt)**

## With an error bound over the entire orbit

Keep the signal, catalyst, allowed group and constants in the main paper. Use the trace distance $D_{\rm tr}$. Suppose an actual input $\xi$ is within $\epsilon$ of the specified product $\rho\otimes c$. Let the actual channel be $\Psi$ with output $\omega=\Psi(\xi)$. Write $T_t$ for conjugation by the joint time evolution and assume

$$
\sup_{t\in\mathbb R}D_{\rm tr}(\Psi(T_t\xi),T_t\Psi(\xi))\le\eta .
$$

Only one orbit is needed. With $\Delta=\epsilon+\eta$ and $\delta=D_{\rm tr}(\omega_C,c)$, every gap forbidden by the specified $\rho$ satisfies

```math
\|\Pi_a\omega_S\Pi_b\|_1\le
\min\left\{\tfrac12,\ \Delta+4\sqrt A\,(\delta+\Delta)^{1/L}\right\}.
```

Indeed average $T_{-t}\Psi T_t$ from 0 to $R$ and take $R\to\infty$. In finite dimensions each matrix coefficient is a finite exponential sum. Averaging removes every nonzero frequency. The limit $\Phi$ is a covariant channel by closedness and translation invariance of the limiting average. At $\xi$ it differs from $\Psi$ in output trace distance by at most $\eta$. Contractivity gives $D_{\rm tr}(\Phi(\rho\otimes c),\omega)\le\Delta$. The comparison output therefore has return error at most $\delta+\Delta$.

To compare the signal blocks, apply the two-level readout of the main proof to their **difference**, using its singular vectors. The resulting two-level difference is Hermitian and traceless. Its trace distance contribution is at least the magnitude of its off-diagonal entry, equal here to the trace norm of the block difference. Contractivity bounds this by $\Delta$. The triangle inequality and the main result finish the proof. If the return error was measured against $\xi_C$ instead of $c$, add $\epsilon$ to that error before using the formula.

This statement also accommodates a small amount of coherence outside a proposed group in the preparation, provided the input has a specified nearby product model. It cannot determine the actual integer group from noisy measurements.

## A finite observation window leaves a loophole

Take a two-level system with energies $0,h$ for $h>0$, no nontrivial catalyst, ground-state input, and the channel which always prepares $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The return error is zero and the forbidden output block has norm $1/2$. Yet the covariance defect along the input orbit on $|t|\le T$ obeys

$$
\sup_{|t|\le T}|\sin(ht/2)|\le hT/2.
$$

At fixed $T$, take $h\downarrow0$ through positive gaps. The finite-window defect vanishes in the limit while the forbidden block stays maximal. At $t=\pi/h$ the defect is one. This disproves the proposed replacement of the all-time condition by a fixed observation window with a uniform vanishing bound independent of the energies. A rate using spectral spacing or a longer observation schedule is a different question.
