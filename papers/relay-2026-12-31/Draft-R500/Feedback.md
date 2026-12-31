# How much is the answer worth after the guess?

**Daniel John Murray · R500 · 31 December 2026 · Written theorem**

[Study guide](README.md) · [Cycles](renewal.py) · [Swap](swap.py) · [Coarsening](order.py) · [Compare channels](Value.html) · [Formal scope](Kernels.md) · [Upper bound](../Draft-R499/Budget.md)

## Two observers

One learns the truth about one guess in a hundred and hears nothing about the rest. The other gets a report every time, correct with probability 55%. Each has the same single qubit to carry forward. Which kind of help lasts?

For the model below, both have the same **order** of sustainable advantage. The relevant statistic is the mean square of the posterior sign, computed under a fair input. Perfect answers with availability $r$ give $r$. Symmetric answers of reliability $a$ give $(2a-1)^2$. Both examples give $0.01$. Their optimal accuracies need not agree. This distinction matters when comparing sparse strong feedback with frequent weak feedback.

## Model and result

Use [R493's source](../Draft-R493/Qubit.md), fresh independent fair signs $X$, and [R495's timing](../Draft-R495/Labels.md). Each trial gives the energy-basis signal
$$
 \tfrac1{\sqrt2}(\sqrt p,X\sqrt q,\sqrt q,X\sqrt p),
 \qquad (0,1,\sqrt5,1+\sqrt5),\quad p=(5-\sqrt5)/10,\quad q=1-p.
$$
The second tuple lists energies. Only a qubit of fixed gap persists, plus an unrestricted finite classical record. Optimize its initial state, gap and adaptive covariant operations with stationary ancillas and invariant classical outputs. After the guess is locked and the other quantum systems are gone, the observer receives $Z$ from a known finite classical channel $K(z|X)$, independently sampled at every turn. Conditional on the current sign, the report is independent of the history, outcome and retained qubit. To see why, store a private fair bit Y taking values ±1. If a source with access to Y reports the product XY, that report alone has zero predictability under the fair prior. The reader can still recover X exactly by multiplying by Y. A source sharing that randomness is excluded.

There is no return requirement. There is no access to a future sign or coherent external control.

Define $\pi_z=(K(z|+)+K(z|-))/2$ and $t_z=\mathbb E[X|Z=z]$ for positive $\pi_z$ under a fair input. Put
$$
 \tau=\sum_z\pi_z t_z^2
 =\frac12\sum_z\frac{(K(z|+)-K(z|-))^2}{K(z|+)+K(z|-)}.
$$
Omit null terms. This is half the triangular discrimination between the two output distributions. Let $A_N$ be the supremum expected fraction correct across $N\ge1$ trials. Then

```math
 \boxed{\frac{\sqrt{1/N+\tau}}{60}\le A_N-\frac12
 \le\min\left\{\frac{1}{2\sqrt5},\sqrt{\frac{1}{2N}+\frac{16}{27}\tau}\right\}.}
```

The numerical constants are conservative. The orders in the horizon and channel quality match uniformly, even when the channel changes between experiments. The experiment keeps the chosen channel fixed throughout each run. A positive limiting advantage is possible precisely when the two report distributions differ. At $\tau=0$ the [exact hidden-answer optimum](../Draft-R494/Rate.md) applies. At $\tau=1$ the report identifies the sign, so [the perfect-answer bounds](../Draft-R495/Certificate.md) apply.

## Upper estimate

[R499](../Draft-R499/Budget.md) applies even to experiments that change the reporting rule in response to the instrument. The actual conditional sign distribution at the time of the report may be biased. R499 bounds the gain in mean squared transverse coherence by $32\tau/27$ after averaging over that bias. Insert this in the price inequality and divide by $4N^2$. The other estimate follows from the [single-use maximum](../Draft-R493/Qubit.md) applied conditionally since the next sign remains fair. Useless gaps have zero contrast.

## A reader that spends more time on stronger answers

Write $g=\sqrt{\tau+1/N}$ and work in mean contrast $x=2A_N-1$. Two admissible policies suffice. First, ignore feedback. [R494](../Draft-R494/Growth.lean) and its [written recurrence](../Draft-R494/Rate.md) give $V_m^2\ge m/5$ for every $m\ge0$. Hence $x\ge1/\sqrt{5N}$. In particular $1/(Ng)\le3x$.

For $N\ge2$ use a second policy at unit gap. Let $L=\lfloor N/2\rfloor$. Start a cycle whenever fewer than $L$ trials have elapsed.

1. Use the first trial of the cycle to replace the reference. Give a fair random guess. Split the signal into its two adjacent pairs by energy, swap the within-pair qubit into the reference, forget the pair and discard the other systems. The swap conserves energy for both pairs because the two within-pair gaps are one. It replaces even a correlated previous reference, whose old state leaves with the discarded signal. Averaging the pairs gives diagonal entries $1/2$ and off-diagonal entry $X/\sqrt5$.
2. On receiving report $z$, correct its sign by a diagonal phase. The state now has transverse weight $w=2|t_z|/\sqrt5$ and equal populations. Choose
$$
 m(z)=\left\lceil t_z^2/(2g^2)\right\rceil.
$$
3. Spend exactly $m(z)$ trials running the hidden-answer schedule, ignoring their reports and earlier guesses. By [linearity of the attaining schedule](../Draft-R494/Turns.md), the conditional expected total contrast is $wV_{m(z)}$. Zero-strength reports cost no extra trials. If time remains after the last cycle, guess at random.

Each cycle has length $1+m$ and $m\le\lceil N/2\rceil$. The last possible start is after $L-1$ trials, so all cycles finish. Its mean length is at most $2+\tau/(2g^2)\le5/2$. Its expected contrast is at least
$$
 \frac25\mathbb E[|t_Z|\sqrt{m(Z)}]\ge\frac{\sqrt2}{5}\frac{\tau}{g}.
$$

The decision to start cycle $i$ depends only on earlier cycles. Multiply its length and reward by that start indicator, take expectations and sum over at most $L$ starts. The expected elapsed time equals the expected number of starts times the single-cycle mean length, and likewise for reward. No independence of reward and length within a cycle is required. Elapsed time is at least $L\ge N/3$, so the expected number of starts is at least $2N/15$. Therefore $x\ge (2\sqrt2/75)\tau/g$ and $\tau/g\le27x$. For $N=1$ the hidden policy alone gives this last inequality since $\tau/g\le1$.

Add the two bounds on the same optimum. This gives $g=1/(Ng)+\tau/g\le30x$, as claimed. For a fixed channel the optimal mean also has a limit. Split a strategy into two blocks. Conditional on any past, future trials have the original distribution and any starting qubit is already allowed. Supremal total contrast is therefore subadditive. The usual block and remainder argument gives convergence of its ratio to the horizon.

## What the statistic measures

A randomized simplification $Z\to Z'$ replaces $t_Z$ by its conditional mean given $Z'$. The loss of $\tau$ is exactly the expected conditional variance. Thus the statistic is unchanged precisely when the posterior sign is still recoverable almost surely. In that case one can also recreate the original report distribution by sampling $Z$ given $Z'$ without knowing $X$, since the two posteriors agree. Every adaptive strategy can then be simulated. Equality of two unrelated values of $\tau$ alone does not give that simulation.

The sufficient statistic for this order bound has a physical role here. A fresh signal supplies coherence. A late classical answer tells the observer how much of that coherence it can use. The bound assumes this source, operation class and timing. Neither the quantum dynamics nor a universal law of perception follows from the calculation. An experimental comparison would have to audit phase references, leakage of the sign, stored systems and every discarded trial before treating a bound violation as evidence against the model.
