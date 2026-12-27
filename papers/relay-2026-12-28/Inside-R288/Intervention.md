# From observation to intervention

R288 · 27 December 2026 UTC · [Guide](README.md) · [Calibrating one bit](Boundary.md) · [Shortening the test](Length.md)

This question is different from recovering a device's blank emissions. If an observer can prepare the four possible inputs coherently, can a short local test bound the response to every future experiment, including experiments in which the observer chooses the next input based on earlier outputs?

## Conditional result

Use the reflection completion of the width $S\ge1$ sine source in R286, now with a maximally mixed store. Put $D=S+1$, $d=4$ and $L=\lceil S/2\rceil+1$. At each contact prepare a fresh maximally entangled input and retained reference. Use the complementary occupation on the reference so total charge is fixed. A probe cell consists of the output and reference. Compare $L$ adjacent probe cells with the support of the ideal probe state. Require the real probe-cell law to be stationary, consistent at all lengths and to come from a causal device with the same interface, independent of the experimenter's initial preparation. These are explicit assumptions. In particular stationarity under a blank stream is not enough. Nothing about the apparatus can change when a probe is replaced by a policy, except through the declared interface.

Let $\epsilon$ bound the population probability of rejection. The worst event discrepancy over all $n$-contact causal policies, including adaptive operations on retained systems, is

$$
 \Theta_S(\min(1,n\sqrt\epsilon)).
$$

At zero population error the test certifies every finite response from this preparation. At nonzero error a coherent policy can accumulate a phase much faster than a passive stream can reveal it. No bound on the rival memory. This first proof uses $L$ for clarity. The shorter quantity $L-1$ is exactly the length at which the target's products first span the store algebra. [Causality](Length.md) also shortens the test to $L-1$ for every $S\ge3$ with the same order of error. Widths one and two require two cells.

## Minimal span length

Write $v_i\propto\sin((i+1)\pi/(S+2))$, $\eta=2+2\cos(\pi/(S+2))$, $t=1/\sqrt\eta$, $b=\eta-2$. For input $h=01$ the outgoing $h,k,u,d$ matrices are $tI,tI,X,Y$ with $X|i\rangle=t\sqrt{v_{i+1}/v_i}|i+1\rangle$ and $Y|i\rangle=t\sqrt{v_{i-1}/v_i}|i-1\rangle$, missing edges zero. In this paragraph $d$ as a letter denotes 11. Let $E$ insert a blank, $C$ insert the emitting isometry. The reflection is $U=I-(E-C)(E-C)^\dagger/(1-t)$. Its Bell-probe matrices are $U_{xa}/2$, one per output and input label. Their span includes

$$
 I,\ X,\ Y,\ X^\dagger,\ Y^\dagger,\ XX^\dagger,\ YY^\dagger,\ XY^\dagger,\ YX^\dagger.
$$

For example the $u,u$ block of $U$ is $I-XX^\dagger/(1-t)$ and the $u,d$ block is $-XY^\dagger/(1-t)$. No step displaces more than two, so a full span needs at least $k=\lceil S/2\rceil$ steps. Products can be padded with identities. We show this suffices.

Write $p_i=v_{i+1}/v_i$ and $q_i=v_{i-1}/v_i$ with exterior zeros. They sum to $b$. The $p_i$ strictly decrease by strict log concavity of the sine sequence. The available diagonal functions are $1$, $R_i=1/p_i$ and $T_i=1/q_i$, setting reciprocals at zero to **zero**. They come from $YY^\dagger/t^2$ and $XX^\dagger/t^2$ respectively. Use positive displacements $e$ and take adjoints for negative ones.

* For $e=2r+1$, first take one up step using either $X$ or $Y^\dagger$, whose coefficients have ratio $p_i$ on the possible starting levels. Continue by $r$ double steps $XY^\dagger$. Put $l=k-r-1$. Up to $l$ diagonal factors before the first step give powers of $R_i=1/p_i$, and immediately after it give powers of $T_{i+1}=p_i$. Factoring out a common nonzero coefficient leaves all powers $p_i^{-l},\ldots,p_i^{l+1}$. The at most $2l+2$ start levels separate by Vandermonde.
* For $e=2r>0$, take $r$ double steps with nonzero weights. There are at most $2l+1$ starts with $l=k-r$. Use the $l$ remaining slots for diagonal polynomials at the start. For $l=0$ only one start is possible. For $l=1$ there are up to three starts. $R$ is strictly increasing on these, and $T$ starts at zero, rises, then falls if there are three. Hence $1,R,T$ separate them. For $l\ge2$ the polynomial $R+T-bRT$ isolates the lower boundary, since the upper boundary is absent. In the interior $1,R^a,T^a$ for $1\le a\le l$ interpolate all at most $2l$ remaining locations. Multiply by $p^l(b-p)^l$ to see a basis of polynomials of degree at most $2l$ by the separate pole orders at zero and $b$.
* For $e=0$ both walls are present. When $k\ge3$, $R+T-bRT$ isolates their union and multiplying it by $R$ isolates the lower wall. Use the same interior interpolation. For $S=1,2$ the constant and $R-T$ distinguish the wall pair, and $R+T$ separates the possible middle since the boundary sum is $1/b$ and the interior sum is at least $4/b$. For $S=3,4$ use reflection symmetry. Odd functions $R-T$ and $R^2-T^2$ separate the two unequal reflected pairs since the two sums differ. Even functions include the constant, the union of walls and $R+T$. The latter distinguishes the two interior orbits when $S=4$ since $1/p+1/(b-p)$ is strictly minimized at the center and strictly monotone on either side. This completes the span proof.

[The calculation](probe.py) constructs the full gate and computes the first span numerically for widths 1 through 12. A small eigenvalue is a warning about conditioning even when rank is known exactly.

## From a local test to finite probe states

Let $\sigma_n$ be the normalized Choi state of the target's $n$ uses and $\rho_n$ that of the rival. The target transfer $T(Z)=\sum_{xa}U_{xa} Z U_{xa}^\dagger/4$ is unital and trace preserving. It is self-adjoint since $U=U^\dagger$. By full span at $k$ the Choi matrix of $T^k$ is positive definite. Thus $T^k$ contains a positive fraction of the completely depolarizing channel, with the remainder also bistochastic after normalization. Contraction on traceless Hermitian matrices gives exponential convergence. Reshuffling the transfer powers gives the word Gram matrices tending exponentially to $I/D$. The nonzero eigenvalues of $\sigma_n$ are those of the Gram divided by $D$. In particular

$$
 c=\inf_{n\ge0}\lambda_{\min}^{+}(\sigma_n)>0.
$$

The support $V_n$ consists of word amplitudes obtained by tracing the products against an arbitrary boundary matrix. For intervals of length $l\ge k+1$, the middle $l-1$ symbols span all matrices. In the intersection argument of R287 the middle annihilator is zero and one letter is proportional to identity. This gives the exact intersection property. With complex probe matrices one can transpose the matrices to use the written time order. At $L=k+1$ the failure projector respects total charge by construction.

Use the uniform Gram estimate, transport of the commuting endpoint constraints, adjacent projection gap and nested central compressions in R287 Forecast. Here the limiting Gram is $I/D$ and the virtual bond is maximally entangled. The same proof gives finite constants depending only on $S$ such that

$$
 D_{\rm tr}(\rho_n,\sigma_n)\le A\sqrt{n\epsilon},\qquad
 \mathrm{Tr}[(I-P_{V_n})\rho_n]\le B n\epsilon .
$$

For the second statement pad to an integral number of at least two tiles. The larger support requires the smaller one. This statement does not follow merely by squaring trace distance.

## Removing the exponential cost of a change of experiment

A fixed causal policy and an event correspond to positive effects $0\le M\le W$ on normalized Choi states. $W$ is the deterministic tester obtained by forgetting the event. It has expectation one on every valid process. Its restriction to the first $t$ uses, stopping with no event, is $W_t$. For any prefix operator $Q$ on those uses, causality gives

$$
 \mathrm{Tr}[W Q\rho_n Q^\dagger]
 =\mathrm{Tr}[W_t Q\rho_t Q^\dagger].
$$

Indeed the last deterministic tester is identity on the last output. Tracing that output in the normalized process leaves a normalized maximally mixed last reference and the preceding process. Contracting the policy then deletes its last input preparation by trace preservation. Iterate on the tail. This step does not require the filtered prefix itself to define a valid process.

Now put $P_0=I$, $P_t=P_{V_t}$ extended on the suffix, and $Q_t=P_{t-1}-P_t$. They are nested prefix projections and orthogonal losses. On $V_n$ the positive tester has compression norm at most $1/c$ since $`\mathrm{Tr}\, W\sigma_n=1`$. On $V_{t-1}$ tensored with the new probe cell the deterministic $W_t$ has compression norm at most $d^2/c$. To see this use the valid process which runs the target for $t-1$ uses and then ignores the input and emits a maximally mixed output. Its Choi state is $\sigma_{t-1}\otimes I/d^2$.

With $X=\sqrt{\rho_n}$ in Hilbert–Schmidt norm, the loss in event amplitude is bounded by

```math
 \|\sqrt M(I-P_n)X\|_2
 \le \sum_{t=1}^n \|\sqrt M Q_t X\|_2
 \le \frac d{\sqrt c}\sum_{t=1}^n\sqrt{\mathrm{Tr}(Q_t\rho_n)}
 \le d\sqrt{B/c}\,n\sqrt\epsilon .
```

Crucially the lost piece need only have a good **past**, since the future tester can be erased when all its outcomes are summed. For the good piece, the difference between $\mathrm{Tr}(M P_n\rho_n P_n)$ and $\mathrm{Tr}(M\sigma_n)$ is at most $A\sqrt{n\epsilon}/c$ by the compressed effect bound. If the loss bound is below one, converting amplitude back to probability costs at most three times that bound because the actual amplitude norm is at most one. Otherwise use the trivial bound. This proves the claimed upper order without assuming independent uses or hidden memory size.

## Matching lower example with no feedback

Before the target gate put a phase $e^{i\theta}$ on the incoming $k$ only. Blank emission on $h$ is unchanged at every length. On Bell probes this is a local phase on a reference letter. It leaves the averaged store channel and stationary preparation unchanged. Failure on $L$ cells is at most $L^2\theta^2$ by the operator norm difference. The observer can instead send

$$
 (|0\rangle |h\rangle^{\otimes n}+|1\rangle |k\rangle^{\otimes n})/\sqrt2
$$

with a retained control in a charge-degenerate pair of states. Both branches use the same total charge. Keep the control and all outgoing signals. The phase is now $n\theta$. Purify the initial store by a second inaccessible register. Let $F_n$ be the root fidelity between the two final states of these inaccessible registers when a pure branch is sent. The trace norm of the retained cross term before the factor $1/2$ is exactly $F_n$ by singular-value decomposition of the two rectangular branch amplitude matrices. The difference of the two retained states has only off-diagonal control blocks, giving trace distance $F_n|\sin(n\theta/2)|$. The states commute with total accessible charge, so an optimal measurement need not violate the charge rule.

On the forgotten store let $H$ be the channel for a fixed $h$ and $K$ that for $k$. Then $K=(1-z^2)\mathrm{id}+z^2 H$ with $z=t/(1-t)$ by the reflection columns. This identity is linear, not necessarily a convex combination. Both channels have common faithful fixed density $\mathrm{diag}(v_i^2)$. Each one's Kraus operators span $I,X,Y$ and the products span all matrices after $S+1$ steps as in R287. A positive depolarizing fraction at that power gives exponential contraction on traceless inputs, also entrywise with a fixed finite reference. The two joint forgotten states therefore approach the same limit $\mathrm{diag}(v_i^2)\otimes I/D$. For each finite length their supports share the vectorized identity because of the scalar holding paths. Thus $F_n>0$ and $F_n\to1$, so their infimum is positive. Taking $\theta=\min(\sqrt\epsilon/L,\pi/n)$ proves the matching order. The two-use output cross term is checked against the smaller complementary calculation in [probe.txt](probe.txt).

**Interpretation.** The passive scaling from R287 and the active scaling here have different experiments and error definitions. The same upper passive estimate applies to the Bell stream in this proof. An experimenter choosing inputs can convert the same tiny input phase into a coherent relative phase over the whole run. An input changed for one use is not the same as a conditional prediction after a rare event. A tester includes all outcomes and cannot discard failures from the denominator.

## Quantitative checks and limitations

The [feedback pilot](tester.py) matches direct evolution on 36 coherent controllers and checks 72 cuts against both the lost projections and separate prefix filters. See [results](tester.txt). These are small numerical checks on the phase rival, not a proof for arbitrary devices. The controls are general complex matrices in the tester check, with no claim of a charge-preserving implementation of those random controllers. The [finite constants calculation](constants.py) supplies a standalone overlap, gap and buffered compression proof and conservative constants for the longer test. It uses integer interval bounds on small matrices. At $S=4$ a sufficient upper bound for event discrepancy is $\min(1,423551875 n\sqrt{\epsilon})$ for the three-cell test. This is a scaling theorem with a very large prefactor. It does not provide a practical calibration threshold. The [binary question](Boundary.md) gives a different guarantee when only one transport relation is needed. [The finite reader](Reader.md) attains the coherent lower example. [Decision](Decision.md) goes further in a known two-device problem.

The network and tester conventions have precedents in [Chiribella, D'Ariano and Perinotti](https://arxiv.org/abs/0904.4483), [Gutoski](https://arxiv.org/abs/1008.4636) and [Pollock et al.](https://arxiv.org/abs/1512.00589). For matrix products see [Pérez-García et al.](https://arxiv.org/abs/quant-ph/0608197) and [Garre-Rubio, Turzillo and Molnár](https://arxiv.org/abs/2501.17109). The method of transporting finite support constraints is used here for a specific reflection. These results are mathematical, without laboratory confirmation or an independent peer review.
