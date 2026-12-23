# What must fluctuate when a wave is captured?

**R51 · Quantum restriction, reversible comparison and local readout**  
[Checks](check.py) · [Transcript](results.txt) · R50, *A light signal that gravity cannot decode* · R50, *Quantum access to the two bits*

A medium can let a specified family of incident waves travel with unchanged electric and magnetic **means**, send a readable fraction of the signal to another port and preserve the quantum brackets. Extending that behavior to **every probe applied during capture** costs something stronger. A strictly instantaneous matched Ohm law forces unbounded electric noise as the time resolution improves, even for a smooth localized spatial test.

| Requirement | Result |
|---|---|
| Transmit the full field operator unchanged while $Q$ decreases | Incompatible with the specified canonical bracket |
| Transmit its mean and share the signal with a second output | Attainable by a local reversible model. The two outputs split the vacuum fluctuations too. |
| Exact matched Ohm response to every weak current during the switch | Mean-square regular electric fields are impossible. Section 2 gives a finite-resolution bound. |
| Store two classical signs in local pointers | Conditional error below $2\times10^{-10}$ in section 5 for the reversible model and the R50 hardware assumptions |

The reversible example carries energy onward as waves. It supplies no conversion to pressureless internal rest energy and no derivation of an irreversible thermal reservoir. The geometry throughout this quantum calculation is prescribed.

## 1. Endpoint accounting

Use conformal time $s$, the torus of period $2\pi$ with normalized volume, and $\hbar=1$. In the electric sign convention of the R50 light example consider
$$
 \mathbf B'=\nabla\times\mathbf E,\qquad
 (Q\mathbf E)'=-Q\nabla\times\mathbf B-\kappa\mathbf E+\mathbf j,
 \qquad \kappa=-Q'\ge0 .
$$
Normalize $Q_{\rm in}=1$ by a constant choice of units. For a real transverse mode of frequency $k>0$, potential $A$ and $E=A'$, the matched equation at zero external current is $A''+k^2A=0$. We stipulate the equal-time bracket $[A,Q E]=i$. If the operators followed that free equation alone, $[A,E]$ would stay constant. This already rules out an operator-level noiseless switch. Changing the identification of the canonical variables changes the question.

At constant endpoints the unit-bracket pair is $(X,Y)=(\sqrt{Q k} A,\sqrt{Q/k} E)$. With $q=Q_{\rm out}$, remove the known free rotation. A linear receiver preserving the incident means with independent additive bath operators must have
$$
 (X_o,Y_o)=\sqrt q (X_i,Y_i)+(N_X,N_Y),\qquad [N_X,N_Y]=i(1-q).
$$
For the symmetrized noise covariance $V_N$, uncertainty gives $\det V_N\ge(1-q)^2/4$ and $`\mathrm{tr}\,V_N\ge1-q`$. An independent vacuum oscillator multiplied by $\sqrt{1-q}$ attains both bounds. At $q=1/2$ each added quadrature variance is $1/4$ in the minimum-trace case. One quadrature can be made quieter only at a cost elsewhere under these assumptions.

A passive beam splitter completes the two outputs with the orthogonal row $(-\sqrt{1-q},\sqrt q)$. The endpoint channel is standard. See [Lami et al.](https://doi.org/10.1103/PhysRevLett.125.110504). The time-dependent response needs a separate argument. For different microscopic approaches to absorbing media and their noise see [Philbin](https://arxiv.org/abs/1009.5005) and [Horsley and Baker](https://arxiv.org/abs/2409.11873).

## 2. A local restriction on every-probe matching

**Assumptions.** Take a real smooth divergence-free test $f$ of unit spatial norm supported strictly inside the apparatus, with mean zero. One can take the curl of a compactly supported smooth vector. Write $`A_f=\int f\cdot\mathbf A\,d\mu`$ and $E_f=A_f'$. The potential test is gauge invariant. Couple an arbitrary weak classical source by $-j(s)A_f$ in the Hamiltonian. Assume ordinary unitary linear response, a fixed background and fixed material coefficients at this order. Demand that the first-order response of $A_f$ obey the displayed Maxwell law for **all** such sources. A zero-mean noise current may be present if its mean response to the drive vanishes. The source normalization is part of the test.

Write $a=1/Q$ and let $\lambda_n=|\widehat f(n)|^2$ including polarizations, so $\sum\lambda_n=1$. First-order expansion of the source-dependent evolution gives the retarded response for $s>t$ as $i\langle[A_f(s),A_f(t)]\rangle$. This is the commutator formula of [linear response](https://www.jstage.jst.go.jp/article/jpsj1946/12/6/12_6_570/_article). The matched equation has impulse response

```math
 i\langle[A_f(s),A_f(t)]\rangle
 =a(t)\sum_{n\ne0}\lambda_n\,\frac{\sin(k(s-t))}{k},
 \qquad k=|n|.
```

Only the open region $s>t$ is used. Taking a derivative in each time there gives
$$
 K(s,t)=i\langle[E_f(s),E_f(t)]\rangle
 =\sum_n\lambda_n\big[a'(t)\cos(kd)+a(t)k\sin(kd)\big],
 \qquad d=s-t>0. \tag{1}
$$
These relations can be read as distributional identities away from coincident times. At a smooth point where $a'>0$, the right limit is $a'(t)>0$. In a mean-square continuous electric field the corresponding commutator expectation would approach zero. An arbitrary term supported only at equal times cannot repair (1).

### A lower bound using separated finite time bins

Choose a short interval on which $a'\ge m>0$, $`0<a\le M`$. Let $`L^2=\sum k^2\lambda_n=\|\nabla f\|^2`$. For interval length $\ell$ satisfying
$$
 b_0=m(1-\ell^2L^2/2)-M\ell L^2>0,
$$
(1) gives $K(s,t)\ge b_0$ for every ordered pair of distinct times in the interval. This uses $\cos x\ge1-x^2/2$ and $|\sin x|\le |x|$ and works with all spatial frequencies.

Choose $J$ nonnegative smooth averages of unit integral on disjoint strictly ordered subintervals. Write $Z_j$ for the corresponding electric observables. For $j>l$ one has $i\langle[Z_j,Z_l]\rangle\ge b_0$. Whenever the individual variances exist,

```math
 \boxed{\frac1J\sum_{j=1}^J\mathrm{Var}\, Z_j
 \ \ge\ \frac{b_0}{\pi}
 \left(\sum_{p=1}^{J-1}\frac1p-1+\frac1J\right).} \tag{2}
```

To prove this, let $G_{jl}=\langle\Delta Z_j\Delta Z_l\rangle$, a positive semidefinite Gram matrix. The matrix $D_{jl}=1/(j-l)$ off the diagonal, zero on it, has norm at most $\pi$. Indeed it is a finite compression of multiplication by $i(\pi-x)$ on the circle in the Fourier basis, as follows by integrating each Fourier coefficient. Pairing opposite entries in the trace gives

```math
 b_0\sum_{j>l}\frac1{j-l}
 \le |\mathrm{tr}(iDG)|
 \le\pi\mathrm{tr}\,G .
```

This proves (2). The observables need not commute. Their variances may be tested in separate repetitions. For a single-mode example take $k=1$, $a=1+S(s)^2$ with $S(x)=10x^3-15x^4+6x^5$ on $[0,1]$. On $[0.4,0.6]$ the sine term is nonnegative and $2S(0.4)S'(0.4)\cos(0.2)>1$, so $b_0=1$ works there.

Thus even a **fixed spatial aperture** cannot have uniformly bounded noise under indefinite temporal refinement and exact every-probe matching. This does not prohibit a distribution-valued electric field with finite smooth readouts, a finite bandwidth approximation, a current with memory, or a different probe coupling. The restriction is stronger than the endpoint bracket test and has different hypotheses.

## 3. A reversible local realization of the prepared signals

Here is a model that meets the endpoint noise bound and has exact Faraday evolution. It also gives a concrete test distinguishing it from section 2.

Use a free Maxwell potential $(F_s,\mathbf F)$ with fields $\mathbf E_0,\mathbf B_0$ and an independent real triplet $\mathbf c$ of massless wave coordinates in the medium frame. The triplet has three physical components, including a longitudinal one. Its conformal Lagrangian density is $(|\mathbf c'|^2-|\nabla\mathbf c|^2)/2$. The full free Hamiltonian is positive and conserved in conformal time. Choose a real nondecreasing mixing coefficient $g$, initially zero, constant at the endpoints, with
$$
 Q=(1+g^2)^{-1},\qquad
 \mathbf A=\mathbf F+g\mathbf c,\qquad A_s=F_s.
$$
The displayed transformation is local and invertible with $\mathbf c$ retained. It specifies which linear combination an external current probes. In the new variables the action density is
$$
 \tfrac12\big(
 |\mathbf E-(g\mathbf c)'|^2-|\mathbf B-g\nabla\times\mathbf c|^2+
 |\mathbf c'|^2-|\nabla\mathbf c|^2\big).
$$
In particular, the electric quadratic terms inside the parentheses equal
$$
 Q|\mathbf E-g'\mathbf c|^2+
 Q^{-1}|\mathbf c'-Qg(\mathbf E-g'\mathbf c)|^2 .
$$
The canonical displacement at fixed $\mathbf c$ is $\mathbf E_0$. Its divergence is zero. The measured $\mathbf E$ includes longitudinal fluctuations. Dropping them would change this local model. The electric and magnetic fields and the material triplet propagate causally by the free equations and pointwise transformation.

Direct substitution gives

```math
 \begin{aligned}
 \mathbf E&=\mathbf E_0+(g\mathbf c)',\qquad
 \mathbf B=\mathbf B_0+g\nabla\times\mathbf c,\\
 \mathbf B'&=\nabla\times\mathbf E,\\
 (Q\mathbf E)'&=-Q\nabla\times\mathbf B-\kappa\mathbf E+
 Q\big(2g'\mathbf c'+g''\mathbf c+g\nabla(\nabla\cdot\mathbf c)\big).
 \end{aligned} \tag{3}
```

The last term is independent of the incident Maxwell data in the undriven experiment. It has zero mean in the centered triplet. Equation (3) transmits **all initial Maxwell means** freely. For a transverse mode the free canonical brackets give $[A,E]=i(1+g^2)=i/Q$. With $g'=0$ at the output the normalized transverse quadratures give precisely the passive splitter of section 1. The complementary electric observable there is
$$
 \mathbf E_R=\sqrt Q(\mathbf c'-g\mathbf E_0).
$$
At intermediate times use the same local combination as a velocity probe. It is defined directly by derivatives of free fields, with no derivative of $g$ in its definition. It need not be a second free Maxwell field.

For an external transverse current coupled to $A$ at time $t$, the response in this model is

```math
 [1+g(s)g(t)]\,\frac{\sin(k(s-t))}{k}.
```

The two terms arise from the independent Maxwell and triplet responses to the same source. Every-probe matching would instead give $[1+g(t)^2]\sin(k(s-t))/k$. For the unit ramp above, a probe at $t=1/2$ and a reading at $s=1$, $k=1$, give a **20% larger response** in the reversible model. This is a comparison of model predictions.

With a centered triplet, the conditional coherent means in the two endpoint ports carry fractions $q$ and $1-q$ of the incident transverse energy. The total baseline-subtracted energy is unchanged. In the free variables the triplet alone never acquires the sign before a detector acts. The signal in the complementary port comes from its physical coupling to a mixture of the two fields. Calling it stored heat or assigning it an independently gravitating material energy would be unjustified.

## 4. A short switch and the cost of many modes

There is a second restriction with different assumptions. Require only free propagation of the prepared inputs, through a linear additive model
$$
 A(s)=A_{\rm free}(s)+\xi(s),\qquad E=A',\qquad
 [\xi,\xi']=i(Q^{-1}-1)=i g^2 .
$$
The last identity follows from the stipulated bracket and independence of the initial free and bath operators. Use a product of a coherent input and a centered bath. Suppose the temporal derivatives exist in mean square per mode, $\xi(0)=0$, and that at $T$ the transmitted pair has vacuum covariance, as for minimum-trace endpoint noise. Put $W=\int_0^T Q^{-1}ds$ and $`\sigma^2(s)=\mathrm{Var}\,\xi(s)`$. Then $\sigma(T)^2=g(T)^2/(2k)$.

Define a specific **instantaneous field** accounting of fluctuations, subtracting the vacuum $k/2$ of a mode frozen at the current $Q$,

```math
 \mathcal E_k=\frac Q2\big(\mathrm{Var}\,E+k^2\mathrm{Var}\,A\big)-\frac k2
 =\frac Q2\big(\mathrm{Var}\,\xi'+k^2\sigma^2-kg^2\big).
```

The uncertainty relation for $\xi,\xi'$ gives $`\mathrm{Var}\,\xi'\ge (\sigma')^2+g^4/(4\sigma^2)`$, since the symmetric covariance is $\sigma\sigma'$. Thus
$$
 \mathcal E_k\ge\frac Q2\left[(\sigma')^2+
       \left(k\sigma-\frac{g^2}{2\sigma}\right)^2\right].
$$
At zeros of $\sigma$ use the weaker $\mathcal E_k\ge Q(\sigma')^2/2$ almost everywhere, by the derivative bound for a norm. Cauchy–Schwarz applied to $\int\sigma'$ yields

```math
 \boxed{\int_0^T\mathcal E_k\,ds\ \ge\ \frac{g(T)^2}{4kW}
 \ \ge\ \frac{1-q}{4kT}} \tag{4}
```

for $q\le Q\le1$. A smooth finite-time switch cannot stay at the instantaneous vacuum throughout while attaining minimum endpoint noise. This bound already applies to one mode and requires no later external probe.

The model of section 3 has $\xi=g c$ on a transverse mode. For nonzero modes in the free vacuum it gives $\mathcal E_k=Q(g')^2/(4k)$. The first inequality of (4) becomes equality for constant $Qg'$, or a linear ramp of $\arctan g$, on the open switching interval. To meet zero endpoint derivatives one can smooth its ends over intervals of length tending to zero, keeping the slopes bounded and fixing the net angle. The ratio to the first bound tends to one. This is a sharp coefficient over switching schedules. The numerical example in the [transcript](results.txt) uses the different smooth choice $g=S(s)$ on $[0,1]$.

For one Maxwell field on the torus, two transverse polarizations and spherical cutoff $\Lambda$, the summed lower bound is
$$
 \frac{g(T)^2}{2 W}\sum_{0<|n|\le\Lambda}\frac1{|n|}
 =\frac{\pi g(T)^2}{W}\Lambda^2+o(\Lambda^2).
$$
The two opposite lattice vectors count the two real sine and cosine modes. The asymptotic follows by rescaling to the unit ball, where the integral of $1/|x|$ is $2\pi$. The small central region contributes $O(\epsilon^2)$ after rescaling, by grouping lattice points into shells of equal maximum coordinate. Arbitrarily smooth switching alone does not keep this integrated field quantity finite in the continuum.

**Scope of the divergence.** Equation (4) uses the measured port and instantaneous vacuum subtraction. The full free Hamiltonian in section 3 has constant expectation after its own vacuum subtraction. The transient term $g'\mathbf c$ explains the difference. The bound does not identify the cost with a renormalized stress tensor, heat, or work by a physical battery. It rules out assigning this particular finite transient budget to all modes at once. A dispersive or bandwidth-limited model can change the high-frequency assumptions.

## 5. Reading two signs locally in the reversible model

Use the [two windows of the classical line](../Line/README.md), $R=1/2$, $T=0.3$, $a_1=0$, $a_2=2.3$. With $t_j=(s-a_j)/T$ clipped to $[0,1]$, set

```math
 Q=1-\tfrac14\sum_j S(t_j),\qquad
 G_j=16t_j^2(1-t_j)^2,\qquad I=\int G_j\,ds=0.32R .
```

The $Q$ here matches the first-lap line schedule. The triplet coupling is $g=\sqrt{1/Q-1}$, distinct from the line transformer coefficient. At the first start $g$ grows as $s^{3/2}$, so $g'$ is continuous and $g''$ is locally integrable. Interpret (3) weakly there. The pointer uses only continuous functions of $Q$.

Use the incident six-beam coherent states and prescribed common scale $b$ of R50, *A light signal that gravity cannot decode*. Supply the selected field with the triplet in its conformal vacuum for nonzero modes. For each uniform triplet mode take a centered Gaussian wave packet of momentum variance $1/2$. The Maxwell electric zero mode is fixed at zero initially. Frozen pointers read the negative of the complementary electric observable in section 3. Their equations are

```math
 X_j'=\frac{G_j}{b}\left(\sqrt{1-Q}\,E_{0y}-\sqrt Q\,c_y'\right),
 \qquad p_j'=0 .
```

Here the velocities include the response to both pointers. These equations follow by adding $\sum_j p_j$ times the difference between $X_j'$ and its displayed right side to the free Lagrangian. Quantize the coupled system from the start with the independent Gaussian blanks from R50, *Can the observer make and keep both readings?* The apparatus acts throughout the torus. Only local pointer records in the ball are used for the decision.

### Conditional means

The pointer momentum means are zero. On each plateau $E_{0y}$ therefore has mean $d_j V$ for two independent fair signs, $V=1200/R^2$, and $c_y'$ has zero mean. In each slot $`G_j\,ds/I=dS`$. The capture amplitude averaged with this weight is

```math
 \int_0^1 \frac{\sqrt{j-1+u}}2\,du
 =\begin{cases}1/3&j=1,\\(2\sqrt2-1)/3&j=2.\end{cases}
```

The prescribed scale satisfies $1/b>0.96$ through the first window by the R50 light scale equation, since $|(1/b)'|<2.01/20$. Throughout both windows $b<1.26$. The signed scaled means $R^2 d_j\langle X_j\rangle/I$ are therefore at least 384 and greater than 476, respectively, pointwise in the ball. Absolute means before scaling are bounded by $V$ for $X_j/I$.

### Covariance, disturbance and record budget

For a real cell test $h$ supported in the ball let $`S_0=\|h\|^2`$, $`S_1=\|\nabla h\|^2`$, $`S_2=\|\Delta h\|^2`$ in normalized volume. Use $\nu=1/(2R)$ and $L=6/R$ here. Both free systems are energy-norm isometries mode by mode, the Maxwell system including the stationary longitudinal electric subspace. The latter subspace is needed for the pointer-induced shift of the displacement field. The free row measuring the selected combination at any time has norm at most one, since its two weights have squared sum one. Time averaging cannot increase the bound. The nonzero-mode covariance is bounded by $k/2$ times identity in electric, magnetic and triplet velocity and scaled-coordinate variables. Thus the free contribution to $\mathrm{Var}(X_j(h)/I)$ is bounded by
$$
 \tfrac12\sqrt{S_0S_1}+\tfrac12|\widehat h(0)|^2 .
$$

For a unit pointer momentum in slot $l$, the Maxwell and triplet velocity equations are driven by the derivatives of $G_l\sqrt{1-Q}/b$ and $-G_l\sqrt Q/b$ respectively, up to a common sign convention. This follows by differentiating the kinetic momenta, which include the velocity couplings. For Maxwell retain the local electric equation with its full vector source, as in the R50 gauge constraint calculation in *Quantum access to the two bits*. The total variations are at most $2\sqrt{1-Q_{\rm end}}$ and $2\sqrt{Q_{\rm start}}$. Indeed a single-hump nonnegative gate times a nonnegative decreasing factor has total positive variation at most that factor's starting value. For an increasing factor use total negative variation and its ending value. Each product starts and ends at zero. Multiplication by the decreasing $1/b\le1$ cannot increase positive variation.

Consequently the squared norm of the combined driven state is at most $4(1-Q_{\rm end}+Q_{\rm start})=5$ per unit momentum. The averaged readout row still has norm at most one. Two independent pointer momenta of per-mode variance $\nu/(1+k^2/L^2)^2$ contribute at most $10\nu S_0$. As in R50 the initial position has zero symmetric covariance with its own momentum. The resulting bound is
$$
 \mathrm{Var}(X_j(h)/I)\le
 \tfrac12\sqrt{S_0S_1}+\tfrac12|\widehat h(0)|^2+10\nu S_0+
 \frac{S_0+2S_1/L^2+S_2/L^4}{4\nu I^2}.
$$
This is within the variance envelope of R50, *Two signs at the center before time π*. Indeed $\sqrt{S_1/S_0}\ge\pi/R$ by the Dirichlet inequality on a ball. Apply the interval inequality to $r h$ on each radial ray and integrate, using $\int|\partial_r(rh)|^2 dr=\int r^2|\partial_r h|^2dr$ for smooth interior tests, then take limits. Thus $\tfrac12\sqrt{S_0S_1}\ge(2\nu+1/2)S_0$ and $|\widehat h(0)|^2\le S_0$.

The two pointers freeze after their gates and commute by canonical evolution. The finite-mode argument passes to these smeared linear tests by the summable variance estimates. At fixed scale the total extra expected free conformal energy of the driven fields over the same coherent input is bounded by $5\sum_n\nu/(1+|n|^2/L^2)^2$, using the two response bounds, the energy factor $1/2$ and centered independent momenta. This sum converges. It uses the underlying free variables, distinct from (4).

With the R50 local amplifiers, 22,209 cells, 30-bit words and latency assumptions, overflow is below $3\times10^{-38}$. The scaled standard deviation is below 54.90. Outside overflow the two absolute rounding errors sum to less than 5.423. Since $(384-5.423)/54.90>6.8$, a Gaussian union bound for a tie, error or overflow is
$$
 3\times10^{-38}+2e^{-6.8^2/2}<2\times10^{-10}.
$$
The comparison uses both signs independently and needs no statistical independence of the output errors. The late answer is still unpredictable from the early region alone. At fixed early sign, the incident states agree on that region by the R50 preparation, the apparatus and bath are initialized independently, and the equations propagate locally. The stored signs are in the material pointers. This does not establish a gravitational solution with quantum records, a finite physical amplifier, or quantization of the [classical line](../Line/README.md).

## Reproduction

Run `python -B check.py` with Python 3. The [transcript](results.txt) includes finite-resolution bounds, symplectic checks, the impulse comparison, exact switching integrals and cutoff sums. In the symplectic check the input quadratures are $(x,y)$ for Maxwell and $(z,w)$ for one transverse triplet mode. The output rows before their common factor $\sqrt Q$ are
$$
 x+gz,\qquad y+gw+(g'/k)z,\qquad z-gx,\qquad
 w-gy+(Qg'/k)(x+gz).
$$
The last pair supplies a commuting canonical completion. The numerical integrations serve as checks. The inequalities and continuum statements are proved above.
