# Can a Record Catch the Fastest Signal?

Working paper 11.0 for Daniel John Murray's Bounded Observer project, 19 December 2026.

Open Echo-Lab.html in a browser for the moving-platform example. It works offline. Reverse the drift, then set the two speeds equal. The animation uses a single chart and arbitrary units. Its clock times and slopes are proportional because it omits route delays.

Read paper.pdf for the assumptions and proofs. Sections 2–6 give the return race, withheld-station prediction and one-counter argument. Sections 7–11 connect these to geometry. Sections 12–15 give two ways the identification of speeds can fail. Sections 16–17 give bounds on the cost of a narrow packet. Section 18 is the measurement protocol.

These are model results. A fast signal, a reliably decoded bit and a carrier protected from group radiation need separate tests. A finite series of successes bounds a gap. The equality theorem assumes arbitrary finite chains or a separate timing symmetry in the specified propagation model. The calculations do not establish a physical law of unrestricted repeatability.

## Use the timing audit

No installation beyond Python is needed for audit.py. Run from this directory with a distinct output name. The output file will be written or replaced.

    python audit.py times.csv my-results.csv

The provided times.csv is a synthetic input example. Preserve its column names and use one group of 12 rows per scenario. Input values are decimal numbers. All three stations use the same orientation. Within one station use the same near and far baselines for every route.

| Field | Meaning |
|---|---|
| scenario | Shared name for a complete three-station run |
| station | 0 for reference, 1 for second, 2 for held-out station |
| route | FF, PF, FP or PP. First letter outward. F is fast, P protected. |
| near_time, far_time | Elapsed clock durations with a short and a long baseline. Each may include its own route's fixed turnaround delay. |
| max_error | Nonnegative absolute error bound on each elapsed duration in the station's clock units. The long-minus-short error bound is twice this value. |
| D_from_0 | Fast reflected pulse spacing divided by emitted spacing, measured at station 0 for the corresponding moving mirror. Use 1 for station 0 and increasing values above 1 at stations 1 and 2. Repeat within station. |

The echo factors are treated as exact. Independently bound their calibration errors before drawing experimental conclusions. Keep full records of missing returns, uncertainties and baseline changes outside this small table. If any flight fails, do not replace it with an arbitrary long time or discard it unnoticed.

For a blind test, compute the Section 4 prediction before revealing the four held-out mixed durations or their equivalents. The supplied batch program computes the prediction only from the first two mixed ratios and calibrated factors. It reads the third measured ratio solely for comparison. The independent sum and scaling checks span all stations. It reports conservative interval consistency, not proof that one joint fit exists. Bounds on x and y are timing losses, not directly percentages of speed.

| Output | Interpretation |
|---|---|
| gap | Lower bound of R2/R1 exceeds one within the assumed directional model. |
| no_resolved_gap | Intervals include equality. A smaller gap remains possible. |
| reject_sum | The four pure and mixed durations fail the sum check. |
| reject_forecast | The withheld ratio and its predicted interval do not overlap. |
| reject_scaling | The pure-pulse loss scaling, positivity or ordering fails. |
| unresolved | A denominator needed for the forecast is not certified positive. |

## Repeat all numerical studies

Tested with Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9. The last dependency is needed only for diagrams. Keep assertions enabled and run the commands in order in an unpacked working copy.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python echo.py
    python audit.py
    python hybrid.py
    python walk.py
    python focus.py
    python diagrams.py

Each of the five studies before diagrams prints PASS. Compare its console output to the supplied *-run.txt. Numerical tables and logs were regenerated on the same machine from source copies. Other numerical libraries may differ slightly.

| Program | Rows | Scope |
|---|---:|---|
| echo.py | 96 timings and 8 summaries | Event intersections, bounded timing errors, fixed and path-dependent delay controls, a local launch control and 2,048 extra random noiseless tests. |
| audit.py | 8 verdicts | Rational interval arithmetic on the recorded decimal durations. The default command checks the expected diagnoses for the sample file. |
| hybrid.py | 17 | Spectral, curvature, bit control and velocity checks in three directions. The contact example uses a leading matrix element with common normalization omitted. Group counts are kinematic tests with distinguishable copies. |
| walk.py | 11 | The reversible lattice walk, inverse checks, two receiver regions, and a weighted calculation of very small tail probabilities. Independent repeat counts refer to an ideal, noiseless discrimination model. |
| focus.py | 13 | Endpoint widths of focused Gaussian packets and the energy bound at two quadrature orders. Uses a free, positive-energy Fourier representation with a specified position operator. |

The diagrams program regenerates race.pdf, chain.pdf, hybrid.pdf and walk.pdf. Rebuild the paper by running the following twice in a TeX environment with the packages listed in start.tex.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

## Formal checks

Use the pinned Lean toolchain and Mathlib revision in the archive. Dependency setup may require network access. Preparation used the corresponding installed Mathlib build.

    lake update
    lake exe cache get
    lake env lean Echo.lean
    lake env lean Ladder.lean
    lake env lean Hybrid.lean
    lake env lean Aperture.lean

The four *-audit.txt files report 32 named results. Echo checks nine algebraic steps in the mixed comparison, including rigidity and a finite error bound. Ladder checks twelve results, including the implication from arbitrary finite admitted sequences to equality of limiting speeds. Hybrid checks six spectral and curvature inequalities given the formulas in the paper. Aperture checks five scalar steps used in the packet bounds. The group geometry, wave model, spectral interpretation, oscillatory integral estimates and physical assumptions are not fully formalized.

SHA256SUMS.txt covers the other files. Verify these before regenerating outputs, for instance with sha256sum -c SHA256SUMS.txt where GNU coreutils is available. Neither the paper nor the demonstration requires an online service.

