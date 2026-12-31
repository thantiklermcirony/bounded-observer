# A finite witness for the full eight-state crossing

[Full dynamics](Cones.md) · [Finite comparison method](Room.md) · [Exact risk checks](witness.py) · [Transcript](witness.txt)

This experiment tests whether two small control regions each contain a degeneracy of the complete coherent step, with the signed eigenline obstruction on the boundary calculated in [Cones](Cones.md). It does not certify a particular slope or the exact location of a perturbed crossing. The smaller tests in this study address other devices. No experiment has been performed on hardware.

## A larger stability margin using the actual circuit

Take $h=0.115$, and fix $|q|\le h$ around either $k_s$. Then
$$
 r^2-1\le (1+h)h^2+h^4/8<1.13h^2
$$
by $1-\cos x\le x^2/2$ in the transverse coordinates and $1-\cos(s\pi/2+q_y)\le1+h$. Define $\ell=9(\arcsin(r/5)-\arcsin(1/5))$. Then
$$
 \ell\le\frac{9(r^2-1)}{2\sqrt{25-r^2}}<0.014.
$$

The return multiplier $\alpha(p)$ and the leakage length $l=\sqrt{1-|\alpha|^2}$ of [the matched circuit](Match.md) satisfy
$$
 |\alpha-1|^2+l^2\le\ell^2 .
$$
To prove this, use the canonical real two-rail matrix with first column $(\sin\theta,\cos\theta)$ and second column $(-\cos\theta,\sin\theta)$ with $\theta=\arcsin(r/5)$. The scalar recursion of Match applies exactly and gives the same accepted scalar and leakage length. Apply the same constant phase correction on the first output. At the initial angle $\arcsin(1/5)$ its output column is $(1,0)$. Each call or inverse has derivative norm one with respect to $\theta$, so the nine-call column changes by at most $\ell$.

Compare the full device to the block unitary
$$
 B(q)=s\exp H_s(q)\ \oplus\ \mathrm{polar}(D(k_s+q))
$$
where $D$ is the six-state complement after calibration. The first-order expansions of $-JA$ and $s\exp H_s$ agree, with second directional derivatives bounded by one for each. For the first bound each coordinate term has second derivative norm at most its squared direction component, and the squares sum to one. Normalizing $-JA$ cannot increase its distance from the unit quaternion comparator since $r\ge1$. The upper-block discrepancy is therefore at most $h^2+|\alpha-1|$. Each off-diagonal block has norm $l$, by unitarity, and the lower block differs from its polar unitary by $1-|\alpha|\le l^2$. In bounding the diagonal discrepancy one can use $1-|\alpha|\le|1-\alpha|$. The norm of the off-diagonal part alone is the maximum of its two block norms. Together

```math
 \|U-B\|\le h^2+|\alpha-1|+l\le h^2+\sqrt2\,\ell<h^2+0.020 .
```

The two errors share one column norm budget. Summing two separate bounds of 0.014 would be insufficient for the claimed tolerance.

The complement of $B$ remains at distance at least $\sqrt2-9h-0.014^2>3h$ from $s$. On the boundary the two chosen eigenvalues have separation $2\sin h$. Because $`h^2+0.020+0.08<h-h^3/6\le\sin h`$, an unknown continuous unitary within **0.08 in uniform operator norm**, up to one constant phase for the entire family, retains the two boundary charges. The two-band cluster also stays isolated throughout the ball. Its ideal eigenvalues are within $h$ of $s$, the complement is farther than $3h$ away and the total perturbation is strictly below $h$. A circle of radius $2h$ separates them. Thus each ball must contain at least one crossing of this pair.

## From a finite room to a whole-family bound

The model must be fixed, unitary on exactly eight labels, and known to have Fourier support $`\|n\|_1\le9`$ for all entries, as follows from nine one-axis calls in the target. A side-19 periodic cube separates the $M=1+\sum_{j=1}^9(4j^2+2)=1159$ allowed arrivals. The shell count follows by counting one, two and three nonzero coordinates separately. Prepare a localized source and a normalized maximally entangled input with a reference of dimension eight. Compare the **entire** output with the ideal full device by reversing the ideal step and projecting onto the initial state. The overlap-squared $p$ obeys, for a constant choice of relative phase,

```math
 \sup_k\|U(k)-V(k)\|^2\le 16 M(1-\sqrt p).
```

This is [the finite-column estimate](Room.md) applied to all eight inputs, including the otherwise hidden rails. If either certified property fails, then
$$
 p\le p_0=\left(1-\frac{0.08^2}{16M}\right)^2=0.9999993097499\ldots .
$$
This small statistical separation makes simple repetition expensive.

## A coherent comparison using a finite list of lengths

Use amplitude amplification with the standard two reflections, about the initial state and the candidate comparison output. The latter uses the comparison and its inverse, so inverse access is an explicit extra assumption. Put $\cos^2\theta=p$, $0\le\theta\le\pi/2$. Starting in the comparison output, after $j$ pairs of reflections the probability of missing the initial state is $\sin^2((2j+1)\theta)$, by the rotation through twice the angle between the two reflecting lines. This is the random-length technique of [Boyer, Brassard, Høyer and Tapp](https://arxiv.org/abs/quant-ph/9605034) applied to the comparison.

Choose $j$ uniformly in $0,\ldots,m-1$, $m=625$, afresh per trial. Averaging the finite cosine series gives
$$
 \bar e=\frac12-\frac{\sin(4m\theta)}{4m\sin(2\theta)} .
$$
Whenever $p\le p_0$ this is at least $1/4$. Up to $\pi/4$ use $\sin(2\theta)\ge2\sqrt{p_0(1-p_0)}>1/m$. Above $\pi/4$ put $\phi=\pi/2-\theta$. For $\phi\ge\pi/(4m)$ concavity gives $\sin(2\phi)\ge4\phi/\pi\ge1/m$. For smaller positive $\phi$ the numerator is nonpositive. At $\theta=\pi/2$ every trial misses.

**Decision.** Use 17 independent amplified trials and require 17 returns. Allow absolute probability error $0.0005$ for a whole amplified trial, including reflections, randomization, initialization and measurement. The probability of declaring the property when it fails is at most $(0.75+0.0005)^{17}<0.00761$. The probability of a declaration for the ideal target exceeds $0.99153$ with that noise allowance. A failure to pass is inconclusive. The comparison requires at most $17(2m-1)=21,233$ candidate forward or inverse uses, with expected 10,625 if all trials run, plus the known inverse or forward target and other controls. A whole-trial accuracy of this size over long coherent sequences is a demanding premise. There is no claim of present hardware feasibility.

All of this certifies features of the continuously labeled family **given the specified support and coherent access**. A large periodic box alone does not prove these conditions. The [alias counterexample](Room.md) explains why. The confidence calculation is independent of the [numerical eigenline replay](flux.txt).
