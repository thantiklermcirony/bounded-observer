# R373 · Using a binary preparation label to bound energy changes

[Lean proof](Thermal.lean) · [Axiom report](Thermal-log.txt)

A fair bit selects one of two source distributions $w_0,w_1$. At source state $j$, write $m_j=(w_{0j}+w_{1j})/2$ and $m_jr_j=w_{1j}/2$. When $m_j>0$, $r_j$ is the conditional probability of label one. If both weights vanish, any value of $r_j$ gives the same result.

Both preparations must undergo the **same** nonnegative transition kernel $P_{ij}$ with columns summing to one. Source and destination sets may differ. For a score $s_i$ predicting the bit at destination $i$, the squared loss is

$$
L(s)=\sum_{ij} P_{ij}\frac{w_{0j}s_i^2+w_{1j}(1-s_i)^2}{2}.
$$

## The measured excess

The best source score is $r_j$, with baseline $L_0=\sum_j m_jr_j(1-r_j)$. Completing the square gives

$$
L(s)-L_0=\sum_{ij}P_{ij}m_j(s_i-r_j)^2.
$$

This uses identical kernels across labels. No symmetry of the kernel or constraint on row sums is needed. Normalized source distributions give an expectation. The same algebra works for unnormalized nonnegative arrays as weighted sums.

## When excess bounds energy exchange

Let $H_j$ and $E_i$ be the source and destination energies. Use the same score law $F$ on both sides, with $r_j=F(H_j)$ on populated inputs and $s_i=F(E_i)$. Suppose $|F(E_i)-F(H_j)|\ge\alpha|E_i-H_j|$ for some $\alpha>0$. Then

$$
L(s)-L_0\le\epsilon\quad\Longrightarrow\quad
\sum_{ij}P_{ij}m_j(E_i-H_j)^2\le\epsilon/\alpha^2.
$$

Zero excess is equivalent to energy conservation on every pair with $P_{ij}m_j\ne0$. Motion between equal-energy states remains possible. For $F(x)=ax+b$, the excess equals $a^2$ times the weighted squared change exactly.

## Two Gibbs preparations

For $w_{bj}=\exp(a_b-\beta_b H_j)$ with $\beta_1>\beta_0$, set $a=a_0-a_1$ and $\beta=\beta_1-\beta_0$. Lean derives the source score $F(x)=1/(1+\exp(a+\beta x))$. If both energy lists lie in $[L,U]$, one explicit positive lower slope is

$$
\alpha=\beta\bigl(1-F(L)\bigr)F(U).
$$

A small temperature contrast or saturation of the score can make the bound weak. The proof assumes the stated calibration and an upper bound on expected excess. It does not estimate that bound from finite samples or verify that a physical channel is independent of the preparation label.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Thermal.lean` in the pinned environment.
