# How many readings can rule out a local wave model?

**Daniel John Murray · The Bounded Observer · R201 · 26 December 2026**

[Guide](README.md) · [Main theorem](Return.md) · [Exact rational check](finite.py) · [Transcript](finite.txt)

An identity theorem concerns exact equality. Finite instruments need another argument. Here is a finite exclusion with explicit precision. Its assumptions include the dimension of the entire coherent wave, the candidate's axis and the calibrated momentum and frequency scales. The exclusion gets much weaker when any of these are unknown.

## 1 · Exact samples

On the specified axis let $H(p)=B+pA$ be Hermitian of size $d$. Allow arbitrary constant shifts in both origins, absorbed into $B$. Set $D(E,p)=\det(EI-H(p))$. For an interior law in [the main paper](Return.md) the two light-cone coordinates of the proposed branch are $E-p=M e^{(1+b)z}$ and $E+p=M e^{(b-1)z}$. Substitution into this polynomial of total degree at most $d$ gives a linear combination of at most

$$
 N=(d+1)(d+2)/2
$$

real exponentials with distinct exponents. A nonzero real combination of $k$ such functions has at most $k-1$ distinct real zeros. Divide by one exponential, differentiate and apply Rolle's theorem inductively. The polynomial is real on real inputs by Hermiticity. Thus $N$ exact hits at distinct real parameters imply the full axial identity and force $b=0$. Different eigenvectors can account for different hits.

The logarithmic endpoint uses $1,e^{2z},z$. The result is a sum of polynomials of degree at most $d-j$ multiplying $e^{2jz}$ for $0\le j\le d$. The same zero bound holds with the sum of the degree bounds plus one per block. Divide out one exponential and differentiate as many times as the degree of its polynomial plus one. Every other block keeps its degree, since its exponential rate is now nonzero. Induct on blocks, starting with the polynomial case. Hence the endpoint is excluded by the same $N$. This count is sufficient and sometimes wasteful.

## 2 · A quantitative test with no bound on the rest frequencies

Set $b=1/2$, measure energies and momenta in units of $M$, take $1\le d\le 4$ and assume $`\|A\|\le1`$. Write $u=e^{z/2}$ so $E=(u^3+1/u)/2$ and $p=(1/u-u^3)/2$. Sample the following fourteen positive values, specified exactly by their hundredths,

```math
 100u\in\{10,12,18,28,44,63,85,103,127,167,230,330,444,500\}.
```

**At one or more nodes, the distance of the proposed frequency to the entire spectrum exceeds $0.00000196$ in these units.** This is a conservative bound, with no optimization claim. The nodes were chosen by a numerical search and certified independently using rational arithmetic.

Normalize the determinant by the nonzero number $\det(-iI-B)$. This quotient $F(u)$ is a Laurent polynomial supported on powers $3j-k$ for $j,k\ge0$ with $j+k\le4$. There are fourteen distinct powers. At $u=i$, one has $E=-i$, $p=0$, hence $F(i)=1$. Solve the fourteen linear equations $\sum_l w_l u_l^h=i^h$ for these powers $h$. The script solves over pairs of rationals and checks every equation by substitution. In particular $1=\sum_l w_l F(u_l)$.

For real $E,p$, the matrix $L=(-iI-B)^{-1}(EI-B-pA)$ has determinant $F$. Its smallest singular value is at most the spectral distance $\epsilon$ by applying $L$ to a nearest eigenvector and using $`\|(-iI-B)^{-1}\|\le1`$. Its norm is bounded by

```math
 \max_{\lambda\in\mathrm{spec}\, B}
 \frac{|E-\lambda|}{\sqrt{1+\lambda^2}} + |p|
 \le \sqrt{1+E^2}+|p| = C.
```

Thus $|F(u_l)|\le\epsilon_l C_l^3$. Exact rational upper bounds on the square roots give $\sum_l |w_l| C_l^3<510000$. The triangle inequality forces $\max_l\epsilon_l>1/510000$. This proves the claim. If measured momenta miss the nodes, add absolute momentum error to absolute frequency error, by $`\|A\|\le1`$ and the Hermitian eigenvalue bound. Axis and scale errors also need to be included. Failure to meet the bound excludes the conjunction of these assumptions. These are proposed readings, with no laboratory dataset supplied.

## 3 · How to pass every sample

Remove the dimension budget. At each node take a tangent line with slope $v=(1-3u^4)/(1+3u^4)$. Every slope has magnitude below one. Put the fourteen tangent lines on the diagonal of a single Hermitian pencil. Strict convexity makes its largest eigenvalue match all fourteen targets exactly. The envelope has crossings between nodes. The replay checks this construction with fractions.

More generally on a compact interval with $`0<E''\le K`$, a mesh including both endpoints with spacing at most $h$ has maximum tangent-envelope error at most $Kh^2/8$ by Taylor's theorem at the nearest node. An exact exclusion with fixed dimension does not give a uniform finite-precision exclusion for unbounded dimension. The continuous version is the final counterexample in [the main paper](Return.md).
