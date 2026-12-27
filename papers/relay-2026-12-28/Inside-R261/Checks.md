# Reproduce R261

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R261. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R261/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs five calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [compiler log](Record-log.txt) contain 26 statements. The verifier matches all names and the dependency reports, allows only standard Lean axioms and rejects proof placeholders. These statements include the two-direction blend, the capped sum given its partition, local weighted identities, the scalar bound on the cumulative record from the one-step inequality, and estimates used for the two signed moments.
* [walk.py](walk.py) and [results](walk.txt) propagate both launch directions, compare the monitored and unmonitored experiments and check the weighted recurrence. There are 48 extra runs with several input widths, eight checks before first arrival, a violated speed hypothesis and three integer recurrences with exact conservation at every tick.
* [moments.py](moments.py) and [results](moments.txt) compare two signed sums against launch data for ten depths, evolving to tick $400L$. An intentionally uncorrected sign check remains as a failure control.
* [circle.py](circle.py) and [results](circle.txt) use the outer root of the arrival polynomial. They compare grids with 16,384 and 32,768 angles, recover complex amplitudes at four small depths and verify the rational constants. Large-depth calculations remove the exponential factor before quadrature. The chart in the HTML uses 8,192 angles with a separate 16,384-angle replay.
* [ports.py](ports.py) and [results](ports.txt) check 432 schedules and permutations, design the internal rotations and test random complex devices. The decoder is also tested with an entangled reference whenever the designed probability exceeds the numerical threshold.
* [feedback.py](feedback.py) and [results](feedback.txt) use paired rotations up to one million contacts and check 240 phased interactions in five external modes.

The full Hilbert-space arguments, passage to infinite time, complex root analysis, leading constants, converse by volume and proof of the complete device construction are on paper. The Lean statements check selected deductions. Agreement of simulations and spectral integration checks the mathematical model internally. It supplies no physical validation or human peer review.
