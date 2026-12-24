# An equal-gap test using only final spin directions

[R84](../README.md) · [Model](../Escape/README.md) · [Angular weights](../Selection/README.md) · [Exact calculations and grid](check.py) · [Numbers](results.txt) · [Lean](Probe.lean) · [Axiom audit](Lean-log.txt)

**Two pairs of angular levels differ by six.** A prescribed common drive assigns both transitions the same relative phase. That equality survives arbitrary timing noise shared in distribution. An escaping coordinate that responds to the spins assigns them different phases. Two ordinary counts can tell these models apart without resolving a one-in-a-million error rate.

## Predeclare the comparison

Use the **same** fixed matrix $M$ with triplet-projector coefficients $0,9,3,9,3,6$ in order $12,13,14,23,24,34$. Verify the relative couplings independently. Do not retune them on the outcomes. Use random interleaving of the following two preparations with matched initial motion. The arrow direction is the common z axis.

| Run | Preparation | Count a yes when | Rate |
|---|---|---|---|
| A | Singlet 12 and up on 3, down on 4 | 3 is down and 4 is up | $f_A$ |
| R | Singlet 13 and singlet 24 | 1 and 3 have the same sign | $f_R$ |

The primary contrast is $X=2f_R-f_A$. No entangled output measurement is required. Entangled input pairs, stable labels and trusted z readout are supplied for this two-group version.

**Prescribed-drive hypothesis.** The spin evolution of a run is $e^{-i\alpha M}$ up to a global phase. The integrated drive $\alpha$ can vary wildly and need have no finite moments. Its distribution must be the same in both groups, with no dependence on the input spin state. A prescribed separation history with the specified common inverse-square profile is one realization.

**Escape hypothesis.** Use the autonomous half-line Hamiltonian in [Escape](../Escape/README.md), the normalized $x^6e^{-x^2/2}$ launch with $T=1024$, no previous intervention and one read at any $t\ge1024$. In model units the launch is at time $-1024$. No hardware or natural realization of these parameters has been established.

## The reason for the cancellation

A has equal squared weight in the angular eigenspaces 18 and 24. R has weights $3/4,1/4$ on 12 and 18. Project each initial ket into its two eigenspaces, leaving the columns unnormalized. In the resulting two columns the yes effect has matrix

```math
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
\times
\begin{cases}1/4& \text{A},\\ 1/8& \text{R}.\end{cases}
```

The exact [16-state computation](check.py) checks both column identities and both effects. The R group counts **equal** signs on 13. Under the prescribed drive,

$$
f_A=(1-\cos(6\alpha))/2,\qquad
f_R=(1-\cos(6\alpha))/4 .
$$

Hence $X=0$ for every angle and for any common mixture of angles. No knowledge of the clock phase, number of revolutions or stopping rule is needed beyond matching the distribution.

The escape phases instead involve $\nu_\lambda=\sqrt{\lambda+1/4}$. In the double scattering limit,

$$
f_A=\frac{1-\cos(\pi(\sqrt{97}-\sqrt{73})/2)}2,\qquad
2f_R=\frac{1-\cos(\pi(\sqrt{73}-7)/2)}2.
$$

The spacings are strictly between zero and one and the second is larger by strict concavity. The [arithmetic replay](results.txt) encloses the two rates by rational Taylor bounds, using Machin's formula for $\pi$.

| Hypothesis | $f_A$ | $f_R$ | $X$ |
|---|---:|---:|---:|
| Any matched common drive | $p$ | $p/2$ | 0 |
| Escape, scattering limit | 0.73038546 | 0.43856381 | 0.14674216 |
| Escape, $T=t=1024$ on the fine grid | 0.7299125 | 0.4383888 | 0.1468651 |

These are calculations. The last row uses a spatial finite-difference calculation of all sixteen propagated angular components, with a second mesh for comparison. It does not enter the analytic lower bound.

## Finite launches and a sample plan

At finite times the cosines are real parts of phase factors multiplied by the overlap of the corresponding radial states. For $\lambda=12,18,24$, the squared norm of $(L_\lambda-13/2)f$ is $4\lambda^2/99-68\lambda/33+703/22<16$. Thus each normalized outgoing radial state differs from the common reference, after removal of its limiting scattering phase and a common phase, by at most $2u$, where $u=1/T+1/t$. The overlap differs from one by at most $4u$. The deviation of each of $f_A,2f_R$ is at most $2u$. Therefore **$X>0.138$** for the entire stated range of read times. The bound holds even for mixtures over those read times.

For the two stated simple ranges, use 2,500 independent direct preparations per group. Classify with threshold 0.069. For $n$ independent shots per group the bounded-sum one-sided tail for a contrast displacement $b$ is at most $\exp(-2nb^2/5)$ because the squared ranges sum to $5/n$. This is the [Hoeffding inequality](https://doi.org/10.1080/01621459.1963.10500830). At the prescribed threshold each error probability is less than 1% in the ideal model. If each rate has an unknown bias of magnitude at most $\epsilon$, replace the margin by $0.069-3\epsilon$ when positive and increase the sample size accordingly. Unclassified shots must be bounded or reported. Do not silently remove them.

The same mean rates can be estimated via [R83 product ensembles](../../R83/Calibration/Recovery.md), replacing each singlet by the signed combination of two independently randomized ensembles. This changes the ranges and sampling costs. The 5,000-shot plan above applies only to direct preparations.

## What would defeat the claim?

* An interval for $X$ close to zero, narrow enough to exclude the escape interval, rejects this implementation with the stated inputs. A discrepancy in both tests can reject both models.
* A systematic drift between preparations or a change in relative couplings invalidates the equal-gap cancellation. Independently varying the link strengths is a different alternative.
* In the ideal limit a spin-only controller programmed with the nonlinear generator $\sqrt{M+I/4}$ reproduces the spin scattering phases exactly. The two counts alone do not identify motion, gravity or the origin of time. Measuring the predicted [eigenmode-dependent radial response](../Escape/README.md) would address that ambiguity.

The [formal results](Probe.lean) cover the cancellation, curvature ordering, finite interval arithmetic after the analytic estimates, and error propagation. The experiment distinguishes two models within ordinary quantum mechanics. It is not a test against quantum mechanics as a whole.
