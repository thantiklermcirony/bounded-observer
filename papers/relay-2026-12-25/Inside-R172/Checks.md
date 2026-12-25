# R172 verification map

[Guide](README.md) · [Proof on paper](Record.md) · [Verifier](verify.py) · [Contents and SHA-256](SHA256SUMS.txt)

## Formal scope

There are **24 named Lean statements including supporting lemmas**. The top-level result is [Arrival.record](Arrival.lean). The argument works in the spectral representation of finite autonomous quantum dynamics. Set $d=n+1$ and $x_i=(E_i-E_0)T/(\pi\hbar)$. Lean's time variable in Arrival is $u=\pi t/(2T)$. Supply a finite family of nonzero orthogonal launch components at nonnegative coordinates including zero, a self-adjoint linear readout fixing the normalized arrival state, and annihilation of the projected moments through order $n$. An orthogonal projector satisfies the readout requirement. The proof allows more general self-adjoint maps. The interpretation as an event probability uses a projector.

The conclusion is that some active coordinate is at least $d$. If all are at most $d$, each integer slot is filled and the squared projected norm equals $\sin^{2d}u$ at every real $u$. Moment.grid separately confines every coordinate to these slots. Energy units, spectral decomposition and the graph interpretation of the moment zeros are supplied in the paper.

| Lean file | Statements | Scope | Report |
| --- | ---: | --- | --- |
| [Flight](Flight.lean) | 6 | Real amplitude recurrence, existence, uniqueness and transfer | [Output](Flight-log.txt) |
| [Moment](Moment.lean) | 5 | Nonnegative trigonometric witness, support and speed | [Output](Moment-log.txt) |
| [Law](Law.lean) | 5 | Vector polynomial, phase chord and completion probability | [Output](Law-log.txt) |
| [RecordLaw](RecordLaw.lean) | 5 | Passage from vanishing power moments to both tests and the combined result | [Output](RecordLaw-log.txt) |
| [Arrival](Arrival.lean) | 3 | Spectral evolution, projection pairing and the combined theorem | [Output](Arrival-log.txt) |

The scalar weight formula, graph layers, simultaneous input theorem, finite-error bounds, local Hamiltonian constructions, continuum estimates and quantum resolution results have written proofs. Their full contents have not been formalized in Lean. No formal statement identifies a physical law from boundedness alone.

## Calculations

| Program | Independent calculation or test | Saved output |
| --- | --- | --- |
| [chain.py](chain.py) | Rational moments to distance 64, inverse couplings through 32 sites, complex layered graphs and early-read bounds | [Transcript](chain.txt) |
| [loop.py](loop.py) | Local signal, moving marker and bit, 48 to 588 dimensions, all input columns and two controls | [Transcript](loop.txt) |
| [tolerance.py](tolerance.py) | Rational interpolation and conservative constants for the launch-energy spread | [Transcript](tolerance.txt) |
| [separate.py](separate.py) | Interacting spins, local records, folded clocks, unequal rates and missing compensation | [Transcript](separate.txt) |
| [packet.py](packet.py) | Bounds and radial numerical estimates at two mesh widths | [Transcript](packet.txt) |
| [resolution.py](resolution.py) | Rare-pair accounting, coherent discrimination and local error bounds | [Transcript](resolution.txt) |

## Reproduce

From this extracted directory use Python with assertions enabled. The first command checks the internal digests, Markdown targets and saved Lean dependency reports. The second adds all six calculations with NumPy. The third also tests the offline interactive page with Playwright and a local Chromium-family executable.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

The page test compares 500 settings and all distance probabilities at each of four widths, checks all five presets, keyboard operation, links, script errors and horizontal overflow. The layout was also inspected at 320 and 1180 pixels.

Use the [pinned Lean environment](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal) with its dependencies built. The binary must be on PATH and LEAN_PATH must resolve the compiled dependencies from the verifier's working directory. Use absolute library paths if necessary.

```text
lake env python -B "/absolute/path/to/Inside-R172/verify.py" --lean
```

The verifier uses a temporary build directory and treats warnings as errors. It compares the printed dependencies with the transcripts and accepts only propext, Classical.choice and Quot.sound. Browser and Lean flags can be combined. Reference run with Python 3.12.14, NumPy 2.3.5, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Floating-point formatting may vary by platform. Digests detect changed files relative to the recorded manifest. They do not authenticate authorship.
