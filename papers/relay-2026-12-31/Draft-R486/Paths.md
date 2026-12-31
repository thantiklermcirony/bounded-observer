# Can an exchange test use a question that is a mixture of paths?

**Daniel John Murray · R486 · A verification of one step in R411**

[Formal proof](Lift.lean) · [Original-path calculation](paths.py) · [Results](paths.txt) · [Proof scope](Kernels.md)

The [cutoff argument](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R411/Cutoff.md) tests how many travellers are needed to force whole-number weights. It introduces a yes-or-no question in an algebra constructed from the paths. The [published exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) tests lists of the paths themselves. What warrants using the new question?

## A fixed-order theorem

Let $M$ be the original monoid with involution, $A$ a complex algebra with compatible involution, $f:M\to A$ a unital multiplicative map respecting reversal, and $\ell:A\to\mathbb C$ complex linear. The return rule is $W(x)=\ell(f(x))$. No positivity on $A$ has to be assumed. Let

```math
                     p=\sum_{i\in I} z_i f(a_i),\quad p^*=p,\quad p^2=p
```

for a finite set $I$. Suppose only the exchange test at the chosen order $k$ is nonnegative for every finite list of original histories and complex coefficients. Then
$$
               0\le k!\prod_{j=0}^{k-1}(\ell(p)-j)
$$
as a nonnegative real value in the complex numbers. This is [Lift486.projection](Lift.lean). Its assumptions require the map and linear account, without assuming that $p$ is itself the image of a single path.

**Proof.** For fixed endpoint permutation, the product of loop values is complex linear separately in each entry of $A$. This follows by removing the first traveller. A one-traveller loop contributes one linear factor. Otherwise join its entry to that of the preceding traveller and use linearity of multiplication in either factor. The induction is in Lift486.slot, using the original library's definitions of the loops and the two reductions.

Expand in all slots. For each permutation $\sigma$ list every assignment $u$ of one path index per traveller. Give the history coefficient
$$
                 \mathrm{sgn}(\sigma)\prod_t z_{u(t)}.
$$
Taking the quadratic form expands each comparison entry as a sum over two independent assignments, conjugating the first coefficient. Reindex both assignments by the permutation in the first history. Their slot products are unchanged. The sum in each slot is exactly $`p^*p=p`$. The two signs now give the signed count multiplied by $k!$, using the original lemmas sign_twice and joined_const. This uses $k!|I|^k$ histories before any cancellations.

The theorem uses a mathematical mixture in a test of positivity. It supplies no laboratory control for synthesizing that mixture. Both the [two-traveller reduction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R411/Pair.md) to a finite algebra from initial data and further parts of the sharp cutoff remain written arguments.

## A regression from the original paths

Take $`M=\{1,g\}`$ with $g^2=1$, $`g^*=g`$, $W(1)=4$ and $W(g)=-1$. The only path that is itself idempotent is $1$. It misses a problem. Use $f(1)=(1,1)$ and $f(g)=(1,-1)$ in the componentwise algebra $\mathbb C^2$, with $\ell(x,y)=(3x+5y)/2$. Then
$$
                       p=(f(1)+f(g))/2=(1,0)
$$
has weight $3/2$. The [Lean corollary](Lift.lean) proves that weight is impossible at order three. The [independent finite calculation](paths.py) works directly with path products. For each permutation pair it traverses the cycles on source slots. Each loop with even parity contributes 4 and each odd one contributes $-1$. This is the same permutation as the original comparison transported to source slots.

| Travellers | Distinct histories | Signed mixture value |
|---:|---:|---:|
| 1 | 2 | 3/2 |
| 2 | 8 | 3/2 |
| 3 | 48 | −9/4 |

The two-traveller matrix has an exact orthogonal eigenbasis with eigenvalues 3, six copies of 15, and 35. These eight histories exhaust the possibilities at that order. Arbitrary lists only repeat or reweight them. At order three the coefficients are the permutation signs divided by eight and the negative value rules out the law. This is a concrete instance of the distinction between checking individual questions and allowing all their mixtures.
