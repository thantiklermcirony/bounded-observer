# Four signs before a clock has a direction

**Daniel John Murray · The Bounded Observer · R225 · Main analytical draft for independent review**

[Guide](README.md) · [Complex plane lemma](Wedge.md) · [Shape proof](Shape.md) · [Limits and examples](Tests.md)

A signal tells us where it can have an effect. Its Fourier transform tells us which frequencies contribute. Suppose we know these two records, without a metric, a speed calibration, an orientation of time, a mass shell or a rule for moving between laboratories. What agreement between the records can determine the geometry?

## 1 · The test and the result

Let $V$ be a real translation space of finite dimension $n\ge3$ and let $F$ be a nonzero **tempered distribution** on it. Write $`X=\mathrm{supp}\,F`$ and $`Y=\mathrm{supp}\,\widehat F\subset V^*`$. Assume $X$ spans $V$ and $Y$ spans $`V^*`$. The pairing $p(x)$ is the phase increment of frequency $p$ over displacement $x$. We assume

```math
 \boxed{p(x)\,p(z)\,q(x)\,q(z)\ \ge 0
 \quad\text{for every }x,z\in X,\ p,q\in Y.} \tag{1}
```

In words, if two frequencies give increments of the same sign at one separation, they cannot give opposite signs at another. Zero readings cast no vote. Either row or column may be reversed. This is a **universal** condition on the two supports. Four readings can refute it. Four passing readings cannot certify it. The phase increments are linear readings, not angles taken modulo a complete turn.

**Result.** There is a Lorentz form $G$ with one positive and $n-1$ negative squares, unique up to positive scale, such that

```math
 X\subset\{x:G(x,x)\ge0\},\qquad
 Y\subset\{p:G^{-1}(p,p)\ge0\}.
```

Both supports are invariant under the corresponding connected Lorentz actions. Their oriented closed convex conic hulls are the two full dual futures. The choice of time reversal remains free. Conversely these support containments for a common Lorentz form imply (1). The conclusion does not imply invariant amplitudes. It does not select the dimension or the masses.

Only a distribution and the two spanning conditions are needed in addition to (1). Positivity of its Fourier coefficients, a specified energy direction, a quantum field algebra, a particle interpretation and any symmetry of the cone are absent. The translation vector space, Fourier duality, temperance and the exact sign condition are genuine mathematical inputs. For a physical reading of (1) see [the limits](Tests.md).

## 2 · Why accidental zero readings matter

A sign table with some missing entries can pass every rectangle test and still fail to admit consistent row and column signs. The relation between a distribution and **its own** transform rules out the required pattern here. We prove a stronger fact.

**No finite cover.** Neither support can be covered by finitely many proper linear subspaces.

We use two elementary facts about tempered distributions. If a distribution $T$ is supported on a linear subspace $U$, then its Fourier support is invariant under translations along $U^\perp$ (the annihilator). Indeed for each $\ell\in U^\perp$ a sufficiently high power of $\ell$ kills $T$, so the corresponding repeated directional derivative of $\widehat T$ vanishes. A distribution with such a zero derivative is polynomial in that coordinate, with transverse distribution coefficients. Its support is a union of whole lines. The same statement holds on any open cylinder where that derivative vanishes.

For detail, temperance gives a finite derivative order $m$ for the test-function bound. For compact tests insert a cutoff to a tube of width $\delta$ around the subspace. Multiplication by $\ell^{m+1}$ then leaves all derivatives through order $m$ of size $O(\delta)$ there, including cutoff derivatives. Pass to the limit. The polynomial statement follows by iterating the zero-first-derivative case. In that case the distribution kills every test with zero integral along the line since such a test is a compactly supported derivative. A polynomial with distribution coefficients vanishing on a product of a real interval and a transverse open set has all its coefficients zero there, by testing in the transverse variables.

A second fact uses (1). The set $Y$ cannot contain a whole affine plane of dimension two. For independent $p,q$ along that plane the spanning assumption on $X$ supplies $x,z$ such that the two rows of evaluations on $p,q$ are independent. Frequencies in the affine plane can then give the two pairs $(1,1)$ and $(1,-1)$ on $x,z$, violating (1). Nor can $X$ contain a two-dimensional affine plane, by interchange.

## 3 · Excluding a finite union of hyperplanes

Suppose $X$ has a cover by the smallest possible number $m$ of distinct hyperplanes $H_i=\ker p_i$. Any finite linear-subspace cover gives such a cover. Spanning implies $m\ge2$. For each $i$ let

$$
 X_i=X\setminus\bigcup_{j\ne i}H_j,\qquad
 T_i=\Big(\prod_{j\ne i}p_j\Big)^M F,
$$

where $M$ exceeds the distribution order of $F$. Each $X_i$ is nonempty. The support of $T_i$ equals the closure of $X_i$. To check the upper inclusion, away from that closure the original support lies locally in the union of the other hyperplanes. The same cutoff proof as in section 2 works with a cutoff to their union, for instance one minus a product of complementary cutoffs. At every point of its support at least one relevant factor is $O(\delta)$ before taking derivatives, giving the same bound on a fixed compact set. The lower inclusion follows because the multiplier is nonzero at every point belonging to only that hyperplane. Multiplication by a polynomial only differentiates the transform, so $`\mathrm{supp}\,\widehat T_i\subseteq Y`$.

Each $X_i$ spans $H_i$. Otherwise $T_i$ is supported on a subspace of codimension at least two, putting a whole affine plane in $Y$. Thus $\widehat T_i$ has support consisting of lines $q+\mathbb R p_i$. For any such line all ratios

$$
 \frac{q(x)}{p_i(x)},\qquad x\in X\setminus H_i
$$

are equal. Otherwise two readings along that line cross zero at different parameters. Choose one parameter between the zeros and one outside both. Their rectangle has negative product. Hence $q-cp_i$ annihilates the span of $X\setminus H_i$ for a single scalar $c$.

If $m\ge3$, that span contains two distinct other hyperplanes by their points $X_j$, and so is all of $V$. This gives $`\mathrm{supp}\,\widehat T_i\subseteq\mathbb R p_i`$. Transforming back, $X$ contains an affine translate of $H_i$ of dimension $n-1\ge2$, impossible.

If $m=2$, the span outside $H_i$ equals the other hyperplane. Thus both $\widehat T_i$ are supported on the plane $P=\mathrm{span}(p_1,p_2)$. On the complement of $P$ both corresponding derivatives of order $M$ of $\widehat F$ vanish, one along each $p_i$. That complement is a union of whole translates of $P$. Spanning and $n\ge3$ give a support point outside $P$. Following first the $p_1$ lines and then the $p_2$ lines puts a whole affine plane in $Y$, again impossible. This proves the claim for $X$. The inverse Fourier transform gives the same conclusion for $Y$.

## 4 · Recovering an orientation

Choose any nonzero $p_0\in Y$. For each nonzero $p\in Y$ choose its sign to agree with $p_0$ wherever both read nonzero. There is such a point by section 3. The choice works everywhere by (1). For any pair of these signed frequencies there is a point where both and $p_0$ read nonzero, again by section 3. They therefore agree wherever both read nonzero. At every $`x\in X\setminus\{0\}`$ at least one frequency reads nonzero by spanning. We can now choose the sign of $x$ to make all readings nonnegative. Any other consistent orientation either coincides with this one or reverses all choices together.

Call the closed convex conic hull of the oriented frequencies $K$ and let $D=K^\vee$. Both are solid by the two spanning assumptions. Both are pointed by duality. We have recovered

$$
 X\subset D\cup(-D),\qquad Y\subset K\cup(-K).
$$

[Shape](Shape.md) proves that the only possible proper cone with these two supports is a Lorentz cone, and that the two supports are invariant. In particular any nonzero oriented support point generates, by its orbit, positive scaling, convexity and closure, the full corresponding future. To see uniqueness, any other candidate Lorentz geometry must give the same orientation up to reversal, hence the same cone. Two forms with the same future null cone are positive multiples. In coordinates of the first, evaluate the second on $(1,\pm u)$ for every unit $u$. This eliminates all mixed time-space terms and fixes the entire spatial form by polarization.

The converse is immediate from the nonnegative dual pairing of two future vectors and the cancellation of sign choices in each rectangle. This completes the reduction from one unoriented sign test to the geometric problem.
