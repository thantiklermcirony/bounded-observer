# The same reading from a two-qubit emulator

**R49 · A control and an executable benchmark**  
[Comparison](../Contrast.md) · [Calculation](check.py) · [Results](results.txt) · [Circuit generator and tests](circuits.py) · [Circuit audit](circuits.txt)

Two logical qubits suffice to emulate the four ideal count probabilities up to a controlled error in their complex product. The mediator has a Hamiltonian **linear in the displacement**. Its eigenvalue supplies the square root. The example uses conventional two-level quantum dynamics and deliberately programmed coefficients. It is consequently also a counterexample to identifying the cause of an observed square-root phase by that phase alone.

## The input

Use the central and displaced sample labels of [the reference construction](../Reference/README.md) with $N=64$, $m=4$, $\eta=1$. These numbers are model parameters encoded in angles. The device does not contain 64 actual particles. Compare $v=0$ with either $v=+1/16$ or $-1/16$. Define
$$
 A=(1+z)^2+12mz/N+19mz^2/N^2,\quad
 \beta=1-3/N,\quad
 h_v=\sqrt{A+2\beta z^2v+2z^2v^2}.
$$
The full reference load enters $A$. The target relative action in one arm is $`4N\int_{1/2}^1(h_v-\sqrt A)\,dz/z^2`$.

## A mediator with affine controls

Use Pauli matrices $Z=\mathrm{diag}(1,-1)$ and $X$ the swap, on the second qubit. In this section zero is the positive eigenstate of $Z$. For each displacement apply

```math
 B_v(z)=(\sqrt A+\beta z^2 v/\sqrt A)\,Z
       +vz\sqrt{2-\beta^2 z^2/A}\,X .
```

The two squared coefficients sum to $h_v^2$. Thus the spectrum is $\pm h_v$. The mediator starts in zero and the first qubit selects the $v=0$ or $v\ne0$ evolution in superposition. At eight descending midpoints $z_i=1-(i+1/2)/16$ apply
$$
 \exp[-i(4N/16) B_v(z_i)/z_i^2].
$$
The central control uses the same expression with $v=0$. There is no programmed relative phase equal to the target integral. A compiled circuit uses the exact eigenangle at each step to decompose each one-qubit rotation. The conditional relative phase must be preserved.

Prepare the first qubit by a Hadamard. After the eight controls apply $\mathrm{diag}(1,e^{i\chi})$ and a Hadamard to it, then measure zero. Use $\chi=0,\pi/2$ separately. If $p_{v,\chi}$ is the zero probability, form $u_v=2p_{v,0}-1+i(2p_{v,\pi/2}-1)$. It is the inner product of the displaced mediator state with the central one, in this order. Compare the product $u_+u_-$ against the two predicted phases.

## Why a short sequence works

Put $t=z/\sqrt A\le1/2$. The polar angle of $B_v$ measured from positive $Z$ obeys
$$
 \tan\varphi=\frac{vt\sqrt{2-\beta^2t^2}}{1+\beta vt^2}.
$$
Its magnitude is at most $(1/16)(1/2)\sqrt2/(1-1/64)<0.045$. It decreases as the evolution proceeds. Indeed $t$ increases with $z$ and the derivative of the unsigned ratio with respect to $t$ has sign given by $2-2\beta^2t^2-2\beta vt^2>0$.

Insert the instantaneous eigenbasis at each step. The successive basis changes, including initial and final rotations, have total absolute **half angle** $L\le0.045$ by monotonicity. Move the diagonal phase evolutions through those rotations into a common interaction picture. Each rotation still has an off-diagonal generator of norm one in its own half-angle time. Starting on the positive branch, the other amplitude has magnitude at most the accumulated length $s$ by integration. The change in the positive amplitude after the diagonal phases are removed is therefore at most $`\int_0^L s\,ds=L^2/2`$. The undeformed arm is exactly diagonal. Multiplication of the two measured complex amplitudes costs at most $L^2$ relative to the ideal discrete eigenphase product. This bound does not assume a slow sweep or a spectral approximation for small level gaps.

The [check](check.py) also encloses the continuous phase. On 1,024 intervals, all three squared rates increase with $z$. Enclose each root at each endpoint by bracketing the square root of a rational number on a grid of spacing $10^{-20}$. Bound the positive rationalized gap integrand of [Contrast](../Contrast.md) by its numerator and denominator bounds separately. Subtract from the tangent integral. The eight midpoint values use the same rational enclosures. This proves the discrete and continuous root phases differ by less than $0.001$, so the complex product differs from the continuous root target by less than $0.0031$. The two continuous phase predictions differ by more than $0.0363$ radians here.

## Test settings

| Displacement | Analysis angle | Simulated arm-zero probability |
|---|---:|---:|
| [+1/16](plus_x.qasm) | $0$ | 0.2880092492 |
| [+1/16](plus_y.qasm) | $\pi/2$ | 0.0472321393 |
| [−1/16](minus_x.qasm) | $0$ | 0.0993516169 |
| [−1/16](minus_y.qasm) | $\pi/2$ | 0.7987164090 |

The simulated product has angle $0.49223413$ radians and magnitude $0.99937880$. The continuous root angle is about $0.4923194$. A conditional emulator test should keep the circuit and settings fixed, report all outcomes, and separately bound hardware, sampling and preparation errors. Every result here comes from mathematics or local simulation. No quantum hardware or cosmic data were used.

The links in the first column open the four OpenQASM 2 circuits. Each uses two qubits, 16 controlled-NOT gates and 43 single-qubit gates before the one arm measurement. The [optional independent replay](qiskit_check.py) uses Qiskit 2.6.3 to parse the stored files, remove the final measurement and evaluate the statevector probabilities. [The result](qiskit-results.txt) agrees with both the direct Hamiltonian and the local gate verifier.
