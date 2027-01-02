# Can the clocks be set before launch?

**Static alternative to [Switching](Switching.md)**  
[Reconstruction](retime.py) · [Exact output](retime.txt)

Yes for reversible walks. One port and a common tick suffice if an observer can program static delays at all but one of the interior sites. A generic background makes every mode visible. In contrast, **even all possible static delays cannot distinguish a general walk from its time reversal**. On a three-state cycle, two timed pulses give a difference of $3/4$ in survival probabilities by tick three.

## The static theorem

Take the same finite irreducible chain as in [Switching](Switching.md) and now assume detailed balance. There are $n$ interior sites, known and named. Set one site's clock aside, leaving it untouched throughout.

1. Pick $n-1$ independent positive advance probabilities at most one. An unadvanced site holds for the tick. Leave the port and the remaining site at full rate. Keep this background fixed for each whole trial.
2. With this baseline and then with just one additional halving of each adjustable rate in separate trials, obtain the $n$ distributions of first return through tick $2n$, including the no-return bin.
3. For each setting, form $S_j=\Pr(T>j+1)$ for $0\le j<2n$ and the matrix $`(S_{i+j})_{i,j=0}^{n-1}`$. When all $n$ determinants are nonzero the observations recover every transition probability in the original chain.

All determinants pass almost surely under independent continuous choices of the advance probabilities. Uniform independent choices from any $L_0$-point positive grid have failure probability at most $n^2(n-1)/(2L_0)$. A failed check can be retried with a new background. The result gives an exact-population criterion. It does not guarantee a stable finite-sample implementation.

The number of individually adjustable sites is minimal for a guarantee over all such networks if the other interior sites have a common response. Two untouched sites have identical signatures and the [two-site counterexample](Switching.md) already applies to them. It does not prove minimality of the number of static configurations. The path example there proves the tick horizon optimal.

## 1. What one response gives

Use symmetric weights $w_{ij}=m_i P_{ij}$ with masses in units of the port's stationary mass. In the rest of this note, $P$ denotes the baseline after setting the background. The port has unit mass, $M$ is the diagonal matrix of interior masses, $b$ is the column of port contacts and $A$ is the pinned conductance Laplacian,

$$
 b_i=w_{io}=P_{oi},\qquad A=M-W_{II},\qquad A\mathbf1=b,\qquad K=I-M^{-1}A.
$$

A slowdown by advance probability $\gamma_i$ divides the mass by $\gamma_i$ and leaves all off-diagonal weights unchanged. The extra weight is a self-loop. Therefore $A,b$ are invariant. The connected edge energy with the port pinned gives $A>0$.

Put $s>0$, $z=1+s$ and

$$
 h(s)=(A+sM)^{-1}b,\qquad F(s)=\mathbb E[z^{-(T-1)}]
   =w_{oo}+b^\top h(s).
$$

The components $h_i$ are the transforms $\mathbb E_i[z^{-\tau_o}]$ of the time to reach the port from site $i$, by the first-step equations. They are strictly positive and $h(0)=\mathbf1$. Differentiation using symmetry gives

$$
 -F'(s)=h(s)^\top M h(s),\qquad -F'(0)=\sum_i m_i.
$$

To compute $F$ from the finite survival list, observe that $S_j=b^\top K^j\mathbf1$. Let $Q=M^{-1/2}AM^{-1/2}$ and $v=M^{1/2}\mathbf1$. Then $S_j=v^\top Q(I-Q)^j v$ is a positive weighted sum of powers of eigenvalues of $K$. The weights are the corresponding eigenvalues of $Q$ times squared projection lengths of $v$. Thus the determinant test is equivalent to having $n$ distinct eigenvalues, all visible. In particular the list fixes the monic characteristic polynomial $q(z)=\sum_{k=0}^n q_k z^k$ of $K$ by solving

```math
 \sum_{k=0}^{n-1} q_k S_{j+k}=-S_{j+n},\qquad 0\le j<n.
```

The resolvent expansion or polynomial division now gives

```math
 F(s)=1-s\,b^\top(zI-K)^{-1}\mathbf1
 =1-\frac{s}{q(z)}\sum_{k=1}^n q_k\sum_{j=0}^{k-1} S_j z^{k-1-j}.
```

A zero eigenvalue of $K$ is allowed. The formula uses $q(1+s)>0$.

## 2. Recover the hidden responses and the chain

For a halving at $i$ write $F_i,q_i$ for the corresponding transform and characteristic polynomial, using $q_i(z)$ here as a polynomial rather than a coefficient. The new mass matrix is $M_i=M+m_i E_{ii}$. The observable $F'(0)-F_i'(0)$ gives $m_i$. Subtract all recovered masses from $-F'(0)$ to obtain the untouched site's mass.

Put $G=(A+sM)^{-1}$. Adding the one diagonal term to the linear system and solving for the changed $`i`$th coordinate gives

$$
 F-F_i=\frac{s m_i h_i^2}{1+s m_i G_{ii}},\qquad
 1+s m_i G_{ii}=\frac{\det(A+sM_i)}{\det(A+sM)}
               =\frac{2q_i(z)}{q(z)}.
$$

The first determinant equality follows by expanding the changed row. The factor two comes from the mass determinant. Take the positive square root to obtain $h_i(s)$ at each requested $s>0$. The last site's positive response follows from $-F'(s)$ after subtracting the recovered terms.

Let $J=M^{-1}A$. Then $J(\mathbf1-h(s))=s h(s)$. Use $n$ distinct positive values of $s$ to get a nonsingular system for $J$. Indeed $\mathbf1-h(s)=s(J+sI)^{-1}\mathbf1$. In the symmetric eigenbasis the columns, after multiplying by $M^{1/2}$, have entries $s v_j/(\lambda_j+s)$ where $v_j$ is the nonzero component of $v$ and the $\lambda_j$ are distinct positive eigenvalues of $Q$. The matrix of $1/(\lambda_j+s)$ is invertible. A vanishing row combination at those $n$ values gives a rational function with numerator degree at most $n-1$, hence zero identically, and all residues vanish.

Finally $b=MJ\mathbf1$. The original interior transition matrix is $I-\mathrm{diag}(\gamma)^{-1}J$. The port row and the probabilities of returning directly to the port follow by the row sums.

## 3. Why generic clocks suffice even for symmetric networks

Write $D=\mathrm{diag}(d_i)$ for the inverse mass matrix after choosing the clocks, so $d_i=\gamma_i/m_i^{\rm original}$. A full-rank survival matrix is equivalent to independence of the columns

$$
 \mathbf1,\quad DA\mathbf1,\quad\ldots,\quad(DA)^{n-1}\mathbf1.
$$

This follows by the same similarity to $Q$ and the Vandermonde determinant. Their determinant is a homogeneous polynomial of degree $n(n-1)/2$ in the $d_i$.

Here is a direct nonvanishing proof. Allow intermediate principal submatrices $A$ of the original pinned Laplacian and the corresponding restrictions of $b$. Require that each remaining graph component has a positive contact to the port. Put $g=A^{-1}b$ in place of the leading $\mathbf1$. Every component of $g$ is positive. One way to see this is to kill the original walk on reaching a deleted site or the port. The probability of reaching the port first from each remaining site solves $Ag=b$, and is positive by the contact hypothesis.

The one-site determinant equals $g_1>0$. For the induction, choose a leaf $j$ other than the port in a spanning tree of the remaining graph with port contacts included. Removing $j$ preserves the contact hypothesis. Set $d_j=0$ only to evaluate the polynomial. Row $j$ then has just its first entry $g_j$. On the other sites $U$ the remaining columns start with $D_U b_U$ and continue under $D_U A_{UU}$. Their determinant is that of $D_U A_{UU}$ times the smaller induction determinant with leading vector $A_{UU}^{-1} b_U$. For some positive choices of $d_U$ this is nonzero by induction. Thus the original polynomial is nonzero.

By homogeneity a fixed positive value of one specified $d_i$ leaves a nonzero polynomial in the others. Each further halving is an invertible rescaling of one variable and preserves nonvanishing. The union bound over the $n$ determinants and the elementary polynomial grid bound from [Switching](Switching.md) give the stated failure probability. The proof requires no prior knowledge of the graph to select the clock pattern.

## 4. The direction of time is missing from static experiments

For any irreducible chain with stationary law $\pi$, let $`P^*_{ij}=\pi_jP_{ji}/\pi_i`$. Reversing each path from the port back to the port with no intervening visit preserves its probability when changing $P$ to $`P^*`$, by telescoping. A fixed field of positive advance probabilities changes stationary weights proportionally to $\pi_i/\gamma_i$. Thus reversal commutes with every such static retiming. Both chains have the same return distributions in every static experiment, even when every site can be addressed. Zero advance probabilities follow by continuity at each finite horizon.

For a concrete separation take deterministic cycles $o\to1\to2\to o$ and $o\to2\to1\to o$. Slow site one by half on the first interior tick and site two by half on the second. The first walk has no-return probability $3/4$ at tick three, the second zero. This is a controlled example with an explicit time reference. It does not derive an arrow of time from passive equilibrium data.

Run **python -B retime.py** alongside [switching.py](switching.py). The standard-library checks recover four R574 networks, a retimed formerly rank-deficient model, endpoint paths and a uniform 17-state network. They compare the opposite cycles under 64 static settings before switching. Calculations are exact, synthetic and conditional on the stated intervention model. The spectral argument uses the same finite reversible moments as [R574, Returns](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/returns-2027-01-02/Draft-R574/Returns.md).
