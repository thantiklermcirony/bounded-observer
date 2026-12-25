# Replaying R143

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Time reports](Time/TimeCost-log.txt) · [Arrival reports](Speed/Arrival-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the seven calculations and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope of the replay

* [TimeCost](Time/TimeCost.lean) checks six statements, including the integration of successive transfer bounds, the beta integral and the final estimate under a derivative hypothesis. [Arrival](Speed/Arrival.lean) checks four scalar statements about second moments, excess and late occupation.
* [Access](Access/check.txt) covers 200 reconstructions, an invisible change and tests of sharpness. [Time](Time/time_bound.txt) compares 200 controlled examples and checks the first nonzero term. [Pulse](Time/Pulse.txt) examines a nearly saturating control. [Tail](Time/tail.txt) retains and bounds an approximation error.
* [Device](Speed/device.txt) checks the four-lane Hamiltonian against its effective path. [Speed](Speed/check.txt) checks commutators, calculated probabilities and analytic bounds. [Chart](Speed/chart.txt) checks every one of 1,608 probabilities embedded in the page to absolute tolerance 1e-9. Browser checks exercise the display and controls. The curve uses linear connections between samples.
* The operator arguments, graph reconstruction, asymptotic speed theorem, physical interpretation and feasibility remain written work. The simulations use synthetic matrices. Nothing here reports an experimental measurement of the proposed device.
