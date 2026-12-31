# Numerical checks of the quantum launch bound

**R524 · Synthetic examples**  
[Python and NumPy](quantum.py) · [Transcript](quantum.txt)

The test uses a ring of three or four reported positions, possibly with hidden states at each position. The unitary $U$ is symmetric in a basis where time reversal is ordinary conjugation. The projectors $P_x$ and launch state $\rho$ are real in that basis. The first position is measured before the first step and the next position after every application of $U$.

For each starting label $x$ the script builds the clockwise history matrix $K_x=P_{x+T}U\cdots U P_x$, reducing indices on the ring. It computes $A=\sum_x K_x^\dagger K_x$ and $B=\bar A$. The reversed history starting at $x+T$ has matrix $K_x^T$. The unnormalized output after $T$ counterclockwise steps from $\pi=I/d$ is therefore $B/d$. Independently propagating the branch density matrices checks both $q=\mathrm{tr}(A)/d$ and $g=\mathrm{tr}(AB)/d$ as the frequencies of the clockwise run and the counterclockwise-then-clockwise run respectively.

For $T=2,3,4,5,8,12$ the checks cover $q+(T-1)g\le1/2$ and all three inequalities

```math
\mathrm{tr}(e^{t(A+B)})/d
\le\mathrm{tr}(e^{tA}e^{tB})/d
\le 1+2q(e^t-1)+g(e^t-1)^2
\le\max\{e^t,1+(e^{2t}-1)/(2T)\}.
```

The two exponential traces are computed separately. The second uses the squared overlaps between the eigenvectors of $A$ and their conjugates. Launches include real Gibbs states proportional to $e^{t(A+B)}$, pure maximal states and random real density matrices. The script checks the relative entropy to $\pi$ in nats against the proposed linear branch $(2p-1)\log(2T-1)$ for $1/2\le p\le1-1/(2T)$ and the binary relative entropy of $p$ against $1/(2T)$ above that range, where $p=\mathrm{tr}(\rho A)$.

## Sharp examples

* A shuttle moves forward on a cycle of $2T$ hidden positions with observed label $\min(j,2T-j)$ modulo the ring size. Reflection $j\mapsto-j$ followed by conjugation reverses time. Only the turn at zero starts $T$ clockwise steps. Here $A=B$ is rank one. Giving that line probability $p$ and distributing the rest uniformly attains the upper branch.
* A pair of rings carries opposite velocities exchanged by time reversal. Here $A+B=I$, $AB=0$. Direct sums of shuttles and pairs, launched at $t=\log(2T-1)$, attain the linear branch. Both devices have equal partition function per dimension at that value. If the shuttles take fraction $\lambda$ of the dimension, then $p=1/2+\lambda(1/2-1/(2T))$.
* In both constructions each exchanged pair of classical basis vectors is replaced by its normalized sum and its normalized difference times $i$. This makes time reversal ordinary conjugation while keeping the reported positions real.

## Coherent stress tests

A complex unitary $L$ near identity perturbs the step by $U\mapsto L U L^T$ with the same projectors. Additional cases use random symmetric unitaries. The displayed rows use one shuttle and one velocity pair with perturbation angle bounded by 0.2 radians. The column comm_F is the Frobenius norm of $AB-BA$, and p_max is the largest eigenvalue of $(A+B)/2$, attainable by a real launch. KL and bound refer to the launch at $t=5$.

Of 336 devices, 270 had commutator norm above $10^{-6}$. Their launches include 1,172 with $p>1/2+10^{-7}$, covering both branches. The 54 equality checks are additional to the 4,368 launch checks. The exponential totals count 11 settings per device. Values are rounded for display. Run with assertions enabled, Python 3.11 and NumPy 2.3.3. These are finite consistency checks. They neither prove the bound nor supply physical observations.
