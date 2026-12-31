# A vanishing record that reveals the reader

**R486 · Written theorem and counterexample**

[Clock theorem](Main.md) · [Extra visit criterion](Silent.md) · [Direct simulation](clock.py) · [Results](clock.txt)

The clock theorem fixes every single and double answer across one gap. Even perfect agreement for all those experiments leaves room for different interactions. One more visit can expose that freedom.

## Two devices

Use the equality case of the [clock theorem](Main.md), with $L\ge4$ and $`V=(\cos\alpha\,I+\sin\alpha\,K)W`$, $\alpha=\pi/(2L)$. Set $W=I$ for the examples. Let each basis level of the register control one unitary operation on the visiting carrier.

| Device | Carrier operations | Hidden quarter turn $K$ |
|---|---|---|
| Two levels | $I,Z$ | $K_2$ |
| Four levels | $I,X,Y,Z$ | $K_4$ |

Here $X,Y,Z$ are the Pauli matrices and

```math
 K_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 K_4=\frac{1}{\sqrt3}
 \begin{pmatrix}
 0&-1&-1&-1\\
 1&0&-1&1\\
 1&1&0&-1\\
 1&-1&1&0
 \end{pmatrix}.
```

Both matrices are real skew and square to $-I$. Their diagonals vanish. Distinct carrier operations within either list have zero Hilbert–Schmidt overlap. Both devices give $p_n=\sin^2(n\alpha)$ and $d_n=0$ at every integer gap. The four-level read has operator Schmidt rank four across carrier and register because its four carrier matrices and four sector projections are each linearly independent. A two-label controlled read, even with independent spectator motion, has rank at most two.

## One more experiment

Send one member of a singlet through the device. Wait $L$ ticks. Send through a **new mixed carrier**, then discard it. Wait another $L$ ticks. Send in the second member of the original pair and measure whether it has left the singlet.

With no middle visit the answer is always no in both devices. The middle visit removes all coherence between different labels in these examples, since the carrier motions are trace-orthogonal. Each half trip therefore has ordinary transition probabilities $|K_{ji}|^2$.

* The two-level device changes label with certainty and changes back with certainty. Escape probability **zero**.
* The four-level device changes uniformly to one of the other three labels. Its probability of coming back is $1/3$. Escape probability **$2/3$**.

This is a physical difference visible to an observer who never learns what happened to the spare carrier.

## The exact general condition

Keep the full equality case, allowing arbitrary $W$ and the internal phases $D_i$ of [section 2](Main.md). Put $B_a=A_a/\sqrt2$, where $a$ runs over the four carrier matrix entries of the read. They are Kraus matrices for the discarded visit. The outer pair has escape probability

```math
 p_{\mathrm{mid}}=\frac1h\sum_{i,j,a}
                x_{ij}\|P_j K B_a K P_i\|_2^2.
```

Indeed $V^L=KW^L=W^LK$. Move one $W^L$ to the far left and the other to the far right. Both commute with the sector projections and disappear from the norms. The first and last read phases cancel there as well. The phases **inside** $B_a$ remain.

The answer is zero exactly when every $KB_aK^\dagger$ is block diagonal for the $P_i$. Equivalently
$$
                  [B_a,Q_i]=0\quad\text{for all }a,i,
                  \qquad Q_i=K^\dagger P_i K .
$$
Indeed $x_{ij}>0$ whenever $i\ne j$. A quantitative identity avoids dividing by a small separation of carrier operations. Write $C_{ab}=B_a^\dagger B_b$. Then

```math
      p_{\mathrm{mid}}=\frac{1}{2h}\sum_{a,b,t}
                         \|[K^\dagger C_{ab}K,B_t]\|_2^2 .
```

To prove it, let $u_i$ be the unit vector of entries of $U_i/\sqrt2$. The values of $C_{ab}$ on sector $i$ are $\overline{u_{ia}}u_{ib}$. The sum of squared differences of these values between two sectors is the squared Hilbert–Schmidt distance between their rank-one projections, namely $2x_{ij}$. Expand the commutator in sector blocks and conjugate by $K$.

## What zero implies for the hidden architecture

The $C_{ab}$ separate the finitely many sectors, since the vectors of entries represent projectively distinct unitaries. Thus every $P_j$ is a polynomial in those diagonal matrices. For example, for each unwanted sector choose a coordinate that differs and normalize the corresponding affine function to be zero there and one on the desired sector. Multiply those functions.

At zero escape the $Q_i$ commute with each $B_a$ and its adjoint, hence with each $P_j$. The register splits into simultaneous ranges
$$
                  H_{ij}=\mathrm{ran}(P_i Q_j).
$$
There are no $H_{ii}$ because $P_i KP_i=0$. The unitary $K$ exchanges $H_{ij}$ and $H_{ji}$ since $K^2=-I$. Every read block preserves every $H_{ij}$, and so does $W$ since it commutes with $K$ and each $P_i$.

Consequently the device splits into invariant pairs of sectors. Within each pair the tick is a two-level rotation with identical additional motion on the two matched spaces. A visit has only two carrier labels in that pair, although its action on the additional degrees of freedom can depend on the label. Conversely a decomposition of this form, with the stated sector preservation and exchange, makes the middle escape zero. The result does not eliminate phase memory during experiments with more than one gap.
