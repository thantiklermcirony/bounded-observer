# Can the record itself reject the proposed energy law?

**Daniel John Murray · The Bounded Observer · R199 · Three paired readings inside the soft theorem's range**

[Guide](README.md) · [Field record](Recoil.md) · [Energy bounds](Witness.md) · [Exact interval calculation](velocity.py) · [Numbers](velocity.txt) · [Formal steps](Velocity.lean)

**Yes in this model.** There is one interacting spinless Hamiltonian in which the very field that records the charge's motion also supplies a way to rule out every massive square-root law with constant drift and positive spatial matrix. This test concerns *the lowest energy of the momentum sector*. It uses six velocity preparations at three momentum magnitudes, all less than one. Each preparation may require many repeats. The claim is about a mathematical model. No measurements on actual electrons enter.

## 1 · Pin the velocity without prescribing it

Use the Hamiltonian of [Witness](Witness.md), $M=K=1$ and $J=10^{-8}$ with a flat cutoff $\Lambda=2J$. This extreme choice makes the field's momentum fluctuations small at fixed dressing strength. It is a counterexample to a necessity claim. The bare particle is explicitly nonrelativistic. The constants have no proposed values for elementary particles in nature.

For a unit vector $n$ and $`0<p<1`$, let $w=n\cdot\nabla E(pn)$ wherever the true energy has a derivative. Use $b\in(0,1)$ as a comparison parameter. Recall

$$
 H_b=\mathrm{atanh}(b)/b,\quad
 s(b)=[1-(1-b^2)H_b]/2,\quad
 p_b=b+[(1+b^2)H_b-1]/(2b),\quad
 D(p,b)=pb-b^2/2-s(b).
$$

The square completion in [Witness, section 2](Witness.md) bounds the absolute energy from below by $D(p,b)$. Its coherent trial bounds the absolute energy from above by $D(p,b)+[(p-p_b)^2+J H_b]/2$. Use the *same* lower supporting line at neighboring momenta. The concavity of $E(P)-|P|^2/2$, an infimum of affine functions, gives the upper parabola for every real $t$. Hence

$$
 D(p,b)+tb \le E((p+t)n) \le E(pn)+tw+t^2/2 .
$$

The first inequality holds also for signed $p+t$ by using the same trial direction in the lower bound. Setting $t=b-w$ gives the central estimate

$$
 \boxed{\ (w-b)^2 \le (p-p_b)^2+J H_b\ }. \tag{1}
$$

The same argument with vector increments controls the full vector error from $bn$. No derivative of an approximate energy has been substituted for a derivative of the exact energy.

## 2 · Three small momentum intervals

Take either sign of the axis, using the same magnitude in each opposite pair. Allow $p$ to be **any differentiability radius within $10^{-6}$** of the stated center. Rotational invariance and local Lipschitz continuity give differentiability at almost every positive radius. For the field result use [Recoil, section 3](Recoil.md) at a common generic axis and three such radii. Full measure of the allowed choices follows by polar coordinates, reflection and finite intersection. This avoids assigning an almost-everywhere statement to any preselected exact point.

| Center of momentum interval | Comparison speed $b$ | Upper bound on $|w-b|$ |
|---:|---:|---:|
| 0.386693 | 0.23 | 0.000101 |
| 0.740794 | 0.43 | 0.000104 |
| 0.972218 | 0.55 | 0.000107 |

[Exact arithmetic](velocity.py) uses the positive series for $H_b$ with a geometric remainder. Everywhere in the chosen windows $|p-p_b|\le0.000002$ and $H_b<1.13$. Thus the common upper bound $0.00011$ in [Lean](Velocity.lean) follows.

## 3 · Why an arbitrary spatial matrix cannot rescue the fit

For a candidate $d\cdot P+\sqrt{m^2+P^TA P}$ write $q=n^T A n>0$. Project the two signed velocities on the **same** axis and take half their difference. The drift drops out, leaving

$$
 s_p=\frac{q p}{\sqrt{m^2+q p^2}},\qquad
 Y=\frac{p^2}{s_p^2}=\left(\frac m q\right)^2+\frac1q X,\qquad X=p^2 .
$$

If this model agreed with the six true projected velocities to within **0.00009 each**, all three $s_p$ would lie within $0.00020$ of the respective comparison speeds. Each allowed band gives an interval for $X$ and $Y$. We need only these one-sided consequences.

| Pair | Squared momentum $X$ | Transformed velocity $Y$ |
|---|---:|---:|
| First | at most 0.14954 | at least 2.8217 |
| Second | at least 0.54877 | at most 2.9708 |
| Third | at most 0.94522 | at least 3.1223 |

A line with positive slope through the first two allowed regions must have slope at most $0.37347$. Through the last two it must have slope at least $0.38214$. One line cannot do both. This excludes even a separate fitted speed along this single axis. Changing the other entries of the matrix cannot help. The exclusions in [Witness](Witness.md) also hold at this smaller $J$.

## 4 · How the field could carry the test

At the allowed preparations the occupation law on the specified shrinking shell approaches a coherent Poisson law with angular intensity proportional to

$$
 \frac{|v|^2-(u\cdot v)^2}{(1-u\cdot v)^2},\qquad v=\nabla E(P).
$$

Opposite directions of equal acceptance recover $u\cdot v$ from the difference of the square roots divided by their sum. Looking directly along the motion is blind. For instance select two tilted viewing axes $u_\pm=(n\pm e)/\sqrt2$ with $e$ perpendicular to $n$ and unit length. Adding the two recovered projections and dividing by $\sqrt2$ gives $n\cdot v$. Those views are visible for all six preparations. This requires opposing bins for each view. For finite apertures use a bound on the ratio of integrated counts.

For each direction in a bin suppose $l\le u\cdot v\le h$ with $`-1<l\le h<1`$. The ratio of forward to mirrored intensity lies between $[(1+l)/(1-l)]^2$ and $[(1+h)/(1-h)]^2$. Integrate the two inequalities against the same acceptance and invert the monotone map. This preserves the interval when the denominator is positive. Shrinking the bin then suffices. For fixed visible bins the shell approximation controls the square roots of the true means as in [Recoil](Recoil.md). Use finitely many preparations, first fixing bins, then making the approximation error small, then estimating means with enough independent preparations. For example if all six projection errors are bounded by $0.00004$, no fit can also match all six estimates within $0.00005$ by the triangle inequality.

This is an existence argument for the specified field measurement. There is no uniform finite apparatus budget in the proof. Neither the necessary conditioning of the momentum sector nor collection of the charge-relative field is provided by a far-away photon camera. [Inclusive](Inclusive.md) addresses a distinct radiation experiment. The conditional bridge established here uses the same Hamiltonian on both sides, and shows why obtaining the correct internal record is insufficient to explain the relativistic particle law.
