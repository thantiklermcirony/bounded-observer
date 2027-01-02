# A Page curve cannot tell us who can read a qubit

**R566 · Audit of milestones 4–10 · 2 January 2027**  
[Exact checks](score.py) · [Output](score.txt) · [Milestones 1–3](Verdict.md)

The copied check_milestones_4_to_10.py reproduced 4/4 with the supplied output after trimming outer whitespace. Its SHA-256 is f86499b222d36f280844fb4667ccfc03f807ca6d74040250f9d2a0b638596af6. The four tests cover M4, M5, M7 and M8. None tests a microscopic evaporation law, measures a photon speed or checks all ten milestones.

## M5. Two exact ways to expose the missing information

The script draws **one** normalized ten-qubit vector and varies the partition. It inserts the endpoint entropies as zero, as appropriate for a pure total state. Its comparison is with the ensemble mean of [Page](https://arxiv.org/abs/gr-qc/9305007), proved by [Sen](https://arxiv.org/abs/hep-th/9601132).

**An exact imitation.** Let $s_k$ be that mean in nats for a prefix of $k$ qubits. For $m=2^{\min(k,10-k)}$ and $n=1024/m$ it is $\sum_{j=n+1}^{1024}1/j-(m-1)/(2n)$. For $i=1,\ldots,5$ choose an independent pure pair on qubits $i,11-i$ with entanglement $s_i-s_{i-1}$. Each increment lies strictly between zero and $\log 2$ by the [rational check](score.py), so some $\sqrt p|00\rangle+\sqrt{1-p}|11\rangle$ realizes it. Release the qubits in order without changing the pairs. Each prefix entropy is the sum for pairs split by the cut. It telescopes to $s_k$ for **all eleven cuts** by symmetry. No scrambling, horizon or reconstruction map is needed.

**The same observation, opposite answers for recovery.** Keep even the actual tested vector fixed at cut six. Write it as $\psi_0=\sum_j\sqrt{p_j}|r_j\rangle|b_j\rangle$ on radiation $R$ of dimension 64 and remainder $B$ of dimension 16. Complete the code in either of two ways.

1. Replace the radiation Schmidt vectors by an orthogonal copy to make $\psi_1$. This fits since the rank is at most 16. Mapping the two copies to the logical index and a common Schmidt label recovers every superposition from $R$ alone.
2. Instead let $\psi_1=(I\otimes U)\psi_0$ where $U$ cyclically shifts a completed Schmidt basis of $B$. The words are orthogonal, but $`\mathrm{Tr}_R|\psi_0\rangle\langle\psi_1|=\rho_B U^\dagger\ne0`$. Thus some logical coherence leaks to $B$, precluding exact recovery from $R$ alone by the [erasure criterion](https://arxiv.org/abs/quant-ph/9604034).

Each isometry extends to a unitary with a prepared ancilla. Every prefix measurement on $\psi_0$ is identical in both. In the equal-Schmidt-weight example even the two basis marginals on $B$ agree in both constructions. Their reduced cross terms still differ. The next decisive test must track a logical reference, a recovery operation and the proposed near-horizon partner through the same dynamics. The [firewall argument](https://arxiv.org/abs/1207.3123) has additional physical premises.

## M7. Which step gives the probability?

The simultaneous swaps preserve the eight equal Schmidt terms. The script then assigns $3/8$ directly. With normalized probabilities invariant under the swaps, each fine label has weight $1/8$. If grouping labels preserves and adds their probabilities, the three-label event has weight $3/8$. A context-dependent rule assigning groups weights proportional to squared group size passes all fine swaps but assigns $9/34$ to that event when the partition is $(3,5)$. It fails grouping consistency. This isolates exactly which condition removes it. General amplitudes require a refinement argument plus an extension to arbitrary weights. See [Zurek](https://arxiv.org/abs/quant-ph/0405161). The calculation alone selects no interpretation of single outcomes.

## M8. A positive transfer and parity still allow a linear relative correction

The script squares $30/(1.2209\times10^{19})$ after assigning both scales. The earlier Maxwell kernel has no linear relative error. To test the broader symmetry inference take a nearest-neighbor two-band Hamiltonian with Pauli matrices

```math
h(k)=\sin k\,Z+(1-\cos k)X+\alpha(1-\cos k)I,\qquad 0<\alpha<1.
```

It has $Xh(k)X=h(-k)$ and strictly positive transfer $\exp(-h)$, hence positive reflected Gram pairings in the transfer direction. Put $x=2|\sin(k/2)|$. Its upper band is $x+\alpha x^2/2$, giving $E_+(k)/|k|=1+\alpha|k|/2+O(k^2)$. This counterexample concerns parity and transfer positivity alone. It is a two-band system, with no claim to describe physical photons. To compare with [Fermi-LAT](https://arxiv.org/abs/1305.3463) one needs an actual photon branch, group velocity, physical scale, a propagation model and control of source delays.

## Remaining scope

* **M4.** Requiring a quark mixing CP phase and one-loop asymptotic freedom with two fundamental quark flavors per generation gives $3\le N\le8$. No necessity of this particular CP source for observers or unique generation count follows.
* **M6 and M9.** A de Sitter entropy bound requires assuming a patch capacity formula and showing which present records it must contain. [Reusable memory](../Draft-R563/History.md) alone supplies neither. The hierarchy also has no calculation here.
* **M10.** The proposed tests act on different hypotheses. [Anomaly cancellation](Verdict.md) does not select a unique sterile state. The [coding constraint](../Draft-R565/Charge.md) on continuous transversal logical symmetries predicts no proton lifetime. Cosmological fits test a specified stress model. The supplied files give no fixed protocol or registration record for the list. Each proposal needs a model, observable, uncertainty calculation and exclusion criterion.

## Follow-up on M9. The threshold comes after the first crossing

The separate Higgs calculation reproduced 4/4. Two observations survive. A homogeneous doublet permits an invariant quadratic term. Also the radial integral approximated by the 20,000 midpoint samples equals

```math
\int_0^\Lambda\frac{k^3}{k^2+m^2}\,dk
=\tfrac12[\Lambda^2-m^2\log(1+\Lambda^2/m^2)] .
```

It exhibits leading quadratic sensitivity in this regulator. The finite sum is a quadrature with chosen weights.

The ratio $g^2/2$ follows algebraically from retaining only the common cutoff terms. The [spectral action including Majorana terms](https://arxiv.org/pdf/hep-th/0610241#page=38) gives $\kappa_0^{-2}=(96 f_2\Lambda^2-f_0 c)/(12\pi^2)$ and $\mu_0^2=2 f_2\Lambda^2/f_0-e/a$ in its trace conventions. The ratio is therefore not a universal identity. Comparing a cutoff parameter with a low-energy mass also requires matching. This calculation selects no unique mechanism of gravity.

The one-loop run first goes negative near $9.07\times10^7$ GeV and still gives $-0.016057$ at $9.92\times10^9$ GeV. Only afterward does the script insert $+0.045$, then reuse the same Standard Model equations. The reported minimum $0.006696$ excludes the negative interval. The [coupled singlet calculation](https://arxiv.org/pdf/1208.1030#page=5) evolves additional couplings. Here the weak-scale quartic is supplied and the two-loop size is a dimensional estimate. Neither full-range positivity nor a Higgs mass prediction has been demonstrated.

## Follow-up on M4. A threshold can move the proposed cutoff

If the tested representation, grading, real structure and Dirac blocks satisfy the stated algebraic identities for one copy, taking **identical direct sums** preserves those identities for every positive multiplicity. This alone excludes selection of three by these tests. It makes no assumption about arbitrary mixing matrices. A model designer could add a further condition that does not survive direct sums.

In the reader's one-loop arithmetic, seven generations active all the way from $91.1876$ to $1.2209\times10^{19}$ GeV give

```math
 98.35-\frac{(20/9)\,7+1/6}{2\pi}
 \log\frac{1.2209\times10^{19}}{91.1876}
 \simeq -0.329.
```

Keeping the same inputs but turning on four additional generations at $1000$ GeV adds $4(20/9)\log(1000/91.1876)/(2\pi)$, bringing this to $+3.059$. Thus even the sign depends on the assumed thresholds. This is an algebraic sensitivity test. It makes no claim that four additional generations fit experiment or that the approximation is reliable at strong coupling. A proposed upper bound of six is conditional.

## Follow-up on M6. What drops out of a null measurement

In the [local horizon argument](https://arxiv.org/abs/gr-qc/9504004), adding a constant multiple of $g_{\mu\nu}$ is invisible to every null contraction. This is an exact kernel of that measurement. The [small-ball entanglement argument](https://arxiv.org/abs/1505.04753) has distinct hypotheses.

Suppose the null conditions recover $G_{\mu\nu}+\Lambda_0 g_{\mu\nu}=\kappa T_{\mu\nu}$ after imposing conservation and the integration condition. Substituting $T=T_{\rm other}-\rho g$ gives $\Lambda_{\rm eff}=\Lambda_0+\kappa\rho$. A constant shift of $\rho$ can be offset by an opposite shift of the integration constant. The null equations cannot decide whether a separate boundary prescription makes that compensation automatic. Neither a proof of radiative stability nor a measured residual follows from the zero contraction. If a transition transfers energy between sectors and total stress stays conserved, $\Lambda_0$ stays constant. The effective vacuum contribution can change. Under a separately supplied de Sitter entropy formula the memory requirement gives an inequality only. A derivation must specify which records count, establish the patch capacity, and fix the remaining datum.
