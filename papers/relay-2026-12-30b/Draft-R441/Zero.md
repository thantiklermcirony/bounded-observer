# What zero rate can hide

**Daniel John Murray · Bounded Observer R441 · Written corollaries**

[Rate theorem](Main.md) · [Early stopping](Exponent.md) · [Numerical example](prefix.py) · [Output](prefix.txt)

A zero rate for log dimension leaves open whether a device is constant, linear or much larger. The following two regimes rule out a hidden exponential at a fixed tolerance. The estimates assume **exact persistence** of the warning and a positive fixed error budget $\epsilon<1$ for the complete record.

## Every allowed input risks a warning

If $D$ is positive definite, put $`p=\|I-D\|_\infty<1`$. Every conditional quiet step has probability at most $p$, whatever the retained references. Choose $L$ with $p^L\le\epsilon$. For $N>L$, implement the first $L$ steps exactly, using a separate label for each quiet word. At depth $L$, send every allowed input to red with certainty. This changes only continuations of total mass at most $\epsilon$. Give each red entry a chain of orthogonal ages through the last tick, as in [the construction](Main.md). This costs at most
$$
 h\sum_{j=0}^L q^j+s\sum_{j=0}^L (N-j)q^j .
$$
For fixed instrument and tolerance this is linear in $N$. Constants can be large.

For a lower bound choose a fixed $J$ with $1-p^J>\epsilon$. On a repeated preparation the replacement must have a nonzero first-warning component by tick $J$. Such an entry vector is a red projection of a unitary image of a quiet vector. Every subsequent age is wholly red by exact persistence. Each positive age is orthogonal to the entry, because it is a unitary image of a red vector. By pulling back the common number of unitary steps, distinct ages are mutually orthogonal. For a mixed entry take any nonzero pure component from a purification expanded on the user side. Thus at least $N-J+1$ dimensions are needed. If $p=0$, take $L=0,J=1$. This gives order $N$.

## There is a perfectly quiet input and its maximum exchange entropy is zero

Take the maximally mixed input on $B=\ker D\ne0$. Its environment density has rank one since $`H_*=0`$. In the eigenbasis of that density, all Kraus maps except one vanish on $B$, by the sum of squared norms on a basis of $B$. Put $C=\sum_{i>1}K_i^\dagger K_i$ in this basis. It is supported on $B^\perp$. Consequently $C\preceq cD$ for some finite $c\ge0$, using the least positive eigenvalue of $D$ when needed. For $C=0$ there is one quiet letter and exact linear memory suffices.

Otherwise, let $z=1+1/c>1$. Then
$$
 K_1^\dagger K_1+z C=I-D+(z-1)C\preceq I .
$$
The same first-crossing argument as in [Main](Main.md) assigns multiplier one to the first letter and $z$ to all others. Cut at the first occurrence of $L+1$ exceptional letters. The crossing probability is at most $z^{-(L+1)}$. Choose $L$ fixed so this is at most $\epsilon$. At depth $j$ the retained words number at most
$$
 \sum_{i=0}^{\min(j,L)}\binom ji(q-1)^i .
$$
Using separate quiet labels and red ages gives total dimension $O(N^{L+2})$. This is an upper bound. No matching polynomial degree is asserted.

## Two quiet letters and one fixed input

With independent equal quiet weights $p/2$ and a warning of probability $1-p$, surviving $j$ visits gives $2^j$ equiprobable labels of total weight $p^j$. For any dimension $m$, the best necessary lower bound from this sequence of support tests is $`\max_{1\le j\le N}p^j(1-m/2^j)_+`$. It may peak well before the last tick. This mechanism uses *unnormalized* survival weight. Conditional testing on successful runs would remove the factor $p^j$ and change the result.
