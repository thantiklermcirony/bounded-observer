# How many more comparisons?

[Map](../README.md) · [Example](../Witness/README.md) · [Lean reconstruction](Grid.lean) · [Log](Lean-log.txt) · [Exact matrices](check.py) · [Results](results.txt)

Assume $n\ge2$ equally spaced possible photon energies and all their pair combinations allowed. Suppose both the individual histogram and all pair-total counts have survived. Then exactly

$$
\boxed{(n-2)(n-3)/2}
$$

**independent real linear measurements** are necessary and sufficient to identify an otherwise arbitrary symmetric pair law in the interior. One minimal choice is the set of pair frequencies for which the two energies are at least three steps apart. This counts scalar expectations. It does not count the trials, detector settings or bits required for a given precision.

## Direct recovery

Use an unordered table with one cell for each $i\le j$ in $0,\ldots,n-1$. The histogram counts both photons, so a diagonal cell contributes twice to its own bin. The pair totals give sums on each line $i+j=s$.

After recording all long pairs, process rows in increasing order of the smaller index $i$.

1. The line with $s=2i$ fixes $(i,i)$ after subtracting earlier rows.
2. The line with $s=2i+1$ similarly fixes $(i,i+1)$ if it exists.
3. Count the remaining photons at level $i$. The only possible unknown pair left there is $(i,i+2)$.

At the upper boundary the absent cells give consistency checks. The Lean proof uses the symmetric ordered version, where each off-diagonal unordered count is split in half. It proves uniqueness of every cell by induction, allowing arbitrary grid size and zero extension. The [Python replay](results.txt) constructs the unordered inverse directly.

## Why the count is minimal

There are $n(n+1)/2$ unknown unordered cells. The $n$ histogram entries and $2n-1$ sums satisfy two independent linear identities. The total photon count is twice the count of pairs. The first moment of the photon indices equals the weighted sum of the pair-total indices. Thus the rank is at most $3n-3$. At least $(n-2)(n-3)/2$ dimensions are invisible. Normalizing the probability law fixes a number already measured by the total. Around a strictly positive law, sufficiently small perturbations of both signs are admissible along any null direction.

The row procedure uses exactly that many additional values, proving sharpness. Restricted support or a boundary law with zero cells can lower the cost. At four levels, one extra value suffices, the frequency of the two extremes together.

## Connection with discrete tomography

There is an independent polynomial explanation. For a symmetric ordered difference table form $D(z,w)=\sum D_{ij}z^i w^j$. Equal histograms imply $D(z,1)=D(1,w)=0$. Equal sums imply $D(z,z)=0$. The three different linear factors divide $D$. Exchanging $z,w$ leaves $D$ fixed, so after extracting $z-w$ the quotient is antisymmetric and vanishes on the diagonal again. Therefore

$$
D=(z-1)(w-1)(z-w)^2 R(z,w)
$$

with symmetric $R$ of degree at most $n-4$ in either variable. Conversely every such difference is invisible. Its coefficient count agrees with the direct proof. At $n=4$, constant $R$ generates exactly the [six-photon difference](../Witness/README.md) up to scale. The use of line sums and polynomial factors has an established precedent in [Hajdu and Tijdeman's discrete tomography](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf). The exchange symmetry supplies the second diagonal factor here.

## The exceptional role of equal spacing

For arbitrary known energies, index sums need not equal physical energy sums. If every unordered pair has a unique physical sum, a perfect total histogram already identifies every pair. For intermediate cases form one column per allowed unordered pair and one row for each individual bin and each distinct physical sum. Fill the histogram rows with multiplicities and the sum rows with indicators. Subtract the exact rank from the number of allowed cells. This gives the linear deficit around a positive table on that support. Distinct energy bins with unknown sub-bin energies do not constitute such a grid.

[History](../History/README.md) proves when ideal homogeneous expansion recovers these totals, and why arbitrarily small departures from equal spacing make the exact inverse a poor guide to practical resolution.
