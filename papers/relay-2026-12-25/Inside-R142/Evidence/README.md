# What a photon marker says about two routes

[Reproduce the calculation](check.py) · [All seven settings](check.txt) · [Experiment](https://doi.org/10.1103/PhysRevA.60.4285) · [Figure 2](https://arxiv.org/pdf/quant-ph/9908072v1#page=3)

A photon can take either arm of an interferometer. A wave plate in one arm changes its polarization. How far apart must the two resulting states be if an observer can tell the routes apart?

At the 22.5° setting the reported **optimized** polarization measurement corresponds to about **85.3%** path identification. A fixed choice of analyzer gives about **72.4%**. Both results refer to the same marking interaction. The measured fringe visibility was approximately 0.691. Together these data put a narrow bound on how different the two routes can be. A separate, more restrictive model of the optical calibration misses some of the plotted values.

## Two independent measurement procedures

[Schwindt, Kwiat and Englert, Secs. I and II A](https://arxiv.org/pdf/quant-ph/9908072v1#page=2) used strongly attenuated light and a Mach–Zehnder interferometer. With both arms open they varied the phase and measured the fringe visibility $V$ without polarization analysis. To estimate path knowledge $K$ they blocked each arm in turn, measured both analyzer outputs, corrected counts for background and relative sensitivity and computed the success rate $L$ of guessing the open arm. Their definition gives $K=2L-1$. This is discrimination between calibrated alternatives. It does not assign an actual trajectory to an interfering photon.

The calculations below use plotted values for the vertical input. The diamond series uses the analyzer chosen for optimal discrimination in the intended setup. It need not maximize discrimination over every physical degree of freedom. The triangle series uses a fixed analyzer. We use the diamonds consistently even at zero degrees, where the plotted fixed series is slightly higher.

## What the readings constrain

Let $x,y$ be the two branch amplitudes including their marker states, scaled so their squared norms sum to one. Assume the same relative fluxes for the open-arm calibrations and for the fringe measurement. Purify a mixed input by retaining the same additional degrees of freedom in both branches. A phase scan gives visibility $2|\langle x,y\rangle|$ if complete and ideal. Independent phase averaging can reduce it. Write $C=2|\langle x,y\rangle|$.

For a marker measurement with positive effects $E_i$ summing to the identity, let $p_i=\langle x,E_ix\rangle$ and $q_i=\langle y,E_i y\rangle$. These include the branch weights. Choosing the more likely path for each outcome gives $K=\sum_i |p_i-q_i|$. Cauchy–Schwarz first gives $C\le B=2\sum_i\sqrt{p_i q_i}$. Apply it again to the differences and sums of the square roots. Their squared norms are $1-B$ and $1+B$, giving $K^2\le1-B^2$. Therefore

```math
V\le C\le\sqrt{1-K^2},\qquad
1-\sqrt{1-K^2}\le \min_\alpha \|x-e^{i\alpha}y\|^2=1-C\le 1-V.
```

This is a form of [Englert’s duality bound](https://doi.org/10.1103/PhysRevLett.77.2154). Unequal branch weights contribute to the mismatch. For two equally weighted routes carrying unitary transformations $U,W$ of the same unit input $\psi$, the quantity below is **twice** that mismatch.

```math
\min_\alpha\|(I-e^{i\alpha}U^\dagger W)\psi\|^2=2(1-C).
```

At 22.5° its inferred interval is **0.585 to 0.619** under the equal-weight assumption. With unequal weights retain the first interval, about 0.292 to 0.309. The data constrain the prepared input and do not determine the loop on all inputs. They do not determine its overall phase either.

All seven plotted central values give $V^2+K^2$ between 0.955 and 0.998, with a mean of 0.97572, consistent with the authors’ rounded mean 0.976. At four settings an independent sweep to the plotted error-bar tips includes equality. The two procedures share apparatus. We lack the underlying count records and covariance. These intervals are arithmetic sensitivity checks, with no confidence level.

## A test the simplified optics fails

Can a fixed angular offset and fixed loss of contrast explain the full sweep? Even allowing **complex** coefficients, a single ideal half-wave plate between fixed linear optical elements with a constant intensity denominator gives

$$
V(\theta)=|a\cos(2\theta)+b\sin(2\theta)|.
$$

In a linear polarization basis the ideal plate matrix has diagonal entries $\cos(2\theta)$ and $-\cos(2\theta)$ and equal off-diagonal entries $\sin(2\theta)$ up to a common phase. Fixed linear transformations and taking the overlap with a fixed reference give the two complex coefficients. A fixed angular offset just mixes them.

Put $F_t=V(t)^2$, with $t$ in degrees. The squared visibility is a linear combination of a constant, $\cos(4\theta)$ and $\sin(4\theta)$. Eliminating the three coefficients gives a four-setting test.

$$
2F_{30}=\sqrt{3}F_{22.5}-
\frac{\sqrt{3}-1}{2}F_0+\frac{3-\sqrt{3}}{2}F_{45}.
$$

| Admitted range at each setting | Predicted visibility at 30° from the other three | Measured at 30° |
|---|---:|---:|
| Symbol centres | 0.48763 | 0.47566 |
| Error-bar tips | 0.48463–0.48962 | 0.47329–0.47684 |
| Tips expanded by 0.002 | 0.48137–0.49285 | 0.47129–0.47884 |
| Tips expanded by 0.005 | 0.47645–0.49768 | 0.46829–0.48184 |

This example was chosen after examining the graph. To make selection visible, the script checks **all 35** four-angle subsets by taking the signed three-row minors of the constant, cosine and sine columns. Thirteen exclude zero residual at the plotted tips, three with 0.002 extra allowance and none with 0.005. The contrasts share data. They are neither independent tests nor a joint fit.

The simplified calibration assumes exact angles and neglects setting-dependent normalization, retardance errors and drift. The authors discuss nonideal optics. Repeating the test with independently logged angles, unnormalized count sums and matched calibration blocks could distinguish some of these explanations. The mismatch leaves the duality inequality intact. This optical experiment tests the two-route constraint. It does not implement the full autonomous R142 apparatus.

## Reproduction

Run **python -B check.py** offline. The script contains the heights of the graph symbols and cap endpoints in PDF points. The zero and unit ticks are at 633.759 and 717.674 measured from the bottom of page 3. The recomputed squared sums agree with the separately plotted combined symbols to within 0.0013. Extra digits allow checking the calculation against the drawing, without implying corresponding experimental precision.

For an optional direct check use **python -B check.py /path/to/paper.pdf** with pdfplumber 0.11.9 and the [authors’ v1 PDF](https://arxiv.org/pdf/quant-ph/9908072v1). The checked file had SHA-256 9e6d5453ca61705d5484dc6b441ee9dc8a64e501029c61335b19e4d09ebf3d90. The extraction uses the vector drawing order of this version and verifies the tick positions, horizontal alignment and ordinates. The offline calculation uses only the Python standard library.
