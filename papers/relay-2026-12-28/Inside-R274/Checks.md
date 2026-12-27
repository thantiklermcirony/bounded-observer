# Reproduce R274

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R274. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build FromInside.FromTheLaw
lake env python -B /absolute/path/to/Inside-R274/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Saved replay |
|---|---|
| [Record.lean](Record.lean) | [33 dependency reports](Record-log.txt) |
| [flux.py](flux.py) | [27 exact curvature cases and 9 local inversions](flux.txt) |
| [rain.py](rain.py) | [Anchored reconstruction and failures under noise](rain.txt) |
| [average.py](average.py) | [2,700 simulated noisy histories across nine configurations](average.txt) |
| [hidden.py](hidden.py) | [Indistinguishable histories and shrinking terminal layers](hidden.txt) |
| [past.py](past.py) | [Sudden and finite transitions, two late samples](past.txt) |
| [slope.py](slope.py) | [Two-mass extrapolation, failed early pair and label test](slope.txt) |

The formal result imports the actual FromInside.FromTheLaw module and uses its existence theorem. The source at the pinned commit was compiled before this replay. It has pre-existing linter warnings. The new Record.lean is compiled with warnings treated as errors. The numerical scripts use deterministic seeds or deterministic inputs. The display uses only local code and data.

The formal file verifies the reparametrization and finite-control ambiguity in that library, affine switch and covariance identities, selected steps in the tidal and anchored inverse, two steps in the stability algebra, monotonicity of the squared memory integrand and selected limiting identities. It does not formalize the numerical computations, the differential geometry, the complete estimates, asymptotic expansion, proof of stability or an experimental result.

The research question was developed in dialogue with the local drafts *Weight sets the distances* and *Light takes weight away*. The radiation and shared-light computations are separate work. All inputs needed for the new calculations are supplied here. No private companion drafts are required to run the scripts.
