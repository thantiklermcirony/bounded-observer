# Can a few records force a clock inside the box?

**Daniel John Murray · Bounded Observer · R486 · 31 December 2026 · Local research draft**

[Overview](../Where-we-stand-R486.md) · [Try the experiment](Clock.html) · [A competing explanation](Test.md) · [What an extra visit reveals](Echo.md) · [Reproduce the calculations](README.md)

A pair of signals is prepared in a special state called the singlet. Send one through a device, wait a chosen number of ticks, send its partner through, then ask whether they have left that state. The device holds an unseen memory. The observer never measures the memory directly.

For a four-tick experiment, suppose these are the exact probabilities.

| Experiment | Outcome | Probability |
|---|---|---:|
| No tick between the two visits | The pair leaves the singlet | 0 |
| One tick | The pair leaves the singlet | $(2-\sqrt 2)/4$, about 14.64% |
| Two pairs spanning the same one tick | Exactly one pair leaves the singlet | 0 |
| Four ticks | The pair leaves the singlet | 1 |

**In the closed finite model below these four observations force a rotating two-level factor in the unseen dynamics.** The dimension can be arbitrarily large. The device may contain other degrees of freedom and the reading operation may couple to them. The result gives every later single-pair probability and a case where another experiment still exposes a hidden difference.

One-pair readings at **all** tick counts also fit a [continuously changing classical choice](Test.md) of carrier motion. It is the second pair over one short gap that exposes the difference.

## 1. Assumptions and statement

* Each trial starts with a register of finite unknown dimension $h$ in $I/h$, independent of the observer. All persistent internal degrees of freedom are included.
* A visit applies the same joint unitary $R$ on one qubit and the register. The only evolution during a gap is a fixed register unitary $V$ per tick. There is no intervening tick within either group of visits. The observer can count ticks and switch between a visit and a wait. No duration in seconds is required.
* The observer can prepare the singlet $|s\rangle=(|01\rangle-|10\rangle)/\sqrt2$, preserve the stored carriers, and measure singlet membership. A double trial uses two independently prepared singlets. Send the two first halves successively, let the register tick, send the two partners in the corresponding order, then read both pairs. None of the four carriers visits twice.
* The carrier slots, schedule and distinction between register and observer are supplied. The [original law](../Draft-R485/Main.md) gives a representation of suitable reversible operations and a commutation criterion. Applying it here requires those operations, including the exchange, to be available in a common representation. The law alone does not supply the laboratory.

Write $p_n$ for the probability of leaving the singlet across $n$ ticks. Let $d_n$ be the probability of unequal answers in the double experiment. For any integer $L\ge4$ put $\alpha=\pi/(2L)$.

**Clock theorem.** If $p_0=d_1=0$ and $p_L=1$, then
$$
                       p_1\ge\sin^2\alpha.
$$
Equality forces $h$ even. In a suitable basis for the hidden register, for some unitary $W_0$,

```math
 V=\begin{pmatrix}\cos\alpha&-\sin\alpha\\
                   \sin\alpha&\cos\alpha\end{pmatrix}\otimes W_0,\qquad
       p_n=\sin^2(n\alpha),\quad d_n=0\quad (n\ge0).
```

The conclusion about $V$ is an exact factorization of the tick. It does not say that the entire visit $R$ acts on that qubit alone. [An explicit four-level example](Echo.md) prevents that inference.

**Attainment.** Use one hidden qubit, the displayed rotation, and a visit that applies identity to the carrier on hidden level 0 and the Pauli phase flip on level 1. Then a change of hidden level takes the pair out of the singlet with certainty. Both pairs crossing the same tick give the same answer. [Direct simulation](clock.py) · [Results](clock.txt)

## 2. From a singlet reading to hidden sectors

The first test uses no waiting. In operator form $p_0=0$ means the product $R_2 R_1$ of the two successive visits preserves the antisymmetric carrier subspace tensored with the **entire** register. The hidden start has full support. As the product is unitary in finite dimension, the orthogonal complement is preserved too. Thus the product commutes with the exchange of the carriers. Exchange conjugates it to $R_1 R_2$.

In the carrier basis let the four hidden blocks of $R$ be $A_{ab}$. Equality of the products says every two blocks commute. Unitarity gives $\sum A_{ab}^\dagger A_{ab}=2I$. By [Fraas's theorem](https://arxiv.org/abs/2308.05450), applied after division by $\sqrt2$, they are simultaneously unitarily diagonalizable. This is also the single-button case of the [earlier sign test](../Draft-R485/Main.md).

Group the resulting carrier unitaries by equality up to a phase. With mutually orthogonal projections $P_i$ summing to identity, the read now has the form
$$
            R=\sum_i U_i\otimes D_i P_i .
$$
Each $D_i$ is unitary on its sector and absorbs the phases. The $U_i$ are projectively distinct. Define

```math
 x_{ij}=1-\left|\tfrac12\mathrm{Tr}(U_i^\dagger U_j)\right|^2,\qquad
 w_{ij}(n)=h^{-1}\|P_j V^n P_i\|_2^2 ,
```

where the subscript 2 denotes Hilbert–Schmidt norm. Then
$$
      p_n=\sum_{ij}w_{ij}(n)x_{ij},\qquad
      d_n=2\sum_{ij}w_{ij}(n)x_{ij}(1-x_{ij}).
$$
Indeed the mixed initial register gives sector $i$ with probability $\mathrm{Tr}(P_i)/h$ and leaves it mixed within that sector after either group of first visits. At the end different $j$ blocks vanish against one another under the hidden trace. For each contributing pair the singlet overlap has magnitude $|\mathrm{Tr}(U_i^\dagger U_j)|/2$, from the two-dimensional alternating tensor. The two measured pairs are conditionally independent with this same transition. No label measurement during the wait is assumed.

Since $x_{ij}=0$ exactly for $i=j$, the zero $d_1$ forces $x_{ij}=1$ on every nonzero off-diagonal transition of $V$. The terminal condition gives $P_iV^L P_i=0$ for every $i$. In particular

```math
              p_1=1-h^{-1}\sum_i\|P_i V P_i\|_2^2 .
```

## 3. A distance bound without a chosen spatial geometry

For a given sector $i$ let $\theta_{ir}\in[0,\pi/2]$ be the principal angles between its subspace and its image after one tick. Their cosines are the singular values of the compression $P_i V P_i$ within the sector. The sum of the principal angles defines a distance on subspaces of the same dimension, a case of the [unitarily invariant metrics theorem](https://epubs.siam.org/doi/10.1137/040607605). The final subspace after $L$ ticks is orthogonal to the first. Each step has the same principal angles by unitary invariance. The triangle inequality therefore gives

```math
           L\sum_r\theta_{ir}\ge \tfrac{\pi}{2}\mathrm{Tr}\,P_i.
```

Use the scalar supporting line
$$
       \sin^2 t\ \ge\ \sin^2\alpha+(t-\alpha)\sin(2\alpha)
          \qquad (0\le t\le\pi/2,\ 0<\alpha\le\pi/8).
$$
Equality occurs only at $\alpha$. The derivative of the difference changes sign at $\alpha$ and $\pi/2-\alpha$. Besides $\alpha$ it is enough to check the right endpoint. There the margin decreases with $\alpha$ and is still positive at $\pi/8$, since $3\pi<4(1+\sqrt2)$. This is the reason for the restriction on $L$ in this proof.

Average over all $h$ angles. The left side averages to $p_1$ and the mean angle is at least $\alpha$. This proves the bound. If the bound is attained, **every principal angle equals $\alpha$**, including in sectors of unequal size. The inner product used here belongs to the finite operator representation. No dimension, distance or direction in physical space entered the construction.

## 4. The equality case fixes the motion

Write $c=\cos\alpha$, $s=\sin\alpha$. There is a block diagonal unitary $W$ with $P_iVP_i=cP_iW$ for each $i$, by the equal singular values. Work on the real unit sphere of matrices with scalar product $`\mathrm{Re}\,\mathrm{Tr}(A^\dagger B)/h`$. Set
$$
                 X_j=V^j W^{-j}.
$$
Successive points have inner product $c$ by cyclicity of trace. The endpoint $K=X_L$ has zero diagonal blocks and is perpendicular to $I$. Thus the sum of the step angles is exactly the angle between the endpoints. Each intermediate point is at angle at most $j\alpha$ from $I$ and at most $(L-j)\alpha$ from $K$. Its two coordinates along these perpendicular unit vectors are at least $\cos(j\alpha)$ and $\sin(j\alpha)$. Their squares already sum to one. Hence
$$
                  X_j=\cos(j\alpha)I+\sin(j\alpha)K .
$$
Unitarity of $X_1$ and $K$ gives $K^\dagger=-K$ and $K^2=-I$. Comparing $X_2$ with $X_1^2$ gives $WK=KW$. The formula for $X_j$ now holds for **every** nonnegative integer $j$ by multiplying rotations. [Turn.lean](Turn.lean) checks the algebraic steps with the scalar commutations and nonzero factors specified.

For each spectral projection $Q$ of $W$, the projection commutes with $K$ and every $P_i$. Consequently
$$
              \mathrm{Tr}(QK)=\sum_i\mathrm{Tr}(Q P_i K P_i)=0.
$$
There are equally many $+i$ and $-i$ eigenvectors of $K$ within each eigenspace of $W$. Pair them there. After one two-dimensional change of basis in every pair, $K$ is a quarter turn on a common two-level factor and $W$ acts on the other factor alone. This proves the advertised form of $V$.

For the reading, $W$ preserves each sector and $P_iKP_i=0$. The nonzero off-diagonal blocks of each $V^n$ are among the same sector pairs that occur in $V$. They all have $x_{ij}=1$. The total weight of those transitions is $\sin^2(n\alpha)$, proving both probability formulas.

## 5. What has been identified?

If one tick is generated by a time-independent Hamiltonian in duration $\tau$, the eigenphases occur in pairs separated by $2\alpha$ on the circle. The spectral width in energy must therefore be at least $2\alpha\hbar/\tau$. A single hidden qubit attains the bound. Adding multiples of $2\pi\hbar/\tau$ on spectral components can leave the tick unchanged. Without a time unit, the phase per tick is the observable here. Other unconstrained dynamics can run on the second factor.

The clock is certified under a specified class of laboratory operations. This leaves open how to build that laboratory from the same physical law, whether the required read is available and which Hamiltonian nature realizes. [A finite-error exclusion test](Test.md) addresses a competing model. [A second experiment](Echo.md) tests whether the reading apparatus is as simple as the clock. [An alternative resource account](Single.md) shows what changes when another system supplies a new auxiliary at each step.

Related work on [self-testing from temporal correlations](https://arxiv.org/abs/2012.07593) and [memory cost](https://arxiv.org/abs/1902.06517) addresses different sets of measurements and assumptions. The result here uses an identical unitary visit, the same hidden tick, singlet preparations and a two-pair test. It is a written proof for review. No historical priority or laboratory result is claimed.
