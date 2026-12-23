# The cost of reading a small gravitational difference

**R74 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Record](../../R73/Record/README.md) · [Smooth limit](../../R73/Bridge/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Meter.lean) · [Compiler](Lean-log.txt)

Two internal oscillators share a fixed positive budget. If gravity changes both phases in exactly the same way per unit of cost, **a perfectly compensated meter learns nothing**. If the two oscillators respond separately to the two arriving references, one finite meter can distinguish the signals in R73. The energy scale that converts an allocated gravitational cost into a phase matters enormously.

Here we bound that conversion, construct a meter and give a failure test. The construction uses the same register sizes as R73. Its phase span is within a factor 2.65 of a lower bound for a calibrated class of single-pass meters. Under the smooth-limit budget of R73, holding the conversion fixed eventually defeats even a binary comparison.

## 1. The price and the input

Use the local edge constraint of [Record](../../R73/Record/README.md). At the second diamond the two incoming records have signed log contrast $G=F_R-F_L=\sigma_R-\sigma_L$, where $F=\sigma+\log(t)/4$ and $R,L$ lie on the same time row. Each edge has a common base $B$ in addition to its wave, clock and occupied record costs. The earlier write supplies

$$
G=Kf+Hf^2+\zeta
$$

with a stored charge fraction $0\le f\le1/4$ and wave contribution $\zeta$. These quantities explain the input. **The meter never queries $f$ or adds its cost again.**

Write $s$ for the readout normalization and $P$ for the signed comparison period in those units.

| R73 experiment | Base $B$ | $s$ | $P$ | Register dimension $J$ |
|---|---:|---:|---:|---:|
| Record | $1/1024$ | 1 | 0.0005 | 65,536 |
| Bridge | $h^3$ | $d=h/a$ | $1/16$ | 8,388,608 |

In [Bridge](../../R73/Bridge/README.md), $a$ is the first write edge's midpoint area. Use its sufficiently fine grid assumptions and $d\le1/64$. In both cases $`|G|/s<P/3`$. For Record this follows with $d=2/147$, $e=2/161$, $c=\prod_{i=10}^{16}(64+i)/(64+i+1/2)$, $K=d(1-c)$, $H=d(dc^2/e-1)/2$, $|\zeta|\le2.5\cdot10^{-8}$. For Bridge the normalized bound is $0.06/4+0.01/32+1.8\cdot10^{-6}$.

### One finite stream, two occupations

Place the comparison meter in a marked neutral slot of a stream arriving at the second meeting. It can use the opposite stream from the encoded first word. Reserve $C=B/2$ inside its existing base. The remaining $B-C$ is available to the timing system. Other edges still pay $B$. On each meter level $\ell$ allocate two nonnegative costs $E_\ell$ and $C-E_\ell$. The active levels are $\ell=0,\ldots,N$ with $E_\ell=C\ell/N$ and $`N<J`$. On the remaining levels use $E_\ell=0$. These are orthogonal states of one register with two complementary occupations. The meter has no net clock charge. If the occupations are realized in separate registers their allowed joint subspace must include the reference coherently.

At every stage, including superpositions, the edge price operator on this sector is

$$
E+(CI-E)+(B-C)I=BI .
$$

Hence substitution changes neither route around any diamond. The carrier has this price both before and after the gate. There is no borrowing of the charge already spent by the first clock. Preparation and recombination are assumed to act within the degeneracy of this fixed total cost. The price law for switching controls is a separate physical input.

### What actuates the phase

Assume equally normalized comoving references from $R,L$ can be compared at the common future vertex $V$. Use positive responses

$$
r_R=e^{\sigma_R-\sigma_V},\quad r_L=e^{\sigma_L-\sigma_V},\qquad
X=\frac{2r_R}{r_R+r_L},\quad Y=\frac{2r_L}{r_R+r_L}.
$$

In the smooth longitudinal conformal metric the null covector component $p_t$ is constant along a ray because the conformal derivative contracts with the null norm. The received comoving frequency thus has the indicated redshift. On the discrete cut this is an **assumed local response to the geometry labels**, as in the [R73 gate](../../R73/Record/Gate.md). The model treats these as diagonal controls on the two arriving labels. It includes no extra independently gravitating light beam. A real reference exchange would have to fit its stress into the budget. The normalization uses only a common positive scale. It cancels any common redshift, including the unknown future lapse. The signed signal is

$$
W=X-Y=2\tanh(G/2).
$$

For ratios of three positive references, the half-difference $b_{ij}=(r_i-r_j)/(r_i+r_j)$ obeys $b_{02}=(b_{01}+b_{12})/(1+b_{01}b_{12})$ by multiplication of ratios. This bounded composition holds for all four matter laws.

Let $\chi>0$ be phase per unit edge cost per unit response over the sensing exposure. The positive phase generators are $\chi E$ and $\chi(CI-E)$. Each contributes its own generator divided by $\chi$ to the base. The joint sensing action on level $\ell$ is

$$
A_\ell=\chi[E_\ell X+(C-E_\ell)Y]=\chi CY+\chi E_\ell W,\qquad 0\le A_\ell\le2\chi C .
$$

This postulate charges the stored generators. The normalized exposure factors multiply their accumulated phases. They do not reprice the sources in the constraint. A law charging the entire response-dependent action as additional stress would require solving a different constraint. The parameter $\chi$ can include interaction duration, unit conversion and susceptibility. No universal value of it follows from the edge law.

The preparation is independent of the input. Both responses must be available locally before the differential operation. The control uses the arriving geometry or its local normalized references, with no access to the stored first word. Recombination and output follow. The finite cut convention can group these into a single local operation at the common future. A time-resolved implementation needs the responses held through its exposure and may report later. This does not send information back to either side of the diamond. In a coherent calculation retain the phase $\chi CY$ on each geometry branch. It cancels out of the conditional probabilities considered here.

## 2. Where compensation fails

If both occupations sense $X$, every level has action $\chi CX$. The relative phase vanishes and the meter's conditional output is independent of the signal. More generally if the reference senses $(1-\lambda)X+\lambda Y$ the differential span is reduced by $\lambda$ for $0\le\lambda\le1$. Changing units cannot remove this cancellation. For prices $a,b>0$ and responses $u,v$, changes in occupations $x,y$ satisfying $a\Delta x+b\Delta y=0$ give

```math
u\Delta x+v\Delta y=(u/a-v/b)\,a\Delta x .
```

If only a small **uncompensated** range $D$ of total prices is allowed under a common coupling, only that range can encode a relative phase. One must then also account for its effect on the geometry. A separate loss arises if an orthogonal copy of each occupation escapes into an unread reservoir. Tracing it out removes all phase-dependent off-diagonal terms. Our read operation recombines the whole occupied sector.

### A bound independent of the level spacings

For a single exposure with an input-independent initial state, consider two values separated by $\Delta W$ in absolute signal units. Allow any final measurement, fixed ancillas and arbitrary occupation spacings inside $[0,C]$. There is no other signal input to the decoder. Up to a common rotation all relative eigenphases lie on an arc of width $D=\chi C|\Delta W|$. For $D\le\pi$, the overlap of the two pure outputs has real part at least $\cos(D/2)$ after centering the arc, since it is a convex combination of those phases. Purify a mixed input and keep the purification for the same bound. Diagonalizing the difference of the two pure-state projectors in their span gives eigenvalues $\pm\sqrt{1-|\langle\psi_0,\psi_1\rangle|^2}$. Thus the difference of probabilities of any event is at most $\sin(D/2)$. Error at most $\delta<1/2$ on each alternative requires

$$
\chi C|\Delta W|\ \ge\ 2\arcsin(1-2\delta).
$$

The inequality is automatic for $D>\pi$. It is sharp at zero error. A balanced superposition of the two endpoint occupations gives orthogonal outputs when $D=\pi$. The statement applies to the comparison channel alone. A different sensor that sees the alternatives directly is extra information.

**The constraint value can stay fixed while coherence changes.** Prepare a superposition of two orthogonal geometry labels and run the same controlled read on both. Tracing out the meter multiplies the off-diagonal matrix element by the overlap of the two conditional meter states. If their good bins are disjoint, the probability difference of the first good event is at least $1-2\delta$. The projector bound just derived forces the magnitude of the retained overlap to be at most $2\sqrt{\delta(1-\delta)}$. For the comparison targets below this is at most $2\cdot10^{-9}$ or $6.33\cdot10^{-8}$ respectively. Equal edge prices preserve the diagonal constraint without ensuring that later interference survives. This assertion refers to the controlled read with other systems retained and a pure ready meter.

If the raw differential response has unknown additive error bounded by $\eta$, two inputs separated by at most $2\eta$ can both be reported at their midpoint. No downstream increase of $\chi$ repairs this worst case.


## 3. Engineering a calibrated meter

Let $x$ denote the differential response presented to the meter divided by $s$. Allow a deterministic upstream error

$$
|x-W/s|\le2.4\cdot10^{-8}.
$$

This budget includes analog normalization, differential gain and timing error that act as input shifts. The two shares must stay positive. They can be held at sum two, with any common phase retained. For example, a fractional gain error by itself can be as large as $3(2.4\cdot10^{-8})/P$ since $`|W|/s<P/3`$. This is $0.000144$ for Record and $1.152\cdot10^{-6}$ for Bridge. Errors distorting different levels independently require a separate control estimate.

Use a signed circular estimate of $x$ with period $P$ and tolerance $\epsilon=4.75\cdot10^{-7}$. Because the derivative of $z-2\tanh(z/2)$ is $\tanh^2(z/2)\le z^2/4$, we have
$$
|W/s-G/s|\le s^2(P/3)^3/12<10^{-9}.
$$
A good bin is therefore within $5\cdot10^{-7}$ of $G/s$. The central signed representative is unambiguous since $`P/3+5\cdot10^{-7}<P/2`$. This restores the comparison tolerance in R73. The wave contamination is already included in $G$ and enters the earlier-angle reconstruction in R73 only once.

### How small could the phase span be?

Set $\theta=2\pi x/P$. Consider one exposure with intervening action, up to a common phase, having eigenphases $\ell\theta$ for integer $\ell$ between zero and $N$. Preparations, any ancillas and the final measurement are independent of $\theta$. In our positive two-mode implementation the required normalization is

$$
\boxed{\chi C s=2\pi N/P}.
$$

For a benchmark require error probability at most $\delta$ at tolerance $\epsilon$ throughout $|x|\le P/3$. This is a signed calibration requirement. The four physical launch families need not populate this entire interval. The construction below also works over a full circle.

Consider the probability of reporting within $\epsilon$ of zero. The phase factors in a density matrix have frequencies $\ell-\ell'$, so this probability is a real trigonometric polynomial of degree at most $N$. Average it at $\theta$ and $-\theta$. The even result is a real polynomial $p(\cos\theta)$ of degree at most $N$ by the cosine recurrence. At zero $p(1)\ge1-\delta$. For $2\epsilon<|x|\le P/3$ a good report cannot be that close to zero. By continuity, $0\le p(z)\le\delta$ on $[A,D]$ where

$$
A=-1/2,\qquad D=\cos(4\pi\epsilon/P).
$$

On a full circle replace $A$ by $-1$. Affinely map $[A,D]$ to $[-1,1]$ and use the polynomial $2p/\delta-1$. It has absolute value at most one there. At the outside point $`z_*=(2-A-D)/(D-A)>1`$ its value is bounded above by the Chebyshev polynomial $`T_N(z_*)`$. Indeed, a larger value would let us scale the polynomial down to agree with $T_N$ at $`z_*`$ while staying strictly within one on the interval. The difference then has at least one root between every consecutive pair of alternating extrema plus the outside root, impossible in degree $N$. The constant case is immediate. Hence

$$
N\ge
\frac{\mathrm{acosh}(2/\delta-3)}
{\mathrm{acosh}((2-A-D)/(D-A))}.
$$

[Lean](Meter.lean) checks this polynomial comparison through $`2/\delta-3\le T_N(z_*)`$ and the hyperbolic evaluation identity. This lower bound concerns the specified harmonic calibration. The binary bound in section 2 applies even with other spacings.

### A finite construction

The preparation coefficients below suppress errors far from the correct frequency. Choose integers $`1\le m\le N<J`$, set $n=N-m+1$, $\beta=\sec(\pi\epsilon/P)$, and use polynomials

$$
R_0(z)=1,\qquad R_1(z)=\beta(1+z)/2,\qquad
R_{j+1}(z)=\beta(1+z)R_j(z)-zR_{j-1}(z).
$$
$$
D_m(z)=\sum_{j=0}^{m-1}z^j,\qquad
L(z)=R_n(z)D_m(z)=\sum_{\ell=0}^N a_\ell z^\ell .
$$

Prepare the real unit vector $`a/\|a\|_2`$ padded with zeros to dimension $J$. One explicit choice is the reflection across the plane perpendicular to the normalized difference between the ready unit vector and this target. Use the identity if the two already agree. The reflection has a positive logarithm in the convention $U=e^{-iK}$, with $K$ equal to $\pi$ times the normal projector.

Apply the diagonal sensing unitary $e^{-iA_\ell}$ and the positive-sign Fourier transform $Q_{k\ell}=e^{2\pi ik\ell/J}/\sqrt J$ on the **joint occupation basis**. Use the signed value of $kP/J$. This Fourier gate also admits a positive action of norm at most $2\pi$ by its finite spectral decomposition. These bounds on gate actions do not supply a physical switching mechanism.

For the conditional error analysis put $z_k=e^{i(2\pi k/J-\theta)}$. The bin probabilities are $`|L(z_k)|^2/(J\|a\|_2^2)`$. On the unit circle the recurrence gives

$$
R_n(e^{iu})=e^{inu/2}T_n\big(\beta\cos(u/2)\big).
$$

Outside the tolerance arc $|R_n|\le1$. The sum of $|D_m(z_k)|^2$ over **all** bins equals $Jm$ by discrete orthogonality, also for non-aligned $\theta$. At the center $`L(1)=m\cosh(n\mathrm{acosh}\,\beta)`$. Cauchy–Schwarz gives $`(N+1)\|a\|_2^2\ge L(1)^2`$. Combining these facts yields the uniform failure bound

```math
p_{\rm bad}\le\frac{N+1}{m\cosh^2(n\mathrm{acosh}\,\beta)} .
```

The factor $m$ in the denominator comes from retaining the short sum in the preparation. It reduces the phase span needed for the tail bound. Neither a precomputed exact measurement of $G$ nor a table of launch words enters this transform.

## 4. What it costs on the two examples

The [outward calculation](check.py) supplies the following bounds. The two lower columns give the smallest integers allowed by the polynomial bound. Whether those integers can be attained is open here.

| Experiment | Required $\delta$ | Signed lower $N$ | Full-circle lower $N$ | Used $N$ | $m$ | Comparison failure below |
|---|---:|---:|---:|---:|---:|---:|
| Record | $10^{-18}$ | 3,108 | 3,588 | 8,192 | 168 | $3.07\cdot10^{-19}$ |
| Bridge | $10^{-15}$ | 325,766 | 376,162 | 860,160 | 20,941 | $6.48\cdot10^{-16}$ |

These constructions use less than 2.65 times the signed lower span and less than 2.30 times the full-circle lower span. The dimensions $J$ leave unused occupation levels for the finer output bins. The comparison meter replaces the earlier neutral comparison register. Keep the two angular readers and the reversible lookup of [Gate](../../R73/Record/Gate.md). The amplitude bound for an angular failure is
$$
T=\frac{\sqrt J}{[(J/8)\sin(\pi e_{\rm ang}/P_{\rm ang})]^8}
$$
with $(P_{\rm ang},e_{\rm ang})=(0.008,10^{-5})$ or $(0.001,2\cdot10^{-8})$ respectively. This follows by preparing the eighth power of the length-$`J/8`$ geometric sum and bounding its magnitude outside the good arc. Its coefficient norm is at least its value at one divided by $\sqrt J$. The bound $(2T+\sqrt{p_{\rm bad}})^2$ is below $2\cdot10^{-18}$ for Record and $8\cdot10^{-16}$ for Bridge. It uses the conditional orthogonal sectors of R73 and a triangle inequality. It assumes ideal gates except for the upstream shifts already allowed. Additional apparatus errors need their own allowance.

For Record, $\chi C=102{,}943{,}709$ approximately. At $C=B/2$ this requires $\chi\approx2.1083\cdot10^{11}$, with a signed-calibration lower bound above $7.998\cdot10^{10}$. For Bridge,
$$
\chi C s\approx86{,}472{,}715,\qquad
\chi=\frac{4\pi N a}{P h^4}.
$$
At $h=1/4048$ and offset $1/253$ this gives $\chi\approx5.24\cdot10^{22}$ and absolute upstream noise allowance about $5.25\cdot10^{-12}$. These are resource illustrations. The [Bridge convergence theorem](../../R73/Bridge/README.md) specifies no mesh threshold for its smooth-data guarantee.

The scaling obstruction already follows from the binary comparison. Two fixed, separated normalized input values correspond to $\Delta W=O(h)$, while $C=h^3/2$. With fixed $\chi$ the available distinguishing phase goes to zero as $h^4$. A fixed nonzero absolute noise floor in $W$ also eventually overlaps both readings. More generally, if $C$ scales as $h^p$ and the read scale as $h$, a nontrivial worst-case guarantee requires differential conversion at least of order $h^{-(p+1)}$. This is a constraint on the proposed detector family. A different duty cycle, gravitational budget or readout could change the conclusion.

## 5. Reproduction and limits

Run **python check.py** with SymPy, NumPy and python-flint. The [transcript](results.txt) contains symbolic identities, 200-bit Arb bounds and a small independent numerical Fourier example with a blind-reference control. The large-register results are analytic estimates. No full dense matrix was built. Run **lean -j4 -DwarningAsError=true Meter.lean** in the project Mathlib environment. The [24 declarations](Lean-log.txt) cover cost and response algebra, cancellation, noise and coherence bounds, the polynomial bound, concentration arithmetic and the scaling identity. The phase-channel model, trace-distance argument and Fourier construction are written mathematics.

The cost law, access to both incoming normalized responses, coherent control of the reference and isolation of the comparison channel are explicit assumptions. The response can be strongly constrained without deriving its microscopic existence. The construction leaves the origin of the large conversion factor and the dynamics of a fully gravitating laboratory unresolved.
