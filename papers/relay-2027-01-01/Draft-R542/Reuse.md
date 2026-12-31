# Can one store repair a succession of counters?

**Daniel John Murray · Bounded Observer R542 · Finite construction and limits**

[Calculation](reuse.py) · [Checks](reuse.txt)

The balanced triangle gives two different prices for repeated repair. If the store can only receive energy, exactly $5^n$ final store states are needed for $n$ counters. Allow the next counter to draw on earlier deposits and the exponential base falls to three. A factor growing with $n$ is still necessary when every original offset remains readable. The smaller archive comes with a lower guarantee for retaining the current list.

## 1. The record standard

Fix the evidence. In units of $\lambda=w\sqrt{3/7}$ the correct sector has energies $-3,1,2$ and each of the two wrong offsets has energies $-2,-1,3$. Load $n$ distinct nine-dimensional counters. They can be in arbitrary states. A single store starts in a pure energy-zero ground state. Include every extra register used by the repair in this store, apart from the preloaded counters.

A step acts isometrically on the incoming counter and the current store, preserving their total bare energy. The counter leaves in the correct sector. A correct input keeps its state. Steps have no further access to earlier outputs and no access to later inputs. Require the offset word including zeros to be distinguishable by orthogonal store records. A good step may extend the archive. These are records of input offsets, with no assumption that an original sharp list has also been copied. Correctness holds on superpositions by linearity. The list tests below use definite offsets.

Write $D_n$ for the dimension needed by the final store. Temporary space for the stage of the computation will be counted separately. Even without an archive, injecting $9^n$ dimensions into $3^nD_n$ requires $D_n\ge3^n$. For the maximally mixed input, subadditivity forces at least $n\log 3$ entropy into the store, since the outputs together can carry at most $n\log 3$. The same argument rules out returning any fixed initially independent store to its original marginal, even if correlations with the outputs are allowed. A reset must export information or relax the task. There is no bath or temperature here from which to infer a heat bill.

## 2. A sharp price when withdrawals are forbidden

Forbid matrix elements lowering store energy on reachable inputs at each step. This is stronger than a bound on mean work. Five orthogonal input letters must leave in the same good mode $-3$.

| Input | Number of letters | Deposit |
|---|---:|---:|
| Correct, energy $-3$ | 1 | 0 |
| Wrong, energy $-2$ | 2 | 1 |
| Wrong, energy $-1$ | 2 | 2 |

All $5^n$ such words therefore require orthogonal store states. At energy $h$ the multiplicity is at least $`[x^h]\,(1+2x+2x^2)^n`$. Uniformly mixing those letters produces store entropy $n\log 5$ from a pure start. The dimension bound also holds with withdrawals if the three rows of this table are imposed as output requirements.

Take the five letters themselves as the alphabet of a tape. Each wrong offset has its own tags at deposits 1 and 2. On its top input $3$, write an equal superposition of good $2$ with tag 1 and good $1$ with tag 2. These images are orthogonal to the lower outputs and have the right total energies. Other correct inputs append the zero tag. This attains every coefficient bound. For matched phases the sharp-site retention is $(3+2\sqrt2)/9$ in every round. For reversed good phase use a relative minus sign on the second top branch. The two cross terms then cancel site by site and retention is $1/3$. This tape leaves earlier tags alone.

## 3. Energy already in the store can help

First isolate one step. Supply a pure store energy eigenstate of energy $h$, with enough empty levels. For a fixed wrong offset, the entries below are the changes in store energy.

| Input energy | Output $-3$ | Output $1$ | Output $2$ |
|---|---:|---:|---:|
| $-2$ | 1 | $-3$ | $-4$ |
| $-1$ | 2 | $-2$ | $-3$ |
| $3$ | 6 | 2 | 1 |

A repeated change allows coherence between two rows. With $h<3$, only 1 and 2 can repeat. The two top amplitudes have squared norms summing to at most one, so the two overlaps have sum of moduli at most $\sqrt2$. With $h\ge3$, a third pair becomes possible. Bound each overlap by half the sum of the two squared norms. Each entry occurs at most once among pairs. The three normalized rows give a total at most $3/2$. Flat modes give a baseline $1/3$ and a multiplier $2/9$ on the overlap sum. The sharp matched bounds are therefore

```math
 p_{\min}^{\rm opt}(h)=
 \begin{cases}
 (3+2\sqrt2)/9 & 0\le h<3,\\
 2/3 & h\ge3 .
 \end{cases}
```

At $h=3$ split each row equally over its two repeated entries. Give each pair the same outgoing tag within one offset and disjoint tags across offsets. All pairs add constructively since in increasing energy order both triangles have mode indices $(1,2,0)$. One launch state and six tags suffice. For a uniform mixture of the three input energies of one wrong offset the deposits $1,2,-3$ are equiprobable. Mean work vanishes while the store entropy rises by $\log 3$.

For a stationary mixture, average the upper bounds with the launch probabilities at each energy. Each matched bound holds site by site. Reversing the good orientation makes every pair average to zero over sites. Its worst-site upper bound stays $1/3$, attained by the signed tape step. A spent store with unknown coherences or correlations need not be a fresh stationary fuel state.

## 4. Borrowing while keeping all earlier offsets readable

Allow withdrawals, keeping the store nonnegative. In addition to appending the actual offset, maintain three nonnegative integers $(a,b,c)$ starting at zero with energy $a+2b+3c$. A good input leaves them alone. For either wrong offset use these basis transitions with positive amplitudes.

| Input | Condition | Good output | New integers |
|---|---|---:|---|
| $-2$ | All | $-3$ | $(a+1,b,c)$ |
| $3$ | All | $2$ | $(a+1,b,c)$ |
| $-1$ | $a=0$ | $-3$ | $(0,b+1,c)$ |
| $-1$ | $a=1,\ b=0$ | $-3$ | $(0,0,c+1)$ |
| $-1$ | $a=1,\ b>0$ | $2$ | $(0,b-1,c)$ |
| $-1$ | $a\ge2$ | $1$ | $(a-2,b,c)$ |

Every row conserves energy. For outgoing $-3$ the three images are distinguished by the first positive coordinate. For outgoing $2$ the first coordinate distinguishes the two images. The last row alone gives $1$. Hence the map is injective, including on coherent inputs. Older offset digits are spectators. The occupation sum grows by at most one, so

$$
 D_n\le 3^n{n+3\choose 3}.
$$

The arithmetic behind this choice is visible after adding three to every counter energy. The good and single-wrong multiplicity polynomials are

$$
 G=1+x^4+x^5,\qquad B=x+x^2+x^6,\qquad
 G-B=(1-x)(1-x^2)(1-x^3).
$$

The unbounded occupation register has generating function $1/(G-B)$. Multiplying by $G$ instead of $B$ gives exactly one additional state at zero. The table realizes this counting identity with finite growth from the vacuum.

### A growing factor above the offset count is unavoidable

Fix one offset word and follow its prefixes. At prefix length $m$, let $C_m(x)$ count the dimensions at each store energy of the span reachable for that prefix. Equivalently, use all energy-basis inputs with those offsets and take partial inner products against every completed output energy string. These store vectors have definite nonnegative integer energies by conservation. Their span is the support for a full-rank mixture within the input sectors. Write $d_m=C_m(1)$.

The next counter is fresh. All its modes tensored with that span inject into the good modes tensored with the next store span. Thus, coefficient by coefficient,

$$
 G C_{m+1}\ \ge\ A C_m,\qquad
 A=G\ \text{for a zero offset},\quad A=B\ \text{otherwise}.
$$

Consequently $d_m$ never decreases. When it stays constant all coefficients must agree. Across any stretch of constant dimension with $r$ wrong inputs,

$$
 G^r C_{\rm end}= B^r C_{\rm start}.
$$

Let $\rho>1$ solve $\rho^3=\rho+1$. Then $G(-\rho)=0$ since $G=(1+x+x^2)(1-x+x^3)$, while $B(-\rho)\ne0$ by the difference identity. Hence $C_{\rm start}$ is divisible over the reals by $(x+\rho)^r$. Replace these factors by $(x+1/\rho)^r$. On the unit circle this divides the modulus by $\rho^r$ and leaves the leading coefficient unchanged. The maximum modulus there is at least the modulus of the leading coefficient, by Fourier integration. The original polynomial has positive integer leading coefficient and nonnegative coefficients. It follows that $d_{\rm start}\ge\rho^r$.

If the word contains $s$ wrong inputs and ends at dimension $d$, at most $d-1$ steps increase dimension and at most $d$ constant stretches remain. Thus $s+1\le d(1+\log_\rho d)$. Whether $d$ exceeds $n+1$ or not, this implies $d\ge(s+1)/(1+\log_\rho(n+1))$. Different final offset words occupy orthogonal subspaces. Their average number of wrong inputs is $2n/3$. Combining the bounds gives

$$
 3^n\max\left(1,\frac{1+2n/3}{1+\log_\rho(n+1)}\right)
 \ \le\ D_n^{\rm opt}\ \le\ 3^n{n+3\choose 3}.
$$

This fixes the exponential base exactly. The polynomial gap remains open. The growing lower factor uses sequential access and a readable offset word. It has not been proved here for joint processing without that archive.

## 5. How much of the question survives?

Use matched phases. With a definite occupation triple, the $-2$ and $3$ rows share their final triple and add constructively. The other row has a different triple. The retention is $4/9+1/9=5/9$. This holds for any mixture diagonal in the occupation basis, including the unconditioned store if earlier sharp sites were independent and uniform.

There is a trap with fixed coherent launches. After tracing over earlier outputs, different old triples can interfere. For three wrong counters prepared at sites $(0,1,1)$ the third retention is $43/81$. At $(2,0,2)$ it is $49/81$. The [exact check](reuse.py) sums amplitudes in the cube roots of unity before squaring. The mean over the 27 words is $45/81$.

One can guarantee at least $5/9-\epsilon$ for **every sharp product history**, for unconditioned single-round reads, at polynomial extra cost. Here is an existence proof.

1. In each round assign three independent fair signs to the $-1$ row according to its output energy. For any incoming store, averaging just these new signs removes cross terms involving that row and between its different output energies. Within one output energy the map is injective on the allowed triples. The $-2$ and $3$ pair still agrees exactly on the store. The mean retention is $5/9$.
2. Sample $R$ complete sign tables independently. For a fixed history and tested round, the probability that their mean falls short by $\epsilon$ is at most $\exp(-2R\epsilon^2)$ by Hoeffding's inequality for variables in $[0,1]$. At most $n7^n$ tests are needed, counting a good input as one symbol since it does not affect the buffer. The union bound guarantees a fixed collection if

$$
 R=\left\lceil\frac{n\log 7+\log n+1}{2\epsilon^2}\right\rceil .
$$
3. Include a zero-energy register of dimension $R$, initialized in a pure uniform superposition of its labels. Control the routing signs by that label and the stage. Tracing the label gives the prescribed average. This uses a supplied initial state and fixed couplings. No fresh choices are required. It multiplies the memory bound by $R$.

The guarantee concerns the marginal read in each round. Conditioning on past list outcomes or on the sign label can change it. The proof gives no efficient search for those tables and no optimal retention claim at this storage rate.

## 6. A finite dynamics that pays for its own stage register

Use the length of the offset word as an orthogonal age label. For the first tape use its tag word instead. Keeping distinct length sectors costs $\sum_{m=0}^n5^m$ states for the first design or at most $\sum_{m=0}^n3^m{m+3\choose3}$ for the second, before any sign label. The initial blank is the empty word. This counts all ages in the store. The $n$ preloaded counters are additional physical inputs.

Let $V_m$ be the step isometry from age $m$ to $m+1$, zero off the domain at age $m$, acting only on the word, buffer and next counter. Include spectators by identities. Put $\hbar=1$ and use the time-independent interaction

$$
 J=\kappa\sum_{m=0}^{n-1}\sqrt{(m+1)(n-m)}(V_m+V_m^\dagger),
 \qquad \kappa=\lambda/(4n).
$$

It commutes with the total bare Hamiltonian $H_0$. From the empty word, define $W_m=V_{m-1}\cdots V_0$ with $W_0=I$. The mutually orthogonal history images are a reducing subspace. On that subspace $J$ acts on the age alone as the sum of $n$ equal two-state flips restricted to their symmetric subspace. The matrix elements count the ways to increase or decrease the number of flipped states. Thus its norm there is $\lambda/4$. Under $H_0+J$ the amplitude multiplying $e^{-itH_0}W_m$ is

```math
 \sqrt{\binom nm}\,(-i\sin\kappa t)^m(\cos\kappa t)^{n-m}.
```

The age measurement is internal. Given age $m$, the first $m$ counters are corrected with their original offsets readable. At $t=2\pi n/\lambda$ completion is certain and the integer bare energies remove relative free phases. At twice that time the empty word returns. At arbitrary ages the free phases matter for retention of a sharp site.

One may cancel free motion on the reachable history subspace by adding $-H_0P$ for its projector $P$. It commutes with $H_0$ and costs up to $3n\lambda$ in operator norm on that subspace. Indeed the initial bare energies lie between $-3n\lambda$ and $3n\lambda$ after dropping the common evidence term, and every history isometry preserves them. Then the same retention tests hold conditional on completion at any time of nonzero completion probability. This additional coupling is generally nonlocal. The initial empty word, the interactions and the readout are supplied. Neither design locks the final record forever. The reverse part of the dynamics unwrites it.
