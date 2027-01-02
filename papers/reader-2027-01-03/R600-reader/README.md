# How a noiseless reader can report the wrong gas

**R600 supplement · Exact spatial sampling in the linear model · Local review**

[Question](../Where-we-stand-R600.md) · [Ratio test](../Draft-R600/Ratio.md) · [Reader filter](../Draft-R600/Room.md) · [Code](reader.py) · [Checks](reader.txt) · [Supporting arithmetic](Rows.lean)

## 1. A false positive with no added noise

Use the normalized complex drive in [Transverse](../Draft-R600/Transverse.md), exactly perpendicular to the twist axis, and isolate its transverse Fourier component. The resolved action of the material has axial harmonics $2n$ per twist of length $\pi$. Apply the observation operator of Room **once**, including the axial cell average. The free momentum drive enters directly. Only the readout is filtered. For the three target harmonics $n=0,\pm2$, the transverse transfer is common. Relative to the central line each shifted line receives the additional weight

```math
 W=(1-4/500)\,\frac{\sin(\pi/250)}{\pi/250}.
```

The triangle is the positive averaging multiplier. The sine factor is the average over a cell of width $\pi/500$ centered at the specified point. An origin shift cancels in the gain-independent quotient. Both sidebands have identical positive attenuation.

Suppose the gas has bias $-1/3$. In the long-wave limit the true ratio is between 229.925384 and 229.925447. With uncorrected reception the reported ratio lies strictly between **228.07997 and 228.08006**. The acceptance rule allowing 0.1% error per magnitude at exact alignment assigns that value uniquely to **bias 0**. Even the equal-sideband and phase tests pass. Common-gain cancellation cannot remove different gains at different spatial frequencies.

Divide the measured ratio by $W$ before applying the cuts. This repairs the noiseless example. A direct action measurement that has no such filter should use its own transfer function. The [script](reader.py) uses the outward integer coefficient intervals and rational Taylor bounds on the sine factor. No wave propagation or data fitting enters this check.

## 2. Exactly how many rows?

For this question allow arbitrary nuisance signals in every retained harmonic. The 500 complex row readings $y_j$ at $z_j=\pi j/500$ represent two real linear drives. Their Fourier support after filtering is $-249\le n\le249$. Every vector obeying
$$
 \sum_{j=0}^{499}(-1)^j y_j=0
$$
can occur in this signal class. The 499 Fourier columns are independent by orthogonality and each has nonzero transfer. More restrictive dynamics could reduce the required sample count.

**Result.** Exactly 498 individual rows suffice in the best arrangement. The two omitted rows must be opposite, at $a$ and $a+250$ modulo 500. Any 499 rows suffice if the missing one cannot be chosen.

To see necessity, vary just two missing readings by $(-1)^j$ at one and $-(-1)^k$ at the other. The alternating sum is unchanged. For every target coefficient to be unaffected, the Fourier weight divided by the alternating sign must agree at these two rows for $n=0,2,-2$. If $d=k-j$ is in $1,\ldots,499$, that requires $250d,248d,252d$ to be multiples of 500. Subtraction requires $2d$ to be a multiple of 500. Only $d=250$ works. A third omission cannot be opposite to both others. This is an indistinguishability argument for arbitrary reconstruction, including adaptive queries on the all-zero input.

For sufficiency, subtract a multiple of the known zero alternating sum from each coefficient. Use the weights
$$
 w_{nj}=\frac{e^{-2\pi i n j/500}-(-1)^{j-a}e^{-2\pi i n a/500}}{500}.
$$
Both omitted weights are zero. The remaining weighted sum is exactly the desired coefficient of the filtered signal. The check enumerates all 124,750 pairs by integer arithmetic, then tests all 750 valid reconstructions on a synthetic input containing the entire 499-mode band.

## 3. Cost of errors

By orthogonality the squared norm of the weights is $2/500$. Cauchy–Schwarz bounds the sum of absolute weights by $\sqrt2$. Divide all readings by the common transverse transfer and drive gain for this error budget. A complex error of at most $6.50\times10^{-9}$ per retained row then perturbs each coefficient by less than $9.2\times10^{-9}$. The limiting central magnitude exceeds $9.2\times10^{-6}$ and the attenuated shifted magnitudes exceed $0.00213$. Thus readout error alone fits the 0.1% budget. With unknown gain this is a requirement in normalized units. Any finite-wavelength error, nonlinear effects or calibration uncertainty must share the budget. The estimate supplies no admissible finite wavelength.

## Reproduce

Keep the sibling Draft-R600 folder. Run Python 3.11 with assertions enabled and Lean 4.37.0-rc2. Only the Python standard library and Lean's own modules are needed.

    python -B reader.py
    lean -DwarningAsError=true Rows.lean

Compare with [reader.txt](reader.txt) and [Rows-log.txt](Rows-log.txt). The supplementary Lean statements check the integer congruences, third-row obstruction and error-budget arithmetic. The signal model and Fourier reconstruction are argued above.
