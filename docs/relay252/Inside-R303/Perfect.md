[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Perfect.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# How much must a perfect reader keep?

Daniel John Murray · Bounded Observer · R303 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R303/perfect.py) · [Results](../../../papers/relay-2026-12-28/Inside-R303/perfect.txt)

For almost every orthonormal basis of the full eight-qubit space with exactly four occupied places, a reader needs **35 coherent states** between arrivals to identify the label perfectly. Six qubits suffice. The reader knows the basis and can retain unlimited classical information. The separate example of 70 labels radiated over 48 beats has a different obstruction. The residual body still matters.

## 1. One pass, exact decisions

One qubit arrives at a time. Allow any instrument on that qubit and the current memory, arbitrary classical outcomes, feedback, and a final joint measurement with the last qubit. Only the persistent coherent dimension $M$ is charged. No other quantum system survives between calls on the reader's side. There is no charge restriction on the reader's gates. In particular coherent superpositions of memory labels from different charges are allowed.

Take an orthonormal basis drawn with complex Haar measure in a fixed $K$-dimensional code space. All labels must be correct. Two sharp answers hold almost surely.

* On the entire $n$-qubit space, $M=2^{n-1}$.
* On the entire weight-$`w`$ space of $n$ qubits,

```math
\boxed{M=\max\left\{\binom{n-1}{w},\binom{n-1}{w-1}\right\}.}
```

Here an out-of-range binomial coefficient is zero. All bases admit these upper bounds. Some particular bases cost less, including the computational basis, for which $M=1$.

### The last cut gives the lower bounds

On any prefix, refine the classical branches to individual Kraus maps $A$ from the prefix to the memory. This can only help the reader. Given the rest of the stream and the branch, perfect decisions require that the unnormalized vectors $(A\otimes I)|\psi_i\rangle$ be mutually orthogonal. A zero vector causes no difficulty. The same condition holds almost everywhere for continuous records, using densities with respect to the sum of the finite-dimensional instrument's trace measures. Thus $A^\dagger A\otimes I$ compressed to the code is diagonal in its prescribed basis. This also holds for a strategy chosen **after** seeing that basis.

At the last cut the compression commutes with the projection onto last bit zero in both spaces above. For either nontrivial split this projection has every off-diagonal entry nonzero almost surely in the chosen basis. Indeed any single entry is a non-identically-zero real-analytic function in squared modulus, as a rotation between the two sectors shows. There are finitely many pairs. A diagonal matrix commuting with this projection must be scalar.

On a nonzero branch the scalar is positive. Thus $A$ acts as a scaled isometry separately on the prefixes of each possible final-bit sector. For the full tensor product either sector alone requires $2^{n-1}$ states, attainable by storing the prefix. In the fixed-weight case the two sizes are exactly those displayed above. A one-label code is immediate.

### Attainment in the weight space

Write $a=\binom{n-1}w$, $b=\binom{n-1}{w-1}$. By interchanging occupied and empty take $w\le n/2$, so $a\ge b$. Assume $n\ge3$.

Store each feasible prefix coherently through arrival $n-3$. Earlier prefix counts cannot exceed later ones, since every feasible prefix has an extension. At that cut their number is

$$
\sum_{j=0}^3\binom{n-3}{w-j}
=a+\binom{n-3}{w-3}-\binom{n-3}{w-1}\le a
$$

by binomial symmetry and unimodality.

At arrival $n-2$ the three possible weights are $w,w-1,w-2$, in spaces of sizes $A,B,C$ respectively. Thus $A+B=a$ and $B+C=b$. Merge the two outer spaces into a common memory of size $\max(A,C)$ while keeping the middle one in a separate space of size $B$. Here is the exact operation. Embed the first and third spaces isometrically into that common space and the second into the separate space. With maps $J_0,J_1,J_2$ so chosen, use the two Kraus maps

```math
 2^{-1/2}[\,J_0\quad J_1\quad \pm J_2\,].
```

Their adjoint products sum to identity on the feasible inputs. Arbitrary completions outside that support do not affect the experiment. Keep the sign classically.

The very next bit **must** be zero for weight $w$ and one for weight $w-2$. It therefore separates the merged spaces perfectly. The middle space was already separate. All length-$`(n-1)`$ feasible strings are again represented by orthogonal vectors, with known signs and one common scale. Remove those signs. Merge the two remaining sectors of sizes $a,b$ by the same signed construction. The last qubit distinguishes them. Conditioned on either sign record the original code is recovered isometrically after normalization, so any requested basis can now be read. For $n=2$ use just the final merge, and for $n=1$ measure directly.

## 2. What survives for a smaller arbitrary subspace?

At a cut $X|Y$ with code embedding $V$, define the real space of Hermitian matrices

```math
\mathcal S=\{V^\dagger(H\otimes I_Y)V:H=H^\dagger\},\qquad q=\dim\mathcal S .
```

If $q\le K^2-K+1$, a Haar basis again forces every branch compression to be scalar, almost surely. This gives $M\dim Y\ge K$ by the rank of the resulting isometry. A scaled isometry on the code preserves **code inner products**, but it need not preserve the Schmidt rank of a vector.

**Why the dimension criterion works.** For any real subspace $\mathcal H$ of traceless Hermitian matrices of dimension $h$, its diagonal image in a generic basis has dimension $\min(h,K-1)$. Choose a basis attaining the maximum rank. If this is less than $h$, take a nonzero $H\in\mathcal H$ with zero diagonal. Its graph of nonzero off-diagonal entries can be made connected by small basis rotations without losing either zero diagonal or maximal rank. Rotate a vertex with a neighbor and a vertex of another component. The two-by-two block is zero, and the old neighbors now connect to both vertices. Repeat until connected.

At maximal rank the derivative of the diagonal of $H$ under any small basis rotation belongs to the current diagonal image. Indeed the rank is locally constant. Subtracting a smooth linear combination of fixed matrices with independent diagonal images keeps the diagonal zero, starting with all coefficients zero. Differentiate this relation. On any edge of the connected graph an infinitesimal two-coordinate rotation with suitable phase gives a nonzero multiple of the difference of the two coordinate vectors. These differences span all traceless diagonals. This proves the maximum-rank formula, which holds almost surely by the nonzero minor test. Apply it to $\mathcal H=\mathcal S^\perp$, traceless since $I\in\mathcal S$. If $K^2-q\ge K-1$, the only diagonal matrices in $\mathcal S$ are scalar.

For any code, a sufficient dimension is the maximum over cuts of the support rank of the code projector traced over the unseen suffix. At each step embed that known support isometrically into memory. This works because the next support lies inside the previous support tensored with the new qubit. The argument also works for mixed outputs by using the support of their average. These bounds need not coincide for a general subspace.

## 3. The 70-label source over 48 beats

The parallel calculation *Count the telling* starts in one of 70 four-occupied configurations of an eight-site body. After each beat one site leaves and is replaced by an empty one. The observer receives 48 emitted qubits. The light is generally mixed, and even a pure 70-dimensional code in the weight-four space of 48 qubits would be a small part of its 194,580 dimensions. Neither the 35-state result nor the full 48-site weight-space answer of 178,365 describes this source.

**An upper bound for every measurement on the light.** At cut $t$, a prefix with $j$ occupied sites has dimension $\binom tj$. The body has $4-j$ occupied sites, with the most recently replaced site empty. Across 70 possible initial pure states, the prefix support in that block thus has rank at most $70\binom7{4-j}$ by Schmidt decomposition. For $t\le47$ the sum of the smaller bounds is at most

```math
\sum_{j=0}^4\min\left\{\binom{47}j,70\binom7{4-j}\right\}
=1+47+1081+490+70=1689 .
```

Consequently 11 persistent qubits suffice to implement any joint light measurement in one pass, given the known dynamics and arbitrary coherent gates. This counts the persistent storage only.

**An obstruction even to an unrestricted measurement.** In the specified 32-tick model two distinct starts, $0246$ and $1357$, both leave the entire 48-piece light stream empty with probability greater than $1.3\times10^{-13}$. Total weight is conserved. Tracing out the body therefore makes the all-empty light state a common one-dimensional diagonal block. Even giving the reader a perfect answer outside that block leaves uniform-prior error greater than $1.3\times10^{-13}/70>1.8\times10^{-15}$. This small certificate rules out perfect identification at 48. It is not an estimate of the optimal error.

### Reproducible bounds for that one branch

The [script](../../../papers/relay-2026-12-28/Inside-R303/perfect.py) follows only the empty branch in dimension 70. Let $c_i$ be the fractional parts of the square roots of $2,3,5,7,11,13,17,19$. The hopping matrix $H$ has diagonal $0.8\sum_{i\ \mathrm{occupied}}c_i$ and amplitudes $1,0.6$ to move one occupation by one or two sites respectively in either direction onto an empty site, cyclically. The diagonal $G$ gives $1.3$ per occupied neighboring pair. Apply $(e^{-iH}e^{-iG})^{32}$ and keep just configurations empty at the outgoing site, successively $0,\ldots,7$ six times. Squaring the norm gives the unconditional probability of the full branch.

Here are operator-norm error bounds for the integer replay. Use scale $S=10^{30}$. The integer square roots and flooring of the diagonal give error below $5/S$ in $H$. Both matrices have norm at most 16 by row sums. Flooring real and imaginary parts after a product costs below $100/S$ in norm for matrices up to 70 by 70. For each exponential accumulate Taylor terms through order 40 at a $1/32$ step. Each term is purely real or purely imaginary. Its error is at most half the preceding error plus $71/S$ by the factor $1/(32j)$ at order $j$, the input error and real flooring. The omitted tail is below $1/S$. Thus the accumulated error is below $6000/S$.

Each squaring of an approximate unitary raises an error $e<1$ to at most $3e+100/S$. Five squarings of each exponential, one multiplication of the results, then five more squarings give beat error below $2\times10^9/S$. Projection is exact. Each further beat updates the state error by at most $(1+2\times10^9/S)e+(2\times10^9+100)/S$, so after 48 beats the error is below $10^{13}/S$. The replay rounds the norm down by integer square root and subtracts that allowance before squaring. No simulated detection events or assumptions of random stirring enter this certificate.
