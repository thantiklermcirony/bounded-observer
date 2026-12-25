[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can a clock see who paid when total charge stays fixed?

**Daniel John Murray · Bounded Observer R133 · Conditional mathematics**

[Lean](../../../../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R133/Clock/Clock-log.txt) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R133/Clock/check.py) · [Synthetic results](../../../../papers/signal-2026-12-25/Inside-R133/Clock/check.txt)

A meter of the total alone cannot see an exchange. If both components source gravity in the same way, adding an arbitrarily good clock watching the same geometry still fails. But if one component behaves as radiation and its supply behaves as dust, they have different pressures. At a common scale their energies can balance exactly while their effect on acceleration is different. The first distinguishing measurement in this model is **the third derivative of one clock reading against the other**.

**Four trajectories also distinguish an inverse square-root travel density from an inverse first power without knowing the charge spacing.** The test below uses how the acceleration contrast changes with speed.

The assignment of distinct matter types is an added physical premise. The model keeps the sum of normalized charges fixed. It does not keep the sum of their gravitating energies identical at every scale. That stronger condition would remove the signal.

## 1. Hold the exchange fixed at one scale

Take a homogeneous cell on an expanding branch. Multiply the proper-lapse constraint by the scale $a>0$. Radiation contributes a constant, dust a multiple of $a$. Their canonical times advance in ratio $1:a$. See [Pinto-Neto, Santini and Falciano, equations 18–27](https://arxiv.org/pdf/gr-qc/0505109#page=7). Rescale the dust charge by $s>0$ and its clock inversely. Write $x=a/s$. Use

$$
 C=q+d x+V(a)+f+(1-f)x-K(a,p)=0.
$$

Here $q$ is an adjustable **additional** radiation charge with clock $R$, and $d>0$ an additional dust charge with clock $Y$. The background $V$ is fixed. The target has radiation charge $f\in[0,1]$ and its supply has scaled dust charge $1-f$. These remain constant during one run. At $a=s$ the two contributions sum to one for every split. Compare separately prepared runs crossing that landmark with the same $q,d$ on the same regular momentum branch. There is no assumption that an arbitrary exchange at another scale would conserve the constraint. Realizing the preparations is a separate requirement.

A prime denotes differentiation with respect to $R$. A common lapse cancels. Put $U_0=d x+V(a)$. The Hamilton equations are

```math
 Y'=x,\qquad a'=-K_p,\qquad p'=K_a-U_0'{}_{\!a}-(1-f)/s ,
```

where $`U_0'{}_{\!a}`$ denotes the derivative in $a$. At the crossing, $K(s,p)=q+U_0(s)+1$, independent of $f$. Therefore $Y'=1$ and $Y''=-K_p/s$ agree for all splits. Differentiating once more gives

```math
 Y'''=\frac{K_{pa}K_p-K_{pp}\big(K_a-U_0'{}_{\!a}-(1-f)/s\big)}{s}.
```

For any two preparations $f,g$ let $\Delta$ mean the former minus the latter. At the common crossing

$$
 \Delta Y'''=-\frac{K_{pp}}{s^2}(f-g),\qquad
 \partial_q[(Y'')^2]=\frac{2K_{pp}}{s^2}.
$$

The second identity follows from $\partial_q p=1/K_p$ at fixed $a=s$. It requires smoothness, $K_p\ne0$ and no additional dependence of kinetics or background on $q$. Thus the following recovers the difference without fitting the dispersion or knowing $s$,

```math
 \boxed{ f-g=-2Y'\,\frac{\Delta Y'''}{\partial_q[(Y'')^2]} } .
```

This requires $K_{pp}\ne0$. The factor $Y'$ equals one in the chosen units. It makes the ratio invariant under unknown common affine changes of both clocks. Under $R\mapsto uR+r$, $Y\mapsto vY+y$ with $u,v>0$, the three factors scale by $v/u,v/u^3,v^2/u^4$ respectively. The crossing landmark must still be recognizable. An unknown positive charge scale rescales the inferred difference, preserving signs and ratios. There is no need to read the target charge. The slope calibration **does** require independently repeatable radiation steps. For a sign test alone, knowing the sign of $K_{pp}$ suffices.

For five charge labels let $\mathcal E(z)=(z_{-2}-4z_{-1}+6z_0-4z_1+z_2)/4$. The cost of a second unread copy minus the first in R132 equals $\mathcal E(f)$. Since constants cancel, the same formula with $\mathcal E(Y''')$ replacing $\Delta Y'''$ reads that excess. The result concerns the charge labels of the finite model. For random labels, averaging this linear observable requires identical kinematics at the crossing on every branch and unbiased sampling.

### Four trajectories can identify the travel exponent

There is a second use of the same clock signal. Hold a nonzero partition contrast $f-g$ fixed and repeat it at two different radiation settings. Neither the size of the contrast nor the spacing of the settings has to be known. At the pivot suppose the positive travel density has the form

$$
 -1/K_p=\kappa U^{-r},\qquad U=q+U_0(s)+1,\qquad r>0.
$$

The local kinetic factor $\kappa>0$ may be unknown. It must be unchanged. Differentiating in momentum gives $K_{pp}=rU^{2r-1}/\kappa^2$. Put $v=|Y''|$ and $J=|\Delta Y'''|$ at the crossing. Then $v$ scales as $U^r$ and $J$ as $U^{2r-1}$. Use the same positive clock gains. With $v_2>v_1$ set

$$
 A=\log(v_2/v_1),\qquad D=\log(J_2/J_1).
 \qquad \boxed{r=A/(2A-D)}
$$

In particular **unchanged nonzero $J$ at two distinct speeds selects $r=1/2$ in this entire family**. A logarithmic phase requires $J_2/J_1=v_2/v_1$. This is a comparison of local derivatives from four trajectories. Finitely many imperfect ticks need derivative bounds such as those below. To separate just these two exponents, if every estimated positive $v,J$ has relative error at most $\eta<1$, let $b=\log((1+\eta)/(1-\eta))$. The measured log ratios have errors at most $b$ each. The half exponent requires $|\widehat D|\le b$, the log law requires $|\widehat D-\widehat A|\le2b$. These acceptance intervals are disjoint when $\widehat A>3b$. A small difference of two large third derivatives needs correspondingly good **absolute** resolution before this relative bound applies.

Without a power assumption, a continuum of equal **signed** responses $\Delta Y'''$ forces constant $K_{pp}$ over the sampled momentum interval, since $\partial p/\partial q=1/K_p\ne0$. Integration gives a quadratic in momentum up to linear and constant terms at that scale. Even a uniform relative variation of at most $\eta$ around a reference response gives a Taylor remainder after quadratic order bounded by $\eta |K_{pp}(p_0)|(p-p_0)^2/2$. Two isolated matches cannot give that conclusion. For example a small smooth perturbation of $K$ supported strictly between the sampled momenta leaves both responses and speeds unchanged. The local test requires the specified source profiles, a common crossing, fixed kinetic law and shared clock units. No spatially integrated travel-time calibration is needed.

## 2. A finite clock comparison

If the fourth derivative of $Y$ has magnitude at most $L$ for three radiation steps $h$ after the crossing, estimate $Y'''$ by the third forward difference divided by $h^3$. It equals the average of $Y'''$ at the sum of three independent uniform offsets in $[0,h]$, by three applications of the fundamental theorem. With absolute read error $e$ at each scheduled point, the total error is at most $3Lh/2+8e/h^3$. Include timing jitter via a bound on $|Y'|$ times the timing error. Applying $\mathcal E$ multiplies this budget by at most four. The optimal $h$ for this upper bound satisfies $h^4=16e/L$ when $L,e>0$ and the chosen interval is admissible. The derivative calibration needs an independent slope bound if estimated on a finite grid.

For an exact example use $K=p^2/2$, $s=1$, $V=0$, $d=1/2$. With $t=R-R_{\rm crossing}$, expansion speed $w=\sqrt{2(q+3/2)}$ and zero dust origin,

$$
 Y(t)=t+w t^2/2+(3/2-f)t^3/6.
$$

The four readings at $t=0,1,2,3$ recover the third derivative exactly. The second forward difference at the first three points minus the third difference gives $w$. Charges $q=1/2,3$ give $w=2,3$, so the calibration slope of $w^2$ is exactly two. For $f_j=1/2+j^2/32+cj^4$, $|j|\le2$, the excess inferred at either speed is zero for $c=0$ and $3/256$ for $c=1/512$. Allowing $10^{-5}$ error per dust reading costs at most $0.00032$ on the excess with the stated exact gain. This is a synthetic discrimination test.

### What defeats the test

* If target and supply both have the same profile $b(x)$ their contribution is $b(x)$ for every split. All geometric clock histories with the same initial data agree, including any derivatives. For a kinetic law affine in momentum throughout a sampled region, $a'=-K_p$ is independent of momentum, also erasing this trajectory signal. An isolated zero of $K_{pp}$ removes the local test alone.
* If the background is allowed to change between preparations, replacing $f_j$ by $f_j+\delta_j$ and $V$ by $V+\delta_j(x-1)$ preserves the **entire constraint** pointwise. Taking $\delta_j=j^4/512$ hides the displayed positive excess exactly. This can be mimicked by shifting background radiation and dust in opposite directions, given enough positive reserve. Independent source control matters. Randomizing run order does not remove label-dependent cross-talk.
* If the objective is the original geometric kinetic energy itself, a matter label $f$ is not automatically that energy. A demonstrated transfer into this source sector or an independent identification is needed. The calculation does not derive a gravitating charge from an arbitrary mark.

## 3. A separate quantum implementation in the R129–132 cell

Use an additional radiation clock and read its charge $q$ under the additive constraint. In this alternative the apparatus does not need the classical derivative readings. Let a bounded target observable $F$ have spectrum in $[0,1]$. On a matched charge sector the supply is $I-F$. Write

$$
 C=q+H,\qquad H=H_0\otimes I+I\otimes F+x\otimes(I-F),\qquad x=a/s .
$$

The common self-adjoint $H_0$ on the cell includes the remaining sources. Keep the interval finite. The sign convention matches the radiation equation of R131. Use the same raw spatial launch $\psi$ and a preparation $\chi_j$ of the matched sector at each label. Let $\lambda=\langle H_0\rangle_\psi$, $\mu=\langle x\rangle_\psi$ and $f_j=\langle F\rangle_{\chi_j}$. For the ideal spectral reading $q=-E$ on a draw from the raw spectral measure of $H$,

$$
 \mathbb E_j q=-\lambda-\mu+(\mu-1)f_j.
$$

This identity includes the supply's full gravitational contribution. It needs neither commutation of $H_0$ with $x$ nor any particular dispersion. The common unknown origin cancels. The launch must sample $\mu\ne1$. A fixed positive affine readout preserves the sign for $\mu>1$. The differential null result for identical matter profiles continues to hold exactly, since then the operator becomes independent of the split.

The clock belongs to the closed constraint, but these are **distinct preparations**. It is not claimed that $q$ changes in time along a solution or that the mark alone converts one physical solution to another. A joint shift conserving $F+(I-F)$ need not commute with $H$ away from $x=1$. The product state is the input to projection or history preparation, not an unentangled physical solution.

### An explicit width budget

Take $W=2^{24}$, $P=W^4$, the Dirichlet interval $[0,9W]$, $s=3W$, and a flat launch patch with $H_0=\partial_a^2/(4P)+2P$. This specializes the cell and sets the extra classical dust spectator to zero. Use an interval of length $\ell=2^{14}$ centred on $6W$. In that interval take $\psi$ proportional to

```math
 \exp(-2iP\sqrt2\,a)\sin^2(\pi(a-a_{\rm left})/\ell)
```

and zero elsewhere. The envelope and first derivative match zero at the endpoints, so it lies in the Dirichlet operator domain. Then $\mu=2$. Conjugating the carrier cancels $2P$ and leaves $-i\sqrt2\partial_a+\partial_a^2/(4P)$. The normalized envelope has first and second derivative norms $2\pi/(\sqrt3\ell)$ and $4\pi^2/(\sqrt3\ell^2)$. Thus **conditional on each eigenvalue** $f$ of the matched label, the raw energy $E$ obeys

```math
 \|E-c\|_2\le \frac{2\sqrt{2/3}\pi}{\ell}
 +\frac{\pi^2}{\sqrt3 P\ell^2}+\frac{\ell}{6W}
 <\sigma=1/2000,\qquad c=2-f .
```

This carrier uses a specified kinetic model. The example does not independently select it. More generally the bounds below use $|c|\le4$ and the stated conditional RMS budget, with $c$ allowed a common shift. Because $F$ commutes with $H$, the spectral statistics are a mixture of these conditional measures even for coherent label preparations.

There are two distinct physical readings.

* **Exact weak constraint with a continuous band.** Use the R131 prescription with $\delta(q+H)$ weighting against a constant clock profile on $|q|<16$ and Lebesgue measure. The unit slope in $q$ selects the raw spectrum conditioned on $|E|<16$. This is a distributional construction. It requires a physical inner product and a way to prepare the selected state. For background on group averaging see [Marolf](https://arxiv.org/abs/gr-qc/0011112). At each $f$ the lost mass is at most $\sigma^2/144$. The lost first absolute moment about $c$ is at most $\sigma^2/12$. About the full raw mean add at most one more lost mass since $c$ varies over a unit interval. Thus the conditional bias after normalization is at most $(\sigma^2/12+\sigma^2/144)/(1-\sigma^2/144)<3\cdot10^{-8}$. Any additional reading error must be added. The matter clock can carry a positive reference charge already included in $H_0$, with signed $q$ denoting the offset.
* **Finite clock with an approximate constraint.** With even $M=2^{22}$, step $\delta=1/16$, integer $`-M/2\le k<M/2`$, use $q_k=2\pi k/(M\delta)$ and $w_j=\sqrt{2/(M-1)}\sin(\pi j/(M-1))$ for $`0\le j<M`$. Form the normalized history of the raw state $\Psi$,

$$
 \Omega=M^{-1/2}\sum_{k,j}|k\rangle w_j e^{-ij\delta q_k} e^{-ij\delta H}\Psi .
$$

This second prescription requires controlled propagation up to $(M-1)/16$ and a coherent clock register. It needs no energy list. Conditional on $E$, Fourier orthogonality and the sine recurrence give $\mathbb E_E\cos(\delta(q+E))=\cos(\pi/(M-1))$. The wrap term vanishes because both endpoint weights are zero. On $|E|<16$, $|\delta(q+E)|\le\pi+1$ and $|e^{it}-1|\ge |t|/3$ in this range by concavity of sine on the half-interval. Hence the conditional RMS of $q+E$ is at most $\alpha=48\pi/(M-1)<0.000036$.

Outside this band, $|E-c|\ge12$ and $|q+c|\le 16\pi+4\le5|E-c|$. Therefore $|q+E|\le6|E-c|\le(E-c)^2/2$. Combining the bands gives

```math
 |\mathbb E(q+E)|\le\alpha+\sigma^2/2<0.00004,\qquad
 \|(q+H)\Omega\|\le\alpha+6\sigma<0.0031.
```

The readout bound is separate from the residual. For each fixed label eigenvalue $\mathbb E[(q+c)^2]\le(\sigma+\alpha)^2+25\sigma^2<(0.003)^2$. The standard deviation for a mixture is at most $0.503$ by adding the standard deviation of $c$, at most $1/2$.

### A simultaneous finite decision

In unit charge coordinates assume independent history preparations. Take the median of 41 group means per label with 2,048 samples in each group for deterministic charge labels, or 52 million per group for unrestricted mixtures. Chebyshev's inequality bounds the chance that one group misses its expected reading by more than $0.0002$ by $1/8$. A union bound on 21 failing groups gives failure at most $19\cdot2^{41}/8^{21}<10^{-5}$ across 19 labels. A common affine calibration is harmless if error allowances scale with its gain. Allow further bounded drift or rounding of $10^{-5}$ in charge units. Together with the finite-clock bias the per-label error is below $1/4000$ and each estimated excess is within $1/1000$. The independence assumption concerns the sample errors before the additional bounded perturbation.

For the R132 finite test with initial cost one tenth of the full unit span, some true excess among the 15 centres of radius nine is at least $19/8400$. One short derivation uses $G_j=(f_{j+1}+f_{j-1})/2-f_j$, so the excess is its centred half second difference. Symmetrize $f$ about zero and let $\epsilon$ be the largest excess or zero, whichever is larger. Subtract $\epsilon j^2(j^2-1)/6$ from $f_j$, obtaining $b_j$ with concave costs $h_j$. Put $d_i=h_{i-1}-h_i$, nondecreasing for $1\le i<9$. Summing twice gives $`b_k=b_0+k^2 G_0-\sum_{i<k,\ i\ge1}(k-i)(k-i+1)d_i`$. The weights sum to $T_k=k(k^2-1)/3$. Their normalized upper tails $T_{k-i+1}/T_k$ increase with $k$ since $T_{k+1}/T_k$ decreases for $k\ge2$. Thus the weighted mean drop at 6 is no larger than at 9. Substituting $0\le f_0,f_9$ yields $1\ge f_6\ge(99/8)G_0-105\epsilon$. With $G_0=1/10$ this forces $\epsilon\ge19/8400$. Consequently at least one recorded excess clears the error allowance on the simultaneous success event. This is a resource upper bound for an engineered model, not a feasible cosmological observation.

## Verification boundary

Run **python -B check.py** to verify the rational identities, synthetic clock readings, drift counterexample, error budgets and trial counts. A separate floating-point calculation uses small Fourier clocks. The 20 statements in **Clock.lean** check the algebraic implications, derivative conversion, cubic stencil and scalar inequalities. Dynamics, physical state preparation, spectral arguments, probability estimates and the finite extremal argument above are written reasoning. A clock able to reset charge, choose the two matter species or realize the coherent history is an input. None of these operations has been established for our universe.
