# A finite certificate from the return function

**Daniel John Murray · Bounded Observer R437 · Written corollary for review**

[Guide](README.md) · [Comparison](Main.md) · [Checks](sectors.py) · [Output](sectors.txt) · [Alternative measurement](Residual.md)

Suppose exact returns $W(w)$ are available, including the idle mass $N=W(1)$. Can we determine the rank and a useful rate without choosing coordinates for the reconstructed space?

## Rank and permanent silence

In [Main](Main.md) each $D_b$ is a finite linear combination of represented words. Count each supplied command or its reversal as one letter. Expanding the recursion needs length at most $4b$ because each branch has two letters and each conjugation uses two branches. For $1\le j\le N$, expand the product and replace each trace by its $W$ value. This computes $`p_j=\mathrm{Tr}\, D_b^j`$ using lengths at most $4bN$. The number of terms can be large.

Use Newton's identities
$$
 e_0=1,\qquad k e_k=\sum_{j=1}^k(-1)^{j-1} e_{k-j}p_j .
$$
These follow by comparing coefficients in the logarithmic derivative of $\prod_i(1+z\lambda_i)$ for the eigenvalues of $D_b$. All eigenvalues lie in $[0,1]$. Hence the largest $r$ with $e_r>0$ is the rank. At $b=N$ uniform permanent silence has probability $(N-r)/N$. We may stop earlier when two consecutive ranks agree, since the kernel chain descends and equality persists. For $r>0$ at stability the least nonzero eigenvalue is at least $e_r$, the product of positive eigenvalues. This exact-data result uses words of length at most $4N^2$. It leaves open how to measure the returns and how to infer absolute dimension from normalized readings.

## A lower bound on a coefficient suffices

Suppose at any $b\ge1$ interval arithmetic gives $e_r\ge \ell>0$ for some $1\le r\le N$, with no test of whether higher coefficients vanish. In decreasing order $\lambda_r\ge\gamma=\ell/\binom Nr$, since every product of $r$ eigenvalues contains at least one at most $\lambda_r$ and the other factors are at most one. Write $Q$ for the leading rank-$`r`$ projector, $u=(N-r)/N$ and $X_n=T^n(I)$. Subunitality gives $0\le X_n\le I$. It follows that
$$
 s_n-s_{n+b}=\tau(D_b X_n)\ge\gamma\tau(QX_n)\ge\gamma(s_n-u).
$$
Iterating at block endpoints and using monotonicity gives
$$
 s_n\le u+(1-u)(1-\gamma)^{\lfloor n/b\rfloor}.
$$
This bounds the miss probability for uniform launch even when the measured rank has only a lower bound. A computed value near zero alone cannot establish that a sector is permanent. The [weak rotation](sectors.txt) is an explicit example.

For the [Bell experiment](Bell.md), the same coefficient argument uses hidden dimension $h$. If joint word returns are available, the local shift and phase average gives $I_A\otimes M(t)$, and dividing joint traces by $d$ gives hidden power sums. A finite list of durations and access to the local operations suffice for this expression. Continuous timing additionally requires integration or a separate approximation bound.
