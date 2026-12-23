# Two probes, one clock and a test at any time

**R76 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Derive the interaction](../Meter/README.md) · [Test plan](../Test.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Pair.lean) · [Compiler](Lean-log.txt)

Connect two initially independent probes to the same final exchange of the clock. Repeat the experiment with both disconnected, keeping the clock rate and the query protocol unchanged. Let

- $P_0$ be the chance of completion without the probes,
- $R$ be the chance of completion with both probes,
- $F$ be the fidelity of the two probes on completion with $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt 2$.

Under the coupling specified below, for **every query time**, including any common distribution of times,

$$
\boxed{2RF=P_0.} \tag{1}
$$

The left side is twice a joint probability, which also defines it if there are no completions. When readiness drops below the reference value, the completed probes must be entangled. This result uses coherent quantum evolution and a specified common interaction. It does not derive quantum mechanics from records, or demonstrate entanglement mediated by physical gravity.

## 1. Why the timing drops out

Attach two degenerate probes to the same marked active exchange, prepared in $|00\rangle$. Take $M=k(Y_1+Y_2)$, with $Y_j$ the Pauli y matrix of the indicated probe. Other operations leave the probes alone. The [feedback equation](../Meter/README.md) fixes the forward block as the original hop times
$$
K=(I+i\lambda M)^{-1}.
$$
The reverse block uses its adjoint. There is one terminal configuration with a single incident exchange. A whole terminal data register with the original common data gate works too. The probes start outside the terminal configuration. Any field, travelling packets, flux and clock state common to both runs can be included in the rest of the system. We use independent probes, with no additional probe-environment coupling.

Write $|+\rangle,|-\rangle$ for the y eigenvectors $(1,\pm i)/\sqrt2$. In this basis the input has amplitude $1/2$ on all four products. The terms $|+-\rangle,|-+\rangle$ both have $M=0$, so **the entire generator there is unchanged**. Those two probe components remain coherent with the very same clock state. Their normalized sum is $\Phi^+$. Thus the joint probability of readiness and this Bell projection is exactly $P_0/2$. This also proves (1) for any gain including zero. Linearity extends the joint statement to mixtures and common timing jitter. Average joint probabilities before dividing by readiness.

The remaining two components see opposite phases and equal reductions in the endpoint weight,
$$
s=2k\lambda,\qquad r=(1+s^2)^{-1/2},\qquad \theta=\arctan s .
$$
Conjugate the terminal configuration by the phase $e^{\mp i\theta}$. Each sector now reduces to a scalar endpoint modification by $r$. Let $P_r$ be its completion probability. The completed, unnormalized state from a pure preparation can be written as

```math
\frac12\left[(|+-\rangle+|-+\rangle)u+
(e^{-i\theta}|++\rangle+e^{i\theta}|--\rangle)v\right],
\quad \|u\|^2=P_0,\quad\|v\|^2=P_r .
```

The vectors include all remaining registers and need not be parallel. Consequently $2R=P_0+P_r$. A mere rotation on each crossing has $r=1$ and predicts $R=P_0$. The [flatness theorem](../Flat/README.md) gives a wider obstruction to extracting route information with reversible independent tags.

## 2. A test with local records

Use three matched sets of runs with both probes read in x, y or z after successful completion. The axes refer to fixed, calibrated qubit bases. Let $E_x,E_y,E_z$ be mean products of the two $\pm1$ answers, counting a missing report as zero in each set. Write $C=E_x-E_y+E_z$. Multiplying out Pauli matrices gives
$$
4|\Phi^+\rangle\langle\Phi^+|=I+X_1X_2-Y_1Y_2+Z_1Z_2 .
$$
It follows that
$$
\boxed{C+R=2P_0,\qquad C-R=P_0-P_r.} \tag{2}
$$
A separable conditional state obeys $C\le R$. For each product state the conditional expression is $x_1x_2-y_1y_2+z_1z_2$, at most one by the length bounds on Bloch vectors. Averaging preserves the bound. Thus a positive value of $C-R$ is a witness under trusted, basis-independent selection. This is not a loophole-free Bell experiment.

The use of Pauli measurements to witness Bell-state fidelity is established in [White and colleagues](https://arxiv.org/abs/quant-ph/0308115). Joint parity measurement can entangle two qubits, as illustrated by [Ristè and colleagues](https://arxiv.org/abs/1306.4002). Those experiments and methods do not test the proposed coupling here. The issue in this paper is the link between the unmodified clock and the measured joint probabilities.

With $k=1/2$, $|\lambda|=1$, the [financed 36-slope example](../Meter/results.txt) at the planned time has $P_0>0.999933$, $`0.8200<P_r<0.8336`$. The resulting conservative predictions are

| Observable | Prediction |
|---|---:|
| Readiness $R$ | $`0.90996<R<0.9168`$ |
| Conditional fidelity $F$ | $>0.5453$ |
| Conditional three-axis sum $C/R$ | $>1.181$ |
| Witness per launch $C-R$ | $>0.1663$ |

Slowing the final exchange can **increase** readiness at other times. The identity is independent of that sign. The entanglement guarantee uses the chosen interrogation period. In 37 of 144 deliberately varied [numerical cases](results.txt) readiness increased for the attenuated sector. These cases have no population interpretation.

## 3. Common and independent reversal

Reverse a meter's coupling sign by conjugating its y operator by its z matrix. This leaves its input $|0\rangle$ unchanged. Reversing both together therefore conjugates the completed state by $Z_1Z_2$, leaving readiness, $\Phi^+$ and all three products unchanged. The witness survives a common unbiased random sign. Independent unbiased randomization on each launch instead gives

```math
\frac14\sum_{a,b=0}^1 Z_1^a Z_2^b\,\rho\, Z_2^b Z_1^a
=\mathrm{diag}_{00,01,10,11}(\rho)
```

for the unnormalized completed probe state. Every off-diagonal element changes sign in at least one average. The state of the two probes, ignoring the sign records, is now separable. Readiness is unchanged. Equation (1) with the fixed $\Phi^+$ target is generally lost. Keeping the signs and correcting the readout would undo this control.

This control changes the probe couplings **at the same site**. It does not randomize the 34 directional references of the [extended clock law](../Symmetry/README.md), which can block completion. In that extension a joint sector with a common sign can multiply $\lambda$ here. The [two-stage test](../Selection/README.md) also distinguishes retained and refreshed signs, using a different response.

These results do not impose time reversal on the full apparatus. For a reversal-even probe axis in a real basis one may use $\sigma_x$ in place of $\sigma_y$ and a separate odd reference in the response. A fixed rotation around z takes the old axis to the new one. It also changes the Bell target to $(|00\rangle-|11\rangle)/\sqrt 2$ up to phase. All measurement bases and any idle preparation must be rotated consistently. The reference preparation and other matter gates still need their own symmetry analysis.

## 4. What could mimic it?

**An exact rival.** Define the projector $\Pi=(I+Y_1Y_2)/2$ onto equal y signs. For every gain the hop in (1) of the [meter paper](../Meter/README.md) has the factor
$$
K=\exp[-i\theta(Y_1+Y_2)/2]\big[I+(r-1)\Pi\big].
$$
Apply its two factors on an eigenvector to verify the equality. An ordinary Hamiltonian with this explicitly chosen parity-dependent hop and two spin rotations has exactly the same dynamics, even away from the output. It requires no concept of scale. The interaction is a change in Hermitian hopping when paired with its adjoint. It is not a lossy operation paid for by discarding trials. A direct parity pickup is a real alternative explanation. Although (1) of the meter paper uses a sum of probe operators, solving it generates a joint interaction. No inference that gravity must be quantum follows.

In fact (1) here requires only that the two canceling sectors preserve the same unprobed evolution, that no sectors mix and that the initial weights are as specified. This tests a structural condition on a class of models. The particular numerical readiness interval tests the stronger interaction postulate.

**A distinct alternative from finer subdivision.** Suppose the factor on one marked hop is the product of $n$ equal response factors evaluated at $s/n$. Its value in an equal-sign sector is $(1+is/n)^{-n}$. The squared magnitude tends to one and the phase tends to $-s$. The two-half product is already different for every real $s\ne0$ as a complex factor, since $(1+is/2)^2=1+is$ would force $s=0$. More generally a continuous family $K(s+t)=K(s)K(t)$ with derivative $-i$ at zero must solve $K'=-iK$ and is a pure phase. At $s=1$ the squared magnitudes for one, two and eight pieces are $0.5,0.64,0.88335$. These are alternative rules for constructing the **same hop**. Subdividing the actual evolution time of a fixed Hamiltonian would leave the answer identical.

The test therefore highlights a physical choice. If the response is invariant under arbitrary subdivision in strength, this specific slowdown is excluded. If it is a self-consistent coupling at a single meeting, the resolvent law is possible. The present premises do not choose between those interpretations.

## Scope

[Lean](Pair.lean) verifies cancellation in the coupled web, scalar amplitude bookkeeping, the separability bound, probability implications and parts of the sign and subdivision arguments. The Hilbert-space reduction, construction of a read and physical interpretation are written arguments. [Python](check.py) evolves 144 small complex graph cases, including the rival hop, a pure rotation, mixtures and the two reversal protocols. No measured data entered the calculation.
