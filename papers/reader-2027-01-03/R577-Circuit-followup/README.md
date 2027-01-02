# R577 · Follow-up on the separate purity circuits

These ten OpenQASM 3 files appeared after the measurement studies were assembled. They concern the two-copy purity check in the MGE work. Their detector differs from the balanced four-copy circuit in the main R577 archive.

[Offline calculation](audit.py) · [Transcript and source hashes](audit.txt) · [Main R577 study](../Draft-R577/README.md)

Run `python -B audit.py` using Qiskit 2.6.3 with qiskit-qasm3-import 0.6.0. It opens only the archived local circuit definitions. It parses each circuit and reads the measured quantum wires from their actual classical destinations. It simulates the state just before final measurements. Each outcome pair contributes a minus sign when both bits are one, so exchanging the two bits of a single pair is immaterial. Exchanging members between different pairs can change the observable. The script checks the two measurement orders explicitly.

The comparison values are the six-decimal ideal targets in Agent 3's export report. Gate counts refer to the supplied logical circuit. Actual compilation, hardware error, execution costs and applicability of the physical model remain untested. No cloud execution, credentials or hardware are required for the audit.