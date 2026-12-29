# Four comparisons of three calls determine the response to longer interventions

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Inverse experiment**

[What could be recovered](Marker.md) · [One stored qubit](One.md) · [Calculations](words.py) · [Log](words.txt)

The phase example in Marker supplies a hidden qubit and a specific gate. Here we remove both assumptions. There can be arbitrarily many hidden states. We give a finite-horizon error bound without stationarity, an exact extension to all lengths, and a shorter test under an explicit invariance premise.

## 1. What is physically required

A fresh launch starts in the same hidden state $\rho$, independent of the experiment. One visible qubit per call interacts unitarily with that memory. Nothing else reaches it. Use one fixed unitary $U$ for the all-time conclusions. The finite-horizon proof also permits a fixed sequence of unitaries common to calibration and use, with the same hidden space. Any inaccessible purifying system is carried along. Arbitrary ancillary systems, quantum controls, feedback, stored outcomes and fresh preparations are allowed on the visible side. The claim concerns up to $n\ge3$ calls on a fixed schedule. No claim is made for extra side channels, leaks of test identity or an uncounted evolution between calls.

The comparison model is the following reversible action after two calls. Denote the two previous hidden bits by $a,b$, and the current input by $c$. Return $c$ unchanged and update the hidden pair by
$$
 |a,b\rangle\mapsto(-1)^{ab}|b,a\oplus c\rangle .
$$
Before two calls simply store each incoming computational bit coherently, leaving it visible too. This specifies isometries on the starting sectors, with hidden spaces of sizes one, two and then four, not a cloning operation on arbitrary qubits. The comparison model is exactly the visible behavior of [Marker](Marker.md). To see this, purify its mixed initial memory and call the two controlled hidden operators $A=H$ and $B=HZ$. For a chronological word $x$ write $K_x=K_{x_{\rm last}}\cdots K_{x_{\rm first}}$, where $K_0=A,K_1=B$. The four two-letter columns applied to the purification are orthonormal by Pauli trace orthogonality. The rule

```math
 K_{1bc}=(-1)^b K_{0\,b\,(1-c)}
 \tag{1}
```

follows from $Z^c X^b Z=(-1)^b Z^{1-c}X^b$. Move the oldest bit through each triple. The resulting word is a string of zeros followed by the two stored bits. Their four columns stay orthonormal because the zero steps preserve the mixed state. This proves the identification even with intermediate controls.

## 2. What to test

For the actual unknown $U$ set $K_a=\langle a|U|a\rangle$ on memory. These operators are contractions. A flipped bit can leave the complementary amplitude $\langle 1-a|U|a\rangle$. Let $v$ purify $\rho$, extending every hidden operator by identity on its purification. $K_x v$ is the unnormalized branch in which every visible computational bit returned unchanged.

**Two-call calibration.** Send an equal superposition over the four two-bit inputs, tagged with orthogonal reference labels, with amplitude $1/2$ for each. Keep all outputs and labels. In the subspace where output strings equal their labels, the reduced density matrix is the transpose of $G/4$, where $G$ is the Gram matrix of $K_{ab}v$. Reconstruct this unnormalized block by measurements on those systems. Define $`\eta=\|\sqrt G-I_4\|_{\rm op}`$. A small block probability is never normalized away.

**Four tests.** Choose $`b,c\in\{0,1\}`$ and prepare a reference and three successive inputs in

```math
 2^{-1/2}\big(|0\rangle |1bc\rangle+|1\rangle|0\,b\,(1-c)\rangle\big).
```

Compare the reference and outputs with the same vector except for a relative factor $(-1)^b$. With $j$ preliminary calls, first send $j$ zeros and discard their outputs. Then do the test. Write $p_{jbc}$ for its failure probability and set
$$
 e_j=2\sqrt{\sum_{b,c}p_{jbc}}.
$$
There is no conditioning on a good prefix. The prefix can be chosen at random. The reference tag matters because it prevents a change of the input string from being mistaken for success on the other history.

**Result.** For every accessible experiment of at most $n$ calls, the total variation distance between its record distributions under the true and comparison models is at most
$$
 \boxed{\min\left(1,\ \eta+2e_0+2\sum_{j=0}^{n-3}e_j\right).} \tag{2}
$$
A shortened experiment can be padded with ignored calls. The same estimate bounds any event, including Bell recovery by a decoder. If all four tests and prefix lengths $0,\ldots,n-3$ are sampled uniformly with mean failure $\bar p$, then $\sum e_j\le 4(n-2)\sqrt{\bar p}$ by Cauchy–Schwarz. Since $e_0$ is part of this sum, $\eta+16(n-2)\sqrt{\bar p}$ is a conservative alternative. These are population inequalities. Experimental estimates would require simultaneous statistical and control error allowances.

## 3. Proof for arbitrary starting states

For any possibly unnormalized purified hidden input $w$ to a tested triple with words $x=1bc$, $`y=0\,b\,(1-c)`$, $s=(-1)^b$, the contribution to failure is

```math
 \|w\|^2-\tfrac14\|K_xw+sK_yw\|^2
 =
 \tfrac12\sum_{u=x,y}(\|w\|^2-\|K_uw\|^2)
 +\tfrac14\|K_xw-sK_yw\|^2 .\tag{3}
```

The first sum counts leakage and the last term tests the phase relation. Use $w=K_{0^j}v$. The hidden state after the discarded prefix contains this subnormalized branch as a positive summand. Therefore the left side is at most $p_{jbc}$. The statement remains true after tracing the purification.

Let $J_i$ encode the ideal hidden basis into physical memory with purification. Use $v$ at $i=0$, the two columns $K_a v$ at $i=1$, and the four columns $K_{0^{i-2}ab}v$ at $i\ge2$. These maps need not preserve length. Suppress the identity on the visible system. Write $D_i$ for the ideal step just before call $i+1$. Then for $i\ge2$,

```math
 \|U J_i-J_{i+1}D_i\|_{\rm op}\le e_{i-2}.
```

Indeed inspect each column indexed by $a,b,c$. On the correct visible output $c$ the error vanishes for $a=0$ and equals the difference in (3) for $a=1$. The wrong visible bit has squared norm at most the full three-bit leakage on that history. Summing squared errors over all eight columns is bounded by four times the sum of (3) over the four tests. This bounds the Hilbert–Schmidt norm squared and hence the squared operator norm. For $i=0,1$ only the wrong output contributes. Each prefix leakage is bounded by the leakage on any complete three-letter extension. Selecting distinct extensions bounds each of these first two norms by $e_0$.

Purify all controls and records. The maps $J_i$ commute through accessible operations as they act only on the hidden degrees. The ideal encoded trajectory and the true one start together. Telescoping with true isometries on all later steps bounds the vector error by $2e_0+\sum_j e_j$, without requiring the $J_i$ to be isometries.

To finish, the singular values of $J_2$ differ from one by at most $\eta$. Feed one zero into the step inequality. On the ideal pair the zero step is a signed permutation. On the actual side appending this zero and applying $U$ is an isometry of the hidden space. Hence the norms on all unit vectors of $J_{i+1}$ deviate from one by at most the previous uniform deviation plus $e_{i-2}$. At the end, the singular-value decomposition replaces $J_n$ by an isometry with operator error at most $\eta+\sum_j e_j$, adjoining unused dimensions if necessary. This isometry leaves all accessible probabilities unchanged. Adding the vector errors and using the pure-state trace-distance bound proves (2).

In this proof every $K$ in a word can carry its actual absolute step index, so long as the same step sequence applies in calibration and use. For example $K_{0^{i-2}ab}$ uses zeros at the first $i-2$ times followed by $a,b$ at the last two.

## 4. One preparation condition makes four short tests sufficient

Suppose $U$ is fixed and $\rho$ is stationary under one call with an independent completely mixed qubit. Then $U$ preserves $(I/2)\otimes\rho$. Indeed the final memory entropy is unchanged, the qubit entropy cannot exceed its initial maximum, and unitarity preserves the total entropy. Equality in subadditivity forces the same product. Thus every block commutes with $\rho$. In particular $K_0^j\rho(K_0^\dagger)^j\le\rho$, and (3) is bounded by $p_{0bc}$ at every prefix. In (2) we may replace every $e_j$ by $e_0$.

For **zero failure** in the four tests the two-call tomography can even be omitted under this stationarity premise. Here are the details. The words in the four tests exhaust all eight three-bit histories. There are no flipped bits on any first input. Restrict to the support of $\rho$, which every block preserves. $K_0=A$ and $K_1=B$ are now unitary on it. By faithfulness there, (1) holds as operator identities. Set $R=A^\dagger B$, $S=A^\dagger R A$, $T=A^\dagger S A$. A triple after removing $A^3$ has operator $T^c S^b R^a$. Equation (1) at $(b,c)=(0,0),(0,1),(1,0)$ gives
$$
 R=T,\qquad TR=I,\qquad SR=-TS .
$$
Consequently $R,S$ are anticommuting Hermitian involutions. Choose a basis in the positive eigenspace of $R$ and its image under $S$ in the negative eigenspace. This puts $R=Z\otimes I$, $S=X\otimes I$. Since conjugating by $A$ exchanges them, $A=H\otimes V$ for a spectator unitary $V$ by taking the commutant of both Pauli matrices. Then $B=HZ\otimes V$. The state commutes with $R,S$ and has the form $(I/2)\otimes\sigma$, with $V\sigma V^\dagger=\sigma$. This gives the complete interaction on the occupied sector. Its dimension must be even. An unoccupied sector remains unrestricted.

## 5. Why waiting cannot always be dropped

Without stationarity use a hidden counter starting at zero, incremented modulo $L+1$ at each call. Apply the ideal gate for the first $L$ counter values and flip the visible bit at the last one. This is one fixed unitary, a controlled operation followed by a permutation. For $L\ge3$ it passes all initial short tests and two-call tomography exactly but its $`(L+1)`$st output on zero is certainly one. There is no dimension-independent extrapolation from a fixed clean prefix alone.

For arbitrary initial states one can choose a prefix with a distribution of positive weight at **every** nonnegative integer. Exact zero pooled failure implies zero at each prefix, so with $\eta=0$ the conclusion holds at every finite horizon. A positive pooled error instead requires the probabilities of the tested lengths. Very rare waits can conceal a large defect. The stationary theorem has a shorter experimental specification but a stronger physical premise.
