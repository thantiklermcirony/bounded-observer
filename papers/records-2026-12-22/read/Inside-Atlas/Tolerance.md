[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/Tolerance.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How weak can a link be and still carry a perfect bit?

[Calculation](../../collection/Inside-Atlas/tolerance.py) · [Transcript](../../collection/Inside-Atlas/tolerance.txt)

A weak interaction can accumulate in phase. How small could its one-tick trace be if a receiver can distinguish two messages perfectly after $k$ ticks? In a specified qubit experiment there is a sharp answer. It leads to an exact count of the probes needed to test for such a link.

The results here are written proofs with numerical checks. The measurement model, control labels and fixed time step are inputs. The simulations use no hardware data.

## 1. What is measured

Use a finite tensor product of qubits of total dimension $D$. Apply the same unitary $W$ each tick without intervening controls. A final observable moves back through one tick by $\alpha(A)=W^\dagger A W$. Write $\tau=\mathrm{Tr}/D$ and $`\|A\|_2^2=\tau(A^\dagger A)`$. All traces used for the probes cover the entire space.

At distinct sites $i,j$, choose one Pauli $Q_i$ at the input and one $P_j$ at the output. Define the echo and its defect by

```math
F_{QP}=\Re\tau(\alpha(P_j)Q_i\alpha(P_j)Q_i),\qquad
p_{QP}=\frac{1-F_{QP}}2=\frac14\|[\alpha(P_j),Q_i]\|_2^2.
```

The last equality follows by expanding the square using $P_j^2=Q_i^2=I$. Define the directed weight

```math
K_{ij}=\frac14\sum_{P,Q\in\{X,Y,Z\}}p_{QP},\qquad
K^{XZ}_{ij}=\sum_{P,Q\in\{X,Z\}}p_{QP}.
```

A zero weight means every readout at $j$ after one tick is independent of a trace-preserving local intervention at $i$. Indeed section 3 then confines the evolved readout to the other sites. A small weight describes an average over the full space. It can conceal a powerful channel under a special preparation.

Use two initial states $\rho_+,\rho_-$, their difference $\Delta$, and

$$
c=\frac12\sqrt{D\mathrm{Tr}(\Delta^2)}.
$$

For a yes/no effect $M$ define contrast $`\delta_k=|\mathrm{Tr}(\Delta\,\alpha^k(M))|`$. Guessing the bit with equal priors from this outcome succeeds with probability $(1+\delta_k)/2$ with the better choice of labels. A sender can realize many such pairs by deciding whether to apply a single local flip to a shared state. Correlations in the starting state are allowed.

## 2. A sharp bound at one receiver

Suppose the two inputs agree locally at qubit $B$. Set $E_B=\sum_{i\ne B}K_{iB}$. Every effect at $B$ satisfies

```math
\boxed{\delta_k\le\min\left\{1,\ c\sin\left(\min\left\{\frac\pi2,\ k\arcsin\sqrt{\min(1,E_B)}\right\}\right)\right\}.}
```

In particular, when $c=1$, perfect reception at tick $k\ge1$ requires

```math
\boxed{E_B\ \ge\ \sin^2\!\left(\frac{\pi}{2k}\right).}
```

This sums the weights into the receiver. It does not assume a direct link from a distant sender.

**Proof.** Let $\mathcal E_S$ discard Pauli strings with any nonidentity factor outside $S$. This is the orthogonal projection in the normalized trace inner product onto operators supported in $S$. Averaging conjugations by the four Paulis $I,X,Y,Z$ on each discarded qubit implements it and preserves the bound $`\|A\|_\infty\le1`$.

Section 3 proves $`\|(I-\mathcal E_{\{B\}})\alpha(A)\|_2^2\le E_B`$ for any contraction at $B$. Work with the real vector space of traceless Hermitian operators. On its subspace at $B$, every unit vector for the normalized trace is a Pauli along some Bloch direction and has operator norm one. Thus one step takes **every** such vector within angle $\arcsin\sqrt{\min(1,E_B)}$ of that subspace. For a unit vector, the sine of its distance angle to a subspace equals the length of the perpendicular component. Conjugation preserves angles. At each tick take the nearest unit vector in the subspace to the current observable, evolve both, and apply the angular triangle inequality. The angle after $k$ ticks is at most the sum of the per-tick angles, capped at $\pi/2$.

Any effect on one qubit has form $M=aI+bP$ for a traceless unit Pauli direction $P$ and $|b|\le1/2$. The two inputs agree on the projected component. Trace Cauchy–Schwarz on the perpendicular part gives the displayed bound.

**Attainment.** Use two qubits $A,B$. Choose Pauli directions $R,S$ on their respective sites and a direction $P$ perpendicular to $S$ on $B$. Write $T=iSP$, a Hermitian Pauli direction. Let

$$
W=\exp(-i\theta R\otimes S),\qquad
\rho_\pm=(I\pm R\otimes T)/4,\qquad
M=(I+I_A\otimes P)/2.
$$

These states are uniform mixtures on opposite two-dimensional subspaces. One local flip anticommuting with $R$ exchanges them. Both qubits separately are initially maximally mixed and $c=1$. Direct multiplication gives

```math
\alpha^t(I_A\otimes P)=\cos(2t\theta)\,I_A\otimes P+\sin(2t\theta)\,R\otimes T .
```

For coordinate Paulis on the respective qubits along axes $u,v$ and direction components $R_u,S_v$, the echo defect is

$$
p_{uv}=\sin^2(2\theta)(1-R_u^2)(1-S_v^2).
$$

Indeed only the component perpendicular to $S$ in the output Pauli contributes a nonlocal term. Commuting that term with the input Pauli contributes the second perpendicular factor. Summing gives $K_{AB}=\sin^2(2\theta)$. The contrast is $|\sin(2t\theta)|$. With $\theta=\pi/(4k)$ the bound is attained at every tick through $k$, including perfect reception at $k$. For $R=Z,S=X$ the four $X,Z$ probes also give exactly this weight.

## 3. Dropping links from a larger map

Let $S$ be any region supporting an observable $A$ of operator norm at most one. For a proposed region $U$ one tick earlier,

```math
\|(I-\mathcal E_U)\alpha(A)\|_2^2
\le\min\left\{1,\sum_{i\notin U,\ j\in S}K_{ij}\right\}.
```

Here take $S\subseteq U$, as when retaining the sites already reached. The bound charges only the edges crossing the proposed boundary.

**Proof.** Let $D_i$ project onto Pauli strings nontrivial at site $i$. For every operator $H$,

```math
\|D_i H\|_2^2=\frac18\sum_{Q=X,Y,Z}\|[H,Q_i]\|_2^2.
```

Each nonidentity Pauli anticommutes with two of the three probes, and the affected strings remain orthogonal under multiplication by a fixed probe. Counting strings shows $`\|(I-\mathcal E_U)H\|_2^2\le\sum_{i\notin U}\|D_iH\|_2^2`$. For each $Q_i$ put $B=\alpha^{-1}(Q_i)$. Since $\mathcal E_{S^c} B$ commutes with $A$,

```math
\|[\alpha(A),Q_i]\|_2^2=\|[A,B]\|_2^2
\le 4\|(I-\mathcal E_{S^c}) B\|_2^2
\le 4\sum_{j\in S}\|D_j B\|_2^2.
```

Inserting the Pauli identity twice gives exactly the factor $4/8^2=1/16$ in front of the sum of squared commutators. This proves the claim. With just $X,Z$, each nonidentity string is detected at least once. The same identity with the sum restricted to $X,Z$ and coefficient $1/4$ becomes an upper bound. Applying this comparison first at $i$ and then at $j$ after conjugating back shows $`K_{ij}\le K^{XZ}_{ij}`$.

For $k$ ticks choose nested regions $S_0\subseteq\cdots\subseteq S_k$ from the readout backwards. Suppose the two inputs agree on $S_k$. Starting at $A_0=2M-I$ supported in $S_0$, iterate $A_{t+1}=\mathcal E_{S_{t+1}}\alpha(A_t)$. Every iterate remains a contraction. Telescoping in normalized Hilbert–Schmidt norm and using the agreement on $A_k$ gives

```math
\boxed{\delta_k\le\min\left\{1,\ c\sum_{t=0}^{k-1}
\sqrt{\min\left\{1,\sum_{i\notin S_{t+1},\,j\in S_t}K_{ij}\right\}}\right\}.}
```

The result bounds the error of an observable approximation and requires no exact unitary with the pruned graph.

If every estimated echo has simultaneous absolute error at most $\epsilon$, use a certified upper weight. For each pair, compute $\widehat K$ and $\widehat K^{XZ}$ by the formulas in section 1. Valid upper estimates are $\widehat K+9\epsilon/8$ and $\widehat K^{XZ}+2\epsilon$ respectively. Use the smaller if both apply. The square root explains why an error in a trace can lead to a substantially larger error in a predicted probability.

## 4. Exactly how many probes?

Consider the following restricted decision experiment with two qubits. The promise is either $K_{AB}=0$ or there exist two inputs with $c=1$ agreeing on $B$ and a measurement at $B$ giving perfect contrast after $k$ ticks. Require zero false alarms for a missing edge. On each of $N$ trials choose one of the nine coordinate Pauli pairs and receive an independent sign conditional on the chosen pair, with mean $F_{QP}$. Equivalently each trial has probability $p_{QP}$ of a minus. This assumes a fresh, unbiased implementation of the echo, for example by controlling the word on one arm of a plus-state ancilla, using a maximally mixed system and reading the ancilla along $X$. Access to a controlled word is an additional physical resource.

The smallest achievable worst-case probability of missing the second possibility is

```math
\boxed{P_{\rm miss}^*(N,k)=
\left(1-\frac49\sin^2\!\left(\frac{\pi}{2k}\right)\right)^N.}
```

**Upper bound.** Choose the pair independently and uniformly each trial. Report an edge on any minus. The average minus probability is $4K_{AB}/9$. The lower bound on $K_{AB}$ gives the result.

**Matching lower bound.** Set $R=S=(X+Y+Z)/\sqrt3$ in the attaining device of section 2. Every coordinate pair now has exactly the same minus probability $4\sin^2(\pi/(2k))/9$. Even choosing pairs adaptively cannot change it. Whenever all signs are positive the record is indistinguishable from a missing edge, including the distribution of the choices made by a randomized tester. The zero false alarm requirement forces a miss on that record.

| Target tick $k$ | Smallest weight permitting a perfect bit at $c=1$ | Trials for worst miss at most 5% |
|---:|---:|---:|
| 1 | 1 | 6 |
| 8 | 0.0380602337 | 176 |
| 32 | 0.0024076367 | 2,799 |
| 128 | 0.0001505907 | 44,759 |
| 1,024 | 0.0000023531 | 2,864,480 |

These are total trials with replacement. The count grows quadratically with the time horizon at fixed error. The numbers follow from the formula and include no measured equipment noise. Outside the promise, one minus can detect a nonzero edge without establishing a perfect future channel. An all-positive sequence provides a bound on this test's miss rate under the promise. It gives no posterior probability that an edge is absent.

## 5. Why the state factor is essential

Let $m$ spectator qubits permit an Alice-controlled flip on Bob only when all spectators are one. Call the projector on this sector $L$, of normalized spectator weight $q=2^{-m}$. The unitary is identity elsewhere. The echo gives $`K_{AB}=K^{XZ}_{AB}=q`$ because the active controlled flip has weight one. Prepare

$$
\rho_\pm=L\otimes (I\pm Z_A Z_B)/4.
$$

The inputs agree everywhere except in correlations involving Alice and are exchanged by her local $X$. After one tick Bob's $Z$ distinguishes them perfectly. With $`S_0=\{B\}`$ and $S_1$ containing everyone except Alice the dropped weight is just $q$, while $c=1/\sqrt q$. Thus the general bound in section 3 is exactly attained for **arbitrarily small** dropped weight. No state-independent bound tending to zero with that weight alone can hold uniformly in dimension.

There is a second failure if the laboratory only ever visits a sector with the gate off. With spectators fixed to zero and $m>0$, all experiments using only Alice and Bob's controls see the identity evolution. Those data cannot determine the full-space trace used above. An unobserved sector and a weak measured coupling represent different uncertainties.

## 6. Reproduction and a withheld check

The [script](../../collection/Inside-Atlas/tolerance.py) computes the nine traces directly, compares them with commutator norms, tests the attaining directions and the rare-sector example, and checks 48 four-qubit devices over 12 ticks each. All 576 tests of the changing regions passed, with 381 contrast bounds strictly below one. The [transcript](../../collection/Inside-Atlas/tolerance.txt) lists the exact decision formula evaluated numerically. The large trial counts are calculated, with no need to simulate millions of draws.

A device test could first bound $E_B$ from one-tick echoes and independently certify an upper bound on $c$ for two inputs agreeing at $B$. Fix the number of repeated ticks before measuring the later contrast. A lower confidence bound on that contrast above section 2's upper prediction would contradict the joint calibration, fixed unitary model and readout assumptions. An ordinary noisy device would need error and drift estimates covering both stages. This prediction constrains a class of laboratory models and supplies no direct evidence of a fundamental physical substrate.
