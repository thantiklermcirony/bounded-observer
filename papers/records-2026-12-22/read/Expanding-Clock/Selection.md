[All studies](../../ORDER.md) · [Original source](../../collection/Expanding-Clock/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What selects the square root in the expanding clock?

[Chapter guide](README.md) · [Earlier two-clock comparison](../Clock-Sky/Sky.md) · [Local gravitational argument](../Common-Cone/Separation.md) · [Checks](../../collection/Expanding-Clock/selection.py) · [Numerical bounds](../../collection/Expanding-Clock/selection.txt)

Three energy levels suffice to **challenge** the proposed homogeneous gravitational generator. Repeating the test over a range of loads can identify the entire function on that range, under a regularity assumption. Two separate arguments say why that function might arise. One concerns how many amplitudes carry a conserved current. The other concerns whether small independent errors in short-range couplings can make an ordinary measurement diverge.

Both require extra physical premises. Simply saying that an observer is bounded leaves alternatives alive.

**The experimental target in the model.** Prepare energies in the ratio $1:4:16$. The square-root rule predicts that the second phase gap is twice the first. Section 2 gives numerical rejection margins and a gravitating one-bit meter whose settings work unchanged for four candidate laws. Section 5 predicts the sign of failure for whole classes of alternatives.

## 1. What is being selected?

Use the flat homogeneous sector and the chapter's normalized units. Put $v=a^3$ and $p=-p_v=-p_a/(3a^2)$. Assume a single canonical gravitational pair and a constraint
$$
 C=H_{\rm m}(a)-vG(p)=0.
$$
Every contribution to the matter energy, including the clock, enters $H_{\rm m}$. A homogeneous lapse multiplies $C$. Choose the orientation with $G'(p)>0$ on the positive branch, so $\dot v/v=G'(p)$ at unit lapse. Set $c=G(0)$ and suppose $G$ is even and $C^3$ at zero with $b=G''(0)/2>0$. Define $F(x)$ by $G(F(x))=c+x$, $F(0)=0$, on the increasing branch. Then
$$
 F(x)=\sqrt{x/b}+o(x)\quad(x\downarrow0),\qquad
 K_a=3a^2F(H_{\rm m}/a^3-c).
$$
The expansion follows from $G(p)=c+bp^2+o(|p|^3)$. The generator follows by solving the constraint for $-p_a$. We assume spectral functional calculus after this reduction when passing to quantum matter.

If $G=c+bp^2$, the calibration $b=3g/4$, $c=0$ gives $K_a=\sqrt{12aH_{\rm m}/g}$. Neither constant is selected by the shape tests below. A common canonical shift of momentum can be removed before imposing reflection symmetry. The [earlier local calculation](../Common-Cone/Separation.md) addresses far more general spatial fields with different assumptions. This paper stays in one homogeneous sector.

## 2. A phase test using only positive loads

Take a calibration run with a pressureless register of three total energies $E,4E,16E$, with $E>0$, and a uniform background $cv$ that cancels the calibrated offset. There are no other variable loads in this run. All three components gravitate. Between two **fixed** volumes $`0<v_i<v_f`$ take the energy labels to commute and remain constant. In units of the reduced Planck parameter $\eta$ a component of energy $E$ acquires phase factor $e^{-i\Phi(E)}$ with

```math
 \Phi(E)=\frac1\eta\int_{v_i}^{v_f} F(E/v)\,dv .
```

Test the combination
$$
 \boxed{D(E)=\Phi(16E)-3\Phi(4E)+2\Phi(E).} \tag{1}
$$
A common phase cancels. Two relative complex coherences suffice. For example with prepared phases removed put $z_{ij}=\exp[-i(\Phi_i-\Phi_j)]$ in order $E,4E,16E$. Then $z_{32}z_{12}^2=e^{-iD}$. Complex errors of at most $\delta$ in each of these two unit phasors, with estimates projected into the unit disk, cost at most $3\delta$ in the product by telescoping. Varying the phase setting on repeated preparations can estimate both quadratures. This assumes access to such preparations and readout with calibrated pulse phases. Extra energy during the interval or entanglement with other degrees of freedom can change (1).

**Identification theorem.** If $e^{-iD(E)}=1$ for every $`0<E\le E_*/16`$ at this one volume interval, then

```math
             F(x)=\sqrt{x/b}\quad(0\le x\le E_*/v_i).
```

The converse holds. One nonzero measured deviation beyond total uncertainty would rule out the combination of assumptions. One zero by itself gives no uniqueness.

**Proof.** Continuity and $D(0)=0$ remove the $2\pi$ ambiguity on the connected interval. Put $Q(s)=\eta\Phi(s^2)$ and $L(s)=Q(2s)-Q(s)$. Equation (1) says $L(2s)=2L(s)$. Since $Q(s)/s\to A=2(\sqrt{v_f}-\sqrt{v_i})/\sqrt b$, repeated halving gives $L(s)=As$ for $`s\le\sqrt{E_*}/2`$. Sum $L(s/2^j)$ for $j\ge1$ to obtain $Q(s)=As$ throughout $`[0,\sqrt{E_*}]`$.

It remains to undo the average over a nonzero interval. For $r(x)=F(x)-\sqrt{x/b}$ the last identity gives

```math
 0=\frac1E\int_{v_i}^{v_f}r(E/v)\,dv
   =\int_{E/v_f}^{E/v_i}\frac{r(x)}{x^2}\,dx .
```

Differentiating in $E$ gives $r(x)/x=r(\lambda x)/(\lambda x)$ with $\lambda=v_i/v_f<1$ and $x=E/v_i$. Iteration and $r(x)=o(x)$ prove the claim.

**A real ambiguity.** If the origin is less regular, a single fixed span can miss

```math
 r(x)=\epsilon x\sin\left(2\pi\log(x/x_*)/\log(v_f/v_i)\right).
```

This integrates to zero in the preceding formula. For small $|\epsilon|$ the perturbed $F$ stays increasing on any fixed bounded positive range down to zero. Its even inverse extension $G(p)=c+F^{-1}(|p|)$ has $G(p)=c+bp^2+O(|p|^3)$ but fails the stated cubic smoothness. A second volume span with incommensurable logarithmic ratio removes the ambiguity on the common range. Indeed the continuous $r(x)/x$ then has two incommensurable periods in $\log x$ on the negative tail. Extend by the first period to the line, where the second remains a period by shifting far enough down the tail. Density of their integer combinations forces constancy. The zero integral sets the constant to zero. This variant still needs the leading square-root asymptote to fix $A$.

### Four theories with the same weak-load calibration

The [calculation](../../collection/Expanding-Clock/selection.py) uses $\eta=1$, $v_i=1$, $v_f=4$, $E=b/8$ and $c=0$. Every row has $G''(0)=2b$. Values of $D$ are in radians.

| $(G(p)-c)/b$ | $D(E)$ |
|---|---:|
| $p^2$ | Exactly zero |
| $p^2/(1+p^2/4)$ | $[0.332874,0.334924]$ |
| $p^2+p^4$ | $[-0.254641,-0.253522]$ |
| $4\sin^2(p/2)$ on $0\le p<\pi$ | $[0.094612,0.096303]$ |

The last row uses a continuous reduced generator with a cosine dispersion. An actually discrete volume coordinate could require a different quantization. A product error below $0.04$ in complex magnitude separates the square-root prediction from all three examples even allowing that error radius on both sides, since the nearest chord exceeds $0.09$. No claim is made that this preparation or precision is available in nature.

The bounds use left and right sums over 4,096 subdivisions because every $F(E/v)$ decreases with $v$. For $u=E/(bv)$ the respective inverses are $\sqrt u$, $\sqrt{4u/(4-u)}$, $\sqrt{2u/(1+\sqrt{1+4u})}$ and $2\arcsin(\sqrt u/2)$. Integer arithmetic rounds outward at scale $10^{22}$. For the last function $u\le2$ so consecutive positive series terms have ratio at most $1/2$. Twice the first omitted term bounds the tail after 44 terms.

### Store the test without building a square root into the meter

Here is a readout for these four calibration runs. It includes its own pulse energy under whichever gravity law is being tested. It uses the degenerate memory mechanism of [Readout](Readout.md) with a different control. A pulse whose settings depended on first knowing $G$ could undermine the comparison.

Use the same units and loads as the table. Prepare $(|1\rangle+|2\rangle+|3\rangle)/\sqrt3$ at $v_i$ and a memory in $|0\rangle$. Write $D_0=\mathrm{diag}(E,4E,16E)$ and $B=16E=2b$. All unmarked operators act trivially on the memory. After the free interval ramp the matter energy above $cv$ from $D_0$ to $BI$ by
$
 (1-r)D_0+rBI,\qquad r=\sin^2\left(\frac{\pi(v-4)}{2w}\right),
 \quad 4\le v\le v_0=4+w,\qquad w=1/200 .
$
The clock phases at the end of the ramp are $\phi_j=\Phi(E_j)+\chi_j$. Since $E_j/(bv)\le1/2$ and even the raised levels obey that bound throughout the ramp, all four inverses lie in $[0,1]$ there. Thus $0\le\chi_j\le w$ and $|\chi_3-3\chi_2+2\chi_1|\le3w=0.015$. No assumption of a costless instantaneous switch is used.

Choose an internal projector $\Pi$ and put $P=\Pi\otimes|-\rangle\langle-|$ with $|-\rangle=(|0\rangle-|1\rangle)/\sqrt2$ in the memory. Over the next six volume units take the energy above $cv$ to be
$
 BI+u(v)P,\qquad u(v)=\tfrac14 bv\sin^2\left(\pi(v-v_0)/6\right).
$
Then reverse the first ramp with the memory uncoupled. The added energy relative to $D_0$ is positive semidefinite throughout. The scale dependence includes pressure $-\partial_v H_{\rm m}$, finite for these continuously differentiable profiles. The construction assumes a homogeneous interaction controlled by $v$, with the same calibrated $b$ for all four laws.

During the middle part the generator is $F(B/v)I+[F((B+u)/v)-F(B/v)]P$. Its nontrivial unitary is $e^{-iA P}$ where $A$ is the integral of the bracketed difference. Hence the stored bit has probability
$
 \Pr(1\mid\Pi)=\sin^2(A/2)\langle\Pi\rangle_{\rm ramp}.
$
The final ramp and subsequent free evolution preserve that bit. Here $\eta=1$. For all four candidates the normalized argument is at most $3/4$, its inverse lies below one and $`0<G'(p)\le6b`$ on the positive momentum range in use. Consequently $1/8\le A\le6$ by integrating $u/(6bv)$ for the lower bound. The efficiency $\sin^2(A/2)$ exceeds $0.003$ for each model. Its value need not be known.

For a pair $j,k$ choose $\Pi$ onto $(|j\rangle+e^{i\alpha}|k\rangle)/\sqrt2$. Then
$
 \Pr(1\mid\alpha)=\tfrac13\sin^2(A/2)[1+\cos(\phi_j-\phi_k-\alpha)] .
$
The difference of opposite settings divided by their sum recovers cosine at $\alpha=0$ and sine at $\alpha=\pi/2$. The unknown pulse efficiency cancels. Two pairs, each with four settings on separate preparations, give the phase test using persistent bits. If every frequency estimate is within $10^{-6}$ of its probability, every ratio error is at most $4\cdot10^{-6}/(0.002-2\cdot10^{-6})$. The complex product error after disk projection is below $0.009$. Including the ramp adds at most $0.015$ in chord distance, leaving disjoint prediction regions for the square root and each alternative.

These are sufficient precision conditions. No frequency estimates have been measured. Repetition, phase preparation, the initial energy calibration and the ability to impose these volume-dependent interactions are physical costs and assumptions. The pulse works here because the calibration sector has no other fluctuating field. It does not resolve the general problem of local switching in spacetime.

## 3. A conditional microscopic rule for the square root

To make signed flux precise in the **volume coordinate**, consider a separate calibration sector with $H_{\rm m}=vP_\tau$ for a canonical momentum $P_\tau$. The conjugate variable obeys $\dot\tau=v$ at unit lapse and measures accumulated four-volume. This is a vacuum-pressure source. It is an additional hypothesis to allow superpositions of its values and use the same $G$ as for the pressureless register. For related uses of four-volume time see [Chiou and Geiller](https://arxiv.org/abs/1007.0735).

Assume a translation-invariant bulk wave equation $i\eta\partial_\tau\psi=-G(i\eta\partial_v)\psi$ with local density $|\psi|^2$. Take the translation-invariant model on a line as an interior calibration, or explicitly assume its plane-wave law in a patch away from $v=0$. This does not solve a boundary condition at zero volume. Its plane components are $\exp[i(G(p)\tau-pv)/\eta]$. At a cut, absorb these phases into the component amplitudes $u_j$.

Require a continuous translation-invariant bilinear current with $\partial_\tau|\psi|^2+\partial_v J=0$. Inserting two components gives

```math
 J=\sum_{ij}\bar u_i u_j\,J(p_i,p_j),\qquad
 J(p,q)=\frac{G(p)-G(q)}{p-q},\quad J(p,p)=G'(p).
```

The cross terms fix every off-diagonal entry and continuity fixes the diagonal. Finite component sums test the local identity. Smooth narrow packets can approximate the same matrix values. This is a divided-difference matrix, familiar from [rational interpolation](https://www.sciencedirect.com/science/article/pii/0024379590901408).

**Capacity hypothesis.** At a cut suppose the *same two complex linear summaries* of the incoming amplitudes suffice to reconstruct both the density and the signed current for arbitrary coherent inputs in the tested spectral set. This bound concerns the wave law's instantaneous boundary data. It does not follow from recording two bits on a detector. It allows arbitrary linear filters, with no polynomial dependence on momentum required.

**Three-component test.** For three momenta $p,-p,q$ with $p>0$, $d=G'(p)>0$, $q\ne\pm p$, the joint column space of the density and current matrices must have dimension at most two. Indeed a displacement in the kernel of the summary map leaves each quadratic form unchanged on every input. Polarization then places that displacement in the kernel of each Hermitian matrix. Conversely a joint column space of dimension at most two suffices on the tested set.

The density matrix has all entries one. Take its first column and the first two columns of the current. Using reflection of $G$ gives

```math
 \begin{pmatrix}
 1&d&0\\
 1&0&-d\\
 1&J(q,p)&J(q,-p)
 \end{pmatrix}.
```

The first two rows force $J(q,p)-J(q,-p)=d$ on the third. Therefore
$$
             \boxed{G(q)=G(p)+\frac{G'(p)}{2p}(q^2-p^2).} \tag{2}
$$
One fixed anchor pair and all other $q$ identify the quadratic on the tested band. No large-density assumption is needed. Conversely a quadratic needs only $\sum_j u_j$ and $\sum_j p_j u_j$, since $J(p,q)=b(p+q)$. A single summary cannot recover both for distinct velocities. In particular (2) comes from **minimal** dimension, which is stronger than finite dimension.

**Expansion-only variant.** Coherent preparations across opposite orientations may be unavailable. Suppose the capacity test instead holds at $0,p,q$ by continuity from all positive triples. At zero, $G'(0)=0$. Put $H(x)=(G(x)-c)/x$ for $x>0$. The columns $1,J(\cdot,0),J(\cdot,p)$ are dependent, and the first two are independent at $0,p$ since $H(p)>0$. Thus
$$
 J(q,p)=H(p)+\alpha H(q),\qquad
 \alpha=[G'(p)-H(p)]/H(p).
$$
Substitution gives $H(q)[(1-\alpha)q+\alpha p]=q H(p)$. Letting $q$ tend to zero, $H(q)=bq+o(q^2)$ implies $\alpha bp=H(p)$ and $1-\alpha=0$. This again gives $G(q)=c+bq^2$ throughout the band. The limit needs a smooth calibration near zero, whereas the opposite-orientation proof can be run away from it.

**Failures worth keeping.**

* Signed current alone can be computed from two summaries for $G(p)=c+bp^2/(1+\gamma p^2)$, using weights $1/(1+\gamma p^2)$ and $p/(1+\gamma p^2)$. Reconstructing the density in general needs a third. A quartic $G$ admits both using the four weights $1,p,p^2,p^3$.
* The selected current itself can be negative even on expanding components. With $b=1$, $p=1,2$ and amplitudes $1,-2/3$ it is $-2/9$. This is the [quantum backflow phenomenon](https://arxiv.org/abs/1301.4893). The signed conservation law cannot be equated to a nonnegative clock-trigger probability. An actual record requires a separate measurement law.

## 4. Can locality or limited precision justify the hypothesis?

Here is what would suffice, and what would fail. Approximate **configuration volume** by points $`v_j=v_*+jh`$ with one complex scalar per point. Work in the bulk. Let a symmetric translation-invariant hopping law of finite range $R$ have
$$
 G_h(p)=c+\sum_{r=1}^R 2t_r[1-\cos(rhp/\eta)] .
$$
The real $t_r$ may depend on $h$. The sign of the time generator is as in §3.

**A single link.** For $R=1$ the density on the left edge site and net current through the cut use just $\psi_j,\psi_{j+1}$. The current is $`-2ht_1\,\mathrm{Im}(\bar\psi_j\psi_{j+1})/\eta`$ for density $|\psi_j|^2$, by the discrete evolution equation. For general $R$ with $t_R\ne0$ the matrix of couplings across the cut from sites $0,-1,\ldots,1-R$ to sites $1,\ldots,R$ has entries $t_{i+j}$ with $i=0,\ldots,R-1$, $j=1,\ldots,R$, zero beyond $R$. Reversing the columns makes it triangular with diagonal $t_R$. The current is proportional to the imaginary part of this cross form, so its Hermitian matrix has rank $2R$ by the two invertible off-diagonal blocks. Exact reconstruction from two linear summaries permits only $R=1$ for such arbitrary site amplitudes. At finite spacing the continuity law is a difference and the dispersion is a cosine. Equation (2) applies to the continuum, with a spatial derivative in the volume coordinate.

**Independent errors give a second route with no fixed rank.** Let the maximum step $\ell=Rh$ shrink with $\ell/\eta\to0$, allowing $R$ to grow. Calibrate the long-wave coefficient
$$
 b_h=\sum_r t_r(rh/\eta)^2\longrightarrow b>0 .
$$
Suppose at **one fixed** $`p_*>0`$ the magnitude of $`G_h(p_*)-G_h(0)`$ stays below $M$ for every independent perturbation $t_r\mapsto t_r(1+\delta_r)$ with $|\delta_r|\le\epsilon$ for a fixed $\epsilon>0$, uniformly in the refinement. Each coupling includes its compensating diagonal term. This tests bounded sensitivity without recalibrating after each perturbation.

For sufficiently fine meshes $`\ell p_*/\eta\le\pi`$. Subtract the results for $`\delta_r=\pm\epsilon\mathrm{sgn}\,t_r`$. Using $4\sin^2(z/2)\ge4z^2/\pi^2$ for $0\le z\le\pi$ gives

```math
  B_h=\sum_r |t_r|(rh/\eta)^2\le\frac{\pi^2M}{4\epsilon p_*^2}.
```

Conversely bounded $B_h$ implies the required stability by $4\sin^2(z/2)\le z^2$. Taylor's theorem now yields
$$
 |G_h(p)-c-b_hp^2|\le\frac{B_h}{12}(\ell/\eta)^2 p^4,\qquad
 |G_h'(p)-2b_hp|\le\frac{B_h}{3}(\ell/\eta)^2|p|^3 .
$$
Hence the continuum dispersion is quadratic on each fixed compact momentum range. On compact positive density intervals the increasing low-momentum inverses converge as well, since the limiting slope there is bounded away from zero. This argument assumes neither exactly two summaries nor positive edges. If every $t_r\ge0$, calibration alone bounds $B_h$.

**Why the independent-error premise matters.** Put $u_h=4(\eta/h)^2\sin^2(hp/(2\eta))$. Then $G_h=c+bu_h+\lambda u_h^2$ for $\lambda>0$ is a positive addition to $c$ using range two, with
$$
 t_1=b(\eta/h)^2+4\lambda(\eta/h)^4,\qquad
 t_2=-\lambda(\eta/h)^4 .
$$
The continuum law is $c+bp^2+\lambda p^4$. Here $B_h=b+8\lambda(\eta/h)^2$ diverges. Independent errors in the two hopping strengths destroy bounded response. Independent errors in the two *physical coefficients* $b,\lambda$ need not do so. A microscopic symmetry or a squared difference operator could enforce just that correlation. Bounded observers alone cannot decide which controls are independently variable.

The coordinate $v$ labels homogeneous geometries. Locality of couplings in $v$ is an extra hypothesis distinct from locality of interactions in spacetime. The mathematical links are now explicit. A minimal boundary representation or a refinement stable to independent link errors selects the quadratic dispersion, and a pressureless three-level phase combination tests its inverse from within the reduced dynamics. Demonstrating either microscopic premise for actual gravity, the availability of the calibration sectors and a detector with controlled error remains open.

## 5. One sign test for a whole family of short-range laws

Equation (1) gives a stronger finite prediction for positive link strengths. Use the continuum reduced generator $F$ associated with a fixed $G_h$ from §4, with all $t_r\ge0$ and at least one nonzero. Assume that the momenta probed by all three loads throughout the test lie in $`0<p<\pi\eta/\ell`$`. Then **`$D(E)>0$**. The quadratic gives zero, and $G=c+bp^2+\lambda p^4$ with $b,\lambda>0$ gives **$D(E)<0$** for every positive load.

For a quantitative version put $k_r=rh/\eta$, $\mu_j=\sum t_r k_r^j$, $z_r=k_rp/2$, and
$$
 W(p)=\sqrt{G_h(p)-c}=2\sqrt{\sum_r t_r\sin^2 z_r},\qquad
 w_r=\frac{t_r\sin^2 z_r}{\sum_j t_j\sin^2 z_j}.
$$
Logarithmically differentiating the norm of the vector with entries $\sqrt{t_r}\sin z_r$ twice gives

```math
 \frac{p^2 W''}{W}=\mathrm{Var}_w(z_r\cot z_r)-\mathbb E_w z_r^2 .
```

On this band $0\le1-z\cot z\le1-\cos z\le z^2/2$, since $\sin z\le z\le\tan z$. The variance is at most $\mathbb E_w z_r^4/4\le(\pi^2/16)\mathbb E_w z_r^2$. Thus $W$ is increasing and strictly concave. Moreover

```math
 \mathbb E_w z_r^2\ge \frac{p^2\mu_4}{\pi^2\mu_2},\qquad
 2p\sqrt{\mu_2}/\pi\le W\le p\sqrt{\mu_2},\qquad 0<W'\le\sqrt{\mu_2}.
```

These follow from $2z/\pi\le\sin z\le z$ and Cauchy–Schwarz on the norm derivative. Consequently $f(s)=W^{-1}(s)=F(s^2)$ satisfies
$$
 f''(s)=-\frac{W''(p)}{W'(p)^3}\ge C s,\qquad
 C=\frac{2(1-\pi^2/16)\mu_4}{\pi^3\mu_2^{5/2}} .
$$
Apply convexity of $f(s)-Cs^3/6$ to $s,2s,4s$. Then $f(4s)-3f(2s)+2f(s)\ge7Cs^3$. Integrating gives the falsifiable lower bound
$$
 \boxed{ D(E)\ \ge\ \frac{14 C E^{3/2}}{\eta}
      (v_i^{-1/2}-v_f^{-1/2}). }
$$
For the positive quartic alternative $W=p\sqrt{b+\lambda p^2}$ is strictly convex, so the inverse and hence the inequality of the three phase levels bend the other way. Sign inference from a complex phase needs unwrapping or a known range within $(-\pi,\pi)$. On a known $[0,\pi]$ range a measured upper bound $\delta$ on $|e^{-iD}-1|$ implies $D\le\pi\delta/2$. The boxed inequality would then give an upper bound on the moment ratio $\mu_4/\mu_2^{5/2}$. It says nothing model-independent about a spacing in physical spacetime.
