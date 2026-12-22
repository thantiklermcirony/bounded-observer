[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Capacity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The price of keeping every interval

[Combined theorem](../../collection/Internal-Paths/Capacity.lean#L172) · [Dimension in Lean](../../collection/Internal-Paths/Capacity.lean#L76) · [Thermal reader](Equilibrium.md) · [Recalculate](../../collection/Internal-Paths/segments.py) · [Results](../../collection/Internal-Paths/segments.txt)

Consider three steps. One device erases the live amplitude at the first step and then idles. A second erases it at each step. Both give the same zero product. To reproduce **every interval**, including a fresh start at the middle step, they require different amounts of coherent workspace. With two live dimensions the minima are **four and eight**.

Erasing here means transferring amplitude out of the selected route by a reversible gate. Nothing is destroyed in the whole system. The resource counted below is Hilbert-space dimension. A space of dimension $m$ fits in $\lceil\log_2 m\rceil$ qubits. This is a different question from how much energy it takes to erase a classical record.

## 1. Exact requirement

For a sequence of square contractions $K_1,\ldots,K_L$ on $q$ live dimensions, take a single closed workspace of dimension $m$. A fresh live input at position $i$ followed by the gates to position $j$ must have live amplitude $K_j\cdots K_{i+1}$. No environment can be discarded between these two positions. Any hidden ancillary space retained by the gates counts towards $m$.

Move the live embedding at each position back to position zero by the inverse cumulative unitary. Write the resulting isometry as $F_i$. Then

```math
F_i^\dagger F_i=I,\qquad F_j^\dagger F_i=K_j\cdots K_{i+1}\quad (i<j).
```

Conversely any such isometries can be extended to unitaries $W_i$ by completing their columns. For a common fixed live injection $E$, take $W_i E=F_i$. The gate from $i$ to $i+1$ is $W_{i+1}^\dagger W_i$. The products telescope. This asks for the right amplitude if we start afresh at either end of any segment. It does not require simultaneously making copies of unknown intermediate states.

**Exact minimum**

$$
\boxed{m_{\min}=q+\sum_{j=1}^{L} \mathrm{rank}(I-K_jK_j^\dagger).}
$$

For the lower bound write $D_j=F_j-F_{j-1}K_j^\dagger$. Every earlier $F_i^\dagger D_j$ vanishes by the segment equations. Also $D_j^\dagger D_j=I-K_jK_j^\dagger$. Thus $D_j$ contributes exactly that many new independent dimensions orthogonal to the whole past. The span of all the columns gains precisely this rank at each step. [Lean proves the span identity](../../collection/Internal-Paths/Capacity.lean#L76) and the resulting lower bound. Its zero-based index $t$ names the gate from $t$ to $t+1$.

For attainment, take disjoint new coordinate spaces of these ranks and put in each a rectangular matrix $D_j$ with the indicated Gram matrix, using the positive eigenvalues and corresponding eigenvectors. Start with $F_0$ on the first $q$ coordinates and set $F_j=F_{j-1}K_j^\dagger+D_j$. Orthogonality gives $F_j^\dagger F_j=I$ and induction gives every segment product. The gate completion above proves attainability for a programmed sequence. This constructive upper bound is on paper and in the numerical check.

For a constant contraction this is the familiar defect count in finite unitary dilation theory. See [Levy and Shalit, *Dilation theory in finite dimensions*](https://arxiv.org/abs/1012.4514). They also treat a single fixed dilating unitary. Here the gates may vary with position, and we use the varying-rank formula to price the reader. No priority claim is made for the linear algebra.

## 2. A finite limit on replay

Suppose a fixed dimension $B$ supports every horizon of repetitions of $K$, even allowing a new design at each horizon. Then $q+L\mathrm{rank}(I-KK^\dagger)\le B$ for all $L$. This forces $KK^\dagger=I$, hence unitarity for a square matrix. Conversely the powers of a unitary suffice with $B=q$.

Now an action has outcomes $y$ with one square matrix per outcome and $\sum_y K_y^\dagger K_y=I$ in positive dimension. If every outcome fits that indefinite replay condition, every summand is $I$. There can be only one outcome. A complete, single-outcome action has a unitary branch and does fit. [This equivalence is formal](../../collection/Internal-Paths/Capacity.lean#L144).

This quantifies over all listed outcomes, including zero branches if requested. Removing artificial zero outcomes is allowed before defining the test. A genuine split with at least two nonzero branches still cannot pass it. A nonzero example is a two-outcome fair coin with $K_0=K_1=I/\sqrt2$. Each repeated outcome sequence has positive probability $2^{-L}$, and exact replay on every interval already requires $(L+1)q$ dimensions for one repeated branch. Sampling a coin, predicting its law, replaying only probabilities or allowing approximate dynamics are all weaker tasks.

A finite observer can therefore describe the rule for an indefinitely long experiment while lacking the capacity to implement this particular exact replay. Replacing the rule with an ever larger store of past states would obscure that difference. The [earlier ordering resource](../Selection-Clock/Matching.md) deals with making blank records for a reset. Replacement and reset can evade the closed-workspace premise. Their environment and preparation have to be accounted for.

## 3. The number that changes the clock

In the [two-arm thermal reader](Equilibrium.md), apply the formula to the direct sum of the two live gates at each step. The input dimension of this segment problem is $2n^2$, before choosing the balanced input. Each arm has a spectator of dimension $n$. For the full pair of live outputs the minimum workspace per $n^2$ is

$$
D_{\min}=2+\frac1n\sum_{j=1}^L\left[
\mathrm{rank}(I-A_j A_j^\dagger)+
\mathrm{rank}(I-B_j B_j^\dagger)\right].
$$

Unitary paths need $D=2$. The coin example on both arms needs $D=2(L+1)$. For an isospectral menu of differently programmed paths the maximum of the minima suffices by padding unused dimensions. If only the final products matter, two coisometries in [Realize.lean](../../collection/Internal-Paths/Realize.lean#L90) give a uniform $D=4$ construction. Some final products need less.

Why is this visible? In the specified Hamiltonian every extra workspace mode outside the input acquires the pinned clock spectrum. At fixed $\beta>0$, the reference contrast $(a-b)/(a+(D-1)b)$ falls strictly with $D$. For fixed $D$ and $\beta=tN^2$, $t>0$, the angle formulas and the summable Gaussian bounds in [Equilibrium](Equilibrium.md) give

$$
Na\to u(t)=1+2\sum_{k\ge1}e^{-\pi^2 k^2t},\qquad
Nb\to w(t)=2\sum_{k\ge0} e^{-\pi^2(k+1/2)^2 t}.
$$

Half reference contrast occurs in the limiting functions when $u=(D+1)w$. For $D$ growing like $N$ the corresponding scale in this design is $N^2\log N$. The table gives numerical roots of the finite clock equations. No uniqueness of a root is required.

| Positions $N$ | $\beta_{1/2}/N^2$ for $D=2$ | $D=4$ | $D=2N$ |
|---:|---:|---:|---:|
| 8 | 0.78998 | 1.02472 | 1.58627 |
| 128 | 0.72965 | 0.93883 | 2.54811 |
| 8192 | 0.72561 | 0.93321 | 4.21434 |

[The replay](../../collection/Internal-Paths/segments.txt) checks every subproduct of 216 small schedules against the unitaries reconstructed at minimum dimension. It checks two-arm dimensions 8, 14 and 32 at the same data size. The three-outcome [decision study](Power.md) uses a fixed padded $D=2N$ apparatus even for signs. A dedicated sign comparator can save the extra workspace. Cooling and copy counts depend on the chosen Hamiltonian, energy units, readout and computational task.

## 4. What would break the argument?

Exhibit finite matrices satisfying the isometry and every segment identity with a smaller dimension than the boxed expression. Alternatively, relax one premise and measure how much memory that saves. Changing the initial state, discarding a register during a segment, allowing an error, or using only final readings changes the problem. A fundamental cosmological memory bound would require a physical argument for imposing this exact interface on nature.
