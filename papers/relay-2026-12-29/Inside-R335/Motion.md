# A signal that makes three readings agree on a scale

**R335 · A proposed interacting mechanism** · [Interactive model](index.html) · [Test by deadline](Deadline.md) · [Driver](feedback.py) · [Results](feedback.txt) · [Lean](Feedback.lean) · [Guide](README.md)

A recorder can always look up the angular prediction if someone gives it the three settings. That explains little. Here three channels communicate one complex residual per tick. They never receive a target angle or a probability table. A rule fixed in advance generates the tangent case $I=1$ of the R334 law. The rule also predicts the approach to that law, where mechanisms with identical long-run statistics can disagree.

This is a constructed classical system. It has post-setting interactions, a shared timing convention and circular phase coordinates. The [isolated-apparatus restrictions](Scales.md) explain why its communication matters.

## 1. What has to be built

Give ports A, B, C independently calibrated positive gains $a,b,c$. Each port supplies the same gain to its two incident channels. Add the two contributions in phase. The cyclic channel strengths AB, BC, CA, normalized by their total, are

$$
(\ell_0,\ell_1,\ell_2)=\frac{(a+b,b+c,c+a)}{2(a+b+c)}.
$$

They sum to one and each is strictly less than half. Absolute units cancel. In unnormalized hardware the feedback path needs the ratio of a complex sum to a positive total. This is a real resource.

Give each channel a distinct unit phase $z_i$. At a tick the bus returns $P=\sum_i\ell_i z_i$. Apply the same rule to each phase simultaneously,

$$
p=P/2,\qquad z_i^+=\frac{z_i-p}{1-\bar p z_i}.
$$

Indices run modulo three. Form channel signals $f_i=\ell_i z_i$. Each port subtracts the signal leaving it from the one arriving and divides by three, giving $r_i=(f_{i-1}-f_i)/3$. Choose a fresh common phase $\phi$ uniformly on a full turn independently of the dials. Each port reports the real part of $e^{i\phi}r_i$. Equivalently apply the common rotation at launch. The update commutes with rotations.

The only numerical operations in a tick are a sum, scalar rescaling, conjugation, multiplication, subtraction and division. The implementation renormalizes unit phases to suppress floating-point drift. The readout uses an ideal uniform phase. No continuum of phases or noiseless complex arithmetic follows from a finite record axiom.

## 2. Why the feedback settles

All three phases remain distinct on the unit circle. The [disk calculation](Feedback.lean) gives

```math
|z_i^+-z_j^+|=\frac{|z_i-z_j|(1-|p|^2)}{|1-\bar p z_i|\,|1-\bar p z_j|}.
```

For the remaining index $k$ let $w_{ij}=1-2\ell_k>0$. The three weights sum to one. Those incident on $i$ sum to $2\ell_i$. Define a scalar that increases as collisions become less favourable,

```math
H=\sum_{i<j}w_{ij}\log(|z_i-z_j|/2)\le0.
```

Put $s=|P|^2<1$. The chord calculation, concavity of the logarithm and $\sum_i\ell_i|1-\bar p z_i|^2=1-3s/4$ yield

$$
H^+-H=\log(1-s/4)-\sum_i\ell_i\log|1-\bar p z_i|^2
\ \ge\ \log\frac{1-s/4}{1-3s/4}\ \ge\ s/2.
$$

Thus $\sum_{n\ge0}|P_n|^2\le-2H_0$. Also $P^+=p+\bar p\sum_i\ell_i z_i z_i^+$ by rearranging the update, so $|P^+|\le|P|$. In particular

$$
|P_n|\le\sqrt{\frac{-2H_0}{n+1}}\longrightarrow0.
$$

The launch restriction matters. The phases $(1,-1,-1)$ at equal strengths remain stuck with $|P|=1/3$. The [replay](feedback.txt) keeps this failed control.

A geometric rate also holds at fixed positive gains and fixed distinct launch. Put $m=\min_{ij}w_{ij}$ and $D=16\ell_0\ell_1\ell_2\exp(2H_0/m)>0$. For clarity, rotate the phases so $P=R$ is real nonnegative. The weighted planar covariance $C$ of the three unit points has trace $1-R^2$. Its determinant is

```math
\det C=\ell_0\ell_1\ell_2\det(z_1-z_0,z_2-z_0)^2
=16\ell_0\ell_1\ell_2\prod_{i<j}(|z_i-z_j|/2)^2\ge D .
```

Here the planar determinant follows from the area of a triangle on a unit circle. The final step uses $`H_0\le H\le m\sum_{i<j}\log(|z_i-z_j|/2)`$. Hence $C_{yy}\ge D$ since $C_{xx}\le1$. For a unit complex number $z$ and real $p=R/2$,

```math
\left|\frac{1+zz^+}{2}\right|^2=1-\frac{(\mathrm{Im}\,z)^2}{|1-pz|^2}.
```

Average this identity and apply convexity of squared norm to the recurrence for $P^+$. Since $|1-pz|\le3/2$, it gives $|P^+|^2\le(1-4D/9)|P|^2$. The phase changes are bounded by $2|P|$ directly from the update, so the phases themselves converge. This bound can become extremely weak at unequal gains.

## 3. The angle appears at the readout

At every instant,

$$
r_{i+1}-r_i=f_i-P/3 .
$$

The directed differences close exactly. At balance their lengths equal $\ell_i$. Thus the three records form a triangle with sides proportional to $a+b,b+c,c+a$. A uniform projection makes a point the middle one precisely when the projections onto its two outgoing rays have opposite signs. The fraction of a full turn with this property is its interior angle divided by $\pi$. Opposite directions exchange the two polarities.

This produces the target law for **every positive triple**. It put the gain addition in at the beginning. It did not put in any triangle orientation, angular response, or probability-dependent feedback. The plane used here is the two-quadrature signal space of the device. A claim about the dimension or curvature of external space would need an additional physical argument.

### A bound at a finite deadline

Write $d_i=a_i/[2(a+b+c)]$ with $(a_0,a_1,a_2)=(a,b,c)$. Each observed difference length differs from $\ell_i$ by at most $|P|/3$. Taking half the sum of the two adjacent lengths minus half the opposite length gives effective gains differing from $d_i$ by at most $|P|/2$. If $\epsilon=|P|/(2\min d_i)<1$, the effective gains are positive, so the record triangle is nondegenerate.

For the predicted middle probability $U_i$ the half-angle formula is

$$
\tan(\pi U_i/2)=\sqrt{\frac{d_jd_k}{d_i(d_i+d_j+d_k)}}.
$$

The corresponding effective tangent changes by at most a factor $(1+\epsilon)/(1-\epsilon)$ in either direction. The derivative of $2\arctan(e^x)/\pi$ is at most $1/\pi$. Hence each middle probability differs from its limiting value by at most $\log((1+\epsilon)/(1-\epsilon))/\pi$. This bounds ideal model error from a measurable residual. It excludes errors of preparation, noise and detector timing.

Replacing the uniform phase by $N$ equally spaced phases also has a simple cost. The middle set is two open arcs, each with grid count differing from its uniform prediction by at most one. Thus the middle probability error rises by at most $2/N$ for a nondegenerate triangle with strict comparison. This alone does not discretize the feedback arithmetic.

## 4. A calibration before any rankings

Start at the three cube roots of unity $1,\omega,\omega^2$ in that order. Measure $P_0$ in the launch frame before feeding anything back. Then

$$
\ell_i=\frac{1+2\mathrm{Re}(P_0\bar z_i)}3,\qquad
\frac{a_i}{a+b+c}=1-2\ell_{i+1}.
$$

The first identity follows from pair dot products of $-1/2$. It determines both independent gain ratios from the two real components of one field reading. It assumes a phase reference and the prescribed launch. No rank observations enter it. Even the next complex reading is fixed,

$$
P_1=\frac{(1/2-|P_0|^2/4)P_0+(3/4-|P_0|^2/8)\bar P_0^2}{1-\bar P_0^3/8}.
$$

Multiply each update by the geometric sum through the squared term and use $z_i^3=1$ to check it. For a blind test measure port gains separately, check $P_0$, and reserve $P_1$, several deadlines, a previously unused triple and a common rescaling for prediction. The [deadline paper](Deadline.md) removes the need to observe even the field in an equal-pair check.

The [simulation](feedback.txt) measures ranks by cutting a turn at each change of order. It compares all six probabilities with the half-angle law only after running the feedback. At the same residual tolerance the inputs $(1,512,512)$ and $(512,1,1)$ take 9,426 and 5 ticks respectively from the symmetric launch. These are numerical stopping times in this model.

## 5. Which coefficient does one broadcast select?

Suppose each port can supply **one** phase to both incident channels. Combine the two contributions by adding their complex amplitudes and measuring the magnitude. If the unit phases at two ports are $u,v$ the squared strength is

$$
|au+bv|^2=a^2+b^2+2ab\mathrm{Re}(u\bar v).
$$

Ask for the same nonnegative coefficient $I$ on all three channels, as required in the R334 family. The three planar unit vectors have a Gram matrix with diagonal one and off-diagonal $I$. Its rank is at most two, so

$$
0=(1-I)^2(1+2I).
$$

**This architecture forces $I=1$.** All three phases agree. Dropping nonnegativity also permits $I=-1/2$ at a symmetric three-way separation. [Phase.lean](Phase.lean) checks this determinant, the alternatives and equality of the unit vectors. These port phases set channel magnitudes before the distinct feedback phases are launched.

There is a stability check. If the three cross terms differ from a common $I\in[0,1]$ by at most $\delta$, then $1-I\le2\delta$. Test the ideal Gram form on a unit null vector of the actual matrix. Its value is at least $1-I$, but the absolute perturbation is bounded by $`2\delta\sum_{i<j}|x_ix_j|\le2\delta`$. Thus a fitted common coefficient of $0.6$ would demand a discrepancy of at least $0.2$ somewhere under this hypothesis.

If separate channels can impose their own shifts before measuring the magnitude, a relative phase $\beta$ on each pair instead gives $I=\cos\beta$. This requires channel-specific freedom at nonzero $\beta\le\pi/2$. Those three magnitudes still obey strict triangle inequalities because each is greater than either of its endpoint gains and no greater than their sum. The feedback proof applies to their normalized values. The update alone therefore leaves a family. One common phase per port, coherent addition and a common nonnegative coefficient are the additional physical restrictions that select the tangent case.

## 6. Related work and limits

The method belongs to a known mathematical family. Phase dynamics on Möbius orbits and their hyperbolic description occur in [Chen, Engelbrecht and Mirollo](https://arxiv.org/abs/1707.00713) and their [weighted generalization](https://arxiv.org/abs/1811.04427). Using a Möbius transformation to close a weighted polygon is central to [Cantarella and Schumacher's CoBarS](https://epubs.siam.org/doi/abs/10.1137/23M1620740). The hyperbolic disk here describes signal transformations. It is no evidence for spatial curvature. We make no priority claim for these methods.

The particular link under test is between an interacting feedback rule, independent gain calibration, rank records and a change in which isolated mechanisms could imitate those records at successive deadlines. The next physical test is to lock the parameters before observing any rankings and measure multiple deadlines. For now the source, gain law, signal exchange, shared clock and uniform phase remain supplied. Neither experimental confirmation nor a deduction of this architecture from the programme's basic law is claimed.
