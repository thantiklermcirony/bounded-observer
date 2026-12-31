# Which clock windows work for every spin?

**R481 · [Clock](Clock.md) · [Exact calculation](spin.py) · [Transcript](spin.txt)**

Use the [R480 apparatus](../Draft-R480/Cut.md), turn $(3I-4iY)/5$ and the same active spin sector. The clock starts independently of the input and launch spin. Its two amplitudes at age $t$ are proportional to $(1,q^t)$ with $q=(5+12i)/13$ for the measured and joint rows. The parity row uses two linearly independent pure labels, one for even ages and one for odd ages.

The table gives the **largest number of consecutive possible ages** for exact heralded recovery of an arbitrary qubit. Every age has positive prior weight. The first number in each entry requires positive average success. The second requires positive success at every age under a single protocol.

| Clock access | Known pure spin | Full-rank mixed spin or one protocol for all spins |
|---|---:|---:|
| None, or identical clock supports | 13 / 13† | 6 / 6 |
| Measure clock first, retain only its classical outcome | 14 / 14 | 7 / 7 |
| Joint operation on system and clock | 26 / 26 | 13 / 13 |
| Parity labels | 27 / 26† | 13 / 12 |

**Exceptions to the entries marked †.** The second number falls from 13 to 12 on the [520 rays of R480](../Draft-R480/Spin.md). For parity it falls from 26 to 24 on a disjoint set of 520 rays. The three named launch spins avoid both sets. The average thresholds hold for every ray. The table gives feasibility only. Mixed states have no accessible preparation label or purification.

## Testing one age at a time

Write $[x_t,y_t]$ for the system launch at age $t$. For a joint read stack $v$ above $q^t v$ for each column $v$. For any ordered age list form $`X=[x_t]_t`$ and $`Y=[y_t]_t`$. In the [scaled spin coordinates](../Draft-R480/Spin.md) all columns depend linearly on the two spin coefficients.

```math
H=\begin{pmatrix}Y&0&X\\0&X&-Y\end{pmatrix},
\qquad c_t=\binom{x_t}{0}.
```

By the rank-one Choi argument a successful Kraus matrix with rows $k_0,k_1$ must act as a scalar times identity at every age. Thus $[k_0,k_1]H=0$ and the scalar at age $t$ is $[k_0,k_1]c_t$. An increase of rank on appending $c_t$ certifies a solution nonzero at that age. Combining one such solution per age as Kraus operators and scaling them together gives a physical recovery positive at every age.

For a mixed spin impose the constraints for both basis spins by horizontal concatenation. The two eigenvectors of the mixed state span the sector, and the scalar conditions are linear in the spin. A common recovery over all pure spins obeys these same constraints. If adjoining the two spin columns $c_t$ increases rank by two, the available amplitudes at $t$ span the spin dual. A scaled basis of solutions then succeeds on every spin at that age.

The first row uses [R480](../Draft-R480/Spin.md) directly. If all clock supports coincide, restrict each successful Kraus operator to each vector in a basis of that support. Every restriction satisfies the system-only constraints. At any age and spin with positive success at least one restriction has a nonzero amplitude. Scaling this whole family together therefore preserves the successful cases. Conversely, the reader can always ignore a clock.

## Joint read

For every pure spin the 26-age matrix with any one scalar column appended has rank 79. Its first 78 columns are independent. At 27 ages the constraint rank is 80, exhausting the row pair. These give the launch and constraint ranks $(40,78)$ and $(40,80)$ since all tested columns lie in two copies of the launch span. For both basis spins together, the 78 constraints at 13 ages and the two scalar columns for any one age form an invertible matrix. At 14 ages the constraints alone have rank 80.

## Measuring first

Within the first 15 ages all clock rays are distinct. A nonzero clock effect can kill at most one ray. The system constraints after **each** possible deletion from 15 ages have rank 40 for every pure spin. For both spins together every deletion from eight ages gives rank 40. These arguments apply to outcome densities for a general measurement as in [Clock](Clock.md).

At 14 ages project onto the orthogonal complement of one chosen ray, using the remaining 13 ages for system recovery. To see how to cover every age, let $Q_j$ be the determinant of the ordinary 13-age $H$ with scalar column $j$ appended, indexing from zero. For an interior age $t$, dropping the first or last ray respectively tests $Q_{t-1}$ or $Q_t$. They have disjoint zero sets. For the endpoints, dropping the opposite endpoint tests $Q_0$ or $Q_{12}$. Dropping age 1 gives a second determinant for each endpoint, coprime to the corresponding first one. Each nonzero determinant allows a solution at the target age. A random choice among dropping 0, 1 and 13 therefore covers every age. Each branch uses only the classical outcome after projection. For both spins at seven ages, dropping either endpoint at random suffices by the six-age recovery in R480.

## Parity

An inverse restricts to each label separately. Conversely, dual clock functionals isolate either label with positive probability after scaling. Each class is a window for the squared system step. A known initial offset can be undone.

For each pure spin the stride-two constraint ranks at 13 and 14 class members are 39 and 40. At 12 members every scalar column increases rank from 36 to 37. At 13 members the solution is unique up to scale. The 13 augmented determinants each have 40 simple roots and no shared roots. On each exceptional ray exactly one class position must have zero amplitude. A 27-age window has class lengths 14 and 13, so only the shorter class can succeed. At 26 ages both classes have length 13. At 25 one still has length 13, explaining why the exceptional rays need a reduction to 24 for success at every age. At 28 both classes fail.

For both spins, six members give 36 independent constraints. Adding both spin scalars at any two positions gives rank 40. Seven members already give 40 independent constraints. Hence a 13-age window can use the shorter class alone, and 12 ages allow success throughout.

All failure tests persist for longer windows by restriction to a subwindow containing a putative successful age. A common shift acts by known invertible powers on the system and ticking clock. For parity it may exchange the two classes. The constructions with success throughout restrict to every shorter window. In the exceptional parity case the 13-member class still has twelve successful positions, covering positive average success at 25 and 26 as well.

## Checking all complex rays

Run the [script](spin.py) with Python, NumPy and assertions enabled. It uses the exact step and determinant routines in [R480](../Draft-R480/spin.py). Reduction modulo 65,537 sends $i$ to 256 and $q$ to 5278. The first 27 reduced clock powers are distinct. All discarded step and phase denominators are units. The 20-term matrix products and modular elimination fit signed 64-bit arithmetic.

For each rectangular pure-spin test transpose a tall matrix first. Take two consecutive-column maximal minors beginning at zero and at the offset below.

| Test | Size | Offset |
|---|---:|---:|
| Joint 26 plus any scalar | 79 | 1 |
| Joint 27 | 80 | 1 |
| Each deletion from 15 | 40 | 2 |
| Stride two, 12 plus any scalar | 37 | 1 |
| Stride two, 13 | 39 | 1 |
| Stride two, 14 | 40 | 2 |

Every reduced pair has full degree and constant gcd after fixing the first spin coefficient to one. The nonzero leading terms cover the missing projective ray. A nonzero reduced resultant implies a nonzero complex resultant, proving uniform rank. For the square augmented 13-member matrices of strides one and two, the same test against each derivative and across all 325 pairs proves simplicity and disjointness. For the mixed tests the transcript lists nonzero square determinants. Where the constraint matrix is wide, the script takes its first 40 or 80 columns.
