# Can a laboratory at rest determine the energy of moving fields?

**R170 · A comparison principle on a bounded set** · [Guide](README.md) · [Lean](RestTest.lean) · [Numerical controls](rest.py) · [Output](rest.txt)

A second route needs no unlimited load range, no payment assumption and no traveling wave measurements. It needs much stronger data at rest than a vacuum test. The result applies to the **whole energy**, including interactions. Once the flux identity is in place, the largest energy discrepancy can be found at zero momentum.

## 1. Statement and scope

Fix all undifferentiated fields. Write $E$ for a reference energy and $F$ for a candidate, with the same energy convention and additive calibration. Take a nonempty compact sublevel $`S=\{x:E(x)\le R\}`$ with $E\ge0$ there. Assume differentiability on a neighborhood. Let $j$ be the measured momentum map and assume

$$
 j(DF(x))=j(DE(x))=j(x).
$$

In [Fields](Fields.md) we use the same calibrated components on gradients and states. The proof only needs a nonnegative function $J$ on derivatives with $J(a u)=a^2 J(u)$ and $J(DF)=J(DE)$. Take $`J(u)=\|j(u)\|`$ for quadratic vector momentum, using any norm. Define the rest set $Z$ by $J(DE)=0$ inside $S$. When using the full vector, **every component of total momentum vanishes**, with counterflows allowed. This is a condition on a homogeneous local state. It is stronger than cancellation of momentum between two remote laboratories.

**Comparison theorem.** An upper bound $F-E\le B$ on $Z$ holds everywhere in $S$. For a two-sided bound require also that $DF\ne-DE$ off $Z$. Then

$$
 \boxed{\sup_{x\in S}|F(x)-E(x)|=\sup_{x\in Z}|F(x)-E(x)|.} \tag{1}
$$

In particular exact rest agreement fixes the full energy. [RestTest.bound](RestTest.lean) proves the signed estimate. The same file proves the absolute bound and exact implication in RestTest.recover and RestTest.exact_rest. Set inclusion gives equality of suprema. For the physical model $Z$ contains the vacuum. The derivative condition rules out exact reversal of the energy response. The exact comparison with the family in [Fields](Fields.md) can dispense with even this condition as shown below.

## 2. Why moving states cannot hide a larger discrepancy

Choose a sign $s=\pm1$. If $s(F-E)$ exceeds its rest bound somewhere, choose a sufficiently small $a>0$ that $g=s(F-E)-aE$ still exceeds the bound at that point. By compactness it attains its maximum, necessarily outside $Z$. There $DE\ne0$. Every direction decreasing $E$ to first order must be non-increasing for $g$, since a short step is inside $S$.

It follows that $`Dg=c\,DE`$ for $c\ge0$. For example, add a small downhill direction to either sign of any vector in the kernel of $DE$ and take the limit. Thus $Dg$ vanishes on that kernel and the downhill inequality fixes the sign. The formal proof uses this argument in the form of a linear inequality, without a differentiability condition on the boundary of $S$.

Consequently $`DF=[1+s(a+c)]\,DE`$. Homogeneity and the nonzero common flux magnitude force this multiplier to be $1$ or $-1$. The tilt excludes $1$. On the upper side the multiplier is greater than one, so no further premise is needed. On the lower side use the stated exclusion of opposite derivatives. This proves (1). The entire argument uses one comparison surface in the full state space. It does not rely on a decomposition into active slices.

## 3. Exact rest data remove the sign premise for the field family

Take the normalized energy of [Fields](Fields.md), subtract its constant and call the result $E$. It is half the squared norm of a smooth triangular polynomial bijection $Y$ with smooth inverse, $Y(0)=0$ and $DY(0)=I$. Sublevels are compact images of closed balls under that inverse. The only critical point is zero. This includes the free reference $E=|x|^2/2$.

**Corollary.** Suppose $F$ is $C^2$ near a positive sublevel, has the same flux, and agrees with this $E$ wherever $j(x)=0$ in that sublevel. Then $F=E$ throughout. A proof follows.

1. The upper estimate gives $F-E\le0$. The vacuum is an interior maximum of the difference. Its first derivative is zero and its Hessian is negative semidefinite. Every coordinate axis contains only rest loads nearby since each momentum term is a product of distinct entries. Hence each diagonal entry of the difference Hessian vanishes. A semidefinite symmetric matrix of trace zero vanishes. Thus $D^2F(0)=D^2E(0)=I$.
2. Both derivatives are $x+o(|x|)$ near zero in these components. They cannot be opposite at a nonzero point sufficiently close to zero. Small reference sublevels lie within that neighborhood. The two-sided comparison now gives equality on a whole positive sublevel.
3. Take the supremum of levels through which equality holds. Equality holds there by continuity, approaching its boundary radially in the $Y$ coordinates. The derivatives agree there too by continuity from the interior. At positive levels $DE$ is nonzero. If the supremum were below $R$, compactness and continuity would exclude opposite derivatives on a slightly larger outer shell. The two-sided comparison would extend equality, a contradiction.

The continuation, regularity checks and identification with the physical field variables are written mathematics. The Lean result proves the comparison principle used in steps 1–3. The argument applies to **any** positive reference with the same local and sublevel properties and with a rest basis through zero.

## 4. A practical error statement and a limitation

Suppose the common-flux equation has a measured error

$$
 |J(DF)-J(DE)|\le\delta,
$$

and the energy discrepancy is at most $B$ throughout the near-rest band $J(DE)\le\eta$, with $0\le\delta<\eta$. Outside this band require that if $DF$ is proportional to $DE$, its proportionality factor is nonnegative. Then

$$
 |F(x)-E(x)|\le B+\left(1-\sqrt{1-\delta/\eta}\right)E(x).
$$

Indeed at a tilted maximum outside the band the multiplier lies between $\sqrt{1-\delta/\eta}$ and $\sqrt{1+\delta/\eta}$. Either deviation from one is bounded by the displayed coefficient. Choose any tilt larger than that coefficient, apply the proof in §2 and decrease the tilt to the coefficient. With a finite net covering the band to radius $h$, a certified Lipschitz bound $L$ for the discrepancy and reading error at most $u$, take $B$ as the largest absolute observed discrepancy plus $u+Lh$. Costs of such coverage may grow rapidly with dimension. This paragraph is an analytic bound. Small energy errors by themselves do not control Hessians or propagation speed without additional derivative bounds.

The radical example $F=\sqrt{(1+q^2)(1+k^2)}-1$ and $E=(q^2+k^2)/2$ have identical flux. For $E\le4$ the largest deficit is exactly two, attained at $(\sqrt8,0)$ or the swapped point and their negatives, since $F+1=\sqrt{1+2E+(qk)^2}$. The moving point $(2,2)$ instead agrees exactly. [The checks](rest.txt) include 6,437 rational points. The example agrees with the vacuum energy and the entire vacuum Hessian. It defeats an inference from those data alone.

## 5. The next physical question

What measured rule fixes the energy on the rest set? A fully charged standing field, two oppositely directed carriers in one volume and an empty cell are all compatible with zero total momentum. They need not cost the same. A common small-signal calibration only at zero leaves those costs undetermined. The question can now be addressed on a bounded set without presuming an answer about untested, arbitrarily large loads. A failure anywhere on that rest set is already a failure of the proposed full energy law in the chosen calibration.
