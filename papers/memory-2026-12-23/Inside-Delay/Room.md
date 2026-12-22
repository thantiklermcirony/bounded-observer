# The information that survives mixing

**Daniel John Murray · Bounded Observer · 23 December 2026**

[Overview](README.md) · [Contact model](Source.md) · [Proofs](Room.lean) · [Exact counts](room.py) · [Results](room.txt)

## What the observer misses

Take 61 three-level systems. In one preparation exactly 35 are in level 0 and 26 in level 2, randomly permuted. In another, a single draw puts **all** of them at 0 with probability 35/61 or **all** at 2 otherwise. An observer who samples one member per preparation sees precisely the same distribution. In one preparation collisions eventually populate the middle level. In the other, no collision can do so.

There is a measurable way to tell whether the difference will last. Label each member by $q_i=1,0,-1$ at levels $0,1,2$ respectively. Write $D=n^{-1}\sum_i q_i$, $m=\mathbb E D$ and $V_D=\mathrm{Var}(D)$ across preparations. The late middle probability $\bar x$ means the average for a uniformly sampled member after mixing, pooled across preparations. Define

$$
y(d)=\frac{\sqrt{4-3d^2}-1}{3}.
$$

**Result.** Under the mixing rule below, for every $n\ge8$,

$$
\frac{V_D}{4}-\frac{2}{n}\ \le\ y(m)-\bar x\ \le\ 2V_D+\frac{2}{n}.
$$

Consequently, as group size grows, the pooled prediction from the mean alone becomes exact **if and only if** the variance of the conserved density tends to zero. The means may vary with group size. The limit takes the stationary reading at each size first. A slow experiment can stop well before this limit. There is no claim about a universal relaxation time.

**An observable before mixing.** Measure a random label twice on two distinct members from the same group, and estimate the mean on separate preparations. With $i,j$ uniform and distinct,

$$
V_D=\frac{\mathbb E q_i^2}{n}+\frac{n-1}{n}\mathbb E(q_i q_j)-m^2.
$$

This is the expansion of $D^2$. It needs no assumption of a symmetric input if the sampling is uniform. Under independent sampling from the same distribution the variance is at most $1/n$. For a common draw of 0 or 2 it is $1-m^2$. Group identity in the data is essential. The variance alone gives an interval at finite size. The full distribution of totals gives the exact answer.

## Dynamics on one finite group

Start in the level basis or dephase into it. Choose a uniformly random pair independently on each active step. Apply the [contact](Source.md) at an angle with $s=\sin^2\theta>0$, then discard the off-diagonal elements in the level basis. Allow a positive probability of doing nothing, strictly less than one. These random choices and dephasings are extra physical resources. One cannot infer this dynamics from a single repeated unitary on an isolated group.

The probabilities for $11\to02$ and $11\to20$ are each $s/2$, as are their reverses. Other transitions preserve the counts. For fixed $D=d$ let $X$ be the fraction in level 1. The outer fractions are $(1-X\pm d)/2$. With $r=1/n$ define

$$
a(t)=\frac{(1-t)^2-d^2}{4},\qquad b(t)=t(t-r).
$$

The probabilities that $X$ increases or decreases by $2r$ are respectively $a(X)$ and $b(X)$ times the same factor $s/(1-r)$ on active steps. This follows by counting unordered pairs, remembering the two orientations of a mixed pair. All neighbouring feasible counts communicate, including either endpoint whenever a neighbour exists. The holding probability removes periodicity. On each fixed total the finite count chain therefore converges to a unique stationary distribution, even from highly correlated inputs. A single feasible count is already stationary.

For total level number $k=n(1-d)$, let $W_n(k)$ be the coefficient of $z^k$ in $(1+z+z^2)^n$. At stationarity a count triple $(n_0,j,n_2)$ with $j+2n_2=k$ has weight proportional to $n!/(n_0!j!n_2!)$. Multiplication by $n_0n_2$ equals the next weight times $(j+2)(j+1)$, proving detailed balance. Counting a single marked position then gives the exact middle probability

$$
x_n(d)=\frac{W_{n-1}(k-1)}{W_n(k)}.
$$

This counts words to compute a marginal. No uniform ordering of the physical sites is required.

## Derivation of the bound

For any test function $g$ the stationary count law obeys

$$
0=\mathbb E\left[a(X)(g(X+2r)-g(X))+b(X)(g(X-2r)-g(X))\right].
$$

Write $x=\mathbb E X$, $`v=\mathrm{Var}\,X`$, $f_d(t)=t^2-a(t)$. Choosing $g(t)=-t/(2r)$ gives $\mathbb E a=\mathbb E b$ and therefore

$$
f_d(x)=rx-3v/4.
$$

Choosing $g(t)=-(t-x)^2/(4r)-(t-x)/2$ gives $\mathbb E[(X-x)(b-a)]=2r\mathbb E a$. The slope of $b-a$ between $x$ and $X$ is $1/2-r+3(X+x)/4$. Thus

$$
(1/2-r)v\le 2r\mathbb E a\le r/2.
$$

For $n\ge8$ this gives $3v/4\le r$, hence $|f_d(x)|\le r$. On the nonnegative axis the slope of $f_d$ is at least $1/2$ and its zero is $y(d)$. This proves $|x_n(d)-y(d)|\le2/n$ on each total.

To pool different totals, let $A=1/2+3y(m)/2\in[1/2,1]$. Subtract the two quadratic equations. Exactly,

$$
A(y(m)-y(d))-\frac{m(d-m)}{2}
=\frac{3}{4}(y(d)-y(m))^2+\frac{1}{4}(d-m)^2.
$$

The same lower slope gives $|y(d)-y(m)|\le |d-m|$ using $|d+m|\le2$. Average the identity. The linear term vanishes. Divide by $A$ and add the per-group error of at most $2/n$. This proves both inequalities. [Room.lean](Room.lean) checks the stationary moment argument, the per-group estimate and the weighted finite sum. The transition model, mixing argument, counting formula and interpretation of the limit are written here.

## Numerical controls

All three sources have starting one-member probabilities $(35,0,26)/61$. The fixed-count source uses exact proportions. The independent source redraws each member. The shared source redraws once per group.

| Members | Fixed counts | Independent | Shared | Large-group prediction from the mean |
|---:|---:|---:|---:|---:|
| 61 | 0.330618406 | 0.326468959 | 0 | 0.327868852 |
| 122 | 0.329239254 | 0.327174632 | 0 | 0.327868852 |
| 244 | 0.328552959 | 0.327523143 | 0 | 0.327868852 |
| 488 | 0.328210633 | 0.327696344 | 0 | 0.327868852 |

The [calculation](room.py) checks exact rational moments and integer flows for every total at sizes 8 through 64, then computes the table by coefficient recursion. These are model predictions. The two agreeing limits approach from opposite sides. The third never moves.
