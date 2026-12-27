# How much of a record must an observer hold?

**Daniel John Murray · The Bounded Observer · R264 · 27 December 2026 UTC**

[Guide](README.md) · [Effort](Effort.md) · [Recovery bounds](Bounds.md) · [Subset calculation](turn.py) · [Optimization](dual.py)

## What would change for a distant observer?

A ten-qubit model releases one qubit at a time. At its eighth release, a unitary on the seven earlier outputs reportedly drops one fixed joint Bell test from about 0.989 to 0.004. How much control did the earlier outputs give their holder? Which observations did that operation actually change?

Let $A$ be the newly released qubit, $S$ the controlled outputs and $E$ the rest. Include any purifying reference in $E$. Write the pure state as $\psi$. For **every** trace-preserving channel $\mathcal N$ acting only on $S$,

```math
\mathrm{Tr}_{S'}[(\mathrm{id}_{AE}\otimes\mathcal N)(|\psi\rangle\langle\psi|)]
=\rho_{AE}.
```

Pair either side with any observable of $AE$ and use $\mathcal N^\dagger(I)=I$. Thus even a controller with unlimited computation cannot signal by this operation to any observer restricted to $AE$. A Bell test involving a decoded part of $S$ is a joint observation. Conditioning on a remote measurement outcome would require access to that outcome.

A known unitary on $S$ also leaves the **best** Bell recovery probability unchanged. In either direction the decoder can undo that unitary. Restrictions on effort or knowledge could change which decoder is available. Consequently the drop in a particular test can establish neither a signal nor an intrinsic loss of the partner. If a proposed interior observable acts on $S$, its independence from the old outputs is exactly what needs justification.

## 1 · One turn

For $P=X,Y,Z$ a Pauli matrix on $A$, define a signed matrix on $S$ and a number

```math
D_P=\mathrm{Tr}_{AE}\big[(P_A\otimes I)|\psi\rangle\langle\psi|\big],
\qquad m_P=\|D_P\|_1.
```

In the eigenbasis of $P$, $D_P$ is the difference of the two unnormalized conditional states. It is Hermitian. Three readings of $m_P$ agree.

* The maximum overlap amplitude between turning $A$ by $P$ and applying a unitary only to $S$ is $m_P$.
* The maximum correlation between $P$ and a binary observable on $S$ is $m_P$.
* The chance of guessing the measurement of $P$ from $S$ is $(1+m_P)/2$ under an optimal measurement, including any bias of $A$.

Indeed all three reduce to maximizing an absolute or signed trace $\mathrm{Tr}(D_P U)$. In an eigenbasis every diagonal entry of a contraction has modulus at most one. The unitary sign, with either sign chosen at zero, attains the sum of absolute eigenvalues. The guessing expression follows by writing the two measurement effects as $(I\pm U)/2$ for a Hermitian contraction. An overlap is an amplitude. For the corresponding pure-state projection probability, square it.

When $A$ is entangled with an inaccessible reference, these quantities can depend strongly on which outputs are held. They are properties of the specified state. A uniform operation on an unknown family would need separate proof.

## 2 · Three turns give a single decoder

Let $p$ be the greatest probability of projecting $AB$ on the normalized Bell state $\Phi=(|00\rangle+|11\rangle)/\sqrt2$ after any deterministic local channel from $S$ to one qubit $B$. Then

$$
\boxed{\quad\frac{1+m_X^2+m_Y^2+m_Z^2}{4}
\ \le\ p\ \le\
\frac{1+m_X+m_Y+m_Z}{4}.\quad}
$$

For the upper bound expand the Bell projector as $\tfrac14\sum_P P\otimes P^T$, now including $I$. Pull each observable on $B$ back through the unital adjoint of the decoder. Each is a Hermitian contraction, so each nonconstant correlation is bounded by the corresponding $m_P$.

For the lower bound choose attaining unitaries $U_P$ on $S$ with positive correlations, $U_I=I$ and $m_I=1$. For coefficients with $\sum |c_P|^2=1$ form the isometry

$$
V=\sum_P c_P (I_B\otimes P_C)|\Phi\rangle_{BC}\otimes U_P .
$$

Orthogonality of the four Bell labels makes $V^\dagger V=I$. Output $B$ and discard $C,S$. When the Bell test succeeds, the remaining unnormalized vector, with $A$ renamed $C$, is

$$
\tfrac12\sum_P c_P(P\otimes U_P)\psi.
$$

Its squared norm is at least the squared overlap with the original $\psi$. Set $c_P=m_P/\sqrt{\sum m_Q^2}$. The resulting probability is at least $\sum m_P^2/4$ as claimed. The construction needs no commutation between the different $U_P$. As a refinement, for fixed turns take the largest eigenvalue of the four-by-four Gram matrix of the vectors $(P\otimes U_P)\psi/2$.

This proof works also with clean work registers and imperfect turns. Replace each $m_P$ in the **lower** construction by the achieved real overlap, including comparison with the initial work state. A uniform choice $c_P=1/2$ instead yields $(\sum m_P)^2/16$ for real achieved values. It needs no estimated coefficients. Only an upper bound valid for all turns can give the ceiling.

**Boundary cases.** All three perfect turns imply perfect recovery. With a classical copy of the computational bit, the state of $AS$ can be the equal mixture of $00,11$. Then $m_Z=1$ and $m_X=m_Y=0$. Both bounds give $p=1/2$. A perfect phase turn alone cannot demonstrate recovery of a qubit.

The use of complementary observables to recover quantum information is established in [Renes, Approximate Quantum Error Correction via Complementary Observables](https://arxiv.org/abs/1003.1150). The construction here provides a direct test using three signed matrices and one coherent four-branch decoder. No priority claim is made.

## 3 · Exactly which outputs suffice in the example?

The local study *Names behind the edge* used ten binary sites, a known all-zero start and independent random two-site unitaries. [The replay](turn.py) regenerates only the prefix through the eighth output. It uses NumPy default generator seed 1. On each step choose two distinct remaining wires in order, draw a four-by-four standard complex Gaussian matrix and use the QR unitary with the diagonal phases restored. Initially use 80 such steps, then choose an output uniformly from the remaining ordered list. After each emission mix four times the number of remaining wires before choosing the next one. The selected prefix uses 248 two-wire gates. The emitted zero-based physical wire labels are $2,6,3,4,5,7,9,8$. Number the **old emissions** from 1 to 7 in their order of release.

For each of the 128 subsets, put everything else except the target into $E$. The following extrema are taken independently in each column. They need not occur on the same subset.

| Held | Best phase amplitude | Best lower bound from three turns | Largest Bell ceiling |
|---:|---:|---:|---:|
| 3 | 0.2595042 | 0.2932709 | 0.4298440 |
| 4 | 0.4535647 | 0.3929702 | 0.5773503 |
| 5 | 0.7727157 | 0.6933156 | 0.8265775 |
| 6 | 0.9459268 | 0.9186335 | 0.9581482 |
| 7 | 0.9850895 | 0.9772738 | 0.9885494 |

The [full table](turn.txt) includes sizes zero to two. For this numerical instance the following thresholds separate.

* **Bell probability 0.90 or 0.95.** Six outputs suffice and five fail. In particular emissions 2 through 7 support 0.95782864 by the calculation below.
* **Bell probability 0.98.** All seven are necessary and sufficient. No six reach even 0.96.
* **Phase overlap amplitude 0.95.** Again all seven are needed. A circuit with arbitrary one- and two-qubit gates, clean auxiliaries and no other access needs at least four gates merely to touch seven wires. That is a weak lower bound. If a single control wire chooses between identity and a turn, the forward cone can at most double per layer. Under the requirement of an exact identity branch and a coherent relative operation supported on that cone, reaching seven data wires takes at least three layers.

These are access thresholds in one numerical instance. They do not count the minimum gates to implement an arbitrary six- or seven-wire operation. No model of travel time between the outputs has been given.

## 4 · Tightening the numerical answer

The [fixed-marginal calculation](Bounds.md) gives a lower bound $q$. We independently improve it and bound the optimum from above. Put $\rho=\rho_{AE}$, $T=I_A/2\otimes\sigma_E$, $`B=\sqrt\rho\,T\sqrt\rho`$, $`f=\mathrm{Tr}\,\sqrt B`$ and $`H=\sqrt\rho\,B^{-1/2}\sqrt\rho`$. The four examples here have full rank on the small side, with strictly positive trial $\sigma$. Then

```math
f^2\le p \le f\,\lambda_\max(\mathrm{Tr}_A H/2).
```

The lower bound is the purification formula. For the upper bound let $T'$ be any other trial. Root fidelity squared is bounded by $\mathrm{Tr}(\rho H^{-1})\mathrm{Tr}(T'H)$ by factoring through $H^{-1/2}H^{1/2}$ and applying Hilbert–Schmidt Cauchy–Schwarz in the trace-norm variational formula. The first factor is $f$. The second is bounded by the indicated eigenvalue. Taking the supremum over trials proves the assertion.

Starting with the actual marginal, set $`G=\mathrm{Tr}_A H/2`$ and replace $\sigma$ by $G\sigma G$ normalized to trace one. Convergence of this iteration is unnecessary for the validity of any one bracket. [The calculation](dual.py) also constructs a unitary by singular value decomposition and evaluates its Bell test.

| Old emissions held | Fixed marginal | Improved lower | Upper |
|---|---:|---:|---:|
| 1234567 | 0.98851560 | 0.988526522 | 0.988526522 |
| 234567 | 0.95768079 | 0.957828643 | 0.957828643 |
| 123467 | 0.95613062 | 0.956301564 | 0.956301564 |
| 34567 | 0.79537836 | 0.807526628 | 0.807526628 |

The [computed gaps](dual.txt) are below $10^{-10}$ in floating-point arithmetic. No interval-arithmetic certificate is claimed. The first line reproduces the other study's 0.989 after rounding. The [independent check of ten rounded rows](Bounds.md) uses their stated precision. The fixed-marginal and three-turn methods each improve on the other in different cases.

## 5 · Remaining physical question

A controller that must collect widely separated outputs has a new, causal task. The costs of moving, storing and phase-aligning them have to be included. The next test would impose explicit receiver locations and allowed connections, then compare the best Bell probability available by a deadline with the unrestricted ceilings here. One cannot replace this information with the total number of qubits in the state.
