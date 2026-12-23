# Which clock can an observer hear?

**Bounded Observer · R49 · Working research · 23 December 2026**  
[Interactive experiment](index.html) · [Sound theorem](Sound.md) · [Wave calculation](Wave.md) · [Four-count test](Contrast.md) · [Two-qubit circuits](Emulator/README.md)

Can the material that carries a clock move, supply its own energy to the expansion and retain a measurable phase? **Yes within the explicitly reduced model here.** Whether the observer sees the motion depends on what the instrument counts. The same physical solution carries a uniform clock charge and a moving combination of charges. Both are conserved. One detector sees the excess reverse direction and the other sees nothing happen.

The more general result is an inverse problem. Two material laws can give the same expansion history and clock rate while assigning different energies to fluctuations. When just two conserved currents are active, the two local sound speeds can reveal that missing curvature. This yields a prediction about a phase experiment. An extra conserved charge can hide from all of those acoustic readings and change the prediction.

## What changed after R48

R48 had a clock whose composition moved with each parcel of matter. It identified a stability condition and a lower bound on a collective signal. It left open whether the components could actually move relative to one another. Here we give two different local actions and show how they disagree when matter moves.

| Test | What happens in the calculation |
|---|---|
| [Common motion](Sound.md) | At starting density, two actions give the same clock and expansion. The squared sound speeds are about (0.122515, 0.544152) in one and (1/3, 1) in the other. Both recover the same response coefficient 1.04758637 at half density. |
| [Relative flow](Flow/README.md) | In the action using two independent rest densities, an explicit counterflow has a pair of nonreal characteristic speeds. Demanding causal propagation at every subluminal relative velocity selects a single coefficient within this quadratic family. Changing the allowed inertia changes that conclusion. |
| [Redistribution](Current.md) | A second action splits into a fluid and a free relative scalar. The latter can use a selected integer-charge sector of the earlier compact comparison field. Its local equations permit spatial transport. |
| [Energy and coherence together](Wave.md) | Six matched scalar waves give an exactly homogeneous and isotropic classical stress. After quantizing this restricted system, a chosen weighted charge is positive and then negative in one trial with probability above 99.91%. A separate collective statistic survives the wave load. |
| [Internal phase reference](Reference/README.md) | Four count probabilities can read phase curvature at fixed total species charges. If only the aggregate populations enter the energy, the reference fails completely. |
| [Competing dynamics](Contrast.md) | For identical matter and drive calibrations, allowing the expansion rate to depend on each branch versus using one common rate gives a limiting phase gap of 0.051571 radians. The finite example retains the difference with the reference, coherent wave and finite drives included. |
| [Ordinary matter control](Lattice/README.md) | Six bosons can move between two cells while retaining detectable correlations. The finite example puts all six on the right with probability 54.15% and also passes the unconditional pair test. Gravity is absent. |
| [Executable control](Emulator/README.md) | Two logical qubits and eight steps reproduce the small example's phase within 0.0031 in complex amplitude. This supplies an alternative mechanism that can imitate the reading. |

These tests use different preparations, scales and access. The two-current inverse, fixed-total phase protocol and two-cell transport experiment do not constitute one implemented apparatus.

## How to read the results

1. Start [the display](index.html) at full density. Advance to the point where the charge profile is momentarily uniform. The current is still flowing. Switch the detector to the isolated clock. Identical geometry and energy now accompany a different report. The display evolves a reference Gaussian mean and shows the predicted limiting correlation.
2. The [derivation](Sound.md) explains exactly when two sound speeds fix that correlation. The [integer-charge test](Reference/README.md) gives an alternative reading that can expose a hidden current. At $N=64$, the same acoustic records allow phase predictions of 0.492319 and 0.756480 radians under the two specified preparations and laws.
3. The [finite comparison](Contrast.md) explains what the gap measures. A smaller [emulator](Emulator/README.md) uses a programmed auxiliary quantum system. Reproducing the output on that system would validate the control logic. It would not establish the cosmological origin of the phase.

## Scope and remaining questions

The probability above uses $N=10^{12}$ and refers to a small signed excess, with initial weighted fraction about $1.21$ parts per million. The finite phase comparison with priced controls uses $N=10^{24}$, a separate design with a large coherent transfer. Neither number is a measured population. Exact wave stress cancellation is sensitive to symmetry. Quantization is performed **after** imposing the classical spatial restriction. A readout on charges distributed across a torus requires a physical collection process. The charge and energy cost of a reference is included in the homogeneous test, but building its controls from causally available signals remains open.

The strongest next check is whether a localized receiver can give a bound of the same kind without being granted a global quadrature measurement, a tuned endpoint and access to the common clock mode. It should include the energy of collecting the signal and quantify loss under imperfect spatial matching. No inference about actual particles, a unique universal dynamics, living observers or experience follows from success in these models.

## Reproduction

Extract the archive without changing line endings. With Python 3.12 and NumPy 2.3.5 run the first command. The second also uses Node.js and Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean path. The third adds optional Qiskit 2.6.3, also tested separately with NumPy 2.5.5.

~~~text
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --qiskit
~~~

[Verifier](verify.py) · [Checksums](SHA256SUMS.txt) · [Sound proof](Sound.lean) · [Sound axiom audit](Lean-log.txt) · [Transport proof](Wave/Transport.lean) · [Transport axiom audit](Wave/Lean-log.txt)

There are 15 Lean statements in each file. They include the integrated inverse, the scalar root estimates, a weighted finite-difference inequality, and numerical implications given the error inputs. Their dependencies are the standard Lean axioms shown in the logs. The field equations, operator domain justification, quantum and statistical interpretation and some inequalities are written proofs. Eight standard Python runs include exact rational bounds and numerical tests. The optional ninth runs the circuits in an independent simulator. No hardware jobs, journal submission or online release accompanied the calculations.
