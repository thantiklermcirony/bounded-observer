# One internal bit can expose the difference

**Daniel John Murray · The Bounded Observer · R189 · Stationary comparison**

[Guide](README.md) · [Setup and sharp energy threshold](Budget.md) · [Independent launch test](Scan.md) · [Density limit](Density.md)

The simplest version uses **one extra bit**. Its two values set two different loads. Can the bit remain in their equal superposition while the entire apparatus has one conserved energy? There is no separate run for the second load. The bit is part of a single time-independent operator.

| Quantity | Constraint on the ring | Positive clock with the same two loads |
|---|---:|---:|
| Probability of the plus result at exact energy | 1 is attainable | At most 0.90 |
| Probability in the specified density window | Above 0.99998 is attainable | Below 0.901 |

The positive ceiling is uniform over all stationary preparations, unequal weights, hidden multiplicities and phases. The target values are existence results. Preparing the target and measuring the effect are separate requirements.

## 1. A stationary bit

Use the [two matter labels](Budget.md), $t_0=0$, $t_1=1/2$. Set

$$
 \mathbb H=I_{\rm bit}\otimes[(h\oplus h)+M]+|1\rangle\langle1|\otimes Q/2.
$$

The constraint version $\mathbb C$ uses $-p^2/(2A)$ instead of $h$. The bit has no other Hamiltonian. All its loading energy is included. Let $S=|+\rangle\langle+|\otimes I$, where $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. We compare its probability at the stipulated energy, tracing over **every other degree of freedom**. On the ring $|+\rangle\Psi$ is a zero eigenvector of $\mathbb C$. The added energy annihilates this vector. Hence $S$ is certain there.

Consider an arbitrary normalized eigenvector $(u_0,u_1)$ of $\mathbb H$ at $E=15/4$. The components need not be normalized separately. Take the matrix element of the difference of the two stationary equations. The common self-adjoint operator cancels exactly, so

$$
 0=\langle u_0,(H_1-H_0)u_1\rangle
   =\tfrac12\langle Qu_0,Qu_1\rangle
$$

where $H_i$ abbreviates $H_{t_i}$. The two parts of the clock outside the desired record are orthogonal. The remaining overlap must pass through $F$. By [the energy bound](Budget.md), $`\|Fu_i\|^2\le(4/5)\|u_i\|^2`$. Therefore

```math
 \Pr(+)=\tfrac12+\mathrm{Re}\,\langle u_0,u_1\rangle
 \le\tfrac12+\tfrac12(\|Fu_0\|^2+\|Fu_1\|^2)
 \le \boxed{9/10}.
```

The same is true of mixtures. No lower bound on the occupancy of either bit value is assumed. For $n$ distinct settings in the allowed interval, $Qu_i$ are pairwise orthogonal. The equal-superposition probability is bounded by

```math
 \frac{\|\sum_i Fu_i\|^2+\sum_i\|Qu_i\|^2}{n}
 \le\frac45+\frac{1}{5n}.
```

This uses the same Hamiltonian, with the setting operator diagonal in an $n$-dimensional register. The result is independent of the number of internal clock channels.

## 2. Finite precision

Write $`r_i=\|(H_i-E)u_i\|`$, $`a_i=\|u_i\|`$, $\sum a_i^2=1$ and $\sum r_i^2\le\epsilon^2$. The homogeneous form of the row estimate gives

```math
 \sum_i\|Fu_i\|^2\le4/5+\sum_i a_i r_i\le4/5+\epsilon .
```

For the pair, $|\langle Qu_0,Qu_1\rangle|\le2(a_0r_1+a_1r_0)\le2\epsilon$. Thus

$$
 \Pr(+)\le 9/10+5\epsilon/2 .
$$

At $\epsilon=1/4096$ this is below 0.901. A bounded error in the full comparison operator can again be added to the residual. This includes a weak term mixing the bit values. An unrestricted change of the hidden clock between settings removes the cancellation.

On the [density half-line](Density.md) use the same selector with the specified larger diagonal entries and budget. The second row is unchanged. Put the normalized packet in the plus bit. Its residual is below $10^{-6}$. Its projection into the constraint window has squared norm above $1-(4096/10^6)^2$. Normalize that projection. The probability of $S$ on the resulting vector is at least this large by its overlap with the original plus vector. This proves existence above 0.99998 inside the actual window. It supplies neither an exact square-integrable zero mode on the half-line nor a preparation procedure.

## 3. The assumption about reading a bit

The raw bit effect need not commute with the full controlled load. On an exact stationary subspace use its compression as in [Budget](Budget.md). This is a well-defined energy-invariant effect and admits a degenerate memory dilation. For a window the ordinary effect describes a read at a specified event. Coherences between different exact energies need not survive an unmarked long wait. [A scattering detector](Readout.md) can instead approximate the read using a static interaction and calibrated incident energies. A test using only launches and spectral weight is given [separately](Scan.md).

The hypothesis requires the **same** clock for both values, a known floor, and the stipulated selector coupling. At budget 5 the positive clock in Budget copies the plus state exactly. A hidden controller that reacts to the selector can undo the obstruction. Merely observing that an ordinary qubit interferes in a laboratory is not a test of these assumptions.

There is no conflict with the [fixed-energy record theorem](Static.md). That theorem compares two functions of one fixed charge. Here the two descriptions have different joint energy subspaces. The bit tests which correlations fit inside those subspaces.
