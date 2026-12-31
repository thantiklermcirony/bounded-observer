# How much agreement makes a joint record?

**Daniel John Murray · Bounded Observer R551 · Written argument · 1 January 2027**

[Probability theorem](Reassign.md) · [Exact checks](lists.py) · [Output](reassign.txt) · [Three reported colours](Compare.md)

Three plausible records can fail to fit together. More strongly, at **any** number of alternatives from three upwards, all smaller collections can fit and the final prediction can still be wrong. For this prediction there is a way around checking all possible lists. Keep the original alternative separate and pool the others in one comparison. This is a test on the entire collection even though its matrix has only two rows.

## 1. Start with two real tables

Let the $m\ge2$ labels be possible reassignments in a finite group, with identity $e$. For each pair $g,h$ record two real symmetric scores $K_{gh}$ and $J_{gh}$ for accepted and rejected comparisons. These include off-diagonal comparisons. Ordinary frequencies of success alone do not give them. Suppose $D=K+J$ has unit diagonal and $D_{ag,ah}=D_{gh}$. Define

$$
 p=\frac{1}{m^2}\sum_{g,h}D_{gh},\qquad r=K_{ee},\qquad q=\frac1m\sum_g K_{gg}.
$$

For a list of signed counts $n_g$, its accepted score is $\sum_{g,h}n_g n_h K_{gh}$, with the corresponding rule for rejection. Demand nonnegative scores for all such lists. Clearing denominators and taking limits gives precisely $K,J\succeq0$. Conversely each positive semidefinite table passes all the integer tests. One may test positivity by finite matrix calculations given exact entries. Exact knowledge of the entries is a separate demand.

**Representation.** Factor $K,J$ as Gram matrices of real vectors $a_g,b_g$. Set $z_g=a_g\oplus b_g$ and let $A$ retain the first summand. This gives exactly the trial in [Archive.lean](Archive.lean). Conversely take $a_g=Az_g$, $b_g=(I-A)z_g$. Their spans are orthogonal. Thus the least real dimension for the entire table with a projective readout is

```math
 \mathrm{rank}\,K+\mathrm{rank}\,J.
```

This count concerns a real vector realization with a projection. General effects and complex dimension change the accounting. We obtained the inner product from the positivity of recorded comparisons. The substantial assumption is that all those signed scores exist and are nonnegative.

## 2. Where the scores enter the programme

Here is one explicit connection to R547. Write $S(w)$ for the real score of the bag containing a single word. Supply a preparation label $B$ with $`N=S(B^*B)>0`$, reassignments $U_g$ satisfying the group relations and $`U_g^*=U_{g^{-1}}`$, and a readout label $`P=P^*=P^2`$. Write $w_g=U_g B$. Then take

```math
 D_{gh}=S(w_g^* w_h)/N,\qquad K_{gh}=S(w_g^* P w_h)/N,\qquad J=D-K.
```

**Two routes to positivity.** The raw R547 rule compares equal-length lists. Thus its integer counts must add to zero. Under the full R547 hypotheses, apply the reconstruction theorem **Inside547.count_and_reverse** first. In that representation $K$ is the real Gram matrix of $T(Pw_g)/\sqrt N$ under the matrix trace inner product. The residual words represented by $T(w_g)-T(Pw_g)$ give $J$. This proves the required unrestricted positivity.

There is a shorter route when the apparatus also supplies a rejection label $`Q=Q^*=Q^2`$ and the following score identity for every pair, including cross terms,

```math
 S(w_g^*P w_h)+S(w_g^*Q w_h)=S(w_g^* w_h).
```

For each $g$ include the words $w_g$ with count $n_g$ and $P w_g$ with count $-n_g$. These counts always sum to zero. The balanced one-traveller test gives $N n^\mathsf T Jn\ge0$ after expanding and using $`P^*P=P`$. Repeating the balanced test with $Q$ gives $N n^\mathsf T Kn\ge0$ by the score identity. This proof uses only one-traveller comparisons and the named filters. The identity on cross terms is a substantive assumption even if the diagonal frequencies sum to one. There is no need to subtract two physical operations. The signs belong to the comparison counts.

**Why the extra condition matters.** Use the monoid $`\{1,P\}`$ with echo fixing both labels and $P^2=P$. Set $S(1)=1$, $S(P)=-1$. A balanced count has total weights $x,-x$ on these two labels and score $2x^2\ge0$. Yet $B=1$ and every $U_g=1$ would give $K_{gg}=-1$. The raw balanced one-traveller test alone cannot justify the probability interpretation. This example fails the stronger hypotheses.

In both routes one may symmetrize the real scores since only the symmetric part enters a quadratic form. The group identities supply the invariance of $D$. The resulting bound needs no universal complex orientation, spatial dimension, clock or decomposition into a selector and its environment.

Conversely, in the real representation above, left translations act isometrically on the span of the $z_g$ because they preserve the Gram matrix. Extend them by identity on its orthogonal complement. Choose a unit vector $a$, $B=|z_e\rangle\langle a|$ and $P=A$ and $Q=I-A$. Real matrix traces then give the displayed scores with $N=1$. Complexify these same matrices and score bags by the real part of the product of traces to obtain a full R547 example. This proves existence of an extension for this restricted table. It does not extend arbitrary additional scores. For the experiment one must still show that these formal operations are available and the scores correspond to the stipulated probabilities.

## 3. A small check with global reach

Let $v$ denote the count vector at $e$, and $w$ the average of the count vectors at all $g\ne e$. Write $K[x,y]=x^\mathsf{T}Ky$. Consider just two requirements for each of $K,J$.

1. The two-by-two matrix on $v,w$ is positive semidefinite. This tests weights which are constant on the nonidentity labels.
2. The average diagonal over the other labels dominates the score of their average. For $K$ the difference is

```math
 \frac{1}{(m-1)^2}\sum_{g<h,\ g,h\ne e}(K_{gg}+K_{hh}-2K_{gh}).
```

   Any ordering gives the same sum. Pairwise nonnegativity on differences suffices. One can also test this sum directly.

**These requirements already imply the sharp R551 interval.** Invariance fixes $D[v,w]=c=(mp-1)/(m-1)$ and $D[w,w]=d=p+(1-p)/(m-1)^2$. Write $y=K[w,w]$. The two determinants give

$$
 |c|\le\sqrt{r y}+\sqrt{(1-r)(d-y)},\qquad 0\le y\le d.
$$

Also $0\le r\le1$ and $d-c^2=m^2p(1-p)/(m-1)^2\ge0$, so $0\le p\le1$. The least allowed $y$ is

```math
 \big(\max\{0,|c|\sqrt r-\sqrt{d-c^2}\sqrt{1-r}\}\big)^2 .
```

For example set $\sqrt r=\cos\alpha$, $\sqrt{y/d}=\cos\beta$ and $|c|/\sqrt d=\cos\gamma$ in the first quadrant. Then $\beta\le\min(\pi/2,\alpha+\gamma)$ with equality feasible. The second test gives $mq\ge r+(m-1)y$. Apply the same reasoning to rejection for the other bound. The realizations in [Reassign.md](Reassign.md) attain both bounds even under full positivity.

This short check certifies the numerical interval. It can leave other directions in the original tables unchecked. Pooling here includes **cross terms** among different alternatives. Randomly sampling an alternative and averaging its individual frequency does not measure those terms.

## 4. No fixed number of separate labels suffices

Take three alternatives first. Use

```math
 D=\frac15\begin{pmatrix}5&4&4\\4&5&4\\4&4&5\end{pmatrix},
 \quad K=\frac15\begin{pmatrix}4&2&2\\2&1&1\\2&1&1\end{pmatrix},
 \quad J=D-K.
```

Every one-label and two-label restriction of both tables is positive semidefinite. The complete $D$ is positive definite and $K$ is positive semidefinite. But $J$ gives the counts $(-4,1,1)$ a score of $-2/5$. The supposed readings are $p=13/15$, $r=4/5$, $q=2/5$. The smallest feasible $q$ is about $0.4251085$. The bad list compares the original with the other two together.

**Construction for every $m\ge3$.** Set $s=4/5$, $`D=(1-s)I+s\,\mathbf1\mathbf1^\mathsf T`$, $a=(2,t,\ldots,t)^\mathsf T/\sqrt5$ with first entry at $e$, $K=aa^\mathsf T$, $J=D-K$. Put

```math
 t_k=\frac{8-\sqrt{4+5/(k-1)}}5\quad(k\ge2),
 \qquad t_{m-1}<t<t_m .
```

The thresholds increase strictly from $1$ towards $6/5$. Every restriction omitting $e$ passes since $`t^2/5<s`$. Every restriction containing only $e$ passes. For a restriction of size $k\ge2$ containing $e$, $J\succeq0$ is equivalent to $a^\mathsf T D^{-1}a\le1$ in the restriction. Eliminating the first entry gives

$$
 \frac45+
 \frac{(t-8/5)^2/5}{(1-s)(s+1/(k-1))}\le1
 \quad\Longleftrightarrow\quad t\ge t_k
$$

in the chosen range. Every proper restriction therefore passes. Each one even admits its own completion with the **same full $D$**. Realize $D$ by independent vectors, embed the chosen subset isometrically into the accepting and rejecting representation of section 1, then enlarge the space to extend that isometry to the remaining vectors. The readout projection extends by zero. No common readout works for all the restrictions together.

Finally $p=(1+(m-1)s)/m$, $r=4/5$ and $q=(4+(m-1)t^2)/(5m)$. In section 3 we have $c=s$ and $d-c^2=(1-s)(s+1/(m-1))$. Substitution gives $L_m(p,r)=(4+(m-1)t_m^2)/(5m)>q$. Thus the inconsistency really changes a prediction. The pooled test detects it.

The example concerns the support size of lists in these two tables. It places no lower bound on the number of laboratory runs or on the power of an instrument that can compare many labels coherently. The [exact arithmetic script](lists.py) checks the three-label witness and rational choices through 1,000 labels. The all-size proof here is written mathematics. The [Lean theorem](Archive.lean) begins at the vector representation.
