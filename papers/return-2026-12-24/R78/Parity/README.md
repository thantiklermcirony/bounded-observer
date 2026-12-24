# How two unknown meters can calibrate one another

**R78 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Word symmetries](../Record/README.md) · [Energy ladder](../Terminal/README.md) · [Lean](Parity.lean) · [Compiler](Lean-log.txt) · [Check](check.py) · [Results](results.txt)

Give two laboratories a pair of signals. Both laboratories have uncalibrated meters. The source can supply two different preparations, but nobody knows either phase. Can an observer use the records from this experiment alone to check the equal-response prediction of [the four-word argument](../Record/README.md)?

**Two tables of signed coincidences suffice** under the source, independence and detector assumptions below. Each laboratory can determine the magnitude of its own phase-to-signal ratio. There is no prescribed length or angle on the raw tables. The determinants of the observed data supply a quadratic form. The result survives an arbitrary fixed invertible mixing of the two columns at the *other* laboratory. We give an example where a simple recording error at home spoils the answer, then a way of recording the comparison before that error.

## 1. The four readings per preparation

At each station record signs $s$ (pointer) and $t$ (final binary label). Use $X$ for the input label, with ordered basis $+,-$, and $Z$ for its real exchange. In this basis $Y=-iZX$ has upper-right entry $i$. Permit an arbitrary local measurement with effects $E_{st}$. Define $F_t=E_{+t}-E_{-t}$ and $`z_t=(F_t)_{+,-}`$. Use $w_u$ for the other meter. For the contrast law
$$
E_{st}=(I+t v X+s a Z+st bY)/4
$$
we get $z_t=(a+i t b)/2$ and want $|g|=|b/a|$. More generally allow positive attenuation of each row independently and a common unknown phase. A real change of sign applied to just one row would change the convention. The experiment estimates effective coefficients. Which physical current produced them is a further question.

The two preparations each lie in the span of $|+-\rangle,|-+\rangle$. Their populations are arbitrary. Let $`c_k=\rho^{(k)}_{-+,+-}`$ for $k=0,1$. Independently dephase one label for a matched control by copying it to an unread bit. At fixed final labels $t,u$, average the product of the two pointer signs times the indicator of these labels over **all launches**. Subtract the same average on the dephased launches. These are joint means, without division by the frequency of either label. Assume the meters act independently, stay fixed and receive no tag identifying the source choice except the input state. Then

```math
(M_k)_{tu}=\mathrm{tr}[(\rho^{(k)}-\rho^{(k)}_{\mathrm{diag}})(F_t\otimes F'_u)]
          =2\mathrm{Re}(c_k z_t\overline{w_u}).
```

A common acceptance factor for a preparation multiplies $c_k$ if it applies equally to the matched control. Unknown diagonal effects cancel. An unmatched change of population on dephasing need not cancel.

## 2. Eliminate the source and the other meter

Make $A$ from the two rows $`(\mathrm{Re}\,z_t,\mathrm{Im}\,z_t)`$, and $B$ from the rows for $w$. Then

```math
M_k=2 A R(c_k) B^T,\qquad
R(u+iv)=\begin{pmatrix}u&v\\-v&u\end{pmatrix}.
```

For real weights $h=(h_+,h_-)^T$ compute twice the oriented triangle area from the two observed row vectors,

```math
Q_A(h)=\det\begin{pmatrix} h^T M_0\\h^T M_1\end{pmatrix}
      =4\det B\,\mathrm{Im}(\bar c_0 c_1)\,\|h^T A\|^2 .
```

The second equality is a two-by-two determinant expansion. This is the key step. A fixed right multiplication by any nonsingular matrix changes every area by its determinant. The unknown preparations also enter through just one multiplier. Transpose both tables to exchange the roles of the meters.

Set $U=Q_A(1,0)$, $V=Q_A(0,1)$ and $W=(Q_A(1,1)-U-V)/2$. Check $UV>W^2$. This test of definiteness is equivalent in the model to both row pairs spanning their planes and the two complex source coherences being linearly independent over the reals. The signed cosine and gain magnitude are
$$
C_A=\frac{\mathrm{sign}(U)W}{\sqrt{UV}},\qquad
\boxed{|g_A|^2=\frac{1-C_A}{1+C_A}}.
$$
Indeed $C_A$ is the row cosine, $(a^2-b^2)/(a^2+b^2)$. It cancels both positive attenuations. **Equal magnitude is exactly the test $W=0$** on the nondegenerate data. For equal row efficiencies the simpler area ratio $Q_A(1,-1)/Q_A(1,1)$ also gives $g_A^2$. Since $\det M_k=4|c_k|^2\det A\det B$, its sign gives the relative gain sign in the calibrated conventions. Complex conjugating both apparatuses and the source preserves all tables. Absolute handedness needs a convention or another operation.

For one signed table there is a continuous ambiguity. Take real source coherence and scale $(a,b)$ in one meter by $(h,1/h)$ and in the other by $(1/h,h)$. The products entering that table stay fixed. This is a statement about the two-by-two signed table alone. Raw counts may contain other information. The [check](check.py) implements three physically allowed choices.

**What two tables alone cannot certify.** If $Q_A$ is definite then $M_0$ is nonsingular, and $M_1M_0^{-1}$ has no real left eigenvector. Otherwise some nonzero row combination gives zero area. Any real two-by-two matrix with complex nonreal eigenvalues is similar over the reals to $R(u+iv)$ by taking real and imaginary parts of an eigenvector. Choose the similarity matrix as $A$ and absorb the rest of $M_0$ in $B^T$. This gives the displayed algebraic form up to scale. It does not guarantee normalized physical effects or admissible source coherences. To test the model with additional data, keep the instruments fixed and prepare a third state. Its table must lie in the span of the first two since $R$ is real linear. A failure refutes the common model. Membership alone does not prove the implementation.

## 3. Numbers an observer can check

Use $(a,b)=(1/2,1/2)$ and $(3/5,2/5)$ with positive $v=\sqrt{1-a^2-b^2}$ in each station. The source coherences for constructing data are $0.4,0.3i$. The inference uses only the tables,

```math
M_0=\begin{pmatrix}0.10&0.02\\0.02&0.10\end{pmatrix},
\qquad
M_1=\begin{pmatrix}-.015&-.075\\.075&.015\end{pmatrix}.
```

The first area ratio is $(-9/625)/(-9/625)=1$, the second is $(6/625)/(27/1250)=4/9$. Thus the meters have gains of magnitude **1 at the first station and 2/3 at the second**. The determinant is positive, so their signs agree. The equal-magnitude rule passes for the first meter and fails for the second.

With equal row efficiencies and absolute error at most $10^{-4}$ on each **table entry**, exact rational arithmetic puts the first magnitude in $(0.994,1.006)$ and the second in $(0.660,0.674)$. For error $\epsilon$ per entry, each entry of the summed or differenced rows has error at most $2\epsilon$. A determinant changes by at most $2\epsilon$ times the sum of absolute entries of its nominal matrix plus $8\epsilon^2$. Divide the resulting intervals away from zero. The tolerance is an input condition. It would require a separate statistical and systematic error analysis for real counts.

A third preparation with $c=0.26+0.08i$ must give $0.65M_0+(4/15)M_1$ at equal acceptance. When the first gain changes to two on that launch family at fixed $v$, the simulated table has Frobenius distance $0.02863$ from the original span. This test does not require knowing the coefficients in advance.

## 4. Put the switch before the error

Suppose the tag $t$ is reported backwards a quarter of the time independently of the pointer and input. Mixing the two rows with the corresponding stochastic matrix gives exactly **half** the phase contrast while preserving the ordinary contrast. Both tables remain definite. Even all four local effects have a description with $b$ and $v$ halved. If the original $v$ is unknown this can look like a change of instrument.

There is a way to avoid trusting a separate tag output. Before the misreporting stage, transmit just $s$ or $st$, selected independently on each side. The four unconditional correlations after control subtraction are $C M_k C^T$ with $`C=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)`$. Multiply on both sides by $C/2$ to recover the table. This requires a reliable conditional sign flip and equal sampling conditions across the four settings. The flip uses a local label and a memory bit. It requires no phase-setting dial.

If an unknown multiplier acts on $b$ **before** both choices, all these statistics still depend only on the product. A different sensitivity and inverse multiplier can pass the entire comparison. An adversarial source that knows the setting can also violate the model. The remedy only addresses a specific place where an error can enter.

## 5. Finite apparatus and unfinished launches

Here is a physical model in the permitted gate class. Encode each signal in the two paths of one excitation with equal bare energy. Pointers and one dephasing bit are degenerate. The $X$ labels are paths in this implementation, rather than the distinct energies of [Terminal](../Terminal/README.md). There is no borrowed phase reference between different total energies. Specified couplers within a degenerate space are still resources.

With the pointer initially zero, set $p=\sqrt{(1+v)/2}$, $q=\sqrt{(1-v)/2}$ and $\theta=\arg(a+i b)$. The two input columns of the signal-pointer operation before the final pointer Hadamard are
$$
|+,0\rangle\longmapsto p|+,0\rangle+q|-,0\rangle,\qquad
|-,0\rangle\longmapsto q e^{i\theta}|+,1\rangle+p e^{-i\theta}|-,1\rangle.
$$
They are orthonormal. Complete each inside its pointer subspace and read the pointer in the exchange basis. Direct multiplication gives the four effects in section 1 at $a^2+b^2+v^2=1$. The two stations act independently. This is a realization of a terminal measurement, without a claim about the state retained for tomorrow.

The [fixed generator construction of R74](../../../measure-2026-12-24/R74/Walk/README.md) suggests counting the timing mechanism as well. Use a five-position controller. Its four advances implement preparation from blank path labels, optional dephasing copy, the two local meters, and optional local sign flips. For the four unitaries $U_j$ define

```math
H=\sum_{j=0}^3\sqrt{(j+1)(4-j)}\, |j+1\rangle\langle j|\otimes U_j+\mathrm{h.c.}
```

A diagonal change of basis by prefix products reduces this to a weighted path carrying the identity. The path is the sum of four Pauli flips restricted to symmetric Hamming weights. Thus its end amplitude from the first position is $(-i\sin t)^4$, and the end state has exactly the required circuit applied. Adding $4I$ suffices for positivity. The generator commutes with the chosen bare energy. This design uses a line clock. It has no claim to the local gravitational source conditions of the earlier wave model.

There are $5\cdot2^5=160$ dimensions per program. A static, four-bit program register selects the two sources, one dephasing choice and two masking bits by block control, giving 2,560 dimensions in all. The [simulation](check.py) exponentiates all 16 blocks separately. Count zero for every launch outside the last position. At read times 0.91 and 1.13 the probabilities of completion are about **15.10%** and **44.76%**. Each table gets one factor. Both recovered magnitudes are unchanged. This requires matched acceptance across masks and controls within a source. It would fail for arbitrary apparatus-dependent losses. A fresh blank, the program and readout remain inputs. Repeated trials require a preparation resource or reset.

## 6. Proof scope and prior work

[Lean](Parity.lean) covers the area factorization, single-table determinant, discriminant identity, cancellation for unequal efficiencies, exact equality test and multiplier ambiguity. The operator implementation, span test and finite error calculation also use written arguments and [computations](results.txt). All data are constructed.

The determinant discriminant belongs to the real $2\times2\times2$ tensor problem studied by [de Silva and Lim, sections 5–7](https://arxiv.org/abs/math/0607647). Estimation without a known angle also has precedents in [Brańczyk and colleagues](https://arxiv.org/abs/1112.4492). The proposed use here is the two-station signed measurement, the blindness to a downstream change of basis on the remote table, and a selectable local sign comparison. No general claim of priority or independence from all detector assumptions is intended.
