# How much of the record is needed?

**R574 · Sharp distance for weak retained coherence**

[Detector and comparison class](Monitor.md) · [Reproduction](sharp.py) · [Output](sharp.txt)

Use the triplet protocol in [Monitor](Monitor.md) with retained coherence $z$. A tick reports a click or a miss. Start immediately after a click. The first positive return time is $T$ and $S_n=\Pr(T>n+1)$. Compare with any finite, time-homogeneous, reversible Markov chain observed passively through a port set, started from stationarity conditional on the port. The port may be a singleton. The first result leaves the stationary port probability free.

Write $\mathrm{TV}(P,Q)=\tfrac12\sum_x|P(x)-Q(x)|$. Set

```math
 z_*=\frac{19-\sqrt{321}}{20}=0.0541763566\ldots,\qquad
 \delta(z)=\frac{z(1+z)^2}{16(1-5z)}.
```

**Theorem.** For $`0\le z\le z_*`$ a three-state reversible chain reproduces every four-tick word exactly. At five ticks the minimum TV distance over the entire comparison class is $\delta(z)$. This holds both for the six first-return bins $1,2,3,4,5,>5$ and for all 32 binary words. It also holds if mixtures of the comparators are allowed. At $z=1/32$ the distance is $121/49152$, about $0.002462$.

Together with the all-$`z`$ obstruction in [Monitor](Monitor.md), this makes five the shortest uniform horizon over $`0<z\le1`$ for these conditional records. It counts ticks in a probability law. It says nothing about how many trials will resolve a small gap. Section 4 gives the different answer when an independent return rate is supplied.

## 1. The separating score

For every comparator there is a positive measure on $[-1,1]$ whose moments equal $S_n$. For the triplet, applying its recurrence gives

```math
 \det (S_{i+j})_{i,j=0}^1=\frac{(1-5z)(1+z)}{32},\qquad
 \det (S_{i+j})_{i,j=0}^2=-\frac{z(1+z)^3}{512}.
```

On the stated interval the first determinant is strictly positive. The unique coefficients solving $S_{n+2}=aS_{n+1}+bS_n$ for $n=0,1$ are

$$
 a=\frac{1-19z+10z^2}{4(1-5z)},\qquad
 b=\frac{2+7z-7z^2}{8(1-5z)}.
$$

Use $p(t)=t^2-at-b$ and the linear functional $L(t^n)=S_n$. For each fixed $z$ the same polynomial is used on every candidate law. Every comparator has $L(p^2)\ge0$. On the triplet, $L(p)=L(tp)=0$, so the Schur complement of the leading two by two block gives

$$
 L(p^2)=S_4-aS_3-bS_2=-\delta(z).
$$

Since $S_n$ is a tail probability, the per-trial scores for $L(p^2)$ in the six bins are the successive partial sums of the coefficients of $p^2$ starting at zero. With $s=a+b$ they are

$$
 0,\quad b^2,\quad b^2+2ab,\quad s^2-2b,\quad s^2-2s,\quad (1-s)^2 .
$$

Their range has length exactly one. Indeed $0\le a\le1/4$, $b>0$ and $a+2b<1$. These follow from $`z\le z_*<1/18`$ and $a+2b=3(1-4z+z^2)/(4(1-5z))$. The fifth value is smallest. The fourth exceeds it by $2a\le1/2$. The sixth exceeds the third since

$$
 16(1-5z)^2\big[(1-a)^2-2b\big]
 =1+6z+109z^2-120z^3+100z^4>0 .
$$

Thus the sixth is largest. A score of range length one bounds its expectation difference by TV. This proves the lower bound for the bins and hence for the full words, which determine the bins.

## 2. A stochastic matrix attaining the bound

Let $D=\sqrt{a^2+4b}$ and $\lambda_\pm=(a\pm D)/2$. Then $-1<\lambda_-<0<\lambda_+<1$. Put $m=S_1/S_0=(7+4z)/12$. Since $p(m)=m^2-S_2/S_0<0$, both weights

$$
 w_-=\frac{S_0(\lambda_+-m)}{D},\qquad
 w_+=\frac{S_0(m-\lambda_-)}{D}
$$

are positive. They match $S_0,S_1$ and the root recurrence then matches $S_2,S_3$.

A positive spectral representation must still be realized by actual transition probabilities. In the order $-,+$ define

```math
 O=\frac1{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix},\qquad
 K=O\,\mathrm{diag}(\lambda_-,\lambda_+)\,O^\top
 =\frac12\begin{pmatrix}a&D\\D&a\end{pmatrix},
```

```math
 e=O\big(\sqrt{w_j(1-\lambda_j)}\big)_j,\qquad
 h=O\big(\sqrt{w_j/(1-\lambda_j)}\big)_j=(I-K)^{-1}e.
```

Both components of $e$ are positive. For the second this follows from

$$
 w_+(1-\lambda_+)-w_-(1-\lambda_-)
 =\frac{S_0}{D}\big[(2-a)m-a-2b\big]>0
$$

since $(2-a)m\ge49/48$ and $a+2b<1$. The symmetric matrix $K$ is entrywise nonnegative with spectral radius below one, so $h>0$ by the geometric series.

Use one port $o$ and two outside states with transitions

$$
 P_{oo}=1-S_0,\qquad P_{oi}=e_i h_i,\qquad
 P_{io}=e_i/h_i,\qquad P_{ij}=K_{ij}h_j/h_i .
$$

Here $i,j$ are outside indices. The rows sum to one by $e^\top h=S_0$ and $e+Kh=h$. Detailed balance holds with masses $1,h_1^2,h_2^2$. The survival probabilities are $e^\top K^n h=\sum_j w_j\lambda_j^n$.

At $`z=z_*`$ the hidden self-transitions vanish, which is permitted. This endpoint is sharp for **two outside states**. For $`z_*<z<1/5`$ any such match of $S_0,\ldots,S_3$ would require the trace of the outside block to be $a<0$, by Cayley–Hamilton and uniqueness of the recurrence. This argument leaves larger blocks open beyond $`z_*`$.

## 3. Attainment for complete records

The fifth survival of the constructed chain is $aS_3+bS_2=S_4+\delta(z)$. The chain transfers exactly $\delta(z)$ from return at tick five to no return through five. This proves equality for the bins.

Both processes restart at a click. The quantum port has rank one, the comparator port is a single state, and both dynamics have fresh noise at each tick. The probability of any word is the product of the successive first-return probabilities and a final survival factor. Every word of length four therefore matches. At length five, any word with a click in the first four ticks still matches. Only 00001 and 00000 in chronological order differ, each by $\delta(z)$ in opposite directions. This proves the second equality. At $z=0$ the fully dephased monitor has a reversible realization for all lengths as described in [Monitor](Monitor.md).

## 4. What a known return rate buys

Suppose the comparator must also have stationary port probability $1/3$, as for the stationary triplet. Equivalently for an irreducible comparator one can supply a mean return time of three. This information is additional to the short conditional record. In fact the chain in section 2 has

$$
 \mathbb E T=1+h^\top h
 =1+\frac{(1-a)S_0+S_1}{1-a-b}
 =3+\frac{z}{4-13z}.
$$

The triplet has mean three. For a direct check let $x_n=(u_n,v_n,w_n)^\top$ and $M$ be the linear update in [Monitor](Monitor.md). Then $\det(I-M)=(1+z)/2$ and $(I-M)(1,1,0)^\top=x_0$. The partial sums of $x_n$ are bounded by the telescoping identity $(I-M)\sum_{n=0}^N x_n=x_0-x_{N+1}$ since each $x_n$ describes a subnormalized positive state. Thus $\sum S_n$ is finite, $x_n\to0$ by positivity, and $\sum S_n=2$.

For the reversible chain, write $\nu$ for the spectral measure of the outside constant vector in its stationary inner product divided by the port mass. Its total mass is two. The survival measure in section 1 is $(1-t)d\nu(t)$. This includes the possibility that $\nu$ has an invisible atom at one. If only the mean of three is given, take the survival measure divided by $1-t$ on $[-1,1)$ instead. Its mass is $\sum_{n\ge0}S_n=2$ by summing the return tails, or taking the limit of their generating function at one. Consequently

$$
 A_0=2,\qquad A_{n+1}=A_n-S_n
$$

must be moments of a positive measure. The triplet through four ticks gives

```math
 \det(A_{i+j})_{i,j=0}^2=-\frac{z(1+z)^2}{256}.
```

Thus **four ticks suffice at every positive coherence** with this independent calibration.

Two fixed scores quantify the calibrated gap. Applying $(4t^2-t-1)^2$ and $(3t-2)^2$ to the $A$ moments gives nonnegative expectations for calibrated comparators. On the triplet these are

$
 C_4=8-3S_0-S_1-8S_2-16S_3=-z+3z^2-z^3,\qquad
 C_2=2+3S_0-9S_1=5/16-9z/4 .
$

The scores have range lengths 28 and 9. For $z\le1/6$ use $C_4\le-z/2$, and above that value use $C_2\le-3z/8$. Thus the four-tick TV distance is at least $z/56$ with exact calibration.

Three ticks still admit a calibrated reversible copy for

$$
 0\le z\le z_\dagger=\frac{7-3\sqrt5}{8}=0.0364745084\ldots .
$$

To verify this, solve $A_{n+2}=aA_{n+1}+bA_n$ for $n=0,1$. The leading determinant is $(1-8z)/16$ and

$$
 a=\frac{1-28z+16z^2}{4(1-8z)},\qquad
 b=\frac{1+4z-6z^2}{4(1-8z)} .
$$

Taking differences gives $S_2=aS_1+bS_0$. Again $0\le a\le1/4$, $b>0$ and $a+2b<1$ since $z_\dagger<1/26$ and $12z+4z^2<1$. Reuse section 2 with these new roots and the weights computed from the same $S_0,S_1$. The positive leading determinant for $S$ still puts $m$ strictly between the roots. This time $h^\top h=((1-a)S_0+S_1)/(1-a-b)=2$ by the recurrence for $A$. The whole three-tick record matches with the required stationary port mass. This establishes the calibrated horizon. No optimal calibrated TV distance is claimed.

## 5. A five-tick test with no initial trigger

Start the monitor at the maximally mixed triplet state and the passive comparator at its own stationary distribution. Observe five ordinary ticks with no conditioning. Let $D_n=\Pr(0^{n+1})$. For any stationary passive reversible chain these are positive spectral moments directly, since $D_n=\langle\mathbf1,K^n\mathbf1\rangle_\pi$ on the outside states. No port calibration is needed. For the monitor, $D_0=2/3$ and stationarity gives $D_n-D_{n+1}=\Pr(10^{n+1})=S_n/3$. Thus $D_n=A_n/3$ for the monitor.

The three by three determinant of $D$ is $-z(1+z)^2/(27\cdot256)$. Applying the two original scores to the first click in these unconditioned words gives $C_2/3,C_4/3$ for the monitor with ranges of length 12 and 16. The bounds in section 4 therefore imply a five-tick TV distance of at least $z/96$ from every stationary comparator. Neither test needs to know which setting produced a particular record.

For $0\le z\le z_\dagger$ the calibrated copy above matches all stationary four-tick words. The click probability is the same. For any suffix $v$ of length at most three, $\Pr(1v)$ is one third times its conditional probability after a click in both models. Now $\Pr(0v)=\Pr(v)-\Pr(1v)$ by stationarity. Induction proves agreement. This proves sharpness in ticks even without a start signal. The independent-shot confidence calculation in [Run](Run.md) does not cover overlapping blocks from a single long record.

## Checks

[sharp.py](sharp.py) uses only the Python standard library. It checks rational identities on 1,025 points and evaluates explicit stochastic matrices and all relevant words with 72-digit arithmetic at zero, $1/32$ and the two boundary values. The next-word TV in the calibrated rows of [sharp.txt](sharp.txt) concerns the exhibited chain only. The proofs above cover the intervals between the checks. These are model calculations.
