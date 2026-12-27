# Reproduce R258

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R258. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R258/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eight calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [compiler output](Record-log.txt) cover 30 statements. They include scalar endpoint and charge inequalities, cancellation and phase algebra, telescoping, penalty and compression identities, a trace obstruction, root multiplicity and the energy test margin. The last lemma proves the mode count conditional on the character identity and an evaluation homomorphism. The spectral, cochain, circuit, isometry, CAR representation and locality arguments are on paper.
* [cochain.py](cochain.py) and [log](cochain.txt) compare the original gate phase with a separate integer charge oracle. The two-layer binary sphere is exhaustive. Larger moduli on two triangulations are sampled. Two incorrect variants serve as controls.
* [packet.py](packet.py) and [log](packet.txt) measure the original circuit with one marker at offset floor(N/2). At N = 1024 and cutoff 12 the average discarded weight on one Fourier axis over 64 frozen samples is 0.30041813. This is a conditional slice. The small-sphere joint tests use another cutoff. This example motivated changing the phase.
* [lock.py](lock.py) and [log](lock.txt) check star increments, corrected phases, the alternative using an inverse of three where available and 320 simultaneous occupation patterns over four moduli and two triangulations. Each before/after comparison in this log uses the same input for both circuits.
* [carry.py](carry.py) and [log](carry.txt) use five local shear amplitudes at N = 27 and a two-site matrix test at N = 9 with one extra frequency per neutral word and an auxiliary band from −3 to 3. This reduced chart tests compression, penalties, the final average and the two marginal states. It omits inactive clock degrees of freedom.
* [extension.py](extension.py) and [log](extension.txt) use integer charge characters, exact clock pairings, signed actions on all 65,536 reference occupation words and a complete two-mode basis check. The placement uses actual triangulation edges.
* [graph.py](graph.py) with [log](graph.txt) and [transfer.py](transfer.py) with [log](transfer.txt) are unchanged R257 sources. They replay the three-loop models including 72 two-particle blocks.
* [probe.py](probe.py) and [log](probe.txt) calculate all eight corners with link variation. A direct occupation construction checks the exterior-square matrices. A separate calculation tests a charge-three transfer through unit steps.
* Browser tests on the [interactive page](index.html) exercise every clock count, 32 link settings, five energy errors per link and restoration of the nominal case.

All examples are finite models. The simulated numbers are in assigned energy units. No external experiment is represented.
