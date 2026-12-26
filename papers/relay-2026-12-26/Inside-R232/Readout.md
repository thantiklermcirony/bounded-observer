# A clock with 75 two-level tags

**Daniel John Murray · The Bounded Observer · R232 · A finite measurement protocol**

[Overview](README.md) · [Four-window theorem](Four.md) · [Code](readout.py) · [Checked values](readout.txt)

## 1 · Encode the crossing without an external stopwatch

Use the material, windows and source assumptions in [Four](Four.md). For mark $j$ write $a=31j/32$, $d=33j/32$ for the window ends and $L=d-a$. These letters refer to density here. Put $v=32(x-j)/j$ and

$$
 w_j(x)=\frac{35}j(1-v^2)^3\quad (|v|\le1),\qquad w_j(x)=0\quad (|v|>1).
$$

The weight is nonnegative, twice continuously differentiable and integrates to one. Use independent two-level registers on a comoving carrier. Each has a projector $P$ on its second state and Hamiltonian term

```math
 \Delta_{ji}(x)(P-I/2),\qquad
 \Delta_{ji}(x)=3H_*\,\pi\,2^i\,x\sqrt{Y(x)}\,w_j(x),\qquad -K_j\le i\le8.
```

Add these terms to the carrier rest energy $m(1+x/576)I$. The integer $K_j$ counts coarse settings and is unrelated to spatial curvature $K$. Prepare each tag before the crossing in $(|0\rangle+|1\rangle)/\sqrt2$. The Hamiltonians commute. Apart from a common phase the final state has relative phase $`-\pi\,2^i M_j`$ since $`d\tau=-dx/(3H_*x\sqrt y)`$. The gaps vanish after the crossing. Choose the final measurement basis by using the reference phase $`-\pi\,2^i`$ for its pass state. This tests a prediction that was built into the apparatus design. No trial-specific adjustment is made.

**Backreaction convention.** Take the gravitational source to be the homogeneous mean energy and its thermodynamic pressure. Each register has $\langle P-I/2\rangle=0$ throughout. Its density derivative term has zero mean too. Thus the carrier material gravitates exactly as specified in [Four](Four.md). One may repeat this cell uniformly throughout the ideal fluid and read a single local register bank. The model posits a continuous density on which local level splittings depend. It does not derive such a medium or replace the fluid by 75 particles.

As a scale check, choosing $`H_*/m=10^{-11}`$ gives each $\Delta_{ji}/m<10^{-4}$ because $\sqrt{Y(d)}<100$, $x\le33j/32$ and $w_j\le35/j$. Even the sum of all maximum absolute shifts stays below $0.004m$. This checks positivity of every instantaneous level. We have not assumed Einstein equations separately in the branches of a superposition. The model excludes branch-dependent metrics, decoherence beyond the stated error model and the costs of preparing and reading the apparatus. The 75 count covers stored two-level systems in one bank only.

## 2 · A bound on the number of windings

A clock with one phase cannot tell $M=1$ from $M=3$ at setting $i=0$. A finite set of dyadic phases still repeats. The missing step is a uniform bound on $M$ for the **whole** comparison class. No minimum Hubble rate is given.

Let $z=y^{3/4}$ and $h=(a/25)^{3/4}$. In the region $z\le h$, the numerator in (2) of [Four](Four.md) is at most $9a/25-4a/5\le-2a/5$. Therefore

$$
 \sigma z''\le -c z^{-5/3},\qquad c=\frac{a}{180d^2}.
$$

For any $`0<r\le h`$, each component of $`\{z<r\}`$ in the window has length at most $C r^{4/3}$ with $C=\sqrt{8/c}$. In fact the magnitude of curvature there is at least $cr^{-5/3}$ with fixed sign. At the midpoint of any subinterval of length $\ell$ inside the component, the deviation from the endpoint chord is at least $cr^{-5/3}\ell^2/8$ by subtracting a quadratic. All three values are in $(0,r)$, proving the bound by taking limits.

For positive $\beta$, strict concavity below $r$ leaves no component with both ends at height $r$. There are at most two components touching the edges. For negative $\beta$, suppose two points below $r$ are separated by a point at or above $r$. The maximum between them is interior. There $z''\le0$, so (2) requires $y\ge(4/5)a/9>2a/25$. The maximum therefore exceeds $r+a^{3/4}/20$. But $z''\ge-(5/12)a^{-9/4}$ on the entire window. The greatest possible excess above the chord is at most $`(5/12)a^{-9/4}L^2/8<a^{3/4}/20`$ since $L=2a/31$ and $a\ge31/32$. This contradiction leaves at most one component. In either case

```math
 |\{z<r\}|\le 2C r^{4/3}.
```

For $r_0=(L/(2C))^{3/4}\le h$, integrate the distribution of sublevel lengths to obtain

```math
 \begin{aligned}
 \int_a^d z^{-2/3}dx
 &\le Lr_0^{-2/3}+\frac23\int_0^{r_0}r^{-5/3}|\{z<r\}|\,dr\\
 &\le Lr_0^{-2/3}+2C r_0^{2/3}=2\sqrt{2CL},\\
 M_j&\le (35/j)\sqrt{Y(d)}\,2\sqrt{2CL}.
 \end{aligned}
```

All fourth powers of the final bounds are rational. This step is what prevents a very slow crossing from disguising itself as a fast one in every register.

| Mark | Upper bound rounded up | $K_j$ | Tags |
|---:|---:|---:|---:|
| 1 | 159 | 8 | 17 |
| 10 | 285 | 9 | 18 |
| 100 | 545 | 10 | 19 |
| 2000 | 2269 | 12 | 21 |

## 3 · Probability of a misleading record

Accept the reference only when every tag passes. Ideal independent tags pass with certainty on the exact reference. For a trial the theorem supplies at least one discrepant mark. Set $D=|M_j-1|$, $k=K_j$ and $`t=\pi D/(2\,2^k)`$. Then $`1/32<D\le2^k`$ and $`0<t\le\pi/2`$. The probability of passing just this mark is

$$
 \left(\prod_{\ell=0}^{k+8}\cos(2^\ell t)\right)^2
 =\left(\frac{\sin(2^{k+9}t)}{2^{k+9}\sin t}\right)^2
 \le \frac{1}{(512D)^2}\le \frac1{256}.
$$

The identity is repeated angle doubling. The bound uses $\sin t\ge2t/\pi$. Passing all marks is at most as likely. Lean checks this product bound for every nonnegative integer $k$. The settings are sufficient. No claim of optimality is necessary.

For a specific error budget suppose the absolute accumulated relative-phase error including basis setting is at most $10^{-3}$ radians per tag. Conditional on those offsets, take product measurements of a product state. Allow any additional bit errors of marginal probability at most $10^{-5}$, with arbitrary correlations. The amplitude product for the discrepant mark changes by at most $21(10^{-3})/2$ by telescoping and the Lipschitz bound on cosine. A union bound on bit flips gives

$$
 P(\text{false pass})\le (1/16+0.0105)^2+75\cdot10^{-5}=0.006079 .
$$

For the reference the false rejection bound is $75[(10^{-3}/2)^2+10^{-5}]=0.00076875$. Both are worst-case **model probabilities**. The absolute phase tolerance can require very precise calibration over many windings. A relative tolerance of $10^{-3}$ would not justify this bound. The model gives no laboratory guarantee of these error rates.

## 4 · Failure controls

* If the crossing fails to complete, the initial state was unknown, or tags cannot be read, report no valid result. Silence is never an Einstein verdict.
* Without a winding bound, $M=1+2^{k+1}$ fools all settings for that mark exactly. This is an alias of the measurement map. We do not claim that such a crossing satisfies the field equations.
* A rejected reference indicates disagreement with the full model including calibration, detector, symmetry and source assumptions. Many physical changes besides a quadratic correction can cause disagreement.
* The [smaller-coupling example](Limits.md) passes every tag even with exact readings. The test makes no universal claim about gravity.
