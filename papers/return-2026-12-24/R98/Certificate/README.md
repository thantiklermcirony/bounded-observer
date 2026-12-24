# A box of measured counts no two-state quantum record can fit

[Map](../README.md) · [Combined return-law theorem](../Bridge/README.md) · [Data and license](../Hardware/README.md) · [All-delay result](../Residual/README.md) · [Source](Certificate.lean) · [Lean output](Lean-log.txt) · [Check](check.py) · [Replay](results.txt)

**At 500 ns** in [Rudinger et al.'s data](https://doi.org/10.5281/zenodo.5146074), the following 16 contrasts lie in a region incompatible with one fixed normalized qubit record and fixed suffix effects. Lean checks exclusion for **every** matrix inside a stated box. Constructing the box from counts and bounding sampling error are separate calculations.

Use the twelve rows of [Residual](../Residual/README.md). Denote the idle rows by $v_0,\ldots,v_5$ in the order empty, X, Y, XX, XXX, YYY. Use $z$ for the measurement row with empty prefix. First form
$$
r_i=v_i-v_{i+3}\ (i=0,1,2),\qquad r_3=z-\frac16\sum_{i=0}^5v_i .
$$
On each row take the four columns $(p_0-p_3,p_1-p_4,p_2-p_5,p_0+p_3)$. Finally subtract $.10r_0+.04r_1+.04r_2$ from the fourth row. This last step improves the diagonal dominance. The confidence bound precedes the subtraction. In units of $1/307200$ the [unmodified counts](../Hardware/PD192v1_QILGST_Q3_ZeroDrive_200515-final.txt) give

```math
\begin{pmatrix}
573000&-2400&-2400&-1800\\
7500&-574200&8400&-3900\\
12000&-300&-571500&-9600\\
-130&2070&-1186&224970
\end{pmatrix}.
```

Before subtraction the first twelve contrasts each have squared coefficient sum four and the final four each have $7/3$. For independent bounded shots within each delay use two-sided [Hoeffding bounds](https://doi.org/10.1080/01621459.1963.10500830) with $N=1024$. Radii .17 and .14 respectively give a sum over 39 delays of
$$
39[24e^{-2N(.17)^2/4}+8e^{-2N(.14)^2/(7/3)}]<0.0005.
$$
On the simultaneous event the last row after subtraction has error at most $.14+.18(.17)$. All sixteen errors are below $54000/307200$. The subtraction coefficients were selected to simplify this proof after examining the table. The bound uses simultaneous errors for the original contrasts and the triangle inequality, so this step spends no additional confidence. These are retrospective checks of one specific set of contrasts.

In any normalized qubit model of this cut, each history has a two-by-two density matrix. All four row combinations have trace zero, including after scaling. Each transformed column is a linear combination of the same suffix effects for all histories. Thus the contrast matrix has entries $\mathrm{tr}(A_i B_j)$ for traceless $A_i$. It factors through three coordinates since the second diagonal entry of $A_i$ is determined by the first. This forces determinant zero by the [original finite-window lemma](../../R96/Origin/InsideKernel/Cut.lean).

The smallest empirical diagonal margin is $224970-130-2070-1186=221584>4(54000)$. Every complex matrix in the box remains strictly row diagonally dominant, hence invertible. The theorem **reject** proves the incompatibility in Lean. It does not formalize the experimental provenance, tail bound, or a mechanism for the excess memory. The [script](check.py) verifies the experimental input's hash, computes the literal in the Lean proof independently and bounds the tail sum by rational arithmetic.
