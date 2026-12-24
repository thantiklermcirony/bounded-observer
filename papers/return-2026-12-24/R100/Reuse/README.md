# What can a reader learn while returning its phase standard?

[Research map](../README.md) · [Delay](../Delay/README.md) · [Single use](../Cost/README.md) · [Repeated signs](../Reference/README.md) · [Lean](Reuse.lean) · [Code](check.py) · [Output](results.txt)

**Result.** For any pair of pure signal qubits and any finite standard of phase, if the standard must be returned in the same state separately for each input and recorded answer, the answer probabilities can be simulated by measuring the signal charge and then using a classical randomizer. We assume continuous phase covariance with a nonzero additive charge gap. The result concerns these two inputs. The actual device can have a different action on other states.

For [the three meters](../Delay/README.md), waiting with a consumable three-level reference can beat an early reader even with unlimited classical storage. Requiring the reference back exactly reduces the optimum to **68%** for every finite size. Changing conservation from ordinary charge to parity allows **73.04%** with one reusable two-level reference. These are model predictions.

## Precise setting

Use signal charge eigenstates $|0\rangle,|1\rangle$ with distinct charges scaled to 0 and 1. A finite-dimensional reference starts in $\rho$ independent of the signal. Its real charges may be degenerate and unevenly spaced. Ancillas start invariant. Each outcome $y$ is neutral and the corresponding completely positive map from signal and reference to returned reference is covariant under joint phase rotations. Trace over discarded waste. Sum over all outcomes for a trace-preserving channel. If a classical clue is available, fix its value throughout the proof.

Let the two possible pure inputs have charge amplitudes $u=(u_0,u_1)$ and $v=(v_0,v_1)$. Write $F_u,F_v$ for the induced maps on the reference at the fixed outcome. **Exact return** requires

$$
F_u(\rho)=p_u\rho,\qquad F_v(\rho)=p_v\rho ,
$$

where $p_u,p_v$ are that outcome's probabilities. This condition includes correlations with the recorded outcome and the true input. A check of the reference averaged over both labels is weaker. The calculation applies to a common preparation in a shared phase convention, without any additional free external drive.

## Why a finite reference cannot hide a better likelihood ratio

**1. Restrict to the occupied space.** Use Kraus operators of definite charge shift. They exist by diagonalizing the positive Choi matrix within the blocks of fixed output minus input charge. For Kraus index $i$, the signal columns $A_i,B_i$ shift the reference by $d_i,d_i+1$ respectively. Thus $K_i(u)=u_0 A_i+u_1 B_i$. Set $`W=\mathrm{supp}\,\rho`$. By positivity each $K_i(u)$ and $K_i(v)$ maps $W$ into itself, even when its outcome has zero chance. For independent inputs invert the two equations to conclude this for $A_i,B_i$ separately. Proportional inputs give identical chances immediately. The subspace $W$ need not be invariant under the charge operator.

**2. Close the path before comparing it.** In the trace on $W$ of a word $K_{i_n}(u)\cdots K_{i_1}(u)$, expand into products of columns. Any product with nonzero net charge shift is nilpotent in a finite real charge spectrum. Its restriction to the invariant subspace $W$ is nilpotent too. It contributes zero trace. Every surviving product contains the same number $j=-\sum_k d_{i_k}$ of B columns. For a word with no such integer in $[0,n]$ both traces vanish. Otherwise

```math
\mathrm{tr}_W K_{\rm word}(u)=C_{\rm word}u_0^{n-j}u_1^j,
```

where the coefficient is identical for both inputs. Suppose $|v_l|^2\le R |u_l|^2$ for $l=0,1$. The squared trace for $v$ is bounded by $R^n$ times the squared trace for $u$.

**3. From the closed path to the chance.** In matrix coordinates $F_u$ on $\mathrm{End}(W)$ is represented by $\sum_i\overline{K_i(u)}\otimes K_i(u)$. Thus the trace of its $`n`$th power is a sum of the squared word traces. It follows that

```math
\mathrm{Tr}\, F_v^n\le R^n\mathrm{Tr}\,F_u^n .
```

For any finite matrix $M$, $`\limsup_n|\mathrm{Tr}\,M^n|^{1/n}=r(M)`$, its spectral radius. The eigenvalue power sum gives the upper bound. For the lower bound take a subsequence on which all peripheral phases approach one simultaneously, by pigeonholing powers on a finite torus. All smaller eigenvalues disappear after rescaling. A zero radius is immediate.

On $W$, conjugating the map by $T(X)=\rho^{1/2}X\rho^{1/2}$ makes $T^{-1}F_uT$ send the identity to $p_u I$. For positive $p_u$ division by it gives a unital completely positive map with radius one, by operator norm contraction and its fixed identity. At zero the restricted map vanishes by positivity. Thus $r(F_u)=p_u$ and **$p_v\le R p_u$**. Taking powers is an algebraic device. It requires no supply of identically prepared physical copies.

**4. A classical simulation.** Write $a=|u_0|^2\ge b=|v_0|^2$ by relabeling. At $a=b$ the probabilities coincide by the ratio bound and its reverse. For $a>b$, assign each outcome probabilities

$$
t_0=\frac{(1-b)p_u-(1-a)p_v}{a-b},\qquad
t_1=\frac{a p_v-b p_u}{a-b}.
$$

The two directional bounds give $t_0,t_1\ge0$. If $a=1$ or $b=0$ the corresponding inequality is immediate without division by zero. Each list sums to one over outcomes. Measuring charge and using $t_0$ or $t_1$ exactly reproduces the original two distributions. Conversely this scheme leaves any standard untouched. This proves equality of the two classes of attainable label distributions.

## The prediction and a robust version

In the example $u=(2,1)/\sqrt5$, $v=(1,2)/\sqrt5$. Fix the clue. A decision to contradict it can be grouped as one outcome. Let $p$ be that outcome's probability when the source agrees with the clue and $q$ when it disagrees. The ratio bound gives $q\le4p$. Since the clue already supplies odds of four to one, contradicting it changes the success for predicting C by $(3/25)(q-4p)\le0$. Simply guessing the clue gives $17/25$.

There is a useful tolerance statement for a full-rank standard. For the grouped decision and each input $w$ assume

$$
-\delta\rho\ \le\ F_w(\rho)-p_w\rho\ \le\ \delta\rho
$$

in operator order. The same argument now on the full space gives $p_w-\delta\le r(F_w)\le p_w+\delta$ by bounding successive positive iterates of the identity after whitening. Thus $q\le4p+5\delta$, and success is at most $17/25+3\delta/5$. A score of 71.2% requires $\delta\ge4/75$ for at least one clue and input. A bound on this relative operator error is stronger than an absolute norm check near a small eigenvalue. An absolute operator error $\epsilon$ gives the sufficient tolerance $\epsilon/\lambda_{\min}(\rho)$. The approximate claim needs full support or a separately justified invariant restriction.

## What breaks if charge wraps around?

With only parity conserved take the standard in $|+\rangle$. For any qubit unitary $U$ implement

$$
\widetilde U=\sum_{m,n=0}^1 U_{mn}|m\rangle\langle n|\otimes X^{m\oplus n}.
$$

This is a unitary by conjugating $U\otimes I$ with a controlled flip. It preserves parity, returns the standard unchanged, and applies $U$ to the signal. A charge measurement after the rotation with first row $(1,-2)/\sqrt5$ gives event probabilities $0$ and $9/25$, violating the bound. The rational delayed axes give 73.04% with exact return. A nonzero shift can now wind around and close, so step 2 fails. This supplies a check on which part of conservation does the work.

## Verification and scope

[Lean](Lean-log.txt) checks the scalar word inequality for the example, the tolerance propagation, the prediction ceiling and the stochastic simulation from the two likelihood inequalities. The operator and spectral-radius arguments are written proofs. [Numerical tests](results.txt) use random trace-decreasing maps with prescribed charge shifts, 1,700 words, classical reconstructions and the modular counterexample. Random maps test the inequalities without assuming exact return. No hardware data enter.

Related work includes [Marvian and Spekkens](https://arxiv.org/abs/1812.08766) and [Lostaglio and Müller](https://arxiv.org/abs/1812.08214) on asymmetry and broadcasting. The question here restricts return to two specified inputs with different charge populations. [Reference](../Reference/README.md) treats orbit-related signals, repeated use and disturbance. No claim of priority is made.
