# How much shared preparation information do two scores require?

**Bounded Observer R527 · Exact result for a specified classical memory model**  
[Calculation](flags.py) · [Transcript](flags.txt) · [Two-score inverse](Inverse.md) · [Test using a single achieved score](Need.md)

What changes when a source sends a copy of its preparation label to each reader? The two readers may then adapt their settings to the preparation. The pair of achievable **optima** changes in a way that lets us calculate a minimum memory entropy.

## 1. One fixed two-qubit state

Use the four- and six-edge tests of [the inverse paper](Inverse.md). Let $X,Y$ be the true maxima over all binary local measurements, allowing constant replies. The controls can differ between tests. Put $P=2\sqrt2$ and $T=3\sqrt3$. For $2\le x\le P$ define $H(x)$ parametrically by

$$
x=2\sqrt{\frac{1+2r-2r^2}{1-r^2}},\qquad
H(x)=2(2-r)\sqrt{\frac{1+r}{1-r}},\qquad 0\le r\le1/2.
$$

The exact feasible region is

```math
2\le X\le P,\qquad \max\{4,\sqrt{27/8}\,X\}\le Y\le H(X).
```

This uses only the known four- and six-edge spin results and the constant-response alternative. At fixed $X>2$, let $v$ range from $\sqrt{X^2/4-1}$ to one, scaling the leading strength by $X/(2\sqrt{1+v^2})$. The six-edge spin optimum decreases continuously in $v$ by the ratio identity in [Two.lean](Two.lean). Every value is physical. The top gives $H(X)$ with a perfect matched bit, and the bottom has equal leading strengths. Clip at four. A four-edge spin maximum at most two implies six-edge spin maximum at most four by the same ratio bound. This covers $X=2$.

Write $z=1+2r-2r^2$. The derivative of $x$ with respect to $r$ is $2(1-r+r^2)/(\sqrt z(1-r^2)^{3/2})>0$. Differentiation gives

$$
H'(x)=(1+r)\sqrt z.
$$

This increases strictly. Hence $H$ is strictly convex, with endpoints $(2,4)$ and $(P,T)$.

## 2. What a recorded label changes

Consider a common source $\sum_i p_i |ii\rangle\langle ii|\otimes \rho_i$ with a finite label alphabet and a two-qubit density operator per label. Each reader has its own copy of the classical label. The label is available before fresh questions are selected and cannot depend on them. No other resource varies with the preparation. In particular exclude a known schedule that bypasses the label.

Compressing a binary effect to each label block yields an ordinary qubit effect. Conversely block-diagonal effects allow the optimal choice within each label. Therefore both optimized scores are exactly the corresponding weighted means. This permits all local binary measurements on the stated systems. The same averaging argument does not follow for coherent superpositions of labels or for a label delivered to only one reader.

Taking the convex hull leaves the lower boundary unchanged. The new upper boundary is

$$
J(x)=4+(T-4)(x-2)/(P-2).
$$

The bound follows because $H\le J$, and the two endpoint preparations realize every point on the chord. At a fixed $x$, mixing this construction with a one-sector source at the same $x$ fills the interval.

## 3. Exact minimum Shannon entropy

Below or on $H$ the minimum is zero whenever the pair is feasible. For $`H(X)<Y\le J(X)`$ let

```math
q_{\max}=\min\{(X-2)/(P-2),(P-X)/(P-2)\},\qquad
G(q)=\max_{t\in\{2,P\}}\left[(1-q)H\left(\frac{X-qt}{1-q}\right)+qH(t)\right].
```

There is a unique $`q_*\in(0,q_{\max}]`$ with $`G(q_*)=Y`$. The least entropy of any common label realizing the two optima, in bits, is

```math
h_2(q_*)=-q_*\log_2 q_*-(1-q_*)\log_2(1-q_*).
```

**Proof.** Suppose one label has mass $1-q$ for $0\le q\le q_{\max}$. Write $t$ for the residual conditional mean of the four-edge optimum if $q>0$. It lies in $[2,P]$. The dominant sector must have four-edge optimum $u=(X-qt)/(1-q)$, which is feasible throughout this interval. The six-edge maximum is bounded by $(1-q)H(u)+qJ(t)$. This expression is convex in $t$, so its maximum occurs at an endpoint. There $J(t)=H(t)$. Each endpoint branch increases strictly in $q$ since its derivative is $H(t)-H(u)-H'(u)(t-u)>0$ by strict convexity and $t\ne u$. At zero we obtain $H(X)$ and at the cap one endpoint attains $J(X)$. This proves the root claim.

Any heavier single label than $`1-q_*`$ contradicts that upper bound. Concentrating the probabilities into $`1-q_*,q_*`$ therefore minimizes entropy. Explicitly, a largest mass in $`[1/2,1-q_*]`$ gives entropy at least its binary entropy by grouping all other labels. If all masses lie below $1/2$, entropy is at least one bit. Two labels actually achieve the formula by taking the maximizing endpoint and the corresponding sector at $H(u)$. This proves sharpness.

## 4. The distinction that an experiment must preserve

At a fair mixture of $|00\rangle$ and $(|00\rangle+|11\rangle)/\sqrt2$, retaining the source label yields $X=2.41421$, $Y=4.59808$. This is the midpoint of the chord and requires at least one bit of label entropy in this model. The largest one-sector six-edge value compatible with that $X$ is 4.50693. Erasing the label while preserving the quantum ensemble gives the pooled-state optima $2.23607$ and $4.26542$.

**Two raw scores cannot certify this cost.** An unlabelled Bell pair can intentionally use constant answers at four edges and optimal directions at six, producing a point even above the chord. A correct application requires maxima or independent bounds on them, especially an upper bound at four edges. A result outside the region questions some part of the stated experimental model. It cannot uniquely identify which assumption failed.

This cost is Shannon entropy of a perfectly shared discrete selector. It need not equal the amount learned about the quantum state, physical memory dimension, work to reset the apparatus or a literal number of storage cells in a single trial. [Need](Need.md) gives a different bound using a known source and an achieved six-edge score. [The randomized replacement](Exchange.md) makes fewer assumptions still.
