# Replaying R147

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Escape-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Escape.lean](Escape.lean) has twelve checked statements. The first three check pair kinematics, the polynomial in the boundary resolvent and exclusion of an exterior root under the tail bound. The next two bound the scaled density and integrate the absolute difference of two unit densities given the cap. The next three check scalar loss, the final numerical lower bound and the integrated survival inequality under a pointwise hypothesis. The last four derive threshold comparison for finite-valued subadditive costs, equality given two zero costs, the line estimate and the implication of accessible work.

The spectral representation, normalization by inversion, Fourier estimates, spatial localization inequality, matching upper and lower orders, general exponent, model realization, extended-valued closed sectors and physical interpretation remain written mathematics or assumptions. In particular Lean does not prove the full aperture theorem. No experiment has been run.

[check.py](check.py) compares 320-site matrix evolution with continuum integration at 56 settings, including a Bessel identity at unit coupling, and tests 500 exact rational pairs, the scaling estimates, four packet probabilities and six trial tail bounds. Spatial integrals use the kernel of an interval of length C in scaled units, C times normalized sinc divided by two pi, with argument C times momentum difference divided by two pi. Runs with 340 and 460 Gauss–Legendre points in the packet agree to within 1e-9. Agreement between numerical methods is a diagnostic, without a rigorous interval enclosure. The finite matrix comparisons end at dimensionless chain time 90. They do not simulate the longest physical journey directly. The web replay checks four window choices and 91 combinations of relative time and momentum at each of four widths. The graph displays the limiting approximation.

The verdict [F] applies to a proposed implication inside this model class. No established physical law is ruled out.
