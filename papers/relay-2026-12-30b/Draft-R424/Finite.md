# One eigenvalue calculation for a noisy marked line

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Written method and numerical checks**

[Machine](Supply.md) · [Limit prediction](Transition.md) · [Replay](transition.py) · [Results](transition.txt)

The number of configurations grows exponentially. The full law needed to predict a visit can nevertheless be computed from one matrix whose size is the number of positions.

## 1. Keep the two counts together

Let the initial occupations be independent with diagonal one-particle probability matrix $\Gamma$. Include the forced tag by setting its entry at $x$ to one. Write $P$ for the projection onto $[x,M]$, $F$ for the projection onto $[D,M]$, $W$ for the one-particle propagator, and $`k=\mathrm{rank}\,P`$. Let $Z$ denote the final count in $F$ minus the initial count in $P$. Because the tagged rank is exactly the initial count in $P$, crossing at inspection is $Z\ge0$.

Then $Z+k$ has the law of a sum of independent binary variables with probabilities equal to the eigenvalues of

```math
 C=(I-\Gamma)P+\sqrt\Gamma\,W^\dagger F W\sqrt\Gamma .
```

In particular, even a spatially nonuniform launch with a different independent probability at every site admits the same calculation. One must recompute the matrix when the launch changes.

**Proof.** For positive $z$, average the squared-minor formula for a fixed set of occupied positions with its initial factor $`z^{-\#(P\text{ occupied})}`$. Expanding the determinant by choosing the occupied rows gives
$$
 \mathbb E z^Z=\det[I-\Gamma+\Gamma z^{-P}W^\dagger z^F W].
$$
Multiply on the left inside the determinant by $z^P$, which commutes with $\Gamma$. This contributes $z^k$ and yields
$$
 \mathbb E z^{Z+k}=\det[I+(z-1)((I-\Gamma)P+\Gamma W^\dagger F W)]
   =\det(I+(z-1)C).
$$
For strictly positive diagonal entries the last equality follows by conjugating with $\sqrt\Gamma$. Extend to zeros by continuity. Both summands in $C$ are positive and bounded above by $I-\Gamma$ and $\Gamma$ respectively. Thus $0\le C\le I$, proving the claim by diagonalization. This is a specialization of generalized binomial counting to the two distinct subspaces needed by a moving mark. See [Abanov and Ivanov](https://arxiv.org/abs/0902.4151). No independence of the actual initial and final particle counts was assumed.

## 2. A finite cutoff with a stated error

To compare with a very long chain remove the two links from $[-m,m]$ to its exterior, keeping the same diagonal potentials, with $-m\le x\le0$ and $1\le D\le m$. Outside sites now contribute identically zero to the excess. For elapsed time $t\le U$ the total variation distance between the exact excess laws is at most
$$
 4h^2 U^2\exp[-(m-D)+2hU\sinh(1)].
$$

To see this, both evolutions have the same generator of flux $i[H,F]$ supported on sites $D-1,D$. Its two nonzero eigenvalues are $\pm h$. Start either of its normalized eigenvectors on the severed chain. Multiply amplitudes by $`e^{\mathrm{dist}(j,\{D-1,D\})}`$ at site $j$. The Hermitian part of the weighted evolution generator for either time direction has absolute row sums at most $2h\sinh(1)$, since only adjacent weights differ and the diagonal potential contributes zero. The weighted norm is therefore at most $e^{2ht\sinh(1)}$. The ordinary norm at the two inside endpoints together is at most $E=\exp[-(m-D)+2hU\sinh(1)]$.

Variation of constants now bounds the difference of the two propagated eigenvectors by $htE$ since the removed links act only on these endpoint amplitudes of the severed solution. Corresponding unit rank-one projectors differ by at most twice this in trace norm, by expanding their difference into two outer products. Summing the two flux contributions and integrating in time bounds the difference of the evolved $F$ projections in trace norm by $2h^2 U^2 E$, even stronger than claimed. Sandwiching by $\sqrt\Gamma$ does not increase that bound.

For Hermitian matrices the sum of absolute differences of ordered eigenvalues is at most the trace norm of the difference. Indeed insert a common upper bound by adding the positive part of the difference to the second matrix, taking the difference as first minus second. Each ordered eigenvalue increases by the min-max principle, and the two trace increases sum to the trace norm. Couple corresponding Bernoulli variables with the same uniform random number. The chance of any mismatch is at most the sum of the eigenvalue differences. Subtract the same initial rank before comparing. This proves the stated conservative cutoff estimate.

## 3. A second check on the limit

Let $C_0$ describe net transfer from the positive-half count at launch to the same count at reading with no mark forced. With $b=D-x$ the two changes of cut have combined rank at most $b$. Forcing occupancy changes only one row and column in $C$. Hence $\mathrm{rank}(C-C_0)\le b+2$. Both matrices are positive contractions. The change in transfer variance has absolute value
$$
 |\mathrm{tr}((C-C_0)(I-C-C_0))|\le b+2 .
$$
Both factors have norm at most one. The change of mean excess is minus the expected two intervening counts up to a unit correction by insertion. Thus the same leading variance as in [Transition](Transition.md) follows when $b=o(U)$. The deterministic test uses floating point, so only the truncation allowance is bounded analytically in those numerical rows.
