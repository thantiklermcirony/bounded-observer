# When the measuring apparatus moves too

**Daniel John Murray · Bounded Observer · R482 · 31 December 2026 · Local research draft**

[Try the six paths](Loss.html) · [Plain-language summary](../Where-we-stand-R482.md) · [Proof and replay guide](README.md)

## Abstract

A reader inside the experiment must obtain its references from physical systems. We study a finite version of that problem. Three pairs of carriers start together and travel on six unknown paths. Each motion is used once. A relative comparison can be recovered using only projective measurements of exchanges between pairs, even if neither set stays still. Under independent random changes of the input and output frames, five ensemble averages determine the distribution of every classical transcript available to this reader. Four are independent for qubits. If any one output is completely discarded on every visit, even perfect knowledge of every remaining channel leaves a positive worst-case error in a specified quantum memory score. We derive this error for every dimension $D\ge2$. It tends to $1/16$. We also find the reference threshold when three paths move together and the cost of estimating each quantity from finite trials.

## 1. The question behind the calculation

[R481](../Draft-R481/Main.md) linked an exchange memory to the question of whether the order of two motions matters. Its measurement needed a coherent readout of a cycle. Where does the reader get that operation, and which conclusions survive when it lacks one?

We retain the programme's [exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) for complex returns $W$. This reconstructs finite matrices with ordinary trace $W$ and size $D=W(1)$. We then add a specific implementation. The relevant histories are reversible, their actions are available on separate carriers, and the reader can compare pairs before and after one product evolution. Initially each carrier is independently maximally mixed. A comparison measures symmetry or antisymmetry under exchange and preserves the state within each outcome space. The reader can permute slots and keep classical records. Trials start fresh. The apparatus has no other source of coherent control in the main experiment.

We assume neither a background metric nor a numerical clock. We do assume physical access to the slots, known pairing and ordering of operations, and a law for repetition of the experiment. Without the ability to compare the outputs jointly the answer can change.

## 2. What remains accessible

Take paired paths $a_i,b_i$ for $i=1,2,3$. Use $`u_i=a_i b_i^*`$, where star denotes reversal, and let

```math
 x=u_1^*u_2,\qquad y=u_2^*u_3,\qquad z=u_3^*u_1 .
```

The ordered product $xyz$ is the identity. The product $xzy$ can retain an observable trace. The five quantities are the ensemble means of

```math
 |W(x)|^2,\quad |W(y)|^2,\quad |W(z)|^2,\quad
 K=\mathrm{Re}\,W(xzy),\quad T=\mathrm{Re}[W(x)W(y)W(z)].
```

[Bridge.lean](Bridge.lean) imports the earlier reconstruction and gives a matrix identity linking the starting law to these moving paths. A separate [measurement derivation](Moving.md) recovers all five quantities using only forward paths. The key operation is to subtract the random baseline from each initial comparison before multiplying the signs. Doing so removes every term in one readout supported on fewer than all six outputs. The remaining terms isolate the order information.

The three pair means sum to $\mathbb E S$. From the five entries follow the mean commutator cost $J$ from [R472](../Draft-R472/Loops.md) and the mean memory fidelity $F$ from [R481](../Draft-R481/Six.md) for the **relative paths**,
$$
  J=1-K/D,\qquad 6(D^3-D)F=D^3-5D+DS+2T-K.
$$
The formulas hold in each draw and are linear in the five entries. Every quantity survives arbitrary common changes of basis at each paired input and each of the two groups of outputs.

The [classification theorem](Five.md) is stronger than the estimator. Under fresh independent Haar changes of the three input frames and the two output frames, equality of the five means is necessary and sufficient for equality of **every allowed measurement transcript**, including adaptive protocols. The same holds when restricting attention to transcript probabilities invariant under those changes. Five is the affine dimension of these data for $D\ge3$. For qubits it is four. A fixed apparatus with additional orientation information is a different problem.

## 3. How much is lost by discarding just one output?

Allow an even more capable reader. Give it exact knowledge of every channel with one of the six outputs removed. The reader may probe the channel with arbitrary inputs, including states entangled with an auxiliary register. Each visit uses a fresh independent draw. The missing output cannot be observed at all on that visit.

For the worst ensemble, the smallest possible guaranteed absolute error in mean $F$ is

```math
 e_{\rm omit}(D)=
 \begin{cases}
  (D^2+2)/[16(D^2-1)] & D\text{ even},\\
  [1+(1+\cos(\pi/D))/D^2]/16 & D\text{ odd}.
 \end{cases}
```

The proof has two independent tasks. A reader can attain the bound using only pair overlaps. Conversely two explicit ensembles give identical channels after **any** one output is removed and attain opposite ends of the interval. For qubits the scores are 0 and $1/4$, so the sharp error is $1/8$. The [even proof](Limit.md) uses trace subtraction in a commutator. The [odd proof](Odd.md) needs a further inequality that uses the parity of the number of rows in a phase sum.

The limit $1/16$ also separates two statistical regimes when all outputs are available. Under the precise worst-case assumptions in [MovingCost](MovingCost.md), at fixed failure probability and fixed positive target error at or below $1/16$, the number of visits grows as $D^6$. At fixed error strictly above $1/16$ and at most $1/4$, it grows as $D^4$. The paper gives a uniform bound through the transition. This is an information limit for one specified memory score. It is not a proposed constant of nature.

## 4. What can replace a stable apparatus?

| Physical resources | What follows |
|---|---|
| Three moving paths plus a group that moves together | Exactly [three reference carriers](Three.md) suffice and are necessary in the worst case under fresh unknown common output rotation. [Trial costs](Cost.md) depend on the target. |
| Fixed qubit motions | [Two references](Fixed.md) suffice and one may fail. The reconstruction has a uniform error bound. |
| Fixed higher-dimensional motions | Two work for all nonzero direct traces. There are [counterexamples needing three](Static.md) at every $D\ge26$. Unrestricted minima at $D=3$ through $25$ remain open here. |
| Calibrated partial exchanges at both ends | No bypass is needed with positive retained information about the relative sign in [the specified error model](Phase.md). One-sided access can fail. |
| Neither group moves together | [Six moving paths](Moving.md) still give the relative comparison. Joint access at readout matters. |

## 5. Context and scope

Physical reference frames and relational encodings have an established literature. [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030) review the role of missing frames. [Oszmaniec, Brod and Galvão](https://arxiv.org/abs/2109.10006) connect state overlaps and higher trace invariants to measurements. [Brahmachari and collaborators on qubits](https://arxiv.org/abs/2508.05046) and [on higher-dimensional systems](https://arxiv.org/abs/2610.02103) use pairwise swap projections for Schur sampling. These papers concern related resources and different estimation tasks. The question studied here is what can be inferred about relative product **motions** from one visit to each hidden draw. We make no claim of historical priority.

The law explains how to evaluate the returns once the histories and implementation have been specified. The agreement with finite quantum mechanics is expected. This work does not select a unique dynamics, fix the dimension of physical space or show that nature supplies the six-carrier apparatus. The next test is to model the physical process that creates, stores and reunites the references using only the same available interactions. Any candidate that assumes a perfect external reader at that stage would leave the main physical question open.
