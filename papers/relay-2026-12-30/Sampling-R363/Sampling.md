# Can ordinary counts reveal a boundary?

**Daniel John Murray · Companion to R363 · Prospective sampling theorem · 29 December 2026**

[Boundary theorem](../Draft-R363/Boundaries.md) · [Numerical certificates](sample.py) · [Output](sample.txt)

Knowing how many dimensions two projections share is a strong starting assumption. Here is a route to the existence test using noisy counts. It specifies the price of the route, the promise it needs, and a failure mode for which no increase in the number of observations helps. It does not choose a unique boundary.

## 1. What the observers must actually receive

Assume the commuting finite control algebras in R363, their known central block labels and a trusted joint measurement of those central labels. Assume fresh independent preparations of the normalized identity on the entire space of dimension $d$, or a calibrated procedure giving exactly those joint probabilities. A recorded outcome is a pair of labels $(i,j)$. Keep all launches. If the block sizes are $a_i,b_j$, the joint probabilities are

$$
p_{ij}=\frac{a_i b_j m_{ij}}{d}.
$$

This follows by summing the equal ranks of the $a_i b_j$ orthogonal minimal-projection products in that joint block. The row and column factors in this rescaling are positive. Consequently **a compatible boundary exists exactly when these two label variables are statistically independent under this reference preparation**. All marginal block probabilities are positive by faithfulness. The equivalence follows from the rank test and requires neither the individual block sizes nor the value of $d$ if exact probabilities are supplied.

It matters whose probabilities they are. On the incompatible table with rows $(1,3),(3,1)$, put total weight $1/4$ on each joint block and divide it equally over that block's dimensions. This is a faithful state and its label distribution is identical to that of the compatible all-twos example with the normalized identity. Arbitrarily many labels from an uncalibrated state leave the two explanations tied.

Even exact normalized traces of every word fail to determine the full dimension. Replace every operator by itself tensored with an unused $k$-dimensional identity. This multiplies the table by $k$ while leaving all normalized traces unchanged. It preserves existence but changes the available allocations. The same warning applies to inferring the number of compatible boundaries from a frequency table.

## 2. A finite test with known dimension

Write $c_{ij}=d p_{ij}$. These are nonnegative integers summing to $d$. A single empirical frequency table from $n$ independent samples satisfies

$$
\mathbb E\sum_{ij}(\hat p_{ij}-p_{ij})^2
=\frac{1-\sum_{ij}p_{ij}^2}{n}\le\frac1n .
$$

If rounding the entries of $d\hat p$ to their nearest integers fails anywhere, the sum of squared errors is at least $1/(4d^2)$. Use any fixed tie convention. Markov's inequality bounds the probability of any error by $4d^2/n$ without a separate penalty for every outcome.

Use $16d^2$ launches per batch. Round each batch and test whether its table has strictly positive entries and all two-by-two minors vanish. Any malformed table can count as failure of compatibility for that batch. The correct answer wins each batch with probability at least $3/4$. Take a fixed odd number $h$ of independent batches and decide by majority. If $E$ counts the incorrect batches then

```math
\Pr(2E\ge h)\le \mathbb E[3^E]\,3^{-h/2}\le (\sqrt3/2)^h.
```

The second inequality uses the per-batch bound and independence. The exact binomial upper tail improves the guarantee. With $d=8$ and nine batches, 9,216 launches suffice for an error bound below 5% on either hypothesis. This is a sufficient design, not a claim that these constants are optimal.

If the true sampling probabilities differ from the promised ones by Euclidean norm at most $\eta<1/(2d)$, the same rounding proof uses a margin $1/(2d)-\eta$. For each independent identically distributed batch, $n\ge4/(1/(2d)-\eta)^2$ suffices for the same majority bound. The norm here measures deviations of probability lists. No spatial geometry is being assumed.

## 3. How much can be saved in the worst case?

Consider two outcomes on each side and dimension $d=4t$ with $t\ge2$. Take all joint ranks equal to $t$ in the compatible case. In the rival, increase the two diagonal entries by one and decrease the other two by one. Each private label is still a fair bit. The determinant is now $4t$, so the rival fails the rank test. Both arise from commuting projections on an actual space of dimension $d$.

Let $\rho$ denote the sum of square roots of products of the two one-trial probability lists. Explicit summation gives

$$
\rho^2=\frac{1+\sqrt{1-16/d^2}}{2}.
$$

On $n$ independent observations the overlap is $\rho^n$. Writing the probability difference as the product of the sum and difference of the two square roots and applying Cauchy–Schwarz bounds the total variation distance above by $\sqrt{1-\rho^{2n}}$. For any decision rule to have both errors at most $\delta<1/2$, the probabilities of its acceptance event have to differ by at least $1-2\delta$. Hence

$$
n\ge \frac{\log(1/[4\delta(1-\delta)])}{-\log(\rho^2)} .
$$

Since $-\log(\rho^2)$ is asymptotic to $4/d^2$, the quadratic cost in dimension cannot be avoided in this observation model. The same upper and lower orders in $d^2\log(1/\delta)$ hold for $0<\delta\le 1/10$ along these dimensions. No finite fixed number of label samples works uniformly over unbounded dimension. A stronger instrument might circumvent these costs.

## 4. What the observer still needs

The unresolved physical premise is the source of a sufficiently uniform reference ensemble and a reliable common label measurement. Repeated sampling costs memory and fresh resources. An arbitrary faithful state is insufficient. A normalized identity on an assumed larger space does not tell the observer whether another idle copy exists. The next useful target is a way to calibrate the reference by operations whose availability is itself witnessed internally.
