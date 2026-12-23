# Measuring the frequency before choosing its interpretation

[Law test](README.md) · [Calculation](recover.py) · [Checks](recovered.txt)

The goal is to expose a redefinition of the geometry sensor. Suppose a controlled translation in the **specified log-volume coordinate** is available. Its generator on the expanding branch is, up to orientation and units, the momentum $p_\alpha$ conjugate to $\alpha$. A one-parameter group of known translations fixes this calibration up to a common unit and a phase origin. Replacing its generator by an arbitrary nonlinear function would implement a different operation. Providing this access is a physical assumption. A relabelled internal clock with unknown speed does not automatically supply it.

Write the dimensionless spectral function of the magnitude as $F(\ell)$. The phase acquired by the geometry arm is $e^{i\tau F(\ell)}$. Here $\tau$ is the chosen **translation amount**, not the unknown exposure. This unitary commutes with the volume-independent rescaled constraint of the model. The undressed time evolution of the universe does not implement a controlled operation between interferometer arms. Their coupling, visibility and translation calibration must be checked separately.

## Reconstruction

Use the comparison from [the phase test](README.md), with a known sweep of the two preparation phases giving relative phase $\theta r$ for a matched transition with $r=i+j$. Allow unknown static offsets and attenuation for individual transitions. Read both quadratures of the resulting complex correlation. With a common normalization that can absorb the match probability,
$$
 A_x(\theta,\tau)=
 \sum_{r=0}^{L-1} z_{xr} e^{-ir\theta}
                     e^{i\tau F(2+x+r)},\qquad L=2n-1.
$$
This follows by measuring real and imaginary parts of the oriented exchange times the geometric translation. Each complex operator is a sum of its Hermitian quadratures. For example $2S=X-i_{\rm imag}J$ in the conventions of the main note. The sweep frequency is determined by the integer populations. Stable errors that change offsets can be included in the complex $z_{xr}$, while errors in the sweep frequencies themselves require separate control.

Use $\theta_j=2\pi j/L$. The discrete inverse Fourier coefficient of $A_x$ is $z_{xr} e^{i\tau F(2+x+r)}$, because the sum of a nonconstant $L$-th root character vanishes. Divide by the coefficient at $\tau=0$. Every nonzero baseline now gives a frequency phase independent of the static offsets, with no quadratic measurement assumed. A zero coefficient is a missing level. A change in the coefficient between the scans can imitate a different law.

If $0\le F<\pi/\tau$ for $\tau>0$, divide the principal argument by $\tau$. Without a prior frequency bound, two translations with irrational ratio distinguish all exact real frequencies. This last inversion is not uniformly stable on the unbounded line. With a single translation, the calculated example $F\mapsto F+24$ at $\tau=\pi/12$ survives every phase setting. A second translation by $`\sqrt2\,\tau`$ removes that exact ambiguity.

If each complex sample has absolute error at most $d<|z_{xr}|$, the inverse Fourier coefficients each have error at most $d$. From the tangent to a radius-$`d`$ disk around each true complex coefficient, the two phase errors sum to at most $2\arcsin(d/|z_{xr}|)$. Divide by $\tau$ for the frequency error, staying within a known unwrapping interval with adequate margin. A measured lower bound $|\hat z|-d$ can replace unknown $|z|$ if it exceeds $d$. This bounds deterministic sample error. It does not assign probabilities to instrument uncertainties.

For $n=8$ the two sources cover levels 2 to 17. The overlapping levels provide 14 direct consistency tests. With $d=10^{-6}$ **after normalization**, $\tau=\pi/12$ and ideal visibility the largest bound falls from about 0.03117 to 0.000489 under the alternate preparation. The smaller matched probability must be included in statistical costs. The [script](recover.py) tests numerical stability for unknown complex offsets, four example laws and two preparations. Its direct matrix counterpart checks the underlying orientation identities in [check.py](check.py).

## What would count against a one-frequency law?

* Disagreement on a shared level after independent calibration of the two experiments.
* A normalized response inconsistent with unit modulus. Positive incoherent mixtures of different frequencies can cause this. Two equally weighted values 3 and 5 give modulus $\cos(\pi/12)$ at this translation. Preparation drift can also do so.
* Inconsistency of the reconstructed phases with the translation group product, beyond the uncertainties.
* Once the calibrated frequencies are reconstructed, lack of constant increments in $F^2$ where the homogeneous kinetic law is proposed.

These are tests of a specific class of experiments. They require a common phase convention, known phase sweep, controlled geometry access and reproducible source preparations. No absolute location in an external Euclidean space is part of the Fourier inversion. Its linear coordinate and operational interpretation are explicit inputs.
