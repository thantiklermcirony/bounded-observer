[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Test.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the physical generator give the predicted return?

[Generator algebra](../../collection/Inside-Returns/FixedFlow.lean) · [Collision gate](Device.md) · [Calibration limits](Challenge.md) · [Star parameters](../../collection/Inside-Returns/driver.py)

Two static Hamiltonians can agree on every prepared input to first order in time and on every compressed second moment. On the same four-site example, **one interferometer setting predicts a forbidden event for one Hamiltonian and a 15.32% event rate for the other**. The event can also be used to bound the error of a whole trajectory.

## 1. Define the test before choosing a rival

Let $J$ be an isometry from a $d$-dimensional input space into a finite apparatus. Call its range the clean port, with $\Pi=JJ^\dagger$ and $Q=I-\Pi$. Let $U$ be the calibrated Hermitian collision with $U^2=I$, $A=J^\dagger UJ$, and put

$$
R=2\Pi-I,\qquad H_0=R-U,\qquad B=2(I-A).
$$

Use units with $\hbar=1$ and unit interaction strength. The prediction is $H_0^2J=JB$. Consider **any** time-independent Hermitian generator $H$ with the same initial action

$$
HJ=H_0J=J-UJ.
$$

This equation is an independent assumption or calibration. It implies $J^\dagger HJ=I-A$ and $J^\dagger H^2J=(HJ)^\dagger HJ=B$. The freedom begins in $E=QH^2J$. In fact

$$
H^2J=JB+E,\qquad J^\dagger H^4J-B^2=E^\dagger E.
$$

Thus the fourth-moment discrepancy measures the failure of the squared generator to stay in the clean port. More generally,

```math
\|H^2J-JB\|_F^2=\|E\|_F^2+\|J^\dagger H^2J-B\|_F^2.
```

[PortMoment.lean](../../collection/Inside-Returns/PortMoment.lean) proves the trace discrepancy criterion and all compressed power identities when this total error vanishes. The symbol $Q$ in that file denotes the target $B$ here. The finite-time measurement and stability estimates below are paper arguments.

**Experiment.** Randomly select a clean input $Je_x$ uniformly from an orthonormal basis. Prepare a control in $|+\rangle$, apply $e^{-itH}$ on one arm and $e^{itH}$ on the other, then read the control in the plus/minus basis. Count the joint event **plus and outside the clean port**, dividing by all trials. This [coherent sum of two unitaries](https://arxiv.org/pdf/1202.5822) gives

```math
p(t)=\frac1d\|Q\cos(tH)J\|_F^2.
```

Here $`\|X\|_F^2=\mathrm{tr}\,X^\dagger X`$. An initial entangled reference is unnecessary. In the [fixed-supply implementation](Device.md) the port test can undo the supply preparation and check whether every supply label is back at reference. The target can be ignored. Using only one input can expose a failure but cannot in general certify all columns.

## 2. When a single time suffices

Choose $t>0$ and a known bound $`t\|H\|_{\rm op}\le\alpha<\pi`$, with $0<\alpha$. Write $`\mathrm{sinc}\,\alpha=\sin(\alpha)/\alpha`$. Then

```math
\boxed{\quad
\frac{t^2}{2}\mathrm{sinc}(\alpha)\frac{\|E\|_F}{\sqrt d}
\ \le\ \sqrt{p(t)}\ \le\
\frac{t^2}{2}\frac{\|E\|_F}{\sqrt d}.
\quad}
```

*Proof.* For any Hermitian $X$, $`\|[X,\Pi]\|_F^2=2\|QXJ\|_F^2`$ by separating the two off-diagonal blocks. In an eigenbasis of $H^2$ with eigenvalues $u_a$, the commutator of $f(H^2)$ with $\Pi$ has entries $(f(u_a)-f(u_b))\Pi_{ab}$. Take $f(u)=\cos(t\sqrt u)$. Its derivative is $-t^2\mathrm{sinc}(t\sqrt u)/2$, including at zero by continuity. The sinc function decreases on $[0,\pi]$ since $\sin x-x\cos x$ has derivative $x\sin x\ge0$. Apply the mean value theorem entry by entry and sum the squares. $\square$

An exact zero therefore characterizes $H^2J=JB$ under the initial calibration. For the real family $H_z=H_0+z(I-R)$,

```math
E=-2zQUJ,\qquad \|E\|_F^2=4z^2\mathrm{tr}(I-A^2).
```

A nonzero tail makes $z=0$ the unique passing member within the bandwidth bound. With no bound a single time can miss a failure. For instance $H_1=I-U$ gives $\cos(\pi H_1)=I$.

**An alternative to a bandwidth bound.** Sample the common arm duration from a continuous density positive on a finite interval. Exact zero *average* probability forces zero throughout the interval by continuity. Each matrix entry is analytic in time, hence vanishes identically. Its second derivative at zero gives $E=0$. This removes exact aliases. The quantitative single-time inequality still requires the specified bound. High frequencies with very little weight can hide large fourth moments.

## 3. What this says about the whole motion

Set $s_T(B)=\sin(T\sqrt B)/\sqrt B$, using the value $T$ at zero. Form the candidate trajectory

```math
Y(T)=J\cos(T\sqrt B)-iHJ\,s_T(B).
```

It starts at $J$ and satisfies $`iY'(T)-HY(T)=iE\,s_T(B)`$. Integrating against the unitary propagator and using $`\|s_u(B)\|_{\rm op}\le |u|`$ gives

```math
\frac{\|e^{-iTH}J-Y(T)\|_F}{\sqrt d}
\le\frac{T^2}{2}\frac{\|E\|_F}{\sqrt d}
\le\frac{T^2}{t^2\mathrm{sinc}\,\alpha}\sqrt{p(t)}.
```

With the calibrated first action, $Y(T)=e^{-iTH_0}J$ since $H_0$ has zero residual. Exact passage fixes the entire evolution from the clean port. It leaves $H$ arbitrary on the orthogonal complement of the generated space $\mathrm{span}(J,UJ)$. The finite-error statement is a root mean square over input columns. A worst-case bound can cost a factor $\sqrt d$.

If only the **compressed** first and second moments are independently known to match, the same residual proof still gives the compressed prediction

$$
J^\dagger Y(T)=\cos(T\sqrt B)-i(I-A)s_T(B).
$$

A full apparatus trajectory then need not be unique. For approximate moment calibration let $`\epsilon_k=\|J^\dagger(H^k-H_0^k)J\|_F/\sqrt d`$ for $k=1,2$. Using $H^2J-JB$ as the residual and projecting onto the port gives

```math
\frac{\|J^\dagger(e^{-iTH}-e^{-iTH_0})J\|_F}{\sqrt d}
\le |T|\epsilon_1+\frac{T^2}{2}
\sqrt{\epsilon_2^2+\frac{4p(t)}{t^4\mathrm{sinc}^2\alpha}} .
```

The first term comes from $J^\dagger HJ$ multiplying $s_T(B)$. The square root uses the orthogonal decomposition in section 1. Without even second-moment calibration, $H=0$ always passes the port test. On its own the test certifies invariance under $H^2$.

## 4. A numerical target and a decision rule

For $H_1=I-U$,

$$
\cos(tH_1)=\cos^2(t)I+\sin^2(t)U,\qquad
p_1(t)=\sin^4(t)\left(1-\mathrm{tr}(A^2)/d\right).
$$

In the calibrated collision $A$ is similar to the classical column kernel $K$. Thus $\mathrm{tr}(A^2)/d$ is the mean two-attempt return probability over uniform starting configurations. For a specified input $x$, replace it by $`(K^2)_{xx}`$. This gives the alternative rate from recorded trials alone.

Take the [direct six-bit star](../../collection/Inside-Returns/driver.py) with $n=3,m=4$, $d=16$, uniform sites and ready supply. At $t=\pi/4$ both rivals satisfy $\alpha=\pi/2$ because their norms are at most two.

| Preparation | Two-attempt classical return | Joint event under $H_0$ | Joint event under $H_1$ |
|---|---:|---:|---:|
| Uniform configurations | 0.387310604 | 0 | 0.153172349 |
| Centre opposite the three leaves, $x=1$ | 0.014943813 | 0 | 0.246264047 |

Under the two **ideal** alternatives, reject $H_0$ at the first joint event. With 28 independent fresh uniform trials the probability of missing $H_1$ is $(1-0.153172349\ldots)^{28}<0.00952$. A positive result rejects some part of the ideal null model. Many faults besides $H_1$ can cause it.

More generally, after zero events in a preassigned $N$ independent identical trials, a one-sided upper confidence limit at level $1-\delta$ is $p_{\max}=1-\delta^{1/N}$. This follows by solving $(1-p)^N=\delta$. At 1,000 uniform trials and 95% confidence, $\sqrt{p_{\max}}=0.05469\ldots$. With $\alpha=\pi/2$ this bounds the root mean square trajectory discrepancy at $T=t$ by $0.08592$ in the calibrated model. A finite run cannot establish an exact zero.

## 5. Time reversal, phase and a forward-only check

The two arms must be coherent inverses in a calibrated phase convention. The comparison fixes an energy reference. Adding a scalar to a Hamiltonian changes the relative control phase. It also changes the assumed first action. Reversing a recorded Markov history does not implement $e^{itH}$.

Let the implemented arm unitaries differ from the intended pair by at most $\epsilon_+,\epsilon_-$ in operator norm, including phase errors. With ideal preparation and readout,

$$
|\sqrt{p_{\rm actual}}-\sqrt{p(t)}|\le(\epsilon_++\epsilon_-)/2
$$

by the triangle inequality. A timing error $\Delta t$ costs at most $`\|H\|_{\rm op}|\Delta t|`$ for that arm, and a constant generator error $\Delta H$ over duration $t$ costs at most $`t\|\Delta H\|_{\rm op}`$ by integrating the difference of the propagators. A separate absolute event-probability error bound $\beta$ for readout and preparation replaces $\sqrt{p(t)}$ in the trajectory upper bound by at most $\sqrt{p_{\max}+\beta}+(\epsilon_++\epsilon_-)/2$ after a zero count. Independent, identically distributed observed trials are still required. Uncharacterized drifts or preparation errors can mask a failure.

**If only controlled forward evolution is available**, use $V=e^{-itH}$, and measure two quantities instead,

$$
L=\Pr(\text{outside after }V),\qquad
S=\frac1d\Re\mathrm{tr}(J^\dagger VQVJ),\qquad
\boxed{p(t)=(L+S)/2}.
$$

Indeed $`\|QVJ\|_F^2=\|QV^\dagger J\|_F^2=d-\|J^\dagger VJ\|_F^2`$ by unitarity. Expand the squared norm of their sum. This identity uses the uniform input mixture.

To measure $S$, interfere an idle arm against two forward applications. Between the two, coherently mark the $Q$ component of the moving arm as passing. Mark the entire idle arm as passing. For a pass, score $+1$ or $-1$ according to the plus/minus control readout. For a failure, score zero. The cross term between $Je_x$ and $VQVJe_x$ gives exactly the required real overlap. This needs a coherent port flag and an idle reference but no inverse evolution. Here cancellation occurs between two measured averages. The rule for zero joint counts no longer applies. For example, with $N$ independent pairs of shots, each paired score lies in $[-1/2,1]$ and has variance at most $9/16$ by comparison to the interval midpoint. The average estimates $p(t)$ with absolute error at most $3/(4\sqrt{N\delta})$ except with probability at most $\delta$, by the second-moment inequality.

These are proposed controlled tests on a finite system. They do not supply the apparatus, time standard, calibration or experimental data.
