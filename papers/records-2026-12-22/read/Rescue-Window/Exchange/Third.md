[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Exchange/Third.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# An arbitrarily large distance hiding in a third level

[Return polynomial](Return.md) · [Numerical verification](../../../collection/Rescue-Window/Exchange/exchange_check.py) · [Selected formal checks](../../../collection/Rescue-Window/Exchange/Exchange.lean)

**Claim.** All one- and two-copy permutation statistics, and even the optimal equal-prior single-shot guessing rate, can agree exactly for two different sources while their ideal log-likelihood distances differ without bound. A third-order observation resolves this ambiguity for preparations on a common space of at most three levels. Increasing the number of two-copy comparisons alone cannot.

## The construction

The reference pair is $(I\pm X/2)/2$ on a qubit. The two self-overlaps are $5/8$ and the cross-overlap is $3/8$. Thus the three antisymmetric probabilities are $3/16,3/16,5/16$. The trace distance is $1/2$ and $d_0=\log3$.

Choose $`0<c\le1/100`$, let

```math
a,b=\frac{1-c\pm\sqrt{c(2-3c)}}2,\qquad M=\mathrm{diag}(a,b,c),\qquad
H=\frac14\begin{pmatrix}
0&\sqrt{1-t}&\sqrt t\\
\sqrt{1-t}&0&0\\
\sqrt t&0&0
\end{pmatrix}.
```

Here $a$ takes the plus sign. Put $A=M+H$ and $B=M-H$. Since $ab=(1/2-c)^2$, the three principal pair products of $M$ sum to $1/4$ and $`\mathrm{Tr}\,M^2=1/2`$. The eigenvalues of $H$ are $0,\pm1/4$. Hence both purities and their overlap agree exactly with the qubit case for every $t$. The trace distance is again $1/2$, so optimal single-copy guessing accuracy is **75%** in both models.

The eigenvalues of $M^{-1/2}HM^{-1/2}$ are $0,\pm s$, where
$$s^2=\frac1{16a}\left(\frac{1-t}{b}+\frac{t}{c}\right).$$

Choose $t=(16as^2-1/b)/(1/c-1/b)$ for any target $s$ between $1/(4\sqrt{ab})$ and one. This gives $`0<t<1`$ since $16ac<1$. The states are positive definite. Their extreme generalized eigenvalues are $(1+s)/(1-s)$ and its reciprocal. Consequently $`d_0=2\mathrm{artanh}\,s`$ can be arbitrarily large. Simultaneously $c$ can tend to zero. This is an explicit example of a small probability carrying a large likelihood ratio.

## How the missing direction becomes visible

Measure the probabilities of the fully antisymmetric outcome on three copies, first for an equal mixture and then for one endpoint. In three dimensions these give
$$w=\det M=c(1/2-c)^2,\qquad v=\det A=\det B=w(1-s^2).$$

No angle has to be estimated. For this family $s^2=1-v/w$. With the [detector floor](Return.md) $x>0$ one gets a particularly simple interpolation. Define $s_2=1/[4(x+1/2)]$ and

```math
\boxed{\quad s_x^2=s_2^2+\frac{w}{w+x(x+1/2)^2}(s^2-s_2^2),\qquad d_e=2\mathrm{artanh}\,s_x.\quad}
```

To prove this, $A-t'B$ for $t'\ge1$ has at most one positive eigenvalue, since it equals $(1+t')H-(t'-1)M$. Thus the maximizing test at the noisy likelihood root still has rank one. Replace $M$ by $M+xI$ in the generalized eigenvalue argument. The denominator becomes $(a+x)(b+x)(c+x)=w+x(x+1/2)^2$ and the numerator becomes $ws^2+x/16$. Division gives the formula. A general three-level pair need not have this reflection symmetry and uses the full return polynomial.

**Two limits disagree.** For fixed $x>0$ the discrepancy in squared contrast is at most $w/[x(x+1/2)^2]$ and vanishes as $c\downarrow0$. For zero floor the discrepancy persists for arbitrarily small $c$. At fixed $s>1/2$, taking $c$ to zero first and then $x$ to zero gives $\log3$. Reversing the limits gives $`2\mathrm{artanh}\,s`$. The neglected level and the detector resolution have to be studied together.

## An experimental target

For $c=0.001$, $s=0.99$, the ideal distances are **1.09861** and **5.29330**. With $x=0.001$ they become **1.09595** and **2.10616**. With $x=0.1$ they become **0.88730** and **0.90332**. These are computed targets. A direct positive-part optimization over tests agrees with the formula at each of eight floors for each of three chosen third-level weights. See [output](../../../collection/Rescue-Window/Exchange/exchange-results.txt).

In this example $w=0.000249001$ and $v=0.0000049551199$. With ideal independent triples, a probability of at least 95% of seeing even **one** antisymmetric outcome requires 12,030 mixture trials and 604,572 endpoint trials, respectively. Use $\lceil\log(0.05)/\log(1-p)\rceil$. Estimating their ratio accurately costs more. Detector backgrounds can dominate both. The data needed to identify a dimension in principle can be very different from the data available to a bounded observer.
