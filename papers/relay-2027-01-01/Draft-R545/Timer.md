# How much memory can hide a future failure?

**Daniel John Murray · Bounded Observer · R545 · 1 January 2027**

[Counting argument](Forecast.md) · [Calculation](timer.py) · [Replay](timer.txt)

Take one fixed step $U$, one unitary probe $S$ and one starting density matrix $\rho$, all on a device of dimension $D\ge2$. Let

```math
 p_j=\tfrac14\|(SU^j-U^jS)\sqrt\rho\|_F^2 .
```

All memory used by the two operations must be included in the dimension. There is no stationarity assumption.

## The exact threshold

If $p_1=\cdots=p_{D-1}=0$ then $p_k=0$ for every later integer $k$. Indeed the characteristic polynomial expresses every power of $U$ as a combination of $I,U,\ldots,U^{D-1}$. The commutator with $I$ vanishes, and each remaining one kills the initial support.

Thus the least possible dimension to pass the first $M$ counts perfectly and then fail is **$M+2$**. The cyclic shift and phase flip in [the counterexample](Forecast.md) achieve certain failure at count $M+1$ in precisely this dimension. Zero observed failures in a finite sample do not imply zero failure probability.

## The sharp noisy version

For $k\ge D$ define

```math
 b_j(k)=\binom{k}{j}\binom{k-j-1}{D-j-1},\qquad 1\le j<D .
```

Then
$$
 p_k \le \left(\sum_{j=1}^{D-1} b_j(k)\sqrt{p_j}\right)^2
 \le \left(\sum_{j=1}^{D-1} b_j(k)^2\right)
      \left(\sum_{j=1}^{D-1}p_j\right).
$$
The factor in the last inequality is the least possible universal multiplier of the **sum**. For $k=D$ it is $\binom{2D}{D}-2$ by the binomial theorem, taking the middle coefficient of $(1+x)^{2D}$. To use the training **mean**, multiply that factor by $D-1$.

| Device dimension | Count predicted from all earlier positive counts | Sharp factor on the earlier mean |
|---|---|---|
| 2 | 2 | 4 |
| 3 | 3 | 36 |
| 4 | 4 | 204 |
| 6 | 6 | 4,610 |
| 10 | 10 | 1,662,786 |
| 27 | 27 | 50,620,425,066,850,860 |

An exact implication can be very poorly conditioned. These are worst-case ratios in the limit of small probabilities. They do not imply a large absolute failure is attainable at any prescribed earlier error. Always cap probability bounds at one.

## Why these coefficients appear

The connection between companion matrices and hook Schur polynomials is established. See [Li and MacHenry, section 3](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-43/issue-4/The-convolution-ring-of-arithmetic-functions-and-symmetric-polynomials/10.1216/RMJ-2013-43-4-1227.pdf#page=8). We give the cancellation directly and use a reflection to realize the worst ratio in the order experiment.

Let $z_1,\ldots,z_D$ be the eigenvalues of $U$ counted with multiplicity, all of modulus one. Write $e_l$ for their elementary symmetric polynomials and $h_i$ for the sum of all monomials with weakly increasing index list of length $i$, with $e_0=h_0=1$. The inverse of $\prod_i(1-z_i t)$ has coefficients $h_i$.

Reduce $x^k$ modulo the characteristic polynomial $\prod_i(x-z_i)$. For $`0\le j<D`$, the coefficient of $x^j$ in the remainder is
$$
 c_j=\sum_{l=0}^{D-1-j}(-1)^l e_l h_{k-j-l}.
$$
Indeed multiply the generating series $\sum_{k\ge0}x^kt^k$ by $\prod_i(1-z_i t)$. In the quotient, coefficients of $t^D$ and higher vanish by the characteristic equation. Reading the coefficient of $x^j$ in the remaining terms and dividing by the product gives the formula.

Put $r=D-1-j$ and $m=k-D+1$. Each summand uses a strict index list $A$ of length $l\le r$ and a weak index list $B$ of length $m+r-l$. The second list is nonempty. Pair equal monomials of opposite sign as follows.

* If $A$ has a first entry no larger than the first of $B$, move it to the front of $B$.
* Otherwise transfer the first of $B$ to the front of $A$ whenever $`l<r`$.

Each transfer reverses the other. The unpaired terms all have $l=r$, with the first of $B$ smaller than every entry of $A$. Thus all remaining terms have sign $(-1)^r$ and modulus one. Their number is the absolute value at $z_1=\cdots=z_D=1$. The remainder there is just the Taylor expansion at one through degree $D-1$. Its $x^j$ coefficient is
$$
 \sum_{l=j}^{D-1}(-1)^{l-j}\binom{k}{l}\binom{l}{j}
 =(-1)^{D-1-j}\binom{k}{j}\binom{k-j-1}{D-1-j}
$$
by Pascal's identity. Hence $|c_j|\le b_j(k)$ for $j\ge1$. Substitute $U$ into the remainder and apply the triangle inequality and Cauchy–Schwarz to the commutators. This proves both inequalities.

## Why no smaller universal multiplier works

Choose $D$ distinct phases $z_i$ close to one, and $U$ diagonal with these entries. Prescribe a sequence $a_0=0$ and $a_j=(-1)^{D-1-j}b_j(k)$ for $`1\le j<D`$. Solve the invertible Vandermonde system $\sum_i w_i z_i^j=a_j$ for $`0\le j<D`$. Put $L=\sum_i|w_i|$. Two unit vectors $\psi,v$ can realize $\overline{v_i}\psi_i=w_i/L$ by giving both entries magnitude $\sqrt{|w_i|/L}$ and choosing their relative phase. They are orthogonal because $a_0=0$.

Let $`S=I-2vv^*`$ and start at $\psi$. Then $S\psi=\psi$ and $`p_j=|v^*U^j\psi|^2`$. Consequently
$$
 \frac{p_k}{\sum_{j=1}^{D-1}p_j}
 =\frac{|\sum_{j=1}^{D-1} c_j a_j|^2}{\sum_{j=1}^{D-1}|a_j|^2}
 \ \longrightarrow\ \sum_{j=1}^{D-1}b_j(k)^2 .
$$
Here the coefficient limit follows from the polynomial formula, with the desired signs. The normalizer $L$ cancels. The phases remain distinct until the limit, so the argument never inverts a singular system.

## Why the initial record matters

Set $D=27$ and predict count 27 from counts 1 through 26. With a stationary initial state the sharp multiplier on the earlier mean is just $162/53$, by [the counting bound](Forecast.md). With an arbitrary fixed initial state it exceeds fifty quadrillion. Both conclusions assume identical physical rules throughout. It is the allowed preparation, including a possible hidden record of the starting position, that changes the worst case.

This is a mathematical contrast about a specified order test. No measured human predictability, physical validation of the full programme, or novelty claim follows. The calculation checks three coefficient formulas exactly over 1,890 cases, constructs finite-dimensional near-extremizers, and checks the bound on 56 mixed-input devices. Run **python -B timer.py** with Python 3.11 and NumPy. These arguments await independent review and full formalization.
