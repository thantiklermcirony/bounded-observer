# How a turn exposes what straight motion hides

**R173 · Evidence and a proposed comparison** · [Guide](README.md) · [Main paper](Phases.md) · [Replay](rotation.py) · [Results](rotation.txt)

Uniform motion can add a phase to every segment yet leave every closed path unchanged. A turn acts differently. This gives another way of testing the linear map in the first-order argument.

## 1. Prediction within the ray model

Assume that the local first-order change in a stationary propagation phase is given by the same translating-endpoint formula with the local velocity $w(x)$. This extension to a spatially varying velocity requires a stationary apparatus chart or a valid short-segment approximation. Account separately for moving guides, forces, phase changes at corners and any time dependence of the apparatus. In particular a shear cannot simply be treated as a rigid rotation.

Write $A=A_\omega$ for the symmetric map measured by [closed routes](Phases.md). A directed circuit $C$ has first-order increment

```math
 I_C=\oint_C (A\,dx)(w(x)).
```

A constant $w$ drops out. For $w=u+Wx$ the increment on a unit parallelogram with sides $b,c$ is $(Ac)(Wb)-(Ab)(Wc)$. This follows by integrating the affine function at the midpoint of each edge. Reversing the same loop changes its sign. The difference of two full opposite trips is $2I_C$.

In a specified three-axis instrument convention let $Wx=\Omega\times x$ and let $S$ be the signed area vector in those labels. Then

$$
 I_C=S^T T\Omega,\qquad T=\mathrm{tr}(A)I-A,\qquad
 A=\tfrac12\mathrm{tr}(T)I-T .
$$

Check the three basis parallelograms and three basis generators, then use bilinearity. The [script](rotation.py) verifies a non-diagonal example. A physical turn about a measured axis must actually implement the specified generator. If the apparatus metric differs from the labels, use its measured $W$ in the parallelogram formula. Do not assume arbitrary coordinate rotations are mechanically possible. One plane measures only one combination.

In isotropic physical units $A=(\omega/c^2)I$ gives opposite full-loop difference $4\omega S\cdot\Omega/c^2$. For two paths whose *difference* already encloses the quoted area, use the single contour coefficient $2$. This convention matters when comparing atom interferometers with ring lasers.

**Proposed discriminant.** Reconstruct the accessible part of $A_\omega/\omega$ at several frequencies while separately testing the translation and clock responses. In the two-signal model this matrix must equal the measured rest clock curvature $G$. A common nonlinear redefinition of wave energy can pass all the first-order translation tests while changing this ratio. The turn comparison adds information if the local-velocity hypothesis and absolute energy convention are independently justified.

## 2. A check against measured atomic phases

[Gautier and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187224/) report a two-axis cesium atom interferometer responding to Earth's rotation. Their setup uses driven Raman pulses and gravity. They provide the connection to the measured phase for that instrument. It is **not** a complete realization of our translating vacuum apparatus or the proposed matrix reconstruction.

We evaluate their leading amplitude using the displayed calibration in [Table 1](https://arxiv.org/pdf/2206.06696#page=9), with the central correction in [supplemental equation 8](https://arxiv.org/pdf/2206.06696#page=33),

```math
 \Phi=\tfrac12 k_{\rm eff}T^3 g\cos\theta_0\cos\psi\,\Omega_E(1-2\epsilon/3).
```

Here $\epsilon$ is the relative mismatch between effective wave vectors. Its uncertainty is not added as a signed shift. There is a numerical discrepancy worth preserving. The [article's prose before Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187224/) gives $+0.7,+6.0$ parts per million. Table 1 and the supplement by equation 8 give $-1.7,-9.3$ for the same axes. The latter reproduce the tabulated predictions using the displayed inputs.

| Axis | Recomputed with table | With prose | Published prediction | First measured fit |
| --- | ---: | ---: | ---: | ---: |
| X | 221.570189 | 221.569835 | 221.5702 | 221.572 ± 0.009 |
| Y | 221.557424 | 221.555165 | 221.5574 | 221.545 ± 0.009 |

All entries are radians. This comparison identifies the internally consistent numerical choice. It does not establish the reason for the discrepancy.

## 3. What twelve runs say

Use the twelve displayed fitted amplitudes from [Table T1](https://arxiv.org/pdf/2206.06696#page=29). We use $T=400.0020$ ms for nominal $2T=800$ ms and carry the same absolute timing correction to the two $801$ ms entries. We keep the other calibration inputs fixed and weight all runs equally. These choices are explicit approximations. We do not refit the orientation scans, model correlated calibration errors or reproduce every pulse correction.

With table calibration the mean fractional residual is **−5.46 ppm**, the sample standard deviation is 79.42 ppm and its value divided by $\sqrt{12}$ is 22.93 ppm. With the prose calibration the mean is **+0.44 ppm**. The calibration choice shifts the estimate about 5.9 ppm. Individual residuals extend beyond 200 ppm in magnitude. The [published assessment](https://arxiv.org/pdf/2206.06696#page=10) reports agreement at 25 ppm and discusses bias drift. Our simple comparison gives a compatible scale. A small average cannot establish each directional comparison, rule out clock offsets, or distinguish this conditional reconstruction from established physics.

This is a reanalysis of published numbers. No new physical observation, independent measurement of a carrier rest energy, or constraint on a new fundamental constant is claimed.
