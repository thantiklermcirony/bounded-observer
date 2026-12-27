[Reading edition](../README.md) · [R301 overview](../R301.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R301/Silence.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R301/index.html)

# How much must silence reveal?

Daniel John Murray · Bounded Observer · R301 · 27 December 2026 UTC

[Guide](README.md) · [Completion proof](Complete.md) · [Lean](../../../papers/relay-2026-12-28/Inside-R301/Record.lean) · [Exact checks](../../../papers/relay-2026-12-28/Inside-R301/projection.py) · [Full matrix example](../../../papers/relay-2026-12-28/Inside-R301/sample.py)

The parallel draft *Who forgets must shine*, section 4, asks whether a single lawful step can be as uninformative as possible about its input for **every piece of light at once**. There are two answers. The distinction is what the absence of a signal tells you.

## 1. Fix the question

Use the eight sectors of the draft. The body has ten two-state places and five units of weight. Three outgoing binary channels $a,b,c$ take respectively one, one and two units when occupied. For a specified output pattern of total weight $w$, the body has $\binom{10}{5-w}$ states left. The entire space is the direct sum of these sectors, with a unitary step on that space.

| Outgoing pattern | None | a | b | ab | c | ac | bc | abc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dimension | 252 | 210 | 210 | 120 | 120 | 45 | 45 | 10 |

Call the total $S=1012$ and the no-incoming-light dimension $D=252$. We require that for **each** uniformly mixed input sector the mean probability of output $j$ is $r_j/S$, where $r_j$ is its dimension. These proportions follow if all sectors give the same mean output distribution, since all the rows of a unitary have unit norm. This assumption describes a single step. It says nothing about successive conditioned steps.

For variation we keep the input sector fixed to no incoming light and vary the initial pure state uniformly over the complex unit sphere in that sector. This is a statement about variation of the conditional probability across preparations. The shot noise of a single observed photon count would be a different quantity.

Let $V$ be the corresponding $D$ columns of the unitary, with row blocks $V_j$. The effects $E_j=V_j^\dagger V_j$ obey

```math
 E_j\succeq0,\quad \mathrm{rank}\,E_j\le r_j,\quad
 \sum_j E_j=I,\quad \mathrm{Tr}\,E_j=c_0r_j,\qquad c_0=D/S=63/253 .
```

For a unit vector $\psi$ the output probability is $\psi^\dagger E_j\psi$. The complex uniform second moment of the pure state tensor square is $(I+\mathrm{Swap})/[D(D+1)]$. For instance take a standard circular complex Gaussian vector, independent in its coordinates, and separate its direction from its length. Pairing coordinates gives the two Kronecker products in the numerator, and the fourth moment of the length is $D(D+1)$. Hence the squared standard deviation divided by the squared mean is

```math
 C_j^2=\frac{D\mathrm{Tr}(E_j^2)/(\mathrm{Tr}\,E_j)^2-1}{D+1}
 \ \ge\ \frac{D/r_j-1}{D+1}.
```

Equality in the eigenvalue sum of squares requires exactly $E_j=c_0P_j$ with $P_j$ an orthogonal projection of rank $r_j$. This recovers the individual floor from the parallel work. For the no-light outcome equality means constant probability.

## 2. A short obstruction and a positive example

The four patterns containing $c$ have rank sum at most $120+45+45+10=220$. Their effects have a common kernel of dimension at least 32. In any unit vector in that kernel the other four outcomes must supply total probability one. Were all four at their floors they could supply at most

$$
 4c_0=252/253 < 1 .
$$

This argument does not even require the four outcomes containing $c$ to reach their own floors. The all-eight assertion fails. If all seven light outcomes reach theirs, silence has probability at least $64/253$ on that subspace, compared with its mean $63/253$.

There is an elementary construction for **all seven** light outcomes. Assign their seven projections successive runs of $210,210,120,120,45,45,10$ coordinate vectors around a cyclic list of 252 directions. No run repeats a direction. The sum $L$ of the projections has 248 entries three and four entries four. Set $E_0=I-c_0 L$. This is positive and has the right trace. Take square roots into the indicated output blocks to obtain an isometry. [Completion](Complete.md) handles all other inputs. This commuting example leaves relative variation of silence about $0.007858$. We can do considerably better.

## 3. The sharp answer

Subject to the seven light floors, the exact smallest relative standard deviation of silence is

$$
 \boxed{ C_0=\sqrt{\frac{64}{47\cdot63\cdot252\cdot253}}
   =0.000582251012\ldots .}
$$

In probability units that is a standard deviation of about $0.0001449874$, or **0.01450 percentage points**. It is not a guarantee that every pair of initial states can be distinguished.

Indeed $`\mathrm{Tr}\,L=760`$ and $E_0=I-c_0 L$. The variance formula reduces to

$$
 D(D+1)C_0^2=\mathrm{Tr}(L-(760/252)I)^2
             =\mathrm{Tr}(L-3I)^2-16/252,
$$

where the trace applies to the squared matrix. Minimize this quadratic over all seven projections of the indicated ranks, temporarily omitting $E_0\succeq0$. The domain is compact. At a minimum every projection commutes with $L$. In fact rotating only $P_j$ by $e^{tK}$ for skew-Hermitian $K$ makes the first derivative proportional to $\mathrm{Tr}([P_j,L]K)$. Take $K$ equal to that commutator to force it to vanish. This is the fusion frame potential problem. See [Massey, Ruiz and Stojanoff](https://arxiv.org/abs/0811.3159) and [Needham and Shonkwiler](https://arxiv.org/abs/2208.11045) for general theory. We give the dimension argument for these particular ranks.

Let the spectral space where $L>3I$ have dimension $h$ and the other space dimension $\ell=252-h$. All seven projections restrict to projections on the two spaces. Let $a$ be the total rank of the two large projections on the lower space, $b,d$ the ranks of the two 120 projections there, and $s$ the combined rank of the last three there.

On the higher space the sum of **any four** projections must have trivial kernel. A vector in the kernel could get at most three from the rest. Taking the three smallest and either 120 gives

$$
 h\le120-b+100-s,\qquad h\le120-d+100-s .
$$

Using $a\le2\ell$ we get $a+b+d+s\le4\ell-64$. Also this lower trace is at most $3\ell$. The upper trace excess $`y=\mathrm{Tr}_{\rm high}(L-3I)`$ is therefore at least both 4 and $h-184$. By the scalar sum of squares inequality,

$$
 \mathrm{Tr}(L-3I)^2\ \ge\ y^2/h\ \ge\ 16/188 .
$$

For $h\le188$ use $y\ge4$. For larger $h$ use $y\ge h-184$ and the increasing function $(h-184)^2/h$. The prescribed trace ensures $h>0$. Equality requires 64 eigenvalues three and 188 eigenvalues $3+1/47$.

Use two full projections on a 64-dimensional block and two complementary rank-32 projections for the two 120 entries, with the last three zero. Its sum is $3I$. On the other block the ranks still required are

$$
 (146,146,88,88,45,45,10).
$$

The next section proves that these admit sum $(142/47)I$ in dimension 188. Since $c_0(142/47)<1$, the omitted positivity constraint holds. Taking the seven row blocks to be $\sqrt{c_0}$ times orthonormal rows for the chosen subspaces, and the first block to be $\sqrt{E_0}$, realizes the isometry. The [completion theorem](Complete.md) then makes the result simultaneous with every required sector mean.

## 4. The 188-dimensional block exists

Choose seven projections of the residual ranks minimizing the trace of their squared sum. Call the sum $T$. Each commutes with $T$ by the first variation. Suppose $T$ is nonscalar. Either its top or its bottom eigenspace has dimension $1\le t\le94$. On the chosen space let their ranks be $a,b,c,d,e,f,g$, written $a_i$ for short, and the original residual ranks $r_i$. Put $m=\sum a_i$ and $\delta=m-3t$.

**Rotations.** In the top case rotate the range of projection $i$ within the chosen space toward its kernel within the complement. This supplies $a_i(188-t-r_i+a_i)$ complex parameters. In the bottom case take the opposite direction, from its range in the complement to its kernel in the chosen space. This supplies $(r_i-a_i)(t-a_i)$. Each is a rotation from higher to strictly lower eigenvalues of $T$.

The first derivative of the sum has only two adjoint rectangular blocks. If the number of complex parameters exceeds $t(188-t)$, a nonzero combined rotation kills that derivative. This dimension argument can simply count twice the dimensions over the reals. The second derivative of $\mathrm{Tr}(T^2)$ in that direction is strictly negative. Indeed the first derivative term $2\mathrm{Tr}(\dot T^2)$ vanishes. In a simultaneous eigenbasis of $T$ and the individual projection being rotated, each entry $z$ from a higher eigenvalue $\lambda$ to a lower one $\mu$ contributes $4(\mu-\lambda)|z|^2$ to $2\mathrm{Tr}(T\ddot T)$. Sum separately over projections. No mutual commutation of the projections was assumed.

**Counting.** Subtract $t(188-t)$ from the two parameter counts. Put $x=t-a$, $y=t-b$ and

$$
 R=x^2+(58-t)x+y^2+(58-t)y+e^2+(43-t)e+f^2+(43-t)f+g^2+(78-t)g .
$$

Direct expansion gives the excesses

```math
 \begin{aligned}
 U&=t^2/2-4t+100\delta+(c-t/2)^2+(d-t/2)^2+R,\\
 L'&=t^2/2-88\delta+(c-t/2)^2+(d-t/2)^2+R .
 \end{aligned}
```

For $t\le94$, the three linear coefficients in $R$ are at least $-2t/5,-11t/20,-t/5$ respectively. The multiplying variables are nonnegative. Completing the squares gives $R\ge-t^2/4$.

* At the top, $m/t>568/188=3+1/47$. Integrality gives $\delta\ge1$. Then $U\ge t^2/4-4t+100>0$.
* At the bottom, $`\delta<t/47`$. For $t\le47$ this gives $\delta\le0$ and $L'>0$. For $`47<t\le94`$ it gives $\delta\le1$ and $L'\ge t^2/4-88>0$.

Either eigenspace would allow a strict descent. This contradiction forces $T$ scalar, proving existence. The [Lean proof](../../../papers/relay-2026-12-28/Inside-R301/Record.lean) checks both expansions, the integer implications, the inequalities and selected steps of the sharp bound. The variational argument and identification of matrix dimensions are on paper.

## 5. Checks and scope

The [exact calculation](../../../papers/relay-2026-12-28/Inside-R301/projection.py) also checks the dimension argument by a different method. For each possible strict upper cut of size $t=1,\ldots,187$, minimize the upper parameter count over integers. Start at each rank's mandatory intersection with the cut and add the least available marginal cost until the least allowed total rank is reached. Each rank cost has positive increasing increments on that interval, so the greedy choice minimizes it. The smallest excess over the 187 cuts is one.

The [numerical construction](../../../papers/relay-2026-12-28/Inside-R301/sample.py) builds the entire real orthogonal matrix to floating-point precision. It searches for the 188-dimensional projections, constructs the 252 columns and adjusts the remaining columns by rotations to match all sector averages. The [saved check](../../../papers/relay-2026-12-28/Inside-R301/sample.txt) measures the errors directly. The existence proof has no dependence on convergence of that search.

The result concerns a **single freely chosen unitary within the fixed total weight space**. It does not assert that a local falling lattice realizes the optimum, that a real radiating body has these ranks, or that a sequence of such emissions recovers a particular input. The no-light probability is a physically separate observable in this model. Conditioning on detection alone omits the quantity forced to vary here.
