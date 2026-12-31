# Can one stable reference replace all those background checks?

**Daniel John Murray · Bounded Observer R552 · Written extension for review**

[Formal starting point](Unsigned.md) · [Exact checks](anchor.py) · [Transcript](anchor.txt)

The formal reconstruction asks for a reversal identity for every short packet against every background. Here is a way to reduce that demand. Keep one destructive comparison stable when other records are added. For other packets one needs just a comparison with a second copy of the same packet. This proof uses the disjoint-slot idea of R548 directly and requires no mixture classification.

## 1. Assumptions and result

Keep the journey syntax, comparisons $B_{ij}$ and ordinary unsigned list test of [Unsigned.md](Unsigned.md). Let $S$ be real with $S(\varnothing)=1$ and $S(\bar X)=S(X)$. Assume

1. **Idle scaling.** $`S(X+\{1\})=dS(X)`$ for a fixed real $d>0$. Do not require it to be integral.
2. **One reference.** There is a label $g$ with $`g^*g=1`$, $`h=S(\{g\})<0`$ and, for every $X$,

```math
 \tfrac12\big[S(X+\{g\})+S(X+\{g^*\})\big]=hS(X).
```

3. **Self comparisons.** For each packet $Y$ containing one or two words, including repeated words, require
$$
 \tfrac12\big[S(Y+Y)+S(Y+\bar Y)\big]=S(Y)^2.
$$

**Result.** These hypotheses force the single finite complex trace representation of R547, with $d$ its dimension. Conversely, within the class with the specified label and negative reading, that representation satisfies all the tests. Arbitrary backgrounds are still used for the idle and the one reference. The result moves the other reversal tests to packets containing at most four words in total. The ordinary list tests still use unbounded finite order, and individual words can have any length.

A simultaneous reversal of every word in a bag is a separate symmetry assumption here. It makes comparison scores real symmetric. Multiplicative stability under adding an idle and a mixed reversal of the reference are genuine demands. The reference may act nontrivially on other words. Centrality and exact cancellation are unnecessary.

## 2. Obtain signed tests first

Compare appending an idle slot with appending the same slot carrying $g$, in each case fixing that slot in the endpoint permutation. Against an old comparison $X$, the two diagonal contributions each give $d S(X)$ since $`g^*g=1`$. The two cross contributions add to $2h S(X)$ by assumption 2. This is a direct calculation with the appended fixed slot and uses no other reversal rule.

Consequently one extra slot multiplies the unsigned quadratic total by $p=2(d+h)$ and the signed contrast by $q=2(d-h)$. The two-journey list alone gives $p\ge0$. Since $`p<q`$, the parity argument gives, after $n$ extra slots,

$$
 Q(c)\ge-\rho^n Q(|c|),\qquad \rho=\frac{d+h}{d-h}<1.
$$

Here $c$ is any vector of integer counts with signs used for the sorting. Clearing denominators and continuity extend this to real vectors. Taking arbitrarily many copies gives full real positivity. This step would be circular if the general short reversal rule had been invoked. Only the stated reference and idle identities entered.

## 3. Obtain the comparisons of packets

Normalize $r(A)=S(A)/d^{|A|}$. Define

```math
 H(A,C)=r(\bar A+C),\qquad e(A)=r(\{a^*a:a\in A\}),
```

where multiplicities in the last bag are retained. For a finite set of packets make $m$ replicas of each. Give every replica, including those of different packets, its own disjoint positions on a common list of slots. In the journey for that replica put its words at those positions and put the idle everywhere else. Endpoints stay in place. If empty packets occur they give all-idle journeys.

Divide every comparison by $d$ to the total number of slots. Two **different replicas** have entry $H(A,C)$ by idle scaling. A self entry is $e(A)$. Divide the coefficient of each packet equally among its $m$ replicas. The resulting finite quadratic form therefore has matrix

$$
 H_m(A,C)=H(A,C)+\mathbf1_{A=C}\frac{e(A)-H(A,A)}{m}.
$$

Here the indicator means the same packet index. Repeated equal packets can also be assigned different indices with disjoint positions. Full signed positivity and the limit $m\to\infty$ prove that $H$ is positive semidefinite on every finite family of packets. This is a derivation of a comparison space for the records. No physical space has been introduced.

## 4. Why testing the packet against itself suffices

Use formal packet symbols $[A]$ with this bilinear form. Let

$$
 u_A=\tfrac12([A]+[\bar A])-r(A)[\varnothing],
 \quad
 V(A)=\tfrac12[r(A+A)+r(A+\bar A)]-r(A)^2 .
$$

By whole reversal $\langle u_A,u_A\rangle=V(A)$. The self test gives $V(Y)=0$ because both sides scale by $d^{2|Y|}$. A vector of zero squared length in a positive semidefinite form is orthogonal to every vector. Thus for every background $X$,

$$
 0=\langle u_X,u_Y\rangle
  =\tfrac12[r(X+Y)+r(X+\bar Y)]-r(X)r(Y).
$$

Undo normalization. This is exactly short reversal for every background. The [R547 theorem](Relative.lean) now yields the trace model. In a finite trace model $V(Y)$ is zero by multiplication and conjugation, and all the other identities follow. This proves both directions with the stated reference requirement.

## 5. What can a finite observer certify?

For packets $X,Y$ use four separate groups of $m$ copies for $X,\bar X,Y,\bar Y$, plus an all-idle journey. Charge $2m(|X|+|Y|)+n$ slots including the $n$ reference copies. Even if packet names agree, different groups use different positions. Let $L$ bound the absolute entries of the **normalized original comparison matrix** including the all-idle journey, before adding the $n$ reference copies. This bound can be specific to that finite matrix.

Set
$$
 V_m(A)=V(A)+\frac{e(A)+e(\bar A)-2r(A+\bar A)}{4m},
 \qquad
 b_A=2L\rho^n(1+|r(A)|)^2 .
$$
Then
$$
 \boxed{\quad
 \left|\tfrac12[r(X+Y)+r(X+\bar Y)]-r(X)r(Y)\right|^2
 \le (V_m(X)+b_X)(V_m(Y)+b_Y).
 \quad}
$$

Indeed the two centered packet vectors have the displayed diagonal entries $V_m$, and their cross term is unchanged by the disjoint positions. For coefficients $\alpha,\beta$ the absolute sum of the original list weights is at most $|\alpha|(1+|r(X)|)+|\beta|(1+|r(Y)|)$. The unsigned form is bounded by $L$ times the square of this sum. Section 2 and $(x+y)^2\le2(x^2+y^2)$ show that adding $b_X,b_Y$ to the two diagonals makes the compressed form positive semidefinite. Its determinant gives the bound. This bounds slot count. It still requires the ordinary list tests for arbitrary multiplicities on those slots and exact idle and reference identities. It gives no finite sampling guarantee. Experimental uncertainty in the reference identities and the inputs needs further propagation.

**Example.** If $L\le1$, $|r(A)|\le1$, $|e(A)|\le1$, $|r(A+\bar A)|\le1$ and $V(Y)=0$, the second factor is at most $1/m+8\rho^n$. The first is at most $1+1/m+8\rho^n$ if $r(X+X)\le1$ also. For $\rho=1/2$, $m=256$ and $n=12$ the resulting bound on the absolute mismatch is below 0.077. A tighter calculation can use the measured entries. This example illustrates a cost. It makes no assertion that such a large comparison is accessible.

## 6. Test that cannot be dropped

Take a two-dimensional representation of a generator $a$ of order four. With probability one half use $iI$, otherwise use $\mathrm{diag}(i,-i)$. Add a separate commuting label $g=-I$ in both realizations. Score each bag by averaging the real products of traces from the same realization throughout the bag. Unsigned positivity, whole reversal, idle scaling and the calibrated reference all hold. Every single word has the same real trace in both realizations, so every one-word self test passes. For $`Y=\{a,a\}`$ the normalized real product is $-1$ or zero, giving $V(Y)=1/4$. The two-word test fails and no single fixed trace table works. This is the R547 hidden setting example with a common perfect negative reference.

The [script](anchor.py) checks that example, the finite error calculation and the disjoint-slot identity. The reduction in this paper is written mathematics. The [formal theorem](Archive.lean) still assumes short reversal, and its trigger allows comparisons more general than the single label used here.
