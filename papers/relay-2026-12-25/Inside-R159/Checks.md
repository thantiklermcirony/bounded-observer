# Replaying R159

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Patch-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Patch.lean](Patch.lean) checks 20 statements. They include the following parts of the written arguments.

* **count, normalization, recover, twoPoint, lastLag, optimal** give the two-block calculation and its linear cost bound. The real coefficient model uses demodulated envelopes. Complex test packets enter through real inner products.
* **twoWaves, transfer, meeting** cover scalar identities for the longer packets, error transfer and the contact argument. The sine construction, finite evolution and speed theorem are written proofs.
* **unitFree, quadraticTest, intervalRefutation, sixReadings** cover the cancellation and contradiction for supplied scalar readings. [trial.py](trial.py) propagates and encloses the data independently.
* **spread, loop, compression, centre, paired, gaps, twoRadii** cover finite comparison inequalities, cancellations and interpolation. The spectral and analytic arguments in [Scale](Scale.md), [Dual](Dual.md) and [Width](Width.md) are written proofs.

Eight independent script runs are compared with the included transcripts. The [packet](check.txt), [control](local.txt) and [scale](scale.txt) demonstrations contain floating point. [Widths](width.txt) uses rational polynomial checks and floating point conditioning. [Trial](trial.txt), [paired scales](dual.txt), [finite witness](witness.txt) and [published intervals](evidence.txt) include exact arithmetic as detailed in the papers. The last replays the recorded boxes. For the additional source extraction use the instructions in [Evidence.md](Evidence.md) with the original paper supplied separately. The source PDF is outside this archive.

The browser check tests two controls for the 30-site example, the envelope sizes, all tolerance steps, links and overflow. All simulation inputs are constructed. The published figure is from a lattice simulation. There is no laboratory confirmation here. Neither the full argument nor a complete physical theory is encoded in one Lean proof.
