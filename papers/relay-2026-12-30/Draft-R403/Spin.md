# A ticking device that remembers what went unread

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written proof and finite design**

[Self-stopping version](Stop.md) · [Complete records](History.md) · [Incomplete records](Partial.md) · [Classical clock for complete records](Ticks.md) · [Checks](spin.py) · [Calculation log](spin.txt) · [Algebra](Spin.lean)

There is a small experiment in which **every sequence of full readings has an exact 16-state classical simulation on the chosen time grid**. Keep the same apparatus, the same grid and the same questions. Sometimes ask just one question. Exact reproduction of all the resulting records then exceeds every finite classical state count. One explicit test has a finite horizon, accepts fresh randomness, charges every discarded trial and gives a quantitative separation for 16 states.

The distinction concerns the memory available to a classical device between operations. A real continuously variable direction is sufficient to simulate the probabilities. The results do not rule out classical physics in general and do not establish that the ideal dynamics occurs in nature.

## 1. One apparatus, one tick

Use two qubits with $A=Z_1$, $B=Z_2$, and
$$
 H=(X_1+Z_1 X_2)/\sqrt2,\qquad \Delta=\pi/4,\qquad T=2\Delta .
$$
Here $X,Z$ are Pauli matrices. The generator squares to the identity. Four ticks give the scalar propagator $-I$. One tick gives $(I-iH)/\sqrt2$. There is no operation that supplies an adjustable rotation angle. The reading operations are joint projective measurements or the ordinary Lüders measurement of $A$ alone. A read of $A$ that secretly resolves and resets $B$ need not work.

When both signs are read, [History](History.md) gives probability $\cos^2(n\Delta)$ of the same pair, $\sin^2(n\Delta)/2$ of either particular one-sign change and zero of both changing after $n$ free ticks. Store the last pair and the free tick count modulo four, draw the new answer from that row, then reset the count. These 16 states suffice for every adaptive schedule of complete readings. [Ticks](Ticks.md) gives the matching lower bound under its assumptions.

In what follows, start by reading both signs. Relabel their values as positive, or score the final $B$ answer relative to the original one. The probabilities are independent of the initial signs. Hidden relabelling conventions must stay fixed. The measurement choices below only need to track the current $A$ outcome.

## 2. Two four-tick instructions

For each attempt, start with $A$ known. During the next four ticks read $A$ once at tick **two** for instruction $F$, or at tick **one** for instruction $G$. Its intermediate outcome is unused. At tick four read $A$ again. Success means its final sign flipped relative to the start of this attempt. Leave $B$ unread throughout.

In the real orbit coordinates of [Partial](Partial.md), put
$$
 x_t=(1,\cos 2t,\sin 2t)/\sqrt2,\quad x=x_0,\quad y=x_T,\quad e=(0,0,1).
$$
At the beginning and end of an attempt the first column is $r x$ with $r=\pm1$. The second is a unit vector $w$ in the plane of $y,e$. Initially $w$ is $y$ times the first recorded $B$ sign. For an intermediate axis $z=x_t$ put $h=x\cdot z$, $u=(z-hx)/\sqrt{1-h^2}$. The law is
$$
 \Pr(\text{flip})=(1-h^2)/2,\quad
 w_{\rm flip}=(I-2uu^\mathsf T)w,\quad w_{\rm repeat}=w. \tag{1}
$$
Indeed, the intermediate signed column is $a z$ with probability $(1+arh)/2$. The final change has conditional probability $(1-arh)/2$. For a repeat the second column undergoes two inverse plane rotations. For a flip the rotations carry $r x$ through $a z$ to $-r x$ in the plane of $x,z$, negating both directions in that plane and fixing its complement. This acts on $w$ as the stated reflection, for either intermediate outcome. The sign $r$ can change without changing this law.

The two success probabilities are $1/2$ and $3/8$. The two reflection normals $u$ are $y$ and $`(y+\sqrt2\,e)/\sqrt3`$. Retry an unsuccessful attempt with the same instruction. It leaves the predictive state intact. A successful $F$ followed by a successful $G$ therefore induces the rotation

```math
 R=\begin{pmatrix}-1/3&-2\sqrt2/3\\2\sqrt2/3&-1/3\end{pmatrix}
```

on the second column and restores the initial $A$ sign. Call this pair one round. Its mean cost is $2+8/3=14/3$ attempts. The reverse order gives the inverse rotation.

Write $`z_*=\exp(i\theta)`$ for its positive-imaginary eigenvalue. The mean final sign product of $B$ after $n$ rounds is
$$
 c_n=\cos(n\theta),\qquad c_0=1,\quad c_1=-1/3,\qquad
 c_{n+2}=-(2/3)c_{n+1}-c_n . \tag{2}
$$
No irrational time labels are needed to compute this score. For $n\ge1$, $3^n c_n$ is an integer congruent to $-1$ modulo three by the recurrence. It follows that $c_n\ne1$ for every positive $n$. The rotation never returns exactly and its powers are distinct.

## 3. What a classical rival may do

Allow arbitrary stochastic changes of its hidden state, even at a read, and fresh independent randomness. Count every persistent state available to its future responses, including stored records, correlated random seeds and any extra accessible timing phase. Use the same instrument each time a given instruction is issued. No message about the number of rounds, the future stopping decision or past settings outside the state is available. A controller outside the device can compare $A$ results and retry. Its relevant $A$ value is the same at each completed round boundary for a fixed initial sign. It keeps no accessible index there. A separate log can be used for scoring after the experiment.

Fix initial signs and a common distribution $\mu$ over $k$ internal states. A completed round defines one $k$-by-$`k`$ substochastic matrix $P$. Its entries sum the path probabilities for all successful completions with the indicated start and end state. An aborted path contributes zero. The final read has some vector $b$ with entries in $[-1,1]$. Hence for $n$ rounds the rival's mean, scoring aborts as zero, is
$$
 f_n=\mu P^n b. \tag{3}
$$
This compression of a round is the only property of the classical implementation used below. It even allows the device to know which half of the current round is running. The comparison counts persistent states across boundaries. Classical access to the trial index or a continuous hidden clock can invalidate (3).

## 4. A quantitative bound from rotation in a polygon

Let a fresh, independent stopping coin with probability $\eta$ of stopping be used before each round. First analyze unbounded length. Set

```math
 V=\eta\sum_{n\ge0}(1-\eta)^n z_*^{-n}P^n b,\qquad
 r=\|V\|_\infty,\qquad
 g_k=1-\sqrt{(1+\max_{1\le j\le k}c_j)/2}.
```

Then for any such device of at most $k$ states,
$$
 \mathrm{Re}(\mu V)\le r\le
 \frac{D_k}{D_k+g_k},\qquad D_k=(1-\eta)^{-k}-1. \tag{4}
$$
Here the left side is the expected product of the real score $c_n$ and the reported sign product. The positive gap $g_k$ comes from (2).

**Proof.** Regard the $k$ entries of $V$ as points in the complex plane. If $r>0$, choose a unit direction $u$ in which one point has projection $r$. Denote the maximum projection in direction $`z_*^j u`$ by $h_j$. The equation $`V=\eta b+(1-\eta)z_*^{-1}PV`$ implies
$$
 h_j\le\eta+(1-\eta)\max(0,h_{j+1}).
$$
If (4) failed, $r-(1-r)D_k>r(1-g_k)\ge0$. Inductively for $0\le j\le k$,
$$
 h_j\ \ge\ 1-(1-r)(1-\eta)^{-j}
 \ \ge\ r-(1-r)D_k \ >\ r(1-g_k).
$$
Indeed each required next lower bound is positive, so the missing row mass represented by a point at zero cannot supply it. Two of these $k+1$ directions would use the same maximizing point. Its mean projection in those directions is at most $r$ times half the norm of their sum, at most $r(1-g_k)$ by definition. This is a contradiction. The case $r=0$ is immediate.

For the ideal quantum experiment, the expected score is

```math
 \eta\sum_{n\ge0}(1-\eta)^n c_n^2
 =\frac12+\frac12\mathrm{Re}\,\frac{\eta}{1-(1-\eta)z_*^2}\ge\frac12 .
```

At any fixed $k$, the upper bound (4) tends to zero as $\eta$ tends to zero. Thus **no fixed finite classical state count suffices for the entire family**. This comparison works with finite caps as well, by first choosing $\eta$ and then reducing the tail and abort probabilities as below.

## 5. A finite specification

Use $k=16$, $\eta=1/6000$. If a seventeenth state is available the stated null need not hold. The test does not assume a particular 16-state encoding. Set the maximum number of rounds $N=60000$. At each $n=0,\ldots,N$ make the stopping decision before any further instructions. If it says continue at $N$, score zero. Within each round allow at most 32 attempts per instruction. If the required flip is absent at the cap, stop and score zero. On any ordinary stop, read $B$ and score $c_n$ times its product with the initial $B$ sign. All scores lie in $[-1,1]$.

The omitted geometric tail is $\rho=(1-\eta)^{N+1}$. For the classical rival, use the substochastic matrix for the capped round in (4). Cutting the sum can raise the mean by at most $\rho$. For the quantum model a round fails with probability
$$
 a=1-(1-2^{-32})(1-(5/8)^{32}).
$$
The surviving history has the same rotation, so its contribution is multiplied by $(1-a)^n$. The full loss is at most $\rho+a(1-\eta)/\eta$ by a union bound. The numerical conclusions, certified by rational bounds in [spin.py](spin.py), are

| Mechanism | Expected score, with every failure included |
|---|---:|
| Any device obeying (3) with at most 16 states | less than 0.246 |
| Ideal two-qubit device with the stated caps | greater than 0.498 |

At 640 independent trials use the threshold $0.37$. By the bounded-sample argument in [Tests](Tests.md) rescaled to $[-1,1]$, either specified one-sided error is at most $\exp(-640\cdot0.124^2/2)<0.008$. For a bounded systematic mean error $\epsilon<0.124$ reduce $0.124$ to $0.124-\epsilon$ in this bound. The worst-case per-trial cost is 3,840,000 four-tick attempts. The ideal mean is at most $5999\cdot14/3<28000$. These are large demands. Coherent control errors and relaxation can accumulate over the whole trial. No feasibility for current hardware is assumed.

The stopping apparatus may be implemented by a fresh random draw at each boundary, a saturating six-bit retry counter, a 16-bit horizon counter and the current sign and instruction. No continuously set clock angle or unlimited feedback tape is required. Evaluating the rational score can happen afterward from the final count and two recorded signs, using finite precision with a separate error allowance. The mathematical test still supplies the ticking law, a reliable readout, an independent coin, initialization and a protected boundary between the device and the scorekeeper. The two qubits count only the device under test. A complete physical accounting of the controller, randomness, heat and records is a further task.

## 6. Distinguishing a memory result from a theory of nature

In the example, each ordinary tick is periodic and storing its phase modulo four solves the entire complete-read problem. The ability to leave one part unread creates a different rotational degree of freedom through the measurement sequence itself. The real-frame simulation in Partial stores it explicitly. A classical process with continuous precision can do so too. A memory of the supplied round number would also change the task. The comparison at 16 states is a concrete resource distinction, with no claim of uniqueness for quantum mechanics.

There are established precedents for [finite automata with quantum and classical memory](https://arxiv.org/abs/quant-ph/9802062), [reversible failure and retry](https://arxiv.org/abs/quant-ph/0408043), [measurement-based transformations](https://arxiv.org/abs/0808.1933), and [limits on classical memory in a different sequential setting](https://arxiv.org/abs/1705.07456). The result studied here compares complete and incomplete records of the same two sign questions with a fixed free step. The finite inequalities above are derived here without relying on a historical priority claim. No laboratory observations were used.
