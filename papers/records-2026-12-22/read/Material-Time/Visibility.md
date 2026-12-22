[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Visibility.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When does the clock actually leave a visible record?

[Guide](README.md) · [Joint evolution](Quantization.md) · [Mode sums](Noise.md) · [Adapt the detector](Weak.md) · [Prepare the incoming modes](Cost.md)

## 1. From quantum evolution to click probabilities

Use $Q$ for the selected position, and $L_{N,H}$ for the integrated incoming fluctuation from the metric and active clock. At fixed $H,N$ in the small-$`x`$ limit let $`r=d_{N,H}/d_*`$ and $`\lambda=\sqrt\eta/(x^2d_*)`$. Scale both detector branches of [Pointer](Pointer.md) by $\theta/2$, where $\theta$ is a fixed positive pulse area. The proof in [Quantization](Quantization.md) works unchanged. The complex overlap read by the register on signal input $j$ becomes

```math
 \chi_j(\theta)=e^{-i\theta/2}\,
 \langle e^{i\theta r Q^2}\rangle_j\,
 \langle e^{i\theta\lambda L_{N,H}}\rangle .
 \tag{1}
```

This uses independent signal and complementary inputs. A click at phase $\varphi$ has probability $(1+\mathrm{Re}(e^{-i\varphi}\chi_j))/2$. Equation (1) follows from the relative unitary. Neither a classical draw of the global $Q$ nor an initial measurement of the clock appears in the dynamics.

For a centred Gaussian complementary state with variance $V$ for $L_{N,H}$ write $z=\rho^2 V$ with $\rho=|\lambda|$. The last factor is $\exp(-\theta^2 z/2)$. In particular, for predicting a single reading one can use the distribution of $rQ^2-1/2$ with independent normal noise of variance $z$. This distributional equivalence answers a limited question. It does not represent successive measurements on the disturbed device by independent classical draws.

## 2. The two comparisons

Use number state one and the fair mixture of zero and two in the signal. Their difference of characteristic functions in (1) is
$$
 \chi_1-\chi_c
 =\frac{3(\theta r)^2}{4}
 e^{-i\theta/2}(1-i\theta r)^{-5/2}\exp(-\theta^2 z/2).
$$
The integral is the same Gaussian fourth-polynomial identity as in [Ramsey](../Local-Gravity/Ramsey.md). At $\varphi=\tfrac52\arctan(\theta r)-\theta/2$ the positive click difference is
$$
 C=\frac{3(\theta r)^2}{8(1+\theta^2r^2)^{5/4}}\exp(-\theta^2 z/2). \tag{2}
$$
The indicated phase presumes calibration of $r$. In the successive limits $N\to\infty$, $H\downarrow0$ one has $r\to1$ by [Response](Response.md), so the limiting phase with $r=1$ suffices for a fixed $\theta$.

For the second comparison use displacements by $\pm\pi/4$ in position. The clock predicts **$D_{\rm odd}=0$** by simultaneous inversion of the signal and probes. This holds even at finite settings for the exact reduced branch quantization with inversion-invariant cutoff and symmetric remaining matter preparations. The quantum branch symbols and hence their Weyl operators commute with the simultaneous parity. It requires that no sign information enters the detector by other routes.

## 3. Three routes through the small-expansion limit

For the earlier choice $\theta=2$ the **ideal** contrast at $r=1$ is $`C_*=3/(2\,5^{5/4})=0.200622091\ldots`$. Now the multiplier $e^{-2z}$ must be included. At fixed $H$ replace $V$ by its continuum sum after the weak-signal limit. The three alternatives below then give different answers as $H\downarrow0$.

| Preparation and scaling | Limit of $z$ | Limiting contrast at area two |
|---|---:|---:|
| Independent widths, fixed $\rho>0$ | $\infty$ | $0$ |
| Independent widths, $\rho=\rho_0 H$ | $\rho_0^2\mathcal C$ | $`C_*\exp(-2\rho_0^2\mathcal C)`$ |
| Correlated velocity preparation, fixed $\rho>0$ | $\rho^2 V_0^{\rm corr}$ | $`C_*\exp(-2\rho^2V_0^{\rm corr})`$ |

For [one explicit pulse](Modes.md), $\mathcal C\approx266.58$ and $V_0^{\rm corr}\approx12.39$. In the second and third rows the respective half-visibility settings are approximately $\rho_0=0.03606$ and $\rho=0.16724$. These are dimensionless choices for a particular covariance, switch and sampling profile. In both cases half visibility gives only 10.03 percentage points, below the earlier 10.5 point decision threshold. The old ideal-power calculation must not be used in that regime.

The independent preparation has a critical scale $\eta$ of order $x^4H^8$ for a fixed nonzero contrast at this pulse area, while the correlated example allows order $x^4H^6$. This comparison follows in the specified successive limits with the pulse and covariance fixed. It is not a universal law for a material clock. The [collective-mode calculation](Cost.md) quantifies the extra state resource relative to the independent preparation. The [adjustable pulse](Weak.md) gives an alternative when the source is reproducible.

## 4. An operational check

Use the two phases of [OnePort](../Local-Gravity/OnePort.md), with the second shifted by $-\pi/2$ from the first. At area two the direct linear hypothesis still obeys the old relation for a common phase-noise factor. The response here can reproduce its rival's zero contrast simply by being too noisy. A null outcome at a single gain therefore does not distinguish the mechanisms. Measuring visibility on a matched control and testing the area dependence in (2) is necessary for this interpretation. Unknown nonlinearities, losses or correlations of the noise with the input can defeat that check.

The central distinction from the earlier proposal is the source of (1). A quadratic response, a linear fluctuation of the metric and clock, and a register disturbance all follow in the same finite regulated Hamiltonian model. The subtraction of $1/2$ is an explicit detector calibration. The response equations themselves use the positive-square matter potential with no prescribed stress subtraction. This is compatible with the [mixture test](../Local-Gravity/Mixtures.md) because the final probabilities come from a common unitary plus one measurement.
