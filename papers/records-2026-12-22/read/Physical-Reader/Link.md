[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Link.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The two-cluster challenge at a fixed tolerance

[Noisy reader test](Survival.md) · [Arithmetic and trajectory replay](../../collection/Physical-Reader/survival.py)

Adapted from the 20 December project paper *When does a physical link need one bit?*, sections 1 through 6. This excerpt is restricted to the tolerance used in the new calculation. Only the introductory cross-references and scope wording have been adjusted.

Two rigid translating groups of three tilting elements face a finite outward pull. Test the gap **increase** from its starting value. The link fails as soon as the increase is at least $1.60\times10^{-6}$ in these dimensionless units. This chosen value lies in the intermediate region where one advance distinction suffices and every blind preparation fails at least one of two challenges. The inward hard stop is separate from this failure test. The following equations define the model here.

## 1. What is allowed

Number the elements in each group from the facing end out. Their internal spacing is $d_c=\log(4/3)$. Let $c=(1,3/4,9/16)$ and $C=\sum c_i=37/16$. The initial facing gap is $g_0=\log256$ and its hard lower limit is $d_c$. The internal interaction matrix $A$ has zero diagonal and entries $(3/4)^{|i-j|}$ off the diagonal. The intergroup weights are $\kappa c_i c_j$, with $\kappa=e^{-g}$. These follow from exponential decay with distance in the same medium.

The right group starts with tangent tilts $p_{Ri}=b r_i$, where $b=\pm1$ and every $r_i\in[0.16,0.5]$. The two trials have the same magnitudes. The left group may be prepared with **any** three $p_{Li}\in[-0.5,0.5]$. All $y$ start at zero. A blind preparation has to be identical for both $b$. The prior sign could be a cue received by both groups before separation. No one has to place a comparator between them. During the trial each group feels the other through the medium. Even the blind preparation is allowed this ongoing interaction.

A guaranteed strategy must work for both signs. Each distinct advance message selects one left preparation. No later control, alternative gap, change of material, extra force, latch or side channel is allowed. Uncertainty about the sign is the only information restriction. A lucky guess or a common initial condition correlated with the sign would change the question. The latter is already an advance physical record under this definition.

## 2. The same signed interaction, with translation constrained

Take $X=1$, $F=0$, $p_i=\tan\theta_i$. In either group $G$, with the other denoted by $K$, the equations are

```math
\begin{aligned}
\dot p_{Gi}&=2y_{Gi}(1-p_{Gi}^2)-2(1+y_{Gi}^2)p_{Gi},\\
\dot y_{Gi}&=\frac{2p_{Gi}}{1+p_{Gi}^2}
-\left(3+\frac{2p_{Gi}^2}{1+p_{Gi}^2}\right)y_{Gi}
+(Ay_G)_i+\kappa c_i(c\cdot y_K).
\end{aligned}
```

These follow by differentiating the energy in the original assembly model in angle and transverse displacement, with the extra term $-\kappa(c\cdot y_L)(c\cdot y_R)$. There is a drift of $4\times10^{-6}$ per element outwards in each group during $0\le t\le T=1/4$. Projection onto translation takes the mean of the three velocities. Internal forces cancel. Before reaching the hard minimum,

$$
\dot g=8\times10^{-6}\mathbf1_{[0,T]}-\frac23\kappa(c\cdot y_L)(c\cdot y_R).
$$

At the minimum replace negative gap speed with zero. When scoring a first failure we can continue the mathematical trajectory through the failure boundary to make comparisons. At release all intergroup forces are zero. Opposite tilts of the same magnitude, with $y=0$, also have equal initial energy. The effect has to develop through motion.

## 3. A short-time bound for every initial tilt

While $1/260\le\kappa\le1/250$, the interval $|p_i|\le1/2$ is invariant since the upper rate is $1.5y-1-y^2<0$ and the lower one points in by reflection. For $Y=\max |y_i|$, the input magnitude is at most $0.8$ and the row sum is at most $1.5+C/250<3$. Hence $Y\le0.8t\le0.2$ up to $T$. It follows that

$$
|g-g_0|\le8\times10^{-6}T+\frac{2 C^2(0.8)^2}{9\cdot250}T^3
<0.00006.
$$

This is strictly inside the proposed range of $\kappa$ and precludes a first exit. The same estimate with the interaction opposing the pull gives

$$
g(t)-g_0\ \ge\ 8\times10^{-6}t-\frac{2 C^2(0.8)^2}{9\cdot250}t^3.
$$

At $t=0.03$ this exceeds $0.15\times10^{-6}$. No information can overcome that initial delay within the allowed class.

## 4. One advance sign is sufficient

Set the left tilts to the same sign as the right, each magnitude in $[0.16,0.5]$. Multiply both $p,y$ by $b$ for analysis. The nonnegative cone is invariant by evaluating each rate at zero. During the pulse,

$$
p_i\ge0.16 e^{-2.5t},\qquad
\dot y_i\ge1.6p_i-3.4y_i,\qquad
y_i\ge0.256t e^{-3.4t}\ge0.10t .
$$

The first inequality uses $|y|\le0.2$. The last uses $t\le1/4$. Therefore

$$
g(t)-g_0\le8\times10^{-6}t-\frac{2 C^2(0.10)^2}{9\cdot260}t^3
<1.30\times10^{-6}.
$$

The cubic reaches its maximum near $0.242$, below $1.289\times10^{-6}$. After the outward pulse the nonnegative cone still holds, and the gap cannot increase. The angular interval is invariant for every $y$, and displacement growth is at most linear in the displacement norm, giving continuation on every finite interval. The short-time bound $|y|\le0.2$ is no longer needed.

For an initially blank left group all six aligned coordinates also remain nonnegative after the same change of sign. This only gives $g-g_0\le8\times10^{-6}T=2\times10^{-6}$, sufficient for the largest tolerance in the original analysis. The right group can start to influence a blank left group. We have explicitly allowed that possibility.

## 5. No single left preparation can protect both trials in the middle range (including the specified tolerance)

Keep an arbitrary fixed left preparation. Multiply just the right coordinates by $b$. This makes the two initial states identical and puts $b$ on both cross interactions and on the gap interaction. Let $E$ be the largest absolute difference between the transformed trials over all twelve $p,y$ coordinates.

Within either group the largest row sum of the Jacobian, using the signed diagonal and absolute off-diagonal terms, is at most 1. For the angular equation the diagonal is at most $-1.6$ and the off-diagonal magnitude at most $2.4$. For the displacement equation the diagonal is at most $-3$, the tilt derivative magnitude at most $2.4$ and the internal neighbour sum at most $1.5$. These estimates hold on the convex box in §3. Take a coordinate attaining $E$, multiply its difference equation by the sign of that difference, and integrate the Jacobian on the segment between the states. Bounding the two cross terms individually gives

$$
E'\le E+2(C/250)(0.8)t=E+0.0148t,\qquad
E(0)=0,\qquad E\le0.0148e^{1/4}t^2/2<0.01t^2
$$

for positive times, with the derivative inequality almost everywhere. Also $|\kappa_+-\kappa_-|\le0.00012/250=4.8\times10^{-7}$ by the mean value theorem.

In the average of the gap equations the two signed products subtract. Expand the difference by changing one factor at a time. The magnitude of the integrated correction to the common drift is at most

$$
\frac{C^2}{3}\int_0^{1/4}
\left[(4.8\times10^{-7})(0.8t)^2+\frac{2}{250}(0.8t)(0.01t^2)\right]dt
<1.15\times10^{-7}.
$$

Hence the average final opening is greater than $1.885\times10^{-6}$. At least one trial fails for every $L$ in the middle range. This proves necessity against even a mixture of tilts chosen in advance. Under fair signs, any independent randomized mixture of blind preparations succeeds with probability at most one half. Matching one chosen sign attains that bound. Sending the sign secures both outcomes by §4.

## 6. The causal comparison and its limits

At $L=1.6\times10^{-6}$ flip all three stored signs on the left at fixed magnitudes. For a fixed challenge the matched state passes, and its reversal must fail by §5 because that preparation passes the opposite challenge. Holding all transverse motion at zero destroys the benefit and gives opening $2\times10^{-6}$. Reinstating the matched preparation and permitting motion restores success. These are interventions on a mechanical model. They demonstrate dependence on the signed record, with an outcome distinct from the survival of that sign.

Aligned starts are accessible under supplied controls. For example, at fixed positions and $X=1$ hold $b y_i=0.4$ with initially neutral angles. While $0\le b p_i\le0.16$ its rate is at least $0.8(1-0.16^2)-2.32(0.16)>0.408$. Within 0.4 time units the target interval is reached and its upper face points inward. Reset the displacements before release. The clamp and the two translating frames are external apparatus. The analysis does not prove an unassisted transition from a planetary forcing to this preparation.

A passive brace would be a serious alternative in a broader class. Nor does a reading of this small dimensionless opening give a physical tolerance until a length scale, noise and allowed errors are measured. The useful advance is that a prior sign becomes indispensable across an explicitly broad family of possible initial tilts even while the other group's sign can be sensed during the test. No biological identity, human feeling or universal need for this mechanism follows.

