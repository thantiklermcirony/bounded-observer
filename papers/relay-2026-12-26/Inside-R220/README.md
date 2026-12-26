# How much of the world can reach a finite observer?

**Daniel John Murray · The Bounded Observer · R220 · 26 December 2026 · Local research edition**

[Interactive experiment](index.html) · [Mathematical result](Endpoint.md) · [Exact certificate](Certificate.md) · [Checks and limitations](Checks.md)

Imagine a line of coupled resonators. Someone may have disconnected the last one. You can touch only the first. You get one launch and one deadline. Can you tell which world you are in? If you need something to compare the returning signal against, it must come out of your own supply.

Two conclusions stand out. First, even when the hidden chain is unchanged, which part of the record survives to the deadline changes the power of time in the cost of learning about it. Second, when an observer must pay for a quantum reference, the best reference design in a specified limit leads to the same mathematical optimization across these chains. Solving that optimization leads to a question about how far a solution of a nonlinear differential equation can extend.

## Start with the mathematics

The [endpoint paper](Endpoint.md) gives a two-way argument for the greatest possible right endpoint of any real solution of the first Painlevé equation regular all the way from negative infinity. Its extremal value satisfies

```math
 3.00016645<z_*<3.00018141 .
```

The argument identifies a unique extremal solution by a separate minimum over probability distributions on the half-line. The [certificate](Certificate.md) bounds that minimum by two polynomial inequalities and exact integrals. A [short Python checker](shape.py) needs only the standard library and [rational data](shape.json). The theorem also uses existence and approximation from [Sharp section 3](Sharp.md). The proof does not require choosing any physical model.

## Start with the physics

The [return paper](Return.md) asks how many excitations a passive, resonant quantum chain needs in order to distinguish the two hypotheses with a fixed probability of success above chance. The central comparison uses the same open lead, hidden links and initial access. Only the readout changes. Each exponent below describes the cost up to fixed factors as $T\downarrow0$.

| Accessible record | Cost for $n$ hidden links | Exponent at three links |
|---|---|---:|
| Emitted field alone | $T^{-(4n+1)}$ | 13 |
| Remaining launch site alone | $T^{-(4n-1)}$ | 11 |
| Both together | $T^{-(4n-2)}$ | 10 |

[Control section 5](Control.md) proves the comparison. With the emitted field alone the leading constant is also determined. At three links, halving a short deadline costs a factor approaching **8,192**. A high-precision calculation of the squared waveform separation ratio at durations 0.0001 and 0.00005 in the example units gives 8,191.8479. [Pulse log](pulse.txt)

[Bandwidth](Bandwidth.md) changes the detector itself. A single stored mode gives exponent 14 at three links. A filter followed by emission gives 15 at fixed finite filter rate, approaching the direct port law when the filter is fast compared with the trial. Equation (7) supplies the crossover and a proposed test with independently calibrated parameters.

## How the two questions meet

1. [Reference](Reference.md) gives the exact finite-total optimization. The reference counts against the same total as the launch. Equal-prior decisions use the entire accessible quantum state.
2. [Curve](Curve.md) treats a reference comparable to fluctuations in the arrival count. The limiting optimal distribution has a unique finite support at fixed budget. In the three-link example with $Nd^2\to1$, counting alone gives 69.68% success. Retaining the temporal modes gives 89.34% without a reference, and a simple two-number reference gives 89.58%. The limiting ceiling is 89.75%. The example pair is an attainable design, with no assertion of optimality. [Numerical check](sectors.txt)
3. [Gap](Gap.md) proves the rate at which the accuracy ceiling can be approached with a larger reference. The loss from diverting particles competes with a fourth-power penalty from a mismatch in count distributions.
4. [Sharp](Sharp.md) derives the leading coefficient. With $\sigma=\sqrt{Np}$ the best mean reference count has scale $(N\sigma^4)^{1/5}$. The remaining shape problem minimizes $\int (f'')^2/f$ at fixed mean, with the density extended by zero below zero. [Endpoint](Endpoint.md) derives the same quantity in reverse from Painlevé I. These are different scales of reference use. Finite support in step 2 is consistent with a continuous distribution in step 4.

## Pressure tests on the observer

| Change | What the draft finds |
|---|---|
| [No calibrated clock](Timing.md) | Two distinct uncalibrated exponential channels and $n+2$ shared time bins per output recover the connected chain in relative units from ideal population records. Finite counts preserve the link-test exponent under the stated separation assumptions. Gain drift can erase the answer. |
| [Local control](Control.md) | With the lead closed, keeping the launch site and allowing auxiliary modes changes the best excitation cost. For three links, the exponent falls from 10 without control to 8 with optimized static coupling, 7 with bounded programmable coupling and 6 with sufficiently rapid control. |
| [Mechanical oscillators](Springs.md) | With a different Hamiltonian and energy budget, the local recorder costs order $T^{-(8n-6)}$ in launch energy. An equilibrium preparation can already contain evidence of the link before the trial. |

## Where this leaves the programme

R219 examined a classical recorder coupled back to its source. R220 supplies quantum decision problems with explicit record access, noise and reference costs. The passive chain uses first-order hopping amplitudes. The mechanical study quantizes a finite chain with a terminal oscillator readout. Neither calculation quantizes the full R219 storage string.

The common result is a precise dependence on what the observer can keep, compare and control. The analysis assumes Hilbert space, Born probabilities, specified Hamiltonians, preparation rules and ideal measurements. It does not derive those laws from boundedness, select the particles or constants of our universe, or establish a theory of everything. The dimensionless endpoint is a mathematical bound. No physical observation of that value is claimed.

**Most consequential next test.** Give the observer a finite, autonomous physical memory and clock with fixed couplings. Require its joint Hamiltonian to produce the record, the comparison and a readable final decision. Determine which gains survive a budget that includes the cost of implementing those operations. A difference that disappears when the ideal readout is removed would locate another assumption doing physical work.

All numerical observations in this edition come from equations or generated states. [Verification](Checks.md) identifies precisely what was formalized and how to replay each component. Independent mathematical and experimental review remain outstanding.
