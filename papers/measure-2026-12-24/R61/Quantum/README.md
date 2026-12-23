# Is a full battery enough to read the sign?

**R61 · An autonomous quantum controller at one station**  
[Continuum comparison](../../R60/Work.md) · [Matrix checks](check.py) · [Results](results.txt) · [Lean algebra](Quantum.lean) · [Compiler log](Lean-log.txt)

The [preceding field calculation](../../R60/Work.md) prescribed a rotation. Here the device that supplies an energy difference is itself quantum. A pump in its highest number state gives **exactly chance** on a phase sign, even if the probability of converting an incoming photon is one. A suitably prepared pump with half that mean energy has error below one part in 26,000 for a 256-step ladder.

Two mechanisms give different laws. With pump cap $N$ an engineered number-independent exchange reaches error of order $N^{-2}$. A bare three-mode resonant exchange, even optimized over pump states, has best error of order $N^{-1}$ during its first half-cycle. We prove both orders, specify the receiver, and give an autonomous repeated-use construction.

This is a finite local benchmark. We change the input encoding and replace spatial waves by modes at one station. The physical question is what energy conservation allows when the control providing the phase is finite. The field stress, geometry and assembly cost of such a converter are separate questions.

## 1. The signed input and its reference

Put $\hbar=1$. One excitation occupies four possible rails. The input $a$ and a blank auxiliary $d$ have energy $\omega>0$. The probe $b$ and a bypass rail $r$ have energy $\omega+\Delta$, $\Delta>0$. The other subsystem is a pump with energies $n\Delta$, $0\le n\le N$, $N\ge1$. Supply either
$$
 |s\rangle=(|r\rangle+s|a\rangle)/\sqrt2,\qquad s=\pm1,
$$
with equal priors, and an independent pump state $\rho$ with a reproducible phase convention relative to the source. Denote the sum of the uncoupled energies by $H_0$. No further phase standard is available. Answers must commute with $H_0$ on the input, as happens for an energy-preserving operation with energy-invariant ancillas and pointer tests. Global dephasing in total energy gives exactly the same statistics. This is a common unknown time origin. Dephasing the signal and pump **independently** destroys the resource.

The energy of $|a,n\rangle$ equals that of $|b,n-1\rangle$ and $|r,n-1\rangle$. Let a resonant operation $U$ rotate each pair $|a,n\rangle,|b,n-1\rangle$ by $\beta_n$, sending the first to the cosine times itself plus the sine times the second. Leave unmatched states and bypass rails fixed. Write
$$
 w_n=\sin\beta_n,\qquad T_w=\sum_{n=1}^N w_n|n-1\rangle\langle n|.
$$
We use $0\le w_n\le1$. The receiver compares $b$ to $r$ with a balanced mixer and two counters, equivalently measuring the involution
$$
 X=|b\rangle\langle r|+|r\rangle\langle b|
   +|d\rangle\langle a|+|a\rangle\langle d|.
$$
The second pair returns a fair answer on unconverted population. It could be replaced by random guessing on a missed detection for a single read. Keeping the pair permits coherent reversal. The outcome $s$ is correct with probability

```math
 p=\tfrac12(1+C),\qquad C=\mathrm{Re}\,\mathrm{Tr}(\rho T_w).
```

Indeed the $b,r$ cross term is the overlap of the pump lowered by one with the unchanged pump. In contrast, the transfer probability conditional on $a$ is $\sum_n w_n^2\rho_{nn}$, with $w_0=0$. Energy flow and usable sign are distinct.

## 2. Sharp bound with a finite pump

Dephase the difference of the two input density matrices in total energy. Its only nonzero blocks couple $|a,n\rangle$ and $|r,n-1\rangle$ with off-diagonals $\rho_{n,n-1}$ and its conjugate. The maximum expectation on any effect is the sum of the positive eigenvalues, so the best allowed contrast is
$$
 \sum_{n=1}^N|\rho_{n,n-1}|\le
 \sum_{n=1}^N x_n x_{n-1},\qquad x_n=\sqrt{\rho_{nn}} .
$$
This is a bound on **every** invariant measurement of this input and pump, including one allowed to keep the pump. Equality on the left can be attained by the positive eigenspaces. For a given diagonal the upper bound is attained by a pure pump with nonnegative components $x_n$ and $w_n=1$. A number-diagonal pump has zero contrast. A gapless encoding or an independent coherent clock would change this problem.

For the specified mixer with general weights, maximizing $C$ over pumps is the largest eigenvalue of the real path matrix with entries $w_n/2$ joining $n-1,n$. Taking componentwise absolute values cannot decrease the quadratic form. At flat weights $w_n=1$ the positive normalized eigenvector is
$$
 x_n=\sqrt{\frac2{N+2}}\sin\frac{(n+1)\pi}{N+2}.
$$
Substitute the sine addition law with zeros at $-1,N+1$. The higher harmonics $2,\ldots,N+1$ give the remaining eigenvalues $\cos(k\pi/(N+2))$. By reflection the mean pump number is $N/2$. Thus
$$
 \boxed{\epsilon_{\rm flat}=1-p=\sin^2\frac{\pi}{2(N+2)}.}
$$
A finite ladder cannot give zero error. The pointwise optimum assumes resources to prepare this state. It makes no optimality claim for creating a phase reference from incoherent matter.

**Mean energy alone.** Even without a hard cap, let $\mu=\sum n x_n^2$ be finite, $C_0=\sum x_nx_{n-1}$, and extend $x$ by zeros to negative indices. Then $\sum(x_n-x_{n-1})^2=2(1-C_0)$. Telescoping from $-1$ bounds $x_n^2\le 2(n+1)(1-C_0)$. For any integer $m\ge0$ with $m+1>\mu$, the mass up to $m$ is at least $1-\mu/(m+1)$. Hence every invariant decision has
$$
 \epsilon\ge\frac{1-\mu/(m+1)}{2(m+1)(m+2)} .
$$
Taking $m=\lceil2\mu\rceil$ and comparing with the sine pump establishes the inverse-square order under a mean budget as well.

## 3. What the actual exchange Hamiltonian changes

Write $c$ for pump lowering, $`c|n\rangle=\sqrt n\,|n-1\rangle`$, and take its truncated adjoint. For a pump operator $L$ use
$$
 H_{\rm ex}=iJ\big(|b\rangle\langle a|\otimes L-
                      |a\rangle\langle b|\otimes L^\dagger\big).
$$
This is the one-signal-excitation sector of resonant conversion. Both choices below have $`\|H_{\rm ex}\|=J`$, commute with $H_0$, and are time independent. Choose $`0<J<\omega`$ so the total is positive. Calculations use the interaction picture. Free phases do not change the invariant measurements.

* **Flat exchange.** $`L=c\,\hat n^{-1/2}`$ with zero inverse at zero. A duration $\pi/(2J)$ gives $w_n=1$ on every allowed pair. The number-dependent matrix element requires engineered dynamics.
* **Bare exchange.** $L=c/\sqrt N$. A duration $t$ gives $w_n=\sin(A\sqrt{n/N})$ with $A=Jt$. The factor $1/\sqrt N$ holds the peak interaction norm fixed. Consider $0\le A\le\pi$.

Here is a two-sided bound on the best error for the bare exchange followed by the specified receiver, optimizing both $A$ in that interval and the pump. Put $l=\lceil\sqrt N\rceil$. Then
$$
 \boxed{\frac1{16N+2}\le \epsilon_{\rm bare}
 \le\frac{\pi^2}{4(l+1)^2}+\frac{\pi^2 l^2}{16N^2}.} \tag{1}
$$
A coherent number-dependent measurement with access to both inputs before conversion could bypass this device restriction. No assertion about arbitrarily long revivals is needed.

**Lower bound.** Optimize with nonnegative amplitudes $x_n$, extended by zero on the whole integer line. Set $V=\sum(n-\mu)^2 x_n^2$. Shifting one summation index gives
$$
 C_0=\sum_n(n-\mu)x_n(x_{n-1}-x_{n+1}).
$$
By Cauchy–Schwarz and the squared norm of two consecutive first differences,
$$
 C^2\le C_0^2\le8V(1-C_0)\le8V(1-C).
$$
Thus high contrast requires large number variance. The bare exchange penalizes that same variance. For $A\ge\pi/2$ set $r=N(\pi/(2A))^2$. For $A<\pi/2$ use $r=N$ and bound the weights above by their values at $\pi/2$. In both cases
$$
 1-w_n\ge\frac{(n-r)^2}{8N^2}.
$$
Indeed the angle's separation from $\pi/2$ is at least $\pi|n-r|/(4N)$ by rationalizing the root, and $1-\cos z\ge2z^2/\pi^2$ for $|z|\le\pi/2$. The same weight inequality holds on adding $w_0=w_{N+1}=0$. Sum over these $N+2$ edges. The inequality $2x_nx_{n-1}\le x_n^2+x_{n-1}^2$ gives
$$
 1-C\ge\sum_{n=0}^N x_n^2
 \frac{(n+1/2-r)^2+1/4}{8N^2}\ge\frac{V}{8N^2}.
$$
Combining bounds gives $C\le8N(1-C)$, proving the lower side of (1).

**Upper bound.** Put the normalized sine profile on just the top $l$ levels, $N-l+1,\ldots,N$. Take $A=\pi/2$. On those links $1-w_n\le\pi^2l^2/(8N^2)$ by $1-\cos z\le z^2/2$. The unweighted contrast there is $\cos(\pi/(l+1))$, giving the upper side of (1).

## 4. Record the sign and give the pump back

Use the optimal eigenvector $x$ for the selected weights. Copy the two eigenspaces of $X$ into a fresh degenerate file qubit by a controlled flip, with $+1$ encoded by zero. Undo $U$ on the rails and pump. Every gate conserves $H_0$. This is coherent uncomputation, with no postselection or simultaneous access to incompatible observables.

On the branch where the file is correct, the action on rails and pump is $U^\dagger (I+sX) U/2$. Taking its matrix element on the original $|s\rangle$ leaves the following operator on the pump, the same for both signs:
$$
 R=\tfrac12 I+\tfrac14(T_w+T_w^\dagger),\qquad Rx=p x .
$$
For $k$ fresh signed inputs, process one at a time with the **same pump**. The amplitude for overlap with all original inputs, the original pump and all correct files is exactly $p^k$, by taking those matrix elements successively. In particular
$$
 \Pr(\text{any wrong file})\le1-p^{2k}\le2k\epsilon,\qquad
 D_{\rm tr}(\text{joint output},\text{ideal})=\sqrt{1-p^{2k}}.
$$
The trace distance is half the trace norm, in the interaction picture for pure inputs. It bounds the pump marginal disturbance. Its mean energy change is bounded by $N\Delta$ times that distance. Free evolution of the desired input and pump must be included when comparing states in the laboratory. Averaging both states over a common unknown origin of time preserves the probability guarantee and can only decrease the trace-distance bound. Fresh signs in this calculation share that time origin. There is no supply of independently randomized phases.

The file guarantee allows order $N^2$ uses at fixed error for the flat pump, or order $N$ with the bare upper construction and a pump optimized at that angle. This gives sufficient budgets. It does not show that each trial is independent, that this many uses are necessary, or that a finite phase reference is an exact catalyst. Separate files and fresh signed excitations are consumed. A single conversion without the inverse would lower the expected pump energy by $\Delta\sum_n w_n^2 x_n^2/2$.

## 5. An autonomous version with a finite reading window

A specified interrogation time for a single exchange still leaves the question of how to order repeated operations without timed external gates. The following finite apparatus is an alternative engineered Hamiltonian. Its matrix elements contain the gate unitaries. It does not implement an unmodified trilinear interaction continuously during the entire computation.

Place all rails, pump, files and a program register in one laboratory cell. Use degenerate stages $0,\ldots,L$ with $L=6k$. Write $U_j$ for the successive gates $U$, copy, $U^\dagger$ for each input, then $3k$ identities. Start at stage zero. Use
$$
 H=H_0+J I+\frac J L \sum_{j=0}^{L-1}
 \sqrt{(j+1)(L-j)}
 \big(|j+1\rangle\langle j|\otimes U_j+\mathrm{h.c.}\big).
$$
Every hopping term commutes with $H_0$. The diagonal basis change controlled by stage $j$ with data block $U_{j-1}\cdots U_0$ conjugates the ungated chain to this one. The ungated hopping is $J/L$ times the sum of $L$ Pauli $X$ matrices on the symmetric spin space, by counting flips between consecutive normalized weight states. Its norm is $J$. Thus the program term including its shift lies between zero and $2J$, with initial mean $J$ and variance $J^2/L$. The initial total mean for the sine pump is $k(\omega+\Delta/2)+N\Delta/2+J$. The initial localized program stage is itself a prepared timing resource. Its couplings preserve the charge $H_0$, so it cannot supply the missing frequency gap.

At elapsed time $t$ the stage weights are binomial with parameter $z=\sin^2(Jt/L)$ from the independent spin rotations. At $\pi L/(2J)$ the gates are complete with certainty. Throughout $\pi L/(3J)\le t\le2\pi L/(3J)$ the probability of fewer than $L/2$ hops in the stage coordinate is at most $[2\sqrt{z(1-z)}]^L\le(3/4)^{L/2}$. This follows by bounding $z^j(1-z)^{L-j}$ by $[z(1-z)]^{L/2}$ for $`j<L/2`$ and summing the binomial coefficients. Add this tail to the wrong-file bound. Tracing out the stage makes the branches an ordinary mixture.

At $\pi L/J$ an **unobserved** run returns the stage and data exactly up to free evolution and global phase. The files are blank again. To retain the answers beyond this recurrence, suppose a separate degenerate register copies the files coherently at the completion instant. This optional export is an additional operation. Write $q$ for the probability that all files were correct. Compare the actual state after export to the undisturbed completed state tensored with the correct label. Their overlap equals $q$ since the output labels are orthogonal. Evolving through the remaining half-cycle preserves this overlap. Thus the trace distance to an ideal reset **with** the correct external copy is
$$
 \sqrt{1-q^2}\le\sqrt{1-p^{4k}}
$$
for pure inputs, with the same upper bound after global time averaging. No external output memory is erased here.

## 6. Numerical and formal scope

| Pump cap | Flat error | Bare error at $A=\pi/2$ | Flat lower bound for 100 correct files and joint return |
|---:|---:|---:|---:|
| 16 | 0.007596 | 0.030925 | 0.217615 |
| 64 | 0.000566 | 0.008495 | 0.892884 |
| 256 | 0.000037 | 0.002215 | 0.992613 |

The last column is the squared joint overlap $p^{200}$, also a lower bound on the probability of all correct files. The bare column optimizes only the pump at that angle. Run `python check.py` with NumPy. The [checks](results.txt) compare path spectra, direct energy blocks, dephased statistics, the unnormalized correct-file channel over twelve reuses and the autonomous stage probabilities. [Six Lean statements](Quantum.lean) verify scalar identities, the combination of the variance bounds and the reuse inequality. The operator and spectral arguments are written proofs.

The example addresses a controller gap in the [field experiment](../../R60/Work.md) at the level of a finite quantum mechanism. A continuum implementation would have to supply resonant modes, phase-aligned preparations, local support and a conserved total stress tensor in a single physical evolution. The mode model alone does not do that.
