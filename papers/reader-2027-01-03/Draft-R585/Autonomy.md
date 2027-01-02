# A finite clock can reload a device it cannot open

**Bounded Observer R585 · Autonomous finite-duration construction and written error bounds**  
[Ideal waiting law](../Draft-R584/Waiting.md) · [Whole-record tolerance](../Draft-R584/Robust.md) · [A lower bound for observing a fast device](Spectral.md) · [Simulation](autonomy.py) · [Output](autonomy.txt)

The ideal experiment has an operator who knows when to intervene. The operator loads one exposed qubit, waits for time $T$, checks whether it emptied and repeats on the **same interior**. The record is the number of successes before failure, capped at $D$. Can another finite piece of the world do that by itself?

**Yes, to controlled accuracy over an interval, with a price for the controller.** We give one time-independent Hamiltonian. The original device evolves continuously. The added terms touch only the exposed qubit, supply, record and clock. They contain no copy of the unknown propagator, no hidden measurement and no timing command from outside during operation. Each added term can act on at most six qubits. Clock precision, coupling strengths, initial preparation and a final inspection window are explicit resources.

For the five-reload design the complete recording error is below 1% in a sufficient, very large model with five million clock links. A much smaller direct simulation is encouraging. It checks two devices at selected times. It cannot replace the uniform theorem.

## 1. What is inside the controller?

Set $\hbar=1$. Use a qubit port $p$ and an arbitrary finite interior with fixed Hamiltonian $H_d$ on that pair. The initial device state is preserved by a wait $T$. This also allows the two distinct preparations in [R584](../Draft-R584/Waiting.md). All controller variables start independently of the device.

* Supply qubits $A_0,\ldots,A_D$ have Hamiltonian $\nu\sum_i n_{A_i}$ with $\nu\ge0$, $n=|1\rangle\langle1|$. The first $D$ start occupied and the last empty.
* A degenerate pointer has states $0,\ldots,D$, initially $D$. This means still active, and at the end it means the cap was reached. Earlier labels are absorbing **in the forward reference protocol**. The actual finite Hamiltonian is reversible.
* A path of $L+1$ clock sites starts with a single excitation at site zero.

The following gates specify fixed terms of the Hamiltonian. They also define the comparison protocol at times $\tau_j=(j+1)T$, $j=0,\ldots,D$. The initial wait of length $T$ preserves the device state. At $\tau_0$, $G_0$ swaps $p$ with $A_0$. The old port, including any initial correlations, stays inside the supply register. For $1\le j\le D$, $G_j$ consists of two operations in this order.

1. If the pointer is $D$, swap $p$ and $A_j$.
2. If $A_j$ is now occupied, transpose pointer states $D$ and $j-1$.

Each gate is unitary on the full space. A successful active step stores an empty output in $A_j$, reloading the port unless this was the final step. A failure stores the index and disables later gates on that branch. Earlier stopped labels cannot be affected by the new transposition. Different failure histories have orthogonal pointer states and never interfere in the forward protocol. Thus reading the final pointer gives exactly the capped waiting law, without intermediate collapse or an erasure operation. The extra emptying of the port on the very last step cannot change an already stored result.

The pointer can be encoded by one excitation on $D+1$ sites. The gate then reads the active occupation and conditionally exchanges the active and $j-1$ sites. Only those two pointer sites, $A_j$ and $p$ participate. The apparent spatial order of the clock is specified by its couplings. No embedding geometry is needed. The port and active pointer site each touch several links. The degree is bounded for a fixed cap, whereas increasing the cap increases this connectivity.

## 2. One static Hamiltonian and its energy

Let

$$
 \Omega=\frac{\pi}{(D+2)T},\quad
 \theta_j=\frac{\Omega\tau_j}{2},\quad
 k_j=\lceil L\sin^2\theta_j\rceil .
$$

Take $L$ large enough that the $k_j$ are distinct. On link $x-1\to x$ use $U_x=G_j$ if $x=k_j$ and identity otherwise. Define

```math
 \begin{aligned}
 H_b&=H_d+\nu\sum_{j=0}^D n_{A_j},\\
 H_c&=\tfrac{L\Omega}{2}I+
 \sum_{x=1}^L \frac{\Omega}{2}\sqrt{x(L+1-x)}
 \big(|x\rangle\langle x-1|\otimes U_x+\mathrm{adjoint}\big),\\
 H&=H_b+H_c .
 \end{aligned}
```

The clock transitions are ordinary excitation hops on adjacent clock qubits with a gate on the indicated register, giving the six-site bound. Outside the one-excitation sector the scalar clock offset can be taken as $(L\Omega/2)$ times clock excitation number. Only the one-excitation sector is used. These ideas build on engineered [spin-chain transfer](https://arxiv.org/abs/quant-ph/0309131) and the problem of [autonomous finite quantum control](https://arxiv.org/abs/1607.04591). Here the unknown device remains active even during the transfers.

For $W_x=U_x\cdots U_1$, $W_0=I$, conjugating by the block diagonal $W=\sum_x |x\rangle\langle x|\otimes W_x$ turns $W^\dagger H_c W$ into the uncoupled clock $C$. Up to the constant it is the restriction of $\frac{\Omega}{2}\sum_{i=1}^L X_i$ to the symmetric subspace of $L$ qubits in the weight basis. Counting possible single flips gives the displayed hopping coefficients. Thus $0\le C\le L\Omega$, and the **free comparison clock** from site zero has position

$$
 X(t)\sim\mathrm{Bin}\big(L,\sin^2(\Omega t/2)\big).
$$

The physical clock need not follow this law. This distinction is essential to the error estimate.

The initial mean and variance of $H_c$ are $L\Omega/2$ and $L\Omega^2/4$. The largest hopping coefficient is at most $\Omega(L+1)/4$. The supplies start with energy $D\nu$ and carry the original port and subsequent spent states. The Hamiltonian conserves its own energy. When $H_d$ preserves the sum of port and hidden occupation, the total device and supply occupation is conserved separately as well. The spin cursor is a finite work resource for the interaction energy. Its terms include the clock-register coupling, so the two assigned energies $H_b,H_c$ need not be jointly measurable. There is no free disposal of spent systems and no automatic renewal.

## 3. A bound on the complete record

Let $B_{-1}=H_b$ and $B_j=(G_j\cdots G_0)^\dagger H_b(G_j\cdots G_0)$. Write $\Delta_j=B_j-B_{j-1}$. Assume bounds

```math
 \|\Delta_j\|\le\beta,\qquad
 \|[B_\ell,\Delta_j]\|\le M
```

for all relevant labels. They need not depend on the total hidden energy or dimension. For example put $H_b=K+V$ with $K$ commuting with each gate. If $[K,V]=0$, it suffices to use $`\beta=2\|V\|`$, $`M=4\|V\|^2`$. In particular a large energy on completely inaccessible spectator degrees of freedom does not change this estimate.

Inspect the pointer once, at any time $s$ satisfying

$$
 (D+\tfrac32)T\le s\le(D+2)T.
$$

Set $\phi=\Omega T/4$, $d=e^{-L\phi^2}$ and

```math
 \begin{aligned}
 A&=\frac{2(D+1)\beta}{\Omega}\sqrt{\frac{2\pi}{L}},\\
 B&=\frac{2\beta}{\Omega L}
 \sum_{j=0}^D\left(\frac3{\sin 2\theta_j}+\frac{d}{2\phi}\right)
 +\frac{4(D+1)M}{\Omega^2 L}.
 \end{aligned}
```

For the total variation error of the **whole capped record**, including all failed or unfinished runs,

```math
 \boxed{\epsilon\le\min\{1,A+d,\ B+(A+\sqrt d)^2\}.}
```

The estimate using $A+d$ requires no commutator bound. The final one is $O(1/L)$ for fixed parameters. It follows by cancellation of a timing bias after the clock is ignored. Both bounds hold for inputs entangled with an external reference if the comparison includes the same initial free wait.

### A clock crossing estimate

For each link event let $\Pi_j$ project onto $x\ge k_j$. Put $\chi_j(t)=\mathbf1_{t\ge \tau_j}$, $\theta=\Omega t/2$ and

```math
 e_j(t)=\|(\Pi_j-\chi_j(t))e^{-itC}|0\rangle\|^2 .
```

This is a binomial wrong-side probability. On the first rising half-cycle,

$$
 e_j(t)\le e^{-L(\theta-\theta_j)^2}.
$$

To see this, write $p=\sin^2\theta$, $a=\sin^2\theta_j$. The probability of the indicated binomial deviation is bounded by $\exp[-L D(a\Vert p)]$ by applying Markov's inequality to the exponential of the count and choosing exponent $\log(a(1-p)/(p(1-a)))$. Here $D(a\Vert p)$ is binary relative entropy with natural logarithms. The ceiling gives exactly the required side in either direction. By concavity of the logarithm applied to the square-root likelihood ratio,

$$
 D(a\Vert p)\ge-2\log(\sqrt{ap}+\sqrt{(1-a)(1-p)})
 =-2\log\cos(\theta-\theta_j)\ge(\theta-\theta_j)^2 .
$$

Limits cover the endpoints. In particular the probability at inspection of missing the final gate in the free clock is at most $d$.

The signed mean crossing error has extra cancellation. For independent uniform variables on $[0,1]$, let $Y$ be their $k_j$-th smallest among $L$ and $\Theta=\arcsin\sqrt Y$. Then $\Pr(\Theta\le\theta)=\Pr(X(t)\ge k_j)$. Differentiating the binomial tail gives the beta density with mean $\mathbb E Y=k_j/(L+1)$. The bound on $e_j$ yields $\mathbb E(\Theta-\theta_j)^2\le2/L$ by integrating both tails. Taylor's formula for $\sin^2$ has quadratic remainder bounded by the squared increment. Thus

$$
 |\mathbb E\Theta-\theta_j|\le
 \frac{|\mathbb E Y-\sin^2\theta_j|+2/L}{\sin 2\theta_j}
 \le\frac3{L\sin 2\theta_j}.
$$

Integrating $\Pr(\Theta\le\theta)-\mathbf1_{\theta\ge\theta_j}$ over $[0,\pi/2]$ gives $\theta_j-\mathbb E\Theta$. Truncation at the inspection angle omits a tail of absolute integral at most $d/(2L\phi)$. The integral with weight $|\theta-\theta_j|$ of the absolute discrepancy is at most $1/L$.

### The device can react back on the clock

In the $W^\dagger$ frame the actual Hamiltonian is $C+H_b+\sum_j\Pi_j\otimes\Delta_j$. Compare it with $C+H_b+\sum_j\chi_j(t)\Delta_j$. The latter has a product evolution $e^{-itC}\otimes R(t)$, with the data evolving successively under $B_{-1},B_0,\ldots,B_D$. Undoing the frame by the **full** gate product at time $s$ gives the reference gate sequence and free evolutions.

In this comparison's interaction picture the error generator is

$$
 E(t)=\sum_j e^{itC}(\Pi_j-\chi_j(t))e^{-itC}
 \otimes R(t)^\dagger\Delta_j R(t).
$$

Let $P=|0\rangle\langle0|\otimes I$ in this picture. By the previous estimates,

```math
 \int_0^s\|E(t)P\|dt\le\sum_j\int_0^s\beta\sqrt{e_j(t)}dt\le A,
 \qquad
 \left\|\int_0^s P E(t)P\,dt\right\|\le B.
```

For the second estimate, freeze $R(t)^\dagger\Delta_j R(t)$ at $\tau_j$. Its variation from that value is bounded by $M|t-\tau_j|$ by differentiating on every interval between gates. The frozen term uses the signed integral and the variation uses the weighted absolute integral. Each change from angle to time contributes $2/\Omega$.

For a unit input $\psi=P\psi$ including any purification, let $\psi+w$ be its exact evolved vector in this picture. Duhamel's identity gives $`\|w\|\le A`$. Moreover

```math
 \|Pw\|\le B+A^2/2 .
```

Indeed beyond the first-order term the integrand between two copies of $P$ is $P E(t) U_E(t,u) E(u) P$ up to sign, with the exact error propagator $U_E$ in the middle and $0\le u\le t\le s$. Its norm is bounded by $`\|E(t)P\|\|E(u)P\|`$. The triangle of integration produces the factor one half. This step accounts for the back action to all orders.

Represent any event by its effect minus $I/2$, of norm at most $1/2$. Pulling back by the ideal evolution and the full gate product gives $O_0$ commuting with $P$. The actual pullback using $W$ instead is $O$. It too has norm at most $1/2$. The difference vanishes on clock positions at or beyond the last gate before the free evolution is pulled back. Consequently $`\|(O-O_0)\psi\|\le\sqrt d`$ and $|\langle\psi|(O-O_0)|\psi\rangle|\le d$. Expanding the measured expectation gives

```math
 |\langle\psi+w|O|\psi+w\rangle-\langle\psi|O_0|\psi\rangle|
 \le d+\|Pw\|+2\sqrt d\,\|w\|+\|w\|^2/2.
```

This yields the final bound. Comparing the pure states by trace distance before changing the effect gives the simpler $A+d$. Maximizing over record events finishes the proof. There is no conditioning on an arrived clock or on an observed success.

## 4. The five-reload calculation

Take $D=5,T=1,\nu=2\pi$ and the balanced device of [R584](../Draft-R584/Waiting.md). Its generator is $2\pi N-\pi I/2+V$ where $N$ counts hidden plus port occupation, $`\|V\|=\pi/2`$ and $[V,N]=0$. Include the supply occupation in the common part. Then $\beta=\pi$, $M=\pi^2$ suffice. The same proof applies to any device meeting the listed bounds with these parameters. It does not automatically include every device in the original unbounded class.

At $L=5{,}000{,}000$ the uniform estimate gives $\epsilon<0.00918$ over $6.5\le s\le7$. This is a **sufficient** size. The price is substantial. The clock's initial mean is $L\pi/14$ in the chosen nonnegative convention and its standard deviation is $`\sqrt L\,\pi/14`$. Its maximum hopping strength is about $561{,}000$. A fixed local strength cap would prevent this increase at fixed time.

A separate direct simulation of the much smaller clocks gives

| Links | Largest connected basis size | Independent error | Correlated error | Distance between outputs at time 7 |
|---:|---:|---:|---:|---:|
| 14 | 1,785 | 0.839387 | 0.820659 | 0.020507 |
| 56 | 6,783 | 0.213917 | 0.211122 | 0.070064 |
| 112 | 13,447 | 0.034541 | 0.032942 | 0.074267 |
| 224 | 26,775 | 0.006624 | 0.006384 | 0.075049 |

The errors are maxima at **five sampled inspection times**. The ideal distance is $7/93\approx0.075269$. The [code](autonomy.py) constructs each reachable component directly from the original Hamiltonian, including reverse hops and undoing the gates. It evolves all ten device basis inputs using a Chebyshev expansion and checks small components by dense diagonalization. It also checks the inverse maps and charge for 19,440 gate cases and compares 1,560 binomial tails. The simulation uses floating point. The [output](autonomy.txt) is a reproducibility test.

The large-clock theorem controls one source of error in the [2,400-trial decision rule](../Draft-R584/Robust.md). To use that rule, preparation, other noise and readout must fit within the same total conditional budget of 0.01 on each trial. Repeated trials still require fresh controllers and specimens, or proof that reuse preserves the requisite conditional law.

## 5. Why a permanent record costs another assumption

In a finite system with one fixed Hamiltonian the expectation of a fixed pointer effect is a finite sum of complex exponentials in elapsed time. If it equals a prescribed value exactly throughout an open interval it has that value at the start as well. An exactly constant new reading on an interval is therefore impossible in this model. A common **approximate** reading over a nonzero interval is meaningful. The result makes no promise after the clock returns.

The observer was supplied with prepared bits, a prepared cursor and known bounds, and someone still has to inspect the pointer in an allowed interval. The bare device may be stationary while the loaded controller and device together are far from equilibrium. In particular, a whole state commuting with the full Hamiltonian would leave every pointer distribution unchanged. The autonomous construction does not imply that arbitrary interactions generate prepared observers, that the global work rule of [Common](../Draft-R584/Common.md) holds for the charged system, or that the supplier's price in [Pressure](../Draft-R584/Pressure.md) equals this physical cost. The [fast-device obstruction](Spectral.md) explains why keeping the cost independent of the hidden energy scale is delicate.
