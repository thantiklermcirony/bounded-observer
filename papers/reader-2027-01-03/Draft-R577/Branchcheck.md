# Reading the balanced circuit in the right order

**R577 · Agent 3 export check**  
[Corrected OpenQASM 3](balanced.qasm) · [Branch simulation](branchcheck.py) · [Output](branchcheck.txt)

The original export puts the first measured qubit of each logical pair into register bit 0. The decision table treats that qubit as the **high bit**. This exchanges the 01 and 10 control branches. Correct both pairs of measurement destinations, sending qubits 2 and 3 to mid-circuit bits 1 and 0, then qubits 0 and 1 to final bits 1 and 0. The supplied correction also retains more digits of the rotation angles.

For balanced flags, group like flags into the two input pairs. Let $d$ and $e$ be the integer mid-circuit and output registers. The sign is positive for $d=e=0$ or for nonzero $d$ with $e\ne d$. Multiply by the product of all four observed left parities before classifying positive as same axes. Omitting that multiplication loses the distinguishing signal when averaging the signs. With those parities averaged the balanced circuit uses 4.5 CNOTs on average. The complete ideal protocol averages 31/16 CNOTs. Gate minimality remains open.

| Parsed OpenQASM | Correct XOR labels | Balanced signed trace | Complete ideal score at strength 0.4 |
|---|---:|---:|---:|
| Original | 8/16 | 112 | 50.52% |
| Corrected | 16/16 | 160 | 50.64% |

The complete scores use the same ideal equal-flag and uninformative branches in both cases. To test the actual decision including coherent superpositions, the script propagates all input columns through **each of the sixteen measurement records**. It compares the resulting signed effect with the matrix sign of the independent Pauli expression in R576 Observe §1. Operator-norm error dropped from 1.73205 to below $10^{-12}$. This is an ideal circuit check only.

Run `python -B branchcheck.py` with NumPy, Qiskit and qiskit-qasm3-import. The script reconstructs the original assignments and rounded angles for regression. Supplying the original export as a command-line argument produced the identical transcript. Its SHA-256 was `41aa0569c97511c381c2124189ae7d3143a7dde0fc3c88bcdd00a0a348821a3c`.

[Error conventions](Readerror.md) use complete pair replacement with probability $p$. Applying one uniformly selected nonidentity Pauli with probability $q$ on two qubits gives $p=16q/15$ by averaging all sixteen Paulis. Thus the ideal-separate crossover of 16.47% replacement corresponds to 15.44% nonidentity Pauli faults on the corrected detector.
