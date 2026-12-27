# A four-contact test with a blind decision rule

R288 · [Mathematical guarantee](Boundary.md) · [Exact arithmetic and planning table](calibration.py) · [Numbers](calibration.txt)

**Proposed experiment. No trials have been performed.** This is a smaller test of the general calibration theorem. It uses a different angle from the 315-contact example.

## Define the two questions

Take an equal-charge two-dimensional input with basis $h,k$. Use rays $d_0=h$, $d_1=\cos(\pi/8)h+\sin(\pi/8)k$. Use the same binary output question $Q$ under both labels. An ideal example rotates the input ray of its own label into the yes output and its perpendicular into no. Unknown interactions with an internal memory are allowed. The promise is tested along one prescribed history. Each preparation must reproduce the same initial law for its label, with no side channel announcing which procedure is in use.

Set $P_j=|d_j\rangle\langle d_j|$, $W_j=I-2P_j$, $W_o=I-2Q$, and $\psi=(h-i k)/\sqrt2$. Then $W_1 W_0^\dagger\psi=e^{i\pi/4}\psi$. Each of the two candidate questions on $\psi$ has equal probabilities for yes and no.

## Part one · Independent calibration

1. For each labelled setting take 600 independent preparations. Before each preparation draw a private uniform integer $t$ from 1 to 4. Do not condition the draw on an output.
2. Feed $\psi$ on contacts before $t$, discarding the output. At contact $t$ measure $P_j$ on $\psi$, send the resulting state and read $Q$. Equivalently prepare the yes or no eigenstate with an independent fair bit. Record disagreement with that bit as a mismatch. Do not retry a lost trial. Count any missing or invalid result as a mismatch.
3. Proceed to a certificate only with **zero mismatches** on all 1,200 preparations. A failure of this stringent rule is inconclusive about the theorem. Repeating the plan until it passes would invalidate its stated error rate.

The per-label rejection probability is the mean over those four histories. With $p=1/160$, the union bound on falsely certifying either labelled rate at or below $p$ is $2(1-p)^{600}<0.04649$. The two labels need not be independent of each other for this union bound. The calibration needs 3,000 device contacts in expectation and 4,800 at most.

## Part two · Blind test

Use 100 new independent preparations, each with a concealed fair random label held fixed for four contacts. Prepare the retained control in an equal superposition. For each contact use $\psi$ and apply $W_0^\dagger$ before and $W_o$ after the box on branch one only. Discard the signal. Read the control in the plus/minus basis, predicting label zero for plus and label one for minus. Record missing or invalid guesses as errors. Include all 100 decisions. No tuning, label revelation or optional stopping until all decisions are locked.

The exact mathematical lower bound on success after calibration is

$$
 \cos^2(4\arcsin\sqrt p)=1-16p(1-p)(1-2p)^2=0.90309384765625.
$$

For this use $\arcsin\sqrt p < \pi/16$, within the first regime. Reserve the difference above 0.90 for a separately justified bound on implementation errors. If the full preparation, coherent control, final measurement and missing-result effects degrade success by at most 0.003, the conservative prediction is at least 90%. This is a requirement of this decision rule, not an assertion that available hardware meets it. Separate calibration readout error must already be included in the mismatch ceiling. Without these conditions the interpretation fails.

**Flag a discrepancy if calibration passes and at most 80 of 100 decisions are correct.** The binomial lower tail at success 0.90 is below 0.001979. The combined false discrepancy probability is below 0.05 by a union bound, assuming the prescribed independence, faithful calibration and implementation bounds. The blind stage costs 400 more contacts. Count 3,400 in expectation if both stages run, at most 5,200. Directly replay the [rational calculation](calibration.py).

## Why start small?

At the near-critical angle $\pi/630$ with 315 contacts, the same zero-mismatch design for 90% ideal success needs about 3.54 million preparations per label, over a billion expected calibration contacts. The decision uses little persistent memory, while confirming its assumptions can be expensive.

A discrepancy would first require auditing drift, inadvertent history selection, loss, phase control and whether the declared interface exhausts the influences on the device. Agreement tests a conditional prediction shared with standard quantum mechanics. It cannot by itself establish the Bounded Observer programme as a unique theory of nature.
