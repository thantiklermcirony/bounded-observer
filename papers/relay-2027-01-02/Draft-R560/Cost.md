# A finite cost comparison for the earlier matter law

**Scope.** [far_spin.py](reference/far_spin.py) with unmarked doors, multiplicity one, reach 3, depth 1 and $\mu=.05$. We compare its bare action. This does not include the gauge fluctuation term of [the newer stack analysis](Crossover.md). The distinction matters for repeated phases.

## Two lists with the same short traces

Set the reference door to the identity. Use all $15^4=50{,}625$ records on the product grid of 15th roots in four independent coordinates. In the second list restrict the first exponent to multiples of three and give each retained record multiplicity three. There are equally many entries.

Both lists commute, so the six-step loops have identical cost. Every nonconstant character with all four component magnitudes below five averages to zero on both. All short scores agree, including the repeated-index terms. The first-list average of the fifth power of the first coordinate is zero. The second-list average is one. The total span of diagonal word vectors has dimension 50,625 versus 16,875 by finite character orthogonality. The complete distinct-tally Gram matrices are identical through radius two.

The [integer interval calculation](cost.py) gives, per ordered pair including self-pairs,

$$
 -0.000019836718\ \le\
 E_{\rm restricted}-E_{\rm full}\ \le\ -0.000019836717 .
$$

The list that loses the distinction costs less. These particular lists use repeated phases. Perturbing duplicates preserves a strict advantage by continuity, though it generally breaks the exact collision. The [newer two-grid result](Finite.md) uses distinct phases from the start.

## Derivation and certificate

For one ordered difference write $p=\sum z_i$ including the reference phase, $b=(25-|p|^2)/4$, $c=(5\sum z_i^2-p^2)/4$, $w=2-3|p|^2/25$ and $a=41/20$. The two squared singular values are $s_\pm=b\pm\sqrt{b^2-|c|^2}$ by [the spin calculation](Spectrum.md). Each contributes twice to the determinant of $C$, canceling the half in the action. Thus the pair cost is

$$
 F=-\sum_\pm\log\left(a+\frac{2w}{\sqrt{w^2+s_\pm}}\right)
   =-\log\left(a^2+\frac{2aw\sqrt{2(w^2+b+R)}+4w^2}{R}\right),
 \quad R=\sqrt{w^4+2bw^2+|c|^2}.
$$

The right expression avoids a vanishing discriminant in interval arithmetic. Each difference list has the uniform distribution on its subgroup. Grouping the four free exponents by sorted multiset allows exact counting. If it has $m$ permutations and a residue occurs $v$ times, exactly $mv/4$ permutations put that residue first.

The script encloses roots of unity from $1/15=2/5-1/3$ and $\cos(2\pi/5)=(\sqrt5-1)/4$. It rounds integer intervals outward at scale $10^{28}$. After four square roots of a positive logarithm argument, put $t=(x-1)/(x+1)$ for the reduced argument $x$. The program checks $|t|\le1/5$ and uses $32\sum_{j=1,3,\ldots,23}t^j/j$ with remainder bounded by $32(1/5)^{25}/(25(1-1/25))$. [Transcript](cost.txt) · [Independent dense-matrix comparison on all sectors](second/second.py) · [Second output](second/second.txt).

## Continuous consequence

Let $\mu_0$ and $\mu_1$ be the full and restricted grid probability measures and $\nu=\mu_1-\mu_0$. Translation invariance on the full grid gives $E(\nu)=E(\mu_1)-E(\mu_0)<0$ for the quadratic pair energy. The gap and positive regulator make $F$ continuous. Smooth $\nu$ by convolution with a sufficiently narrow smooth probability bump on the ambient torus. The resulting mean-zero density $f$ still has negative quadratic energy and the same vanishing low moments. Uniform Haar density plus $\epsilon f$ is positive for sufficiently small $|\epsilon|$ and its cross term is zero. Its cost is strictly less for every such nonzero perturbation.

Thus uniform Haar density fails local minimality for **this bare functional**. The finite grid sign combines Fourier aliases. It does not by itself determine the isolated frequency-five coefficient of the continuous potential, the dominant state of an ensemble, or the spacetime dimension.
