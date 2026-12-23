# What reaches one observer first?

**R72 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Quantum instrument](Quantum.md) · [Gravity and limits](Gravity.md) · [Failed detector](../Station/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Cone.lean) · [Compiler](Lean-log.txt)

**Result.** One observer at site zero can recover the arrival tick and one of four internal curvatures from a single one-sided disturbance. It can also report silence. The receiver has no input giving the launch distance, the speed within ±1%, or the first angular offset within ±30%. It knows the common launch protocol, the clock, the radial and angular units, and the four candidate laws. It needs two local quantities. The radial reading by itself has an exact ambiguity.

There are 61 valid reports, comprising 15 possible arrival times paired with four candidate laws, plus silence. An invalid reading is recorded separately. The [calculation](results.txt) bounds all 60 signal intervals and the [quantum argument](Quantum.md) gives a conditional probability of a wrong report below $10^{-15}$ with the specified resources. This probability describes the instrument in a model. It supplies no probability that the model describes nature.

## 1. Specify the experiment before interpreting its signals

Take 64 sites $i=-32,\ldots,31$ on a ring, with $h=1/64$, $t_n=1+nh$ for $0\le n\le16$. The two fields are a radius $u$ and angle $\phi$ on a real lift, with momenta $p,\ell$. The local internal line element in the measured chart is

$$
r_0^2(du^2+S(u)^2d\phi^2),\qquad r_0=1/4096,\quad
S''=-qS,\quad S(0)=0,\quad S'(0)=1 .
$$

For $q=1,0,-1,-2$ this gives $\sin u,u,\sinh u,\sinh(\sqrt2 u)/\sqrt2$. Sectional curvature is $q/r_0^2$ in the chart. The same spacetime coordinate grid is used throughout. The test concerns the cost of an angular change **in field space**.

The link action uses the potential

$$
V_{ij}=(u_i-u_j)^2/2+S(u_i)S(u_j)(1-\cos(\phi_i-\phi_j)).
$$

This is one choice. Its small-link quadratic term agrees with the line element. Higher terms and the grid do affect the experiment. Use a fixed seam offset when comparing site 31 with site −32. The seam never enters the measured past. For the global quantum device use the extensions and clipping in [Quantum](Quantum.md). They leave the central calculation below unchanged.

Set $1\le z\le1+2^{-136}$, the inverse momentum parameter in [Gravity](Gravity.md). At tick $n$, read at site zero, then kick with $B=zc_nt_n/h$ where $c_0=c_{16}=1/2$ and the other weights are one. Write $V$ for the sum of links. At each site

$$
P=p-B\partial_u V,\qquad L=\ell-B\partial_\phi V .
$$

For $n<16$ use $r=zh/(t_n+h/2)$ and split the drift into three shears

$$
w=u+rP/2,\quad \Phi=\phi+r L/S(w)^2,\qquad
J=P+r L^2 S'(w)/S(w)^3,\quad U=w+rJ/2.
$$

The next site state is $(U,\Phi,J,L)$. The angular shear uses the middle radius. Each drift is on site. The link kicks all read the same positions, so one update can bring information from at most one more site. Backwards induction restricts an observation at tick $k$ to sites $|i|\le k$ initially. The [Lean induction](Cone.lean) assumes the one-step property. The diagonal quantum gates obey it by the commutation argument in the next chapter.

## 2. How the observer subtracts its own motion

In each relevant incoming region take $u_0=0.15$, $p=v\in[5.94,6.06]$, $\ell=0$. The unperturbed angle is zero. For a signal, let $\phi_i=0$ on $|i|\le b$ and at $i=-(b+1)$, and $\phi_{b+1}=\alpha h$ where $1\le b\le15$ and $0.7\le\alpha\le1.3$. Here $b$ counts quiet neighbours on the launch side. Sites farther away may vary. The demonstration continues the ramp to the right. In the silent control, the whole past through site 16 on either side is quiet. The input is prepared at one known initial tick.

Define $H_k=\sum_{j=0}^{k-1}1/(64.5+j)$. Free radial motion is $u_0+zvH_k$. Every case has the same first two free ticks for a fixed $v,z$. A local prediction for radius at tick $k$ is

$$
\widehat u_k=u_0+(u_1-u_0)H_k/H_1.
$$

This eliminates both the unknown speed and the unknown time multiplier from free propagation. It uses no remote value. Measure the two signals in millionths

$$
X_k=10^6 z(\widehat u_k-u_k),\qquad
Y_k=10^6 z\phi_k .
$$

The common factor $z$ comes from the physical interaction. The apparatus does not have to know it. For $2\le k\le b$ both central signals are zero. At $k=b+1$ they obey $`0.5<X_k<30`$ and $`50<Y_k<7000`$. The decision rule is to select the first $X_k>0.25$, look up the row $b=k-1$ and compare

$$
R=10^6 X_k/Y_k^2
$$

with its four intervals. If there is no crossing, report silence. A reading outside all four intervals at a crossing is a failed test. After the first crossing the later signals may be arbitrary.

## 3. A calculation along a single path

At each step on the leading edge a previously undisturbed site has one changed neighbour. All other inputs to that site are free. Write the free radius as $u$, the neighbour's radius as $u-\alpha^2 d$ and its angle as $\alpha y$. Initially $d=0,y=h$. With $A=S(u-\alpha^2d)$ put

```math
D=B\left[d+S'(u)A\,\frac{1-\cos(\alpha y)}{\alpha^2}\right],
\qquad L_* = B S(u) A\,\frac{\sin(\alpha y)}{\alpha}.
```

The new site gets $P=v-\alpha^2D$ and $`L=\alpha L_*`$. Put $w=u+rP/2$. Before moving to the next inward site update

```math
d'=rD-\frac{r^2 L_*^2 S'(w)}{2S(w)^3},\qquad
y'=\frac{rL_*}{S(w)^2},\qquad u'=u+rv .
```

The same formulas apply on arrival. Substitution gives

$$
X=10^6 z\alpha^2d',\qquad Y=10^6 z\alpha y',\qquad
R=\frac{d'}{z(y')^2}.
$$

The explicit amplitude powers cancel. The functions $d',y'$ still depend on amplitude. The whole interval calculation is necessary. For $|\alpha y|<0.025$, the two normalized trigonometric factors are enclosed by $y^2[1-(\alpha y)^2/12,1]/2$ and $y[1-(\alpha y)^2/6,1]$ from the alternating series. Recursion uses 128 equal speed intervals, the entire amplitude interval at once, and ball arithmetic at 160 bits. The code checks the small-angle and chart conditions on every step. The output includes the effects of $|\Delta X|\le0.0005$ and $|\Delta Y|\le0.02$ by multiplying the ratio by $(1+\Delta X/X)/(1+\Delta Y/Y)^2$. The [intervals](results.txt) have more than $0.008$ clearance between adjacent labels in every row after outward rounding. Rows can overlap one another. Arrival time matters.

## 4. Two ways to lose the information

When $b=1,v=6,z=1$, the radial response for $q=+1,\alpha=1$ is strictly between the two responses for $q=-2$ at amplitudes 0.96 and 1. Continuity gives an exact match with a change of less than 4%. A radial-only first reading cannot always identify the law. If equal disturbances arrive from opposite sides with opposite angles, the angular fluxes cancel at the receiver. Our division by the turn then fails. The [earlier detector](../Station/README.md) studies that case independently.

The result uses a prepared quiet region, a fixed grid and clock, a specified signal class, two calibrated coordinate responses and a four-way comparison. A fifth law can agree on these tests. In particular one can change the metric outside all sampled radii while leaving every central result unchanged. A [change in the update rule](../Limit/README.md) defeats both readings together. A second station recovers a distinction within that larger family. The next independent test is [specified here](../Test.md).
