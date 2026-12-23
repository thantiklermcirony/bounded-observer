# Which part of the clock result could be wrong?

[Overview](README.md) · [Reproduction](Checks.md) · [Earlier independent test](../R73/Test.md)

## Separate four questions

1. **Does the programmed clock execute the intended experiment?** Independently implement a small dressed chain from [Walk](Walk/README.md). Use noncommuting neighboring gates. Compare the amplitudes of all reached cuts against the bare clock evolved separately with the gates applied afterward. On the physical triangle, hide the launch and the first word from the [decoder](Experiment/Arrival.md). Reverse one scale input as a negative control. Record all mismatches and the first differing edge. Do not sample forward orders and interpret them as probabilities from the Hamiltonian.
2. **Does exact timing cost really force uniformity?** Choose arbitrary finite independent Hermitian references and nonzero open-chain couplings. Solve the simultaneous kernel problem at small size, with folded assignments for longer chains. Compare the reduced state to the [predicted form](Sharp/README.md). A single exact allowed state with unequal cut probabilities refutes the theorem. Also solve with the total cost alone and with one missing local exchange. Extra solutions there help establish the role of locality and connectivity.
3. **Does the record have to survive?** Independently solve for the outgoing clock value using charge conservation before testing both prices. A passive solution with reduced continuing charge inside the [published assumptions](Experiment/README.md) defeats the inequality. Test the modified expansion with the stated rational values. A discrepancy in the active-reader counterexample must be resolved before interpreting the exact discrete result.
4. **Is the read possible at the stated cost?** Hold the meter's total occupation cost fixed. Independently calibrate the phase response and uncertainty, including the common-response control. Report missed and invalid readings. An implementation that computes the required contrast directly in software does not test the physical coupling.

## The next theoretical test

Retain the same finite source, two stations and incoming records. Promote at least the scale response to a quantum degree of freedom. The target is a single local interaction that both advances the clock and changes the scale observable, with conserved charge, equal physical paths and a nonvanishing discrimination margin. Keep track of any conjugate momentum used to absorb the fluctuation and any power supply used to switch the coupling.

An initial obstruction is general. In a finite autonomous model suppose $H=bI+\sum_s L_s$, and let $\psi$ be a normalized prepared state. Then

```math
\|(e^{-iHt}-e^{-ibt})\psi\|\le |t|\,\|(H-bI)\psi\|
\le |t|\sum_s\|L_s\psi\|.
```

The first inequality follows by integrating the derivative of $e^{-i(H-bI)t}\psi$ and using unitarity. For a ready projector that annihilates the initial state the left side bounds the square root of the later ready probability from above. Thus a fixed exact source with every $L_s\psi=0$ precludes advancing from absent to present in external time. Making the rates tiny pays for accuracy with a long duration. Merely adding another spectator clock cannot fix this.

A dynamical metric model can escape that argument if the local constraint allows the geometric and material contributions to fluctuate together, so the monitored residuals no longer sum to the generator up to a constant. In that case test the actual sum, classify the residual degrees of freedom, and check whether the formerly informative differences of paths survive. Discarding the new noise or assigning it zero gravitational weight would miss the central issue.

## Evidence boundary

Implementation on a quantum simulator could test the mathematical circuit in a controlled medium. A claim about gravity in nature also needs an independently justified calibration in physical units, a specified source and background, and a competing physical theory with matched preparations. Freeze the comparison before measuring held-out data. No likelihood for the programme follows from the number of simulations or Lean statements.
