# Reproduce chapter 32

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Prior checks](../Lightcone/Checks.md)

Extract all 32 directories together. In Selection use Python with assertions enabled. Tested with Python 3.12.14 and the following package versions. Numerical output may vary across platforms. The interactive page and calculations use local files only.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For the new Lean statements use Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on its search path.

    python -B verify.py --lean

Add --previous to invoke the previous verifiers recursively. The default verifies the latest manifest for all chapters, checks local links in this chapter, reruns the eight new calculations and verifies the embedded chart data. The earlier files are compared byte for byte with the preceding archive when the package is built. Each manifest covers the files available at its creation except itself.

| Calculation and stored results | What is checked |
|---|---|
| [attractor.py](attractor.py) · [output](attractor.txt) | Analytical margins, cold reference and a smaller-mass test of the change of variables. |
| [slip.py](slip.py) · [output](slip.txt) | Rational bounds on velocity and density remainders, quadrature and alternative calibrations. |
| [vacuum.py](vacuum.py) · [output](vacuum.txt) | Constrained symplectic reduction, oscillator and excitation bounds. |
| [multipoles.py](multipoles.py) · [output](multipoles.txt) | [North](multipoles_ngc.txt) and [south](multipoles_sgc.txt) extracts, window response, mock covariance, motion profiles and controls. [Original data instructions](Multipoles.md) are included. |
| [contrast.py](contrast.py) · [output](contrast.txt) | Fixed calibrations evaluated in the same survey metric, including noise and geometric variations. |
| [shell.py](shell.py) · [output](shell.txt) | Equal-time counterexample, shell angles, temporal differences and recovering the common clock. |
| [gap.py](gap.py) · [output](gap.txt) | Exact rational filter identities, numerical error intervals and tests with injected errors. |
| [marks.py](marks.py) · [output](marks.txt) | Decision thresholds, attainability ranges and independent discrete linear optimizations. |

The [interactive comparison](index.html) was inspected on desktop and narrow layouts. Automated tests checked 26 history settings, 30 covariance settings and 15 precision levels. The covariance controls vary the error budget and power at unresolved scales for a synthetic pattern. The survey comparison uses different real inputs.

The 41 new [Lean dependency reports](Selection-log.txt) add to 932 earlier ones. They include the determinant and clock algebra, angular inversion, selected finite differences, a finite matrix bound and a finite extremal selection proof. The continuum estimates, covariance reconstruction, quantum physics assumptions and statistical interpretation are documented arguments, outside the scope of the Lean file. Verification of a model does not establish it as a theory of nature.
