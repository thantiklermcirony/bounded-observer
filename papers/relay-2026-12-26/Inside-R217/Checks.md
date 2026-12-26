# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R217 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R217/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## What the 32 statements cover

| Source | Number | Checked scope |
|---|---|---|
| [Relay](Relay.lean) · [log](Relay-log.txt) | 10 | Diamond cancellation, deadline estimates, flux and cost algebra |
| [Access](Access.lean) · [log](Access-log.txt) | 4 | A finite cutoff bound, loss of uniform access and a conditional equivalence given the construction and analytic estimates |
| [Cost](Cost.lean) · [log](Cost-log.txt) | 9 | Trial inequalities, rational clock residual and fit obstruction |
| [Sensor](Sensor.lean) · [log](Sensor-log.txt) | 9 | Adaptive Gaussian mean and variance identities, observation interval bounds |

The PDE arguments, passage to minimizing solutions, Fourier localization, probability laws and physical interpretation are analytical work for review. In particular the formal equivalence takes the analytical implications as hypotheses.

## Calculations

- [binding.py](binding.py) · [output](binding.txt) uses rational arithmetic for the trial and four-speed bounds.
- [reading.py](reading.py) · [output](reading.txt) compares two volume computations and checks two noise models by Monte Carlo. Browser mode compares the [interactive display](index.html) with the Python formulas.
- [halo.py](halo.py) · [output](halo.txt) checks the Fourier response to prescribed data. It does not compute a minimizing state.

All scenarios and data here are mathematical examples or generated trials. The scripts do not fetch any data.
