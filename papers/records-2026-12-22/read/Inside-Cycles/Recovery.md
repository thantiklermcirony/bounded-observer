[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Recovery.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When can the same source be returned exactly?

[Alternating measurements](../Inside-Matter/Renewal.md) · [Branch algebra](../../collection/Inside-Matter/Stream.lean) · [Coefficient certificate and circuit](../../collection/Inside-Cycles/recovery.py) · [Output](../../collection/Inside-Cycles/recovery.txt)

**The dividing line is a finite list of possibilities.** For the promised sizes 2, 3 and 4, a single circuit restores the original source after the 442-question experiment. It uses at most 28 additional controlled singlet reflections, four clean clock qubits and no spare entangled pair. It preserves the original count, including the error rate of the statistical decision. It removes the timeout in the ideal coherent model.

The same kind of exact return can be designed for **any specified finite list**. A single fixed finite protocol that returns the source with certainty for infinitely many sizes leaves **every workspace record independent of size**. This holds even if the reader may swap the two carriers and redesign the entire measurement sequence. The restriction on access to the source is essential.

## 1. What the apparatus can touch

Use the three co-located, distinctly labelled modes of [the renewal experiment](../Inside-Matter/Renewal.md#2-why-the-old-state-survives). Write $A$ for the singlet projector on 23 and $B$ for the one on 12. Fix the input including all untouched partners. In the two orthonormal directions $U$ and $D'=(V-aU)/b$, where $a=1/n$, $b=\sqrt{1-a^2}$, $n\ge2$, the matrices are

```math
A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}a^2&ab\\ab&b^2\end{pmatrix},\qquad
S=\begin{pmatrix}a&b\\b&-a\end{pmatrix}.
```

Here $U$ contains the original singlet, $V=aU+bD'$ the crossed one, and $S$ exchanges modes 1 and 3. These matrices act as the identity on the incoming quantum information. The formulas hold column by column for arbitrary spectator entanglement. The known input is the *pairing*, while the information it carries can be unknown.

The reader has a finite workspace initially independent of size, arbitrary fixed gates on that workspace and controlled reflections $Z_A=2A-I$, $Z_B=2B-I$. One query is one such reflection controlled on a specified subspace of the workspace. Costing elementary gates for implementing that control is a separate question. A reversible coherent test writing the projector bit by XOR gives the corresponding controlled phase by a basis change and a known sign. Destructive measurements alone do not supply this capability. Exact real-valued control is assumed. There is no separate access to carrier coordinates, a dimension label, extra copies or a calibrated gate depending on the true $n$.

After an even number of alternating questions the original-pair state is $U$ on even agreement counts and $D'$ on odd counts, apart from a scalar in the record. This follows because each disagreement toggles the answer, starting at yes. For coherent histories the same statement holds separately in the two parity sectors. A coherent recording must retain the distinction between those sectors. For example, keep the entire answer tape with its reversible count. Mapping orthogonal inputs $U,D'$ to the same output with no distinguishing control would violate unitarity.

## 2. A rotation with a clean clock

Skip recovery on even counts. On odd counts implement

```math
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad JD'=U .
```

The relative phase in this formula matters when the history is coherent. Put $\theta_n=2\arccos(1/n)$, so

$$
R=Z_AZ_B=\cos\theta_n I+\sin\theta_n J.
$$

The two eigenvectors $(U\pm iD')/\sqrt2$ of $R$ have eigenvalues $e^{\pm i\theta_n}$. It suffices to multiply them by $+i$ and $-i$, respectively. No gate acts directly in that unknown basis.

Let $`C=\{2,3,4\}`$ and define a polynomial by

$$
W(z)=(1+z)\prod_{i,j\in C,\ i\le j}
\left(1-2\cos(\theta_i+\theta_j)z+z^2\right)
=\sum_{d=0}^{13} c_d z^d .
$$

All coefficients are strictly positive. For an arithmetic certificate use

$$
\cos(\theta_i+\theta_j)=
\frac{(2-i^2)(2-j^2)-4\sqrt{(i^2-1)(j^2-1)}}{i^2j^2}.
$$

Enclose each square root between $h/10^9$ and $(h+1)/10^9$ by taking the integer square root $h$ of the radicand times $10^{18}$. Multiply the resulting rational intervals. [The check](../../collection/Inside-Cycles/recovery.py) verifies $c_d>39/1000$ for every $d$. The first seven coefficients, rounded, are $1,\ 0.039626,\ 4.016095,\ 1.229635,\ 7.167431,\ 4.369636,\ 7.334769$. The others follow by symmetry.

1. Prepare the clock with amplitudes $\sqrt{c_d/W(1)}$ in basis states $d=0,\ldots,13$. Apply $R^{d-6}$ controlled by the clock. An eigenphase $\phi$ of the source now gives the clock state
   $$
   f(\phi)=\sum_{d=0}^{13}\sqrt{c_d/W(1)}\,e^{i(d-6)\phi}|d\rangle.
   $$
2. The spans of $f(+\theta_i)$ and $f(-\theta_j)$ over the whole candidate list are orthogonal. Their cross inner products equal $W(e^{-i(\theta_i+\theta_j)})/W(1)$ times a phase, zero by construction. Call the two span projectors $P_+,P_-$. Apply the fixed clock gate $F=iP_+-iP_-+I-P_+-P_-$. The unused two levels of a four-qubit clock may be left unchanged.
3. Undo the controlled powers and the preparation. The clock returns to its initial pure state. Each eigenvector retains exactly its prescribed phase, so the resulting source operation is $J$ for all three sizes simultaneously. It factors the original source out of every history without a size-dependent phase. The previous record still exists.

**Query count.** Run fourteen possible reflection slots in chronological order $B,A,B,A,\ldots,B,A$. For $k=d-6>0$ enable slots 1 through $2k$. For $k<0$ enable slots 2 through $2|k|+1$. Enable none for zero. This selects $R^k$ over $-6\le k\le7$, including negative powers without separate inverse circuitry. Reverse the slots for uncomputation, for a total of 28. These slots, the preparation and $F$ can all be conditioned on the count parity. The bound concerns only the extra recovery step. The answer tape, the count, its computation and the first 442 questions retain their original costs.

**A limited optimality statement.** Among clock constructions requiring orthogonality of the two sign spans by weighting integer powers of $R$, the exponent range must have length at least 13 (maximum minus minimum). Shift the minimum power to zero. The nonnegative weight polynomial must vanish on the six distinct conjugate pairs above. The interval check separates all six cosines strictly inside $(-1,1)$. Degree 12 would force a positive multiple of the product without $1+z$. Its linear coefficient is negative, below $-0.96$ for the displayed normalization. This obstruction does not prove optimality of 28 reflections among all circuits.

## 3. Finite lists always admit clean transfer

Take any nonempty finite list of integers at least two. For each unordered pair with repetitions form $\delta=2\pi-\theta_i-\theta_j$, which lies in $(0,2\pi/3]$. Let $m=\lceil\pi/\delta\rceil$. Then

$$
H_\delta(z)=\sin\delta-\sin(m\delta)z^{m-1}+
            \sin((m-1)\delta)z^m
$$

has nonnegative coefficients and is nonzero. Substitution gives $H_\delta(e^{i\delta})=0$ by the sine subtraction formula. Conjugation gives the other root. The product over all pairs supplies a finite clock polynomial. If its degree is $M$, take powers from $-\lfloor M/2\rfloor$ through $\lceil M/2\rceil$. The same alternating schedule uses at most $M+1$ slots each way. Thus exact transfer requires no choice of the actual size at runtime. The preparation and the clock gate depend on the specified list.

A check on the scale of the construction is possible without choosing any particular clock. With no physical swap, suppose a circuit transfers $D'$ to $U$ with clean workspace and fixed phase $+1$ on $s$ distinct sizes. Let $q$ count controlled $B$ queries. The desired amplitude has form $`\sqrt{p(1-p)}\,G(p)`$, $p=a^2$, with $G$ a complex polynomial of degree at most $q-1$. Indeed the two diagonal entries of $Z_B$ are linear in $p$, each off-diagonal entry carries $\sqrt{p(1-p)}$, and a path changing sector takes an odd number of off-diagonal entries. For $q=0$ transfer is impossible.

The signal matrices are unitary for all $`0<p<1`$. Hence $`\mathrm{Re}\,G(p)\le h(p)=1/\sqrt{p(1-p)}`$, with equality and equal first derivatives at every promised point. The difference has at least $2s$ zeros counted with multiplicity. If $q<2s$, repeated Rolle's theorem forces $h^{(2s-1)}$ to vanish somewhere between the extreme promised points, including endpoints. Yet all odd derivatives of $h$ are strictly negative on $(0,1/2)$ by the positive power series of $2(1-(1-2p)^2)^{-1/2}$ in $(1-2p)^2$. All the promised points lie there. It follows that $q\ge2s$. This lower bound uses the **common phase** requirement. The displayed three-size circuit uses 14 such queries plus 14 original-pair reflections.

## 4. Exact return on infinitely many sizes forces a constant record

Consider the entire experiment starting at $U$. Allow the apparatus to change its strategy and retain arbitrary finite quantum records. It may also control a physical swap $S$. Each operation must use the same workspace gates at every size. Intermediate measurements with finitely many branches and a finite worst-case query budget are allowed by retaining their outcomes in an enlarged workspace and controlling later gates on those outcomes. A reset whose discarded environment carries information must be included in this description. No postselection is allowed.

**Theorem.** If the reference returns with certainty on infinitely many distinct sizes, the final workspace state is independent of size on those sizes. In fact the same circuit returns it for every size and leaves the same record.

**Proof.** Work in the basis $U,D'$ and keep all workspace coordinates. Each entry of each signal gate is polynomial in $a,b$. Diagonal entries have even powers of $b$ and off-diagonal entries have odd powers. The same properties hold under products and sums, including coherently controlled gates. Thus the final vector has the form

```math
U\otimes P(a) + D'\otimes b\,Q(a),
```

with polynomial vectors $P,Q$ after substituting $b^2=1-a^2$. The finite-dimensional workspace can include purifying registers. Return with certainty requires $\sum_j |P_j(1/n)|^2=1$. For real $a$ the sum of squared moduli is a real polynomial, obtained by squaring and summing real and imaginary parts. Agreement with 1 on infinitely many distinct points makes it identically 1. In particular each component polynomial is bounded on **the entire real line**, hence constant. This is an algebraic identity. Sizes outside the physical range need no interpretation. Normalization now forces the other sector to vanish for every physical size. Any readout, including a single threshold bit, has a constant law. $\square$

The companion [Lean proof](../../collection/Inside-Cycles/Rigidity.lean) uses the unnormalized direction $D=bD'$. The exchange then maps coefficients $(u,d)$ to $(au+(1-a^2)d,u-ad)$. The proof checks the exchange and projector identities, the symbolic calculation for the finite expression grammar, and constancy from infinitely many unit-norm values. The circuit interpretation and the explicit clock synthesis are given here.

Two consequences describe the boundary more precisely.

* A stand-alone transfer of $D'$ to $U$ on infinitely many sizes is impossible even with $S$. Its $U$ component is $bQ(a)$. A unit return probability would imply the polynomial identity $(1-a^2)\sum_j|Q_j(a)|^2=1$, impossible at $a=1$. A physical swap alone has success probability $1-1/n^2$.
* If a joint experiment is informative and restores exactly on $s$ sizes, it needs $2q_B+q_S\ge s+1$, counting $B$ reflections and swaps. Each $B$ query increases degree in $a,b$ by at most two and each swap by at most one. Thus the leakage vector $Q$ has degree at most $2q_B+q_S-1$. It vanishes at the $s$ promised values and cannot be identically zero by the theorem. Without swaps the leakage takes the sharper form $`ab\,L(a^2)`$ with $\deg L\le q_B-1$, giving $q_B\ge s$.

An unbounded retry time, a finite error in restoration, or an additional physical operation on the carrier outside this signal algebra changes the premises. In particular the [geometric waiting time](../Inside-Matter/Renewal.md#3-deadlines-change-the-answer) permits almost-sure return on every size. Undoing an unmeasured experiment also returns the source but undoes the record. The theorem explains why the finite, exact, informative version needs a restriction.

## 5. What a physical swap buys

Consider transfer from $D'$ alone. With no physical swap, the $U$ amplitude norm can increase by at most $2ab$ per crossed reflection. This follows from its off-diagonal block, while the diagonal block has norm at most one. A $q$-query circuit has success probability at most $\min(1,4q^2a^2b^2)$. For fixed $q$, this tends to zero as the size grows.

A physical swap changes the approximation problem. It must be available as a gate on the two carrier modes. Merely renaming the modes changes no physical state. With $\eta=e^{i\pi/3}$ and $F_P=I+(\eta-1)P$, use [Grover's fixed-point iteration](https://arxiv.org/abs/quant-ph/0503205)

$$
T_0=S,\qquad T_{j+1}=T_j F_{I-A} T_j^\dagger F_A T_j .
$$

If $T_j D'=uU+dD'$, its failure probability is $\epsilon=|d|^2$. The new failure amplitude is

```math
d\,[1+(\eta-1)(\eta(1-\epsilon)+\epsilon)]=d\,\eta\epsilon.
```

Thus $3^j$ swaps and $3^j-1$ selective phases reduce failure to $n^{-2\cdot3^j}$. Nine swaps and eight phases give at most $1/262144$ for every integer $n\ge2$. Each selective phase can use a coherent singlet test, a phase on its output and the inverse test. This is a bound on source failure. It gives no control of the relative phase of different history sectors. It also leaves the exact obstruction of section 4 intact.

## 6. Reproducibility and scope

Run **python -B recovery.py** with NumPy. The coefficient and distinct-root checks use exact rational intervals. A separate floating-point calculation constructs the clock gate and simulates its controlled reflection slots, on both input directions, including an explicit clock preparation and its inverse. The [recorded run](../../collection/Inside-Cycles/recovery.txt) gives a Frobenius residual below $2\times10^{-15}$ on all three promised sizes. Off the list it gives only about 98.0% probability of both $U$ and a clean clock at size five and below 1% at size 100, starting from $D'$. These are examples of this circuit's behaviour beyond its design domain. The exact statements above use algebra, independently of those numerical residuals.

The method builds on known ingredients. [Duan, Feng and Ying](https://arxiv.org/abs/quant-ph/0601150) prove perfect discrimination of finitely many unitaries in a different access model. [Gilyén et al.](https://arxiv.org/abs/1806.01838) develop polynomial transformations of projected unitary signals. [Beals et al.](https://arxiv.org/abs/quant-ph/9802049) provide the general query-polynomial method. The calculations here concern the special pair of singlet questions and the demand that the incoming quantum information be returned exactly. They give neither the physical origin of the available reflections nor a hardware error guarantee.
