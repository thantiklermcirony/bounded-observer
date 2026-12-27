# How many derivatives determine the entire state?

[Guide](README.md) · [Exact tests](cutoff.py) · [Saved output](cutoff.txt) · [A calibrated special case](Witness.md)

## Claim and scope

Fix dimension $d\ge2$. For a constant complex matrix $A$ let

$$
\rho_A(t)=\frac{e^{tA}e^{tA^\dagger}}{\mathrm{Tr}(e^{tA}e^{tA^\dagger})}.
$$

**Theorem on paper.** Two such normalized states agree for every real time if their full matrix derivatives at zero agree through order $d+1$. The cutoff is sharp. The complete state at one input can leave the generator unidentified. No finite precision stability bound is asserted.

The normalized equation appears in [Brody and Graefe, equations 1 and 4–5](https://arxiv.org/pdf/1208.5297#page=2). Iterated commutants appear in a different problem in [Deschamps and colleagues, Proposition 3](https://arxiv.org/pdf/1412.3239#page=5). [Burgarth and Yuasa](https://arxiv.org/abs/1401.5240) address broader identification questions with inputs and outputs. These are related starting points. No priority claim is made for the cutoff.

## Reduction to a sequence of commutators

Write $A=H+iB$ with Hermitian parts and subtract a scalar to make $\mathrm{Tr}H=0$. This leaves $\rho$ unchanged. Then

```math
\rho'=\{H,\rho\}+i[B,\rho]-2\mathrm{Tr}(H\rho)\rho .
```

At zero the first derivative fixes $H$ since it equals $2H/d$. A rival therefore takes the form $H+i(B+L)$ with $L$ Hermitian. Write $`U_j=\mathrm{ad}_B^j H`$ with $`\mathrm{ad}_B X=[B,X]`$. For $m\ge2$ agreement through order $m$ is equivalent to

$$
[L,U_j]=0\qquad (0\le j\le m-2).
$$

Indeed, given agreement through order $n\ge1$, the next derivative differs by $i[L,\rho^{(n)}(0)]$. The $`n`$th derivative has leading term $2i^{n-1}U_{n-1}/d$ plus products of lower iterates with scalar coefficients. This follows inductively from the equation. Only the commutator differentiates the iterates, by the product rule for commutators, and the other terms use previously available derivatives. This proves the equivalence in both directions by induction.

## Why the sequence stops

Use the eigenspaces of $L$, of dimensions $n_i$. A scalar $L$ is immediate. Otherwise the hypotheses through $d+1$ say $U_0,\ldots,U_{d-1}$ are block diagonal. Their diagonal blocks must be $`\mathrm{ad}_{B_{ii}}^j H_{ii}`$ by recursion. Put $F_i(t)=e^{itB_{ii}}H_{ii}e^{-itB_{ii}}$. For distinct blocks, the off-diagonal recurrence says that

$$
B_{ij}F_j(t)-F_i(t)B_{ij}
$$

has derivatives zero through order $d-2$ at zero. Diagonalize $B_{ii}$ and $B_{jj}$ in their own blocks. A fixed entry of the first product uses at most $n_j$ frequencies, all differences from a fixed column eigenvalue. The second uses at most $n_i$, measured from a fixed row eigenvalue. Both candidate lists include zero. Their union therefore has at most $n_i+n_j-1\le d-1$ frequencies. Inverting the Vandermonde on distinct frequencies gives an identically vanishing entry.

The block diagonal matrix with entries $F_i(t)$ now solves the full linear equation $F'=i[B,F]$ with initial condition $H$. Uniqueness makes the entire orbit block diagonal. All iterates commute with $L$, hence all derivatives of the two normalized states agree. The denominator stays positive on the real line. Real analyticity gives the claim.

## A sharp example

Take $B$ the unit adjacency matrix of a path, $H$ the first-site projection and $L$ the last-site projection. Center $H$ if desired. In $U_j=\sum_k(-1)^k {j\choose k} B^{j-k}HB^k$ no term reaches the last site before $j=d-1$. At that order the two endpoint entries have modulus one from the unique shortest path. Thus the first failure is at derivative $d+1$. Projecting on an appropriate equal superposition of the endpoints gives absolute change $2/d$ at that derivative. A common negative scalar shift makes the two preparations contractions for forward time.

The [exact integer checks](cutoff.txt) cover paths through dimension 16 and 160 more pairs, comparing a normalized recurrence, commutators and an independent dimension-squared recurrence. Raw data suffice for the last comparison after equalizing real generator traces because $`\det(e^{tA}e^{tA^\dagger})=e^{2t\mathrm{Re}\,\mathrm{Tr}A}`$ fixes the scalar.

For $d\ge3$, sufficiently many separately available rank-one versus complement clocks give tomography by polarization. This changes the apparatus between trials. The original fixed labels do not promise that access. In dimension two a one-versus-one clock is constant. Neither case contradicts the [marginal counterexamples](Twins.md).
