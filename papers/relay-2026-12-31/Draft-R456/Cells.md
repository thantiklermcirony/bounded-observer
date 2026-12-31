# The memory price of storing the energy locally

**Daniel John Murray · Bounded Observer R456 · Written proof for review**

[Main](Main.md) · [Tests](cells.py) · [Results](cells.txt)

A source receives independent fair qubits and returns a sequence with probability $3/4$ of the upper level. It must give up a quarter of a gap per use. It must also absorb the information that disappeared from the stream. Whether one register can do both jobs depends on how many different states fit near the energy where the register finishes.

## 1 · Contract

The port levels are $0,1$. Use the same unitary on source and port at every encounter, preserving their total free energy exactly. Earlier outputs never return. The launch is independent of the incoming stream. Demand vanishing joint trace distance to the diagonal product target. The converse needs only vanishing total variation of all $N$ joint energy readings. Write

$$
a=1/4,\qquad D=1-h(3/4)=0.1887218755\ldots,
$$

where $h$ is binary entropy. All logs here are base two.

The source is a tensor product of disjoint cells. Its free Hamiltonian is the sum of one Hermitian operator per cell, each shifted to minimum zero with **spectral width at most $J$**, a fixed positive constant. Cell dimensions $d\ge2$ belong to a fixed finite menu, for example 2 for single qubits or 4 for disjoint pairs. The cap covers the entire operator on a pair. Within a cell arbitrary spectra and bases are allowed. Charge the whole Hilbert space including unused levels, blank memory, buffer, counter and auxiliary cells. The converting unitary may act globally. Port delivery and encounter timing are supplied.

## 2 · Sharp rate region

Let $\mu$ denote the limiting log dimension per input, $w$ the limiting total width per input and $e$ an upper budget for initial ergotropy per input. Consider finite rates, passing to subsequences if necessary. For each dimension $d$ let $r_d$ be the limit of the sum of its cell widths divided by $NJ$. Put

$$
w=J\sum_d r_d,\quad s=\mu-\sum_d r_d\log d,\qquad
f_d(x)=h(x)+(1-x)\log(d-1).
$$

Then $s\ge0$, $w\ge a$ and $e\ge a$. One can cap $e$ at $w$. The remaining necessary and sufficient inequality is

```math
\boxed{\quad D\le s+
\max_{\substack{0\le x_d\le 1/d\\ J\sum_d r_d x_d\le e-a}}
\sum_d r_d f_d(x_d).\quad} \tag{1}
```

Here $r_d$ measures how many full-width cells per input the widths add up to. The remaining $s$ bits may be implemented as zero-energy storage. In the attaining design $x_d$ is the fraction of full-width cells that finish excited. One can choose the $r_d$ when designing the source. The limit includes the boundary of the region. A pure stationary launch suffices for attainment within budget. The converse permits mixed launches, including coherence between different energies. For a single cell dimension set $x=\min((e-a)/w,1/d)$. Equivalently,

```math
\mu\ \ge\ \max\left\{\frac wJ\log d,\quad
D+\frac wJ\big[\log d-f_d(x)\big]\right\}.
```

## 3 · Why a mixed launch cannot avoid the count

Let $F(t)$ count source energy eigenwords of energy at most $t$, with all multiplicities. Sort the energies as $u_1\le\ldots\le u_m$ and the launch eigenvalues as $\lambda_1\ge\ldots\ge\lambda_m$. For every $b\ge0$,

$$
F(u_i+b)\le i F(b+J). \tag{2}
$$

If $u_i=0$ this follows by monotonicity. Otherwise, in each counted word stop just before the first cell that takes the running energy to at least $u_i$. If there is no crossing use the whole word as prefix. Pad prefix and remaining suffix separately with a designated zero-energy letter outside their respective supports. The prefix energy is strictly below $u_i$, giving fewer than $i$ choices. The suffix costs at most $b+J$. The pair recovers every letter by taking the non-padding value wherever present and the designated letter elsewhere. Degenerate ground levels cause no ambiguity.

Put $L=N^{3/4}$. Call the input and output words typical when their high counts are within $L$ of $N/2$ and $3N/4$ respectively. Both events have probability tending to one. The output set $T$ has size at most $2^{Nh(3/4)+2L}$ since each of its words has target probability at least the reciprocal of this bound. The joint input operator is bounded by $2^{-N}I$, so $m|T|2^{-N}\ge1-o(1)$. Thus for all large $N$ take

```math
K=2^{ND-4L},\qquad t=\min\{v:F(v)\ge K\}.
```

Sample launch eigenvector $i$ with probability $\lambda_i$ and measure its energy $H$. This dephasing leaves all joint output energy probabilities unchanged. Indeed each input word has definite energy and the overall unitary and final energy readings commute with total free energy. The dephased launch projectors still sum to identity.

With probability tending to one,

$$
H-u_i\ge aN+t-J-2L. \tag{3}
$$

To see this, on the contrary event and typical input and output the final source energy must be strictly below $u_i+t-J$. The number of available final states of the source is less than $iK$. For energies below $u_i$ this follows by rank. For energies at least $u_i$ apply (2) with $`b<t-J`$ so that $`F(b+J)<K`$.

Group the indices into $2^k\le i<2^{k+1}$. Within each group the violating, typical-input part of the initial density is bounded above by $2^{-N-k}I$, since $\lambda_i\le 2^{-k}$ and the projected pieces sum to at most identity before weighting. On a typical output the allowed final source spaces are nested energy cutoffs, with union of dimension at most $2^{k+1}K$. Hence that group's contribution to joint typical success while violating (3) is at most

```math
2^{-N-k}|T|\,2^{k+1}K\le 2^{1-2L}.
```

There are only $O(N)$ groups at finite memory rate. This proves (3). The expectation of $H-u_i$ is exactly the initial ergotropy by passive sorting. All energies lie in an interval of length $O(N)$. Hence $t/N\le e-a+o(1)$, giving also $w\ge e_{\rm actual}\ge a$ in the limit.

## 4 · From energies to cells

For every fixed $\beta\ge0$, $`F(t)\le2^{\beta t}\mathrm{tr}\,2^{-\beta H_B}`$. A cell of width $v$ has partition sum at most $d-1+2^{-\beta v}$ since one eigenvalue realizes $v$. The log of this expression is convex in $v$, hence bounded above by the chord from 0 to $J$. Multiplying cell bounds, taking logs and passing to the limit gives

$$
D\le s+\beta(e-a)+\sum_d r_d\log(d-1+2^{-\beta J}).
$$

The infimum of the right side is the right side of (1). For each cell maximize $f_d(x)-\beta Jx$ at $x=2^{-\beta J}/(d-1+2^{-\beta J})$. Increase $\beta$ from zero until the energy budget binds, using the limit at infinity for zero budget. If the zero value already fits, use it.

## 5 · Construction at the boundary

Use blocks of $b=\lceil\sqrt N\rceil$ qubits, rounding the stream up to whole blocks and retaining its first $N$ outputs. In one block condition the target on words with high count within $b^{3/4}$ of $3b/4$. Multiply by $2^b$ and round the counts to integers by floors and largest remainders. Match the $2^b$ input words bijectively to pairs $(y,z)$ of output word and rank among its allocated copies. Each rank needs at most $bD+O(b^{3/4})$ bits by the individual word probabilities. The total variation error is bounded by the discarded tail plus $2^{-bD+O(b^{3/4})}$. Both the input count tail beyond $b^{3/4}$ from $b/2$ and the target tail are $O(\exp(-c\sqrt b))$ by the bounded-sum inequality.

For each conversion take $\lceil b r_d\rceil$ active cells of type $d$, with one level $J$ and $d-1$ levels zero. Reserve a final shell with exactly $\lfloor b r_d x_d\rfloor$ excited cells of each type, where the $x_d$ attain (1)'s maximum. Its dimension is the product of $\binom{n}{k}(d-1)^{n-k}$ for these counts $n,k$. By the binomial entropy bounds its log is $b\sum_d r_d f_d(x_d)+O(\log b)$. Add zero-energy cells for $bs$ bits plus $\lceil b^{9/10}\rceil$ slack bits, rounding up to whole cells. The resulting labels hold all ranks even at equality.

Launch in a fixed eigenword with $\ell=\lfloor ab/J\rfloor$ more excitations than the final shell. Enough cells are available because $J\sum r_dx_d\le e-a\le w-a$. For typical input $x$ and assigned output $y$ write $k$ for the integer gain in high count. The main cells release $\ell J$. Let $g=\lceil\ell J\rceil$. Discharge one auxiliary cell by $g-\ell J$, splitting the gap across a bounded number of cells if needed. A centered unary register supplies the signed difference $k-g$, which has magnitude at most $2b^{3/4}+2$. Use twice the rounded bound in unit-gap positions, initially half excited. A gap of one can be encoded in $\lceil1/J\rceil$ cells with gaps $1/\lceil1/J\rceil$ by using their all-low and all-high labels. Extra levels in larger cells remain charged to the dimension.

Map the block and its fixed blank source word to $y$, the label encoding $z$, and these adjusted auxiliary values. The pair $(y,z)$ recovers the input, so the columns extend by permutation inside each energy eigenspace. The total energy balances exactly even for irrational $J$.

For streaming, start a buffer with a purification of one target block. Pair each buffer letter with its copy of complementary energy so the state has definite energy $b$. Swap successive ports with buffer letters. At each block end except the last, apply the conversion to the filled buffer and the next unused group of cells. A zero-energy cyclic counter selects each step and advances, giving one fixed energy-preserving unitary. Encoded subspaces can be extended within energy sectors on all unused labels. The untouched purifying copy makes the first output block diagonal. Subsequent basis permutations on independent uniform inputs yield the rounded product blocks until an atypical input occurs. The sum of the block errors over $O(\sqrt N)$ blocks vanishes. Tracing out excess outputs preserves this conclusion.

The counter uses $O(\log N)$ bits, the buffer and copy $O(b)$ cells, and all auxiliary and slack cells together $o(N)$. The total width per use tends to $w$. The launch is pure with energy per use tending to $a+J\sum r_d x_d\le e$, which equals its ergotropy rate. This proves attainment with all idle states counted.

## 6 · Three prices for a quarter gap

Set $J=1$ and require both width and initial ergotropy rates to equal $a$. The final active cells must be at ground energy to leading order.

| Allowed cells | Least bits per use |
| --- | ---: |
| Single qubits | $a+D=0.43872188$ |
| Two-qubit cells only | $2a=0.50000000$ |
| Either kind | $a+D/\log 3=0.36907025$ |

For the last row let $p$ be the active pair rate. Then $\mu=a+p+s$ and $D\le s+p\log3$. A threefold ground level stores more than one bit per extra qubit, so take $p=D/\log3$ and $s=0$.

Allowing larger width and ergotropy, the absolute minimum with singles available is **0.29759608 bits per use**. For $z\ge1$ substitute $z=2^\beta$ in the partition bound and use $e\le w$. Active singles contribute $\log(1+z)$ each, pairs contribute $\log(1+3z)\le2\log(1+z)$ and idle bits contribute one. Thus $D\le\mu\log(1+z)-a\log z$. The limiting minimum is the unique $u$ in $(a,2a)$ with $u h(1-a/u)=D$. Indeed choose $z=a/(u-a)$ for the lower bound and take all active singles with $\mu=e=w=u$ for attainment.

## 7 · Checks and scope

The [finite checks](cells.py) cover 17,550 four-cell spectra with 881,556 rank comparisons, one coherent mixed launch, and an exact four-input block whose two active pairs have gap $3/5$. The final sixfold shell holds its five required rank labels. Its rounded output law has total variation $41/256$ from the small-block target. Larger rows count shell sizes alone. [Results](cells.txt)

The proof uses exact conservation, flexible cell spectra and arbitrary global operations. Interactions of bounded spatial range and operation time remain separate questions.
