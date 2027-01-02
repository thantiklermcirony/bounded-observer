# R578 follow-up · What happens when the observer uses the same standard twice?

[Start with the paper](Exchange.md) · [Main edition](../Draft-R578/README.md) · [Overview](../Where-we-stand-R578.md)

The [two-speed wave system](exchange.py) implements a finite reversible repair process. The [three-setting argument](Transfer.lean) explains when energy conservation forces equality of second moments. The [one-bit construction](standard.py) and [successive uses](reuse.py) locate the difference left by an auxiliary standard in correlations. These last results are written proofs, with exact finite checks through 12 records. [Reuse transcript](reuse.txt).

## Further Agent 3 results and one correction

The original [five-call script](agent3five.py) is archived under a shorter name with SHA-256 ad1e12a3426dc7ea0f8a37ecada6c6bb3295403db8ba4905f6e10b619c4f1911. Our [rerun](agent3five.txt) reproduces the 27 cases, phase and coherence sensitivity, and the near-identity alternative that is accepted about 91% of the time. Only numerical roundoff differs in two lines from the supplied log. Use the 27-case result inside the stated family. Claims of cheapest controls are unproved and the script's fourth check is fixed zero-hit arithmetic. It does not implement the time-varying statistical test mentioned in its header.

**Correction to the archived advice.** The script suggests a single positive $X$ eigenstate catches both possible wrong Pauli flips. But $Y|+X\rangle=-iZ|+X\rangle$. The output rays coincide. Instead prepare a Bell pair, apply the tested spin operation to one half and compare with the expected $Y$ Bell output. The four Pauli outputs are orthogonal. This requires the reference and an ideal joint measurement. A global sign is still undetectable. [Calculation](spin.py) · [Results](spin.txt).

**Compilation.** The [native compilation check](compilecheck.py) uses Qiskit 2.6.3, Aer 0.18.4 and optimization level 2 with seed 578. The [gate counts](compilecheck.txt) change in four IBM-style files. The precursor goes from 88 and 264 two-qubit gates to 78 and 262. The vacuum goes from 88 and 264 to 80 and 264. This is a simulator compilation target. Gate counts do not validate noise scaling. The [readout audit](../Draft-R578/Collaboration.md) applies independently. We do not endorse broader equipment certification claims.

## Reproduce

Keep the sibling folders from the review archive. In the [same environment as the main edition](../Draft-R578/README.md#reproduce) run the [supplement verifier](verify.py) with the same arguments. The five default scripts, optional compilation check and four Lean declarations have their own [manifest](SHA256SUMS.txt) and [replay report](../R578-exchange-replay.txt). No external device calls are needed.
