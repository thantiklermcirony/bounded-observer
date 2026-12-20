# What Can Seven Measurements Decide?

Bounded Observer research draft 13.0, prepared for Daniel John Murray, 20 December 2026.

Start with paper.pdf. It is a self-contained research draft. The two counterexamples explain why positivity of finite records does not determine the speed or gravity law. The upper and lower bounds concern full, exact spectra at individual momenta in a gapped irreducible affine Hermitian model. The gravity argument requires the separate matter and geometry comparison called (C), appropriate substitutions, regular spacetime, clock calibration and conservation. No new physical data are claimed.

## Try the independent spectrum reader

Only standard Python is needed for this step. In an unpacked working copy, run

    python spectra.py
    python spectra.py spectra.csv my-results.csv

The first command checks the bundled examples and replaces readings.csv. The second syntax allows a new input and writes or replaces the indicated output. Use distinct file names.

| Column | Meaning |
|---|---|
| case | Identifier for one physical block and momentum step. |
| setting | Text label with components in units of one step. Preserve leading zeros. |
| mode | Unique label at the setting. Include every mode, repeating degenerate frequencies under different labels. |
| frequency | Signed energy in common units, as an integer, decimal or fraction. |
| max_error | Nonnegative hard bound in those units. A zero asserts an exact value. |

Use the seven labels 000, 100, 010, 001, 110, 101, 011. To recover the full quadratic include -100, 0-10, 00-1. These last three denote negative single-axis steps. The code checks the setting set and a consistent mode count. It cannot tell whether an unobserved mode exists.

- equal_if_model means the exact input satisfies the square test conditional on the model in Section 2. No finite readings establish those hypotheses. With ten points the table also gives b and u for the affine frequency mean, then the coefficients of Q(x) = Q0 + 2 h·x + xᵀ C x. The coordinates x measure momentum in units of the chosen step.
- reject_split means that readings within a sign have disjoint allowed ranges. reject_multiplicity means unequal sign counts. Each contradicts the common-boundary conclusion under the stated model, with trustworthy errors and a complete spectrum.
- unresolved_sign means an interval contains zero. unresolved_width means that finite widths prevent an exact positive verdict. This conservative screen may stop at the first unresolved sign. It does not jointly fit uncertain spectra.
- outside_model and inconsistent results flag failed input or model checks. These checks are necessary conditions only. No experimental uncertainty should be set to zero for convenience.

## Repeat the constructed studies

The numerical studies use Python 3.12 with NumPy 2.3.5. ReportLab 4.4.9 is only needed for vector diagrams. Leave assertions enabled.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python worlds.py
    python six.py
    python coast.py
    python cuts.py
    python sector.py
    python spectra.py
    python figures.py

| Study | Output | Check |
|---|---|---|
| worlds | 30 rows | Two irreducible wave systems, their exact echo values and the energy bounds for pair protection. |
| six | 100 rows | Six chosen points per design. The alternative returns the same spectra at the selected points and fails the full seven-setting test. The first seven rows each leave out a different setting. The normalization is a numerical construction. The existence argument is in Sections 6–7. |
| coast | 105 rows | Current-return measurements and withheld spectra for ordinary and shifted waves. Includes separate seven-, eight- and ten-point layouts. The missing corner faults are controls. The eight-point layout uses a cycle of four midpoints around four vertices. |
| cuts | 512 rows | Two normals for each of 128 source substitutions in four synthetic models. Incident energy and momentum are checked separately before the geometric contrasts are computed. |
| sector | 18 rows | Rational stress and tilt comparison, number of independent directions, and continuous parallel transport check. Each background is a separate solution. |
| spectra | 188 input rows and 5 verdicts | Exact and uncertain reader examples. |

The five study scripts and spectrum reader write CSVs. Compare console output to the corresponding run logs. The figures script reads six.csv and regenerates seven.pdf, miss.pdf and swap.pdf silently. To rebuild the paper, run the following twice with a TeX installation providing the packages in start.tex.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

## Check the selected proofs

The three files are independent, with the Lean version in lean-toolchain and a pinned Mathlib revision in lakefile.toml. Initial dependency setup may need a network connection.

    lake update
    lake exe cache get
    lake env lean Coast.lean
    lake env lean Streams.lean
    lake env lean Flux.lean

Coast has 29 audited results, Streams 20 and Flux 10. Compare the printed dependencies with the included audit logs. These checks cover the indicated parts of the arguments. They do not verify the entire paper, physical assumptions, matrix representation of the physical systems, lower bound, or the differential geometry.

SHA256SUMS.txt lists every other file in the archive. Verify before regeneration with sha256sum -c SHA256SUMS.txt where GNU coreutils is available. Release checks compiled all three files again with the pinned installed Mathlib build and ran all seven scripts from source copies. The tables, audit logs and vector figures matched on the same machine. Numerical rounding, metadata and line endings can vary between installations.
