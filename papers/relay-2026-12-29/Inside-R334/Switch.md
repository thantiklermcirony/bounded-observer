# What changes when a second observer gets to choose?

**R334 · Written proof with [a formal rank lemma](Rank.md) · [Overview](README.md) · [Test it](index.html)**

Take three commands. Command $i$ leaves radius $i$ alone and multiplies the others by $q>1$. Start with equal radii. The observer is allowed just one final reading. In the [repeated-command experiment](Deadline.md) the same button is pressed from launch through readout. Here a second observer can choose a continuation after the first has finished. Can a small device still afford to forget the late times?

## Result

At deadline $T$, measure memory by the dimension $d$ of the carrier that contains **everything about the first part of the experiment accessible to the continuation**. The upper constructions use a fixed initial state, three fixed unitaries and a common three-outcome measurement. The lower bounds permit mixed states, irreversible channels and arbitrary final measurements. A clock, controller or environment that can carry input information to the reader counts in the carrier. The repeated-command column uses a single fixed device. Neither a hidden copy of the input nor a previously entangled external receiver is free.

| Accuracy required on every endpoint through $T$ | One command repeated, closed unitary device | Any sequence of the three commands |
|---|---|---|
| Exact | $\Theta_q(T)$ | $\Theta_q(T^2)$ |
| Fixed $0<\varepsilon<2/3$ | $\Theta_{q,\varepsilon}(\log T)$ | At least a positive power of $T$. [Smaller than quadratic](Scales.md) suffices. |
| Error at least $2/3$ | Constant | Constant |

The cost is Hilbert space dimension, so capacity in qubits is its base-two logarithm. Error is worst absolute error of any single probability. For exactly three exhaustive outcomes it also equals total variation distance. No error is accumulated by observing a run repeatedly. The observer measures once at the end of a fresh preparation.

The important property of these commands is that each one has an operational inverse. The other two together undo it up to common scaling. A later question can therefore bring a difference back into view after it has become nearly invisible on the original display.

## Which law is being tested?

For counts $c_1,c_2,c_3$ the radii after removing a common factor are $q^{-c_i}$. Let $a_i=q^{c_i}$. By [the local shape rule](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Middle.md), the proposed output is

$$
p_i(c)=\frac2\pi\arctan\frac{a_i}{\sqrt{a_1a_2+a_2a_3+a_3a_1}}.
$$

Only count differences affect it. If one count leads the other two by at least $h$, its probability is at least $1-Cq^{-h/2}$ with $C=2\sqrt3/\pi$. Indeed divide the square root by its leading weight and bound each product by $q^{-h}$ after normalization. Conversely if a count trails any other by $h\ge0$, its probability is at most $(2/\pi)q^{-h/2}$ by keeping just the product with that other weight.

These are statements about a specified scale response. The return law alone permits other responses. No geometry of physical space is assumed in the subsequent memory argument.

## Exact upper bound

Track $(c_1-c_3,c_2-c_3)$ by the three translations $(1,0),(0,1),(-1,-1)$. Commuting permutation matrices on two counters modulo $2T+1$ work. A fixed diagonal measurement assigns the specified probabilities to each position. For arbitrary fixed unitaries there is a smaller table. Identify triples differing by a common translation by subtracting the smallest count. The canonical triples have a zero entry and total at most $T$, giving $1+3T(T+1)/2$ states by counting shells. Each command translates the states of minimal length below $T$ injectively into this set. Extend each partial injection to a permutation by matching the unused sources and targets. The extensions need only commute on paths within the deadline.

## Exact lower bound with one handoff

Fix a positive stride $s$ divisible by three with $q^{-s/16}\le1/10$. Write $K=ms$ with $m=\lfloor T/(5s)\rfloor$. Use every pair of multiples $x,y$ of $s$ from zero through $K$. A prefix $j$ has counts $(x_j,y_j,0)$. A query $i$ appends counts $(K-x_i,K-y_i,K)$. Both may be padded with the same number of each of the three commands to make the prefix length exactly $2K$ and the suffix exactly $3K$. Divisibility guarantees this is possible. A reader cannot recover the pair from elapsed time. The data travel in one direction. The second observer gets the carrier and the choice of query.

Let $\rho_j$ be the state at the handoff and $E_i$ the effect of the entire continuation followed by asking whether the answer is three. Put $P_{ij}=\mathrm{Tr}(E_i\rho_j)$. No commutation of the underlying channels is required. After dropping the common shift, the final counts are $(u,v,0)=(x_j-x_i,y_j-y_i,0)$. Thus $P_{jj}=1/3$ and $\sqrt{P_{ij}}\le q^{-\max(0,u,v)/4}$. Introduce positive weights $w_j=q^{(x_j+y_j)/16}$. Then

$$
\frac{w_j}{w_i}\sqrt{P_{ij}}\le q^{-(|u|+|v|)/16},
$$

since $u+v+|u|+|v|\le4\max(0,u,v)$. Off the diagonal the sum of this bound down any column is at most

$$
\sum_{l\ge1}4l(1/10)^l=40/81<1/\sqrt3.
$$

The factor $4l$ counts integer lattice points at taxicab distance $l$. This count uses arithmetic on the two command differences. It makes no assertion about a spatial metric. The rescaling is a proof device, with no physical postselection.

**Why the square roots matter.** Decompose $\rho_j$ into a finite mixture of pure unit vectors $v$. The root mean square of $`\|\sqrt{E_i}v\|/w_i`$ is $\sqrt{P_{ij}}/w_i$. For each column we can select one vector $v_j$ for which the actual diagonal norm exceeds the sum of the other norms. Otherwise the triangle inequality for the root mean square would contradict the strict inequality above. For each row take a unit linear functional attaining its norm on $\sqrt{E_i}v_i/w_i$. The resulting scalar matrix is strictly diagonally dominant in columns. It has full rank, yet factors through the $d$-dimensional carrier. Hence

$$
d\ \ge\ (1+\lfloor T/(5s)\rfloor)^2.
$$

The [formal file](Rank.lean) checks the finite-dimensional implication under explicit hypotheses. The angular estimate and identification of these physical queries are written steps. The coefficient in this bound assumes one common state and effect factorization. With a free independent public random seed $r$ selecting both the encoder and the decoder, the same **order** still follows. Let $N=(m+1)^2$, write $P_{ij}(r)$ for conditional probabilities and put

$$
B_j(r)=\sum_{i\ne j}(w_j/w_i)\sqrt{P_{ij}(r)}.
$$

Minkowski's inequality and the bound on the averaged probabilities give $`\|B_j\|_2\le40/81`$. A column is good at seed $r$ when $\sqrt{P_{jj}(r)}>B_j(r)$. Since $P_{jj}(r)\le\mathbf1_{\rm good}+B_j(r)^2$, its chance of being good is at least $1/3-(40/81)^2=587/6561$. Some seed has at least $(587/6561)N$ good columns. Restrict to the matching rows and columns and apply the same rank lemma at that seed. Thus even a free public seed requires dimension at least $(587/6561)N$ in the worst case.

The exponential weights make this exact argument sensitive to error. We next use a different test that tolerates fixed noise.

## The lower bound at fixed accuracy

Fix $0\le\varepsilon<2/3$. Take $h$ a positive multiple of three, $N=2^m$, $K=2hN$ and $5K\le T$. Let $x=(2X+1)h$ and $y=(2Y+1)h$ with $X,Y$ integers from zero to $N-1$. Again use prefix $(x,y,0)$ with padding to $2K$. Suppose a later reader knows the more significant digits of $X$ and wants the next bit. The possible integers form a dyadic block. If its upper half starts at $b$, set the threshold $z=2hb$. Then $x$ falls on the desired side with gap at least $h$.

* **Binary questions.** Append $(K,0,K+z)$ to test $x$. The winner is site 1 for the high half and 3 for the low half. The nuisance count $y$ is at most $K-h$. Exchange the first two positions to ask about $y$. Both strings can carry arbitrary independent bits. Only one bit is queried on each trial.
* **Three-way questions.** In each binary position use one of the three digit pairs $(0,0),(1,0),(0,1)$. Knowing earlier pairs gives two thresholds $z_x,z_y$. Append $(K-z_x,K-z_y,K)$. The largest count names the symbol, respectively 3, 1 or 2. In all cases the lead over both competitors is at least $h$.

Pad all queries to $3K$ as above. The probability of failing to recover the requested letter is at most $\delta=\varepsilon+Cq^{-h/2}$. For the binary version, use the sequence of the $m$ bits of $X$ followed by the $m$ bits of $Y$. The decoder can ignore surplus earlier information. It does not have to reconstruct the earlier bits itself.

Let $H_2$ denote binary entropy in bits. For independent uniform letters of alphabet size $b$ and a quantum carrier $S$, the mutual information about the full word is at most $\log_2 d$ by the Holevo bound. Expand it by the chain rule. Given all previous letters, the specified decoder for the next letter has error at most $\delta$. Data processing and Fano's inequality give at least $\log_2 b-H_2(\delta)-\delta\log_2(b-1)$ bits per term when $\delta<1-1/b$. Thus

```math
\begin{aligned}
\log_2 d&\ge2m(1-H_2(\delta)) &&(\delta<1/2),\\
\log_2 d&\ge m(\log_2 3-H_2(\delta)-\delta) &&(\delta<2/3).
\end{aligned}
```

This is the serial encoding argument of [Nayak](https://arxiv.org/abs/quant-ph/9904093) applied to a concrete family of continuations. The proof does not assume a single quantum state can be read repeatedly. The earlier letters enter only as side information for the respective conditional bound. Shared randomization independent of data and questions can be conditioned on, using concavity of the entropy bound for the mean error.

Choose $h$ growing logarithmically with $T$ and $m=\lfloor\log_2(T/(10h))\rfloor$. Then $m/\log_2 T\to1$ and $\delta\to\varepsilon$. For any fixed error below two thirds the second exponent is positive. For small error the first is stronger and approaches two as the tolerance approaches zero. Together with [the upper constructions](Scales.md), these bounds identify the change from logarithmic dimension to polynomial dimension. The optimal noisy exponent remains open.

**The lower bound needs less than the full angle formula.** For the positive-error argument any response with a uniform tendency toward the highest count as its lead grows works, replacing $Cq^{-h/2}$ by its own tail bound. The exact proof needs the additional exponential suppression of a trailing site and a positive balanced response. Neither step uses the equation of a wave or a spacetime metric. That breadth limits what can be inferred from a successful memory test.

[The fifteen-command test](Witness.md) · [Exact grid checks](switches.py) · [Results](switches.txt)
