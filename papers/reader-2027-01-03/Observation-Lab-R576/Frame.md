# Paper 14 · Which two-qubit errors does randomization remove?

[Replacement helper and exhaustive matrix tests](frames.py) · [Output](frames.txt)

I inspected the frame routine in the supplied hardware runner. The source has been left unchanged.

| Gate | Runner | Proposed change |
|---|---|---|
| RZZ | All eight sampled Paulis commute with $Z\otimes Z$. They preserve both the target rotation and any error along that same axis. | Draw all 16 Paulis uniformly. Reverse the commanded angle on the eight anticommuting frames. |
| CX | All 16 table entries are correct up to a global phase. | Keep this action. The helper also compensates the two negative phases. |
| CZ | No branch handles this gate. It passes straight through. | Draw all 16 Paulis and conjugate the output frame by CZ. |

## Exact action

Write $H=Z\otimes Z$, $R(\theta)=\exp(-i\theta H/2)$. For input Pauli $P$ define $PHP=sH$, $s=\pm1$. The corrected sequence is $P$ then $R(s\theta)$ then $P$, giving $P R(s\theta)P=R(\theta)$ exactly.

For CX or CZ use output $Q=UPU^\dagger$ so $QUP=U$. The helper encodes each single-spin Pauli as $x+2z$, with $Y$ represented by both bits set. CX toggles the target $x$ by the control $x$ and the control $z$ by the target $z$. CZ toggles each $z$ by the opposite $x$. The physical Pauli strings omit a minus sign on CX inputs XZ and YY, and CZ inputs XY and YX, in gate argument order. The helper adds a global phase of $\pi$ in those rows. The matrix check verifies the corrected unitary on all 48 gate-frame combinations.

## Why the error model matters

Suppose the actual commanded rotation at angle $\phi$ is $R(\phi+e(\phi))$. After correcting the ideal target, the residual angle is $s e(s\theta)$.

* A fixed additive offset $e(\phi)=\delta$ becomes equally likely $+\delta$ or $-\delta$. Ensemble averaging gives $\rho\mapsto\cos^2(\delta/2)\rho+\sin^2(\delta/2)H\rho H$. At $\delta=0.02$ radians the stochastic ZZ probability is 0.000099996667. The original eight-frame rule leaves the full coherent offset.
* A fractional error $e(\phi)=\eta\phi$ gives $\eta\theta$ for every frame, including the corrected rule. For $\theta=0.7$ and $\eta=0.02$ all residual rotations are $0.014$ radians.
* For $e(\phi)=\delta+\eta\phi$ the residual is the same coherent gain error followed by the additive-offset mixture. An independently calibrated gain or a different error-control scheme is needed for that component.

CX and CZ permute all 16 frame labels. With ideal frame gates and a fixed output error $R(\delta)$ their exact ensemble also gives the above ZZ mixture. The script compares the full channel matrices in each test. It uses the first tensor factor for the first gate argument.

Run `python frames.py` with NumPy. These are exhaustive ideal small-matrix checks. The optional Qiskit wrapper is written for unconditional static gates and passed [96 Qiskit matrix comparisons](framecheck.txt) with both wire orders and global phase included, using [this check](framecheck.py). No backend or hardware results follow. An implementation needs signed rotations with an established error model, effective frame operations after compilation and enough random draws. Finite sampling, frame errors, gate-dependent noise and compiler cancellations can change the observed channel.

## Model versus runner

The first calculation in the source proposal was replayed separately. The [output](gate-sweep.txt) reproduces the 0.16% bias in the proposed noise model at 0.06. It applies a mixture directly in the model. The source runner uses only the commuting RZZ frames. Matching ideal matrices does not show that the assumed noisy channel has been implemented. The Ising exponent in the draft uses a full angle multiplying ZZ while the Qiskit RZZ convention uses a half angle. Compare offsets only after converting units. The proposed repair is a separate helper, with no change to the agent's source or notebook.
