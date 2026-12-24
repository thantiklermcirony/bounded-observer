# A fixed spin program for the two hidden settings

[Overview](../README.md) · [Task and test](../Witness/README.md) · [Compiler](check.py) · [Replay](results.txt) · [Angular recipes](../Gates/README.md) · [Finite room](../Box/README.md)

The full 17-outcome signal plus a failure flag can be produced by the project's angular interaction model. This calculation compiles the **zero ideal error** two-setting detector. The slightly higher tolerance optimum in the test note uses a different detector.

## 1 · A common unitary

Encode layer numbers $0,\ldots,16$ in five logical bits and reserve address 17 for failure. Bits 5 through 7 are initially clear helpers. Bit 8 is a source selector. One logical bit uses four physical spin halves in the chosen singlet encoding. The source selector is left intact. The detector's programmed angular terms address **none** of its four spins. No interaction is chosen in response to an observed event.

Take real columns $x=|0\rangle$, $y_j=\sqrt{\binom{16}j(1/65)^j(64/65)^{16-j}}$ and similarly $v$ with parameter $1/17$, padded with zeros. The actual second probe has phases $(-i)^j$. The first two binary digits suffice to encode these phases and undo them at detector entry. Let

$$
F=x^\top y,\qquad q=(1-F)/(1-v_0),\qquad
M=[x,y],\qquad N=\sqrt q [x,v]+\sqrt{1-q}|17\rangle[1,1] .
$$

Then $M^\top M=N^\top N$. Use real rotations to reduce both matrices to the common two-row form with columns $(1,0)$ and $(F,\sqrt{1-F^2})$. Write $A M=B N$ for these reductions. One controlled rotation prepares the reduced source according to bit 8. Undo $A$ and attach the probe phases. The detector removes those phases and applies $B^{-1}A$ without touching the selector. The final two columns are precisely $N$.

This prepares the two clock states directly. It does not synthesize two elapsed times or use a detector that can consult an external time label. The finite room models the gates. Actual isolation would need experimental verification.

## 2 · Compiling a rotation

A string of single-bit changes connects the two addresses. Exchange successive neighboring addresses until the selected pair differs on one bit. Rotate that bit only at the correct pattern of the remaining four bits, then undo the exchanges. Complement the negative controls temporarily. A chain of Toffoli gates computes the positive conjunction and is reversed after use.

For a two-level real rotation of angle $\theta$, implement $R_y(\theta)$, CNOT, $R_y(-\theta)$, CNOT in chronological order, with $R_y(\theta)=\exp(-iY\theta/2)$. The two rotations cancel when the control is zero. When it is one they combine to give the desired real plane rotation $R_y(2\theta)$. Each $R_y$ uses a phase conjugation of $H D(\theta/\pi)H$. The two scalar phases cancel. The target-bit ordering chooses the sign.

| Part | Real two-level rotations | Angular encounters |
|---|---:|---:|
| Source | 15 plus controlled launch | 7,396 |
| Detector | 32 | 15,358 |
| Total | 47 plus launch | 22,754 |

These are upper bounds for this compilation. It uses the continuous phase version of the [angular recipe](../Gates/README.md), with the same generator ceiling 310. The twenty-setting bound for the logical tape does **not** cover arbitrary new rotation angles. Arbitrary accurate tuning, addressing and preparation are assumptions.

## 3 · What was actually checked

The compiler tests the detector on all 32 logical signal basis states with helpers initially clear. It checks unitarity on that input space, restoration of helpers, the two source states and the full complex final amplitudes. It expands each logical instruction into ordered four-spin terms and checks the addressed ports. The underlying gate identities have separate physical-spin column tests, including Toffoli on twelve spins. The replay computes at logical gate boundaries and checks the ingredients. It does not store the full $2^{36}$-component spin state or integrate the radial wave equation.

In the scattering limit both inputs succeed with probability $0.303537495625$. Deliberately dephasing the second input changes the accepted distribution by TV about 0.21208 for this detector. The abstract optimum in [Witness](../Witness/check.py) uses a different extension away from the input pair. Dephasing leaves the two-state span, so the two extensions need not agree on that control.

At precision factor one the [finite-room bound](../Box/README.md) uses 22,754 prepared radial coordinates, wall coordinate $`31\,064\,670\,960\,000\,000`$ and maximum duration $`62\,130\,252\,080\,000`$ in model units. The whole outcome law for each preparation differs from the ideal by less than $\epsilon=4.2\times10^{-6}$. For any event among successes with ideal conditional probability $a$, test the bounded function $\mathbf1_A-a\mathbf1_{\rm success}$ whose range spans at most one. The change in expectation is at most $\epsilon$, so the conditional error is at most $\epsilon/(q-\epsilon)<0.000014$ and acceptance exceeds 0.30. These scales are sufficient bounds. Their size makes this a mathematical implementation, not a practical apparatus proposal. The three-outcome compression in the [test note](../Witness/README.md) is a smaller experiment.

Run from this folder with Python and NumPy. The optional second command exports numerical weight triples and port addresses to a **new** JSON file outside the hashed package.

~~~text
python -B check.py
python -B check.py --emit /path/to/new-plan.json
~~~

The export is a floating-point rendering of the analytical recipe. Finite numerical precision in manufactured strengths, ports, spin preparation or boundary control requires a separate error budget.
