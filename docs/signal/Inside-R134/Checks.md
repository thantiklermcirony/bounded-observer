[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R134/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproducing R134

[Guide](README.md) · [Replay script](../../../papers/signal-2026-12-25/Inside-R134/verify.py) · [File manifest](../../../papers/signal-2026-12-25/Inside-R134/SHA256SUMS.txt)

Extract the archive to a clean directory. From Inside-R134 with Python assertions enabled, run any of the following.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The first command checks SHA-256 file consistency, local Markdown links and recorded proof reports. The default adds eight standard-library calculations, comparing with the saved transcripts. The third command also recompiles the three Lean sources treating warnings as errors. The last adds the two interactive pages at 320, 390, 768 and 1200 pixels with Playwright and a Chromium-family browser. The tested environment is Python 3.12.14, Lean 4.37.0-rc2 with compiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e available via LEAN_PATH. Floating diagnostics can vary across hosts.

| File | Reports | Scope |
|---|---:|---|
| [Mirror](../../../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean) | 19 | Sparse stability, exact interpolation and an energy implication from an integrated clock rate |
| [Recoil](../../../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean) | 7 | Three tracers, finite-scale errors, midpoint stability, count change and an energy implication along a path |
| [Choice](../../../papers/signal-2026-12-25/Inside-R134/Choice/Choice.lean) | 7 | Change of policy, constant effect, limits on the advantage over another policy and the better fixed choice |
| **Total** | **33** | Includes supporting algebra |

Only subsets of propext, Classical.choice and Quot.sound are accepted in these reports. The [writer](Device/README.md), [direction count](Directions/README.md), [forward gate](Forward/README.md), full physical interpretations, error transfers to the energy, [figure analysis](Electron/README.md), [IDA confidence calculations](Choice/README.md) and sampling model use written arguments and numerical or exact arithmetic checks. No compiler certifies those as physical facts. The optional original-PDF replay in the electron note is separate from the offline archive.
