[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/Effect.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# Certified packet effects

Daniel John Murray · R305 · 27 December 2026 UTC

[Guide](README.md) · [Body and integer beat](Ring.md) · [Timing](Delay.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R305/effect.py)

For the first eight individual count choices, `exact_effects()` returns eight pairs $(R_t,I_t)$ of integer matrices in the same order as the input labels of [Ring](Ring.md). With $Q=10^{30}$ the resulting Hermitian matrices satisfy

```math
\left\|\frac{R_t+iI_t}{Q}-E_t\right\|_{\rm op}<4\cdot10^{-20}
\qquad(1\le t\le8).
```

Here $E_t$ is the exact click effect with no earlier count. Use the identity minus the returned matrix for the complementary effect with the same error. Near a zero eigenvalue an approximant need not itself be positive.

## Arithmetic

The calculation uses the integer beat from Ring. A product divides each part of each entry by $Q$ and takes the floor, exactly as in that calculation. To do this quickly, represent an integer by six digits in base $B=10^6$, with the leading digit signed and all digit magnitudes below $B$. Convolve the real and imaginary parts. The sum of absolute products contributing to one coefficient of either part is below

$$
2\cdot6\cdot70 B^2=8.4\cdot10^{14}.
$$

A carry of magnitude at most $10^9$ preserves that same carry bound at the next position. All intermediate coefficients fit in signed 64-bit arithmetic. Euclidean division propagates carries from low to high, so dropping five digits divides by $B^5=Q$ with flooring even for negative values. Conversion back to ordinary integers uses arbitrary precision. The replay also compares signed examples to direct multiplication.

## Accumulated error

Write $\delta=2\cdot10^{-21}$ for the beat error from Ring and $r=140/Q$ for the operator error from rounding one matrix product. The latter follows from the Frobenius norm since each dimension is at most 70. At the chosen count, take the occupied rows of the beat, then form their Gram matrix. Its error is at most $(2+\delta)\delta+r$.

On prepending an earlier beat, form the block matrix $C$ of restricted effects described in [Timing](Delay.md). Compression, relabeling and taking a direct sum propagate at most the largest sector error $e$. The exact $C$ is a contraction. Conjugation by the approximate beat with two rounded multiplications therefore gives

$$
e_{\rm next}\le (1+\delta)^2 e+(2+\delta)\delta+(2+\delta)r .
$$

The code omits only sectors with weight below $\max(0,4-j)$ after $j$ beats, since at most one unit can leave per beat. Descending weight order keeps the lower-weight input available until used. At the end taking the Hermitian part cannot increase error against the true effect. Rounding its entries symmetrically adds at most $r$. Including the initial Gram computation and at most seven earlier beats gives the uniform bound

$$
8(1+\delta)^{14}(2+\delta)(\delta+r)+r < 4\cdot10^{-20}.
$$

This controls the effect matrices. A claimed game value also needs bounds on the recovery and adversarial witnesses.
