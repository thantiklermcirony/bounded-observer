# When the detector hides the answer

**Daniel John Murray · Bounded Observer programme · Working note following R66**  
[Edition overview](../../../R66/README.md) · [Nine readings](../../../R66/Return/Nine.md) · [Clock and fields](../../../R66/Return/README.md) · [Lean](Exposure.lean) · [Numerical test](check_exposure.py) · [Results](exposure_results.txt)

**Question.** The comparisons in R66 were made at points. A finite observer may instead accumulate an exposure over an interval. Can a calibration that is identical at every location hide the very difference we seek to observe?

Yes. Even an unlimited number of readings with that instrument can be insufficient. A second way of weighting the same interval can change what one can infer. The precise results below concern positive signals and specified measurement channels.

## 1. A smooth detector that loses the sign everywhere

Take $f_0(s)=\cosh(\lambda s)$ and $f_1(s)=f_0(s)(1+\rho\cos(\omega s))$, with $\lambda,\omega>0$ and $0<\rho<1$. They are strictly positive. Their curvatures $-f''/f$ at zero are $-\lambda^2$ and $-\lambda^2+\rho\omega^2/(1+\rho)$, respectively. Choose $\omega$ large enough to give opposite signs. The normalization at zero need not be known. If both metrics must take value one at zero, normalize $f_1$ by $1+\rho$ and allow the corresponding unknown constant gain. The following unnormalized construction works at identical gain.

Set $a=\pi/\omega$ and $b=\cosh(\lambda a)$. Define a nonnegative, constant-preserving average
$$
              Tf(s)=\frac{f(s-a)+2bf(s)+f(s+a)}{2+2b}.
$$
Then $Tf_1=Tf_0$ at **every** $s$. Indeed the cosine changes sign at either shift and $f_0(s-a)+f_0(s+a)=2bf_0(s)$. The terms proportional to $\rho$ cancel exactly. This last algebraic step is [Exposure.invisible](Exposure.lean).

Average $Tf$ again against any smooth compactly supported nonnegative unit-mass window. The result is a single ordinary smooth nonnegative window with the same blindness, formed by adding three translated copies with the indicated weights. Translating the entire window makes it causal relative to the end of the pulse. Both signals now give the same complete exposure history. No inference that uses only that history can distinguish them, even with perfect precision. This is an existence example of a blind window, with its parameters chosen for these profiles. It does not assert that every averaging rule loses this particular signal.

## 2. Two differently weighted readings of one interval

For any positive continuous $f$ let $w>0$ be the field-distance width. Keep the ordinary area and the area with a weight declining linearly to zero,

```math
 A(s)=\int_0^w f(s+t)\,dt,\qquad B(s)=\int_0^w(w-t)f(s+t)\,dt.
```

They are available at the end of the interval. Elementary endpoint differentiation gives
$$
                     B'(s)=A(s)-wf(s). \tag{1}
$$
Thus both curves together determine the original profile. This pair uses ideal sharp edges, different from the smooth blind window in §1. It suffices to observe two functions along **one** clock. This is a continuum result.

There is a useful consequence without relative calibration. If **each** of $A$ and $B$ obeys $Y(s+h)+Y(s-h)=2cY(s)$ with the same $c$ for every center on an open interval, differentiate the second recurrence and subtract from the first. Equation (1) forces the same recurrence for $f$ wherever these relations hold in a neighborhood. The separate constant gains need not be known. This gives a way to transfer the [two-spacing result](../../../R66/Return/README.md) from exposures back to the signal, subject to the interval and sign conditions there. A finite grid alone does not license differentiating a recurrence.

In [Exposure.lean](Exposure.lean), the inputs to the derivative proof are antiderivatives $F'=f$ and $G'(x)=xf(x)$. The formulas are $A(s)=F(s+w)-F(s)$ and $B(s)=(s+w)A(s)-G(s+w)+G(s)$. The theorem **recover** checks (1) and **shift_law** proves the real-line recurrence implication.

## 3. The finite price of differentiating

Use normalized readings $U=A/w$ and $V=2B/w^2$. Given absolute errors at most $\eta$ in each reading and a known Lipschitz constant $L$ for $f$ on the needed interval, form
$$
 \widehat f(s)=\widehat U(s)-\frac{w}{2\delta}
         [\widehat V(s+\delta)-\widehat V(s)],\qquad \delta>0 .
$$
By (1), $V'=2(U-f)/w$. Since $U$ is also $L$-Lipschitz, $V'$ is $4L/w$-Lipschitz. Integrating the derivative over $[s,s+\delta]$ gives
$$
 |\widehat f(s)-f(s)|\le\eta+w\eta/\delta+L\delta.
$$
When it fits the clock window and $L,\eta>0$, $\delta=\sqrt{w\eta/L}$ gives $\eta+2\sqrt{w\eta L}$. This finite inversion requires calibrated relative gains. A common overall unknown gain can be absorbed into $f$ and the bounds. At $w=0.42$, $L=6$ and $\eta=10^{-7}$ the optimum is near $8.37\times10^{-5}$. The [numerical check](exposure_results.txt) shows that taking still smaller shifts can increase the worst error. No derivative prior follows from boundedness.

## 4. A finite local quantum record under a mean-source prescription

Return to the [post-pulse core](../../../R66/Constraint/README.md). Grant a material worldline direct local access to the positive scalar $M$ of [R66](../../../R66/Return/README.md), including the nonlinear ratio and square root. This is a **new interaction assumption**. In a region with both currents nonzero, clock distance $\sigma$ increasing and constant gains, $M(s)=C f(s)$ at $s=\sigma$, $C>0$. Assume $m\le M\le M_{\max}$ for positive known bounds throughout the chosen windows. Use the mean-action convention of [the passive reader](../../../R66/Medium/README.md). Attach a finite bank of qubits to a single material element. In proper time let each have the local interaction

```math
 H_i/\hbar=-\tfrac12 g Z_i\,\frac{d\sigma}{d\tau_{\rm proper}}\,
                  k(\sigma-s_i)\,M(\sigma),
```

where $k$ is a nonnegative normalized fixed profile of finite width, zero outside $[0,w]$. Each qubit starts in the equal superposition of the two $Z$ levels. The added classical source is the variation of the expectation in the worldline action. Every $\langle Z_i\rangle$ and its time derivatives are zero on the solution. Thus this added term changes no mean field equation or mean constraint on the background, as long as the smooth local coefficients are defined. A smooth $k$ suffices in this section. The rest material, blank storage and control addresses are granted. Read after switch-off.

The relative phase written at address $i$ is $gY_i$, where $`Y_i=\int k(t) M(s_i+t)\,dt`$. The factor $d\sigma/d\tau_{\rm proper}$ removed the unknown clock speed. The expectation of the negative Pauli $Y$ observable is $\sin(gY_i)$. Take $`0<gM_{\max}\le\pi/4`$. With $N$ independent qubits per address, clip the sample mean into $[0,1/\sqrt2]$ and apply $\arcsin/g$. This inverse is $\sqrt2/g$-Lipschitz there. By the variance bound and a union bound, all nine estimates have absolute error at most $\eta$ except with probability at most
$$
                              \frac{18}{Ng^2\eta^2}.
$$
There is no requirement of independence *between* addresses in the union bound. For two calibrated channels and 27 estimates as in §3 the numerator becomes 54. Ideal box and ramp edges can instead be treated as piecewise controls or approximated, with an added deterministic bias bounded by $M_{\max}$ times the $L^1$ change of each normalized window.

**A useful distinction.** For the three restricted profiles $\cosh s,1,\cos s$ on a positive patch, integration against *any* translated common profile preserves the exact comparison, because the same linear recurrence holds at every translated center. In that restricted problem there is no need to invert the detector. For $`0<h\le1`$ choose nine equally spaced addresses and set $\eta=m h^2/64$. All true one-step ratios are $\cosh h,1,\cos h$ respectively. Relative error in a raw exposure is at most $h^2/64$. The absolute error in its ratio is at most $`\cosh(1)\,2h^2/63<h^2/20`$. Since $\cosh h-1\ge h^2/2$ and $1-\cos h\ge11h^2/24$, thresholds $1\pm h^2/4$ distinguish these rows. This uses a known three-law restriction. A single triple suffices for that classification. The nine positions also allow both longer-spacing consistency comparisons, whose errors must be included when using the [finite bands](../../../R66/Return/Nine.md). Reusing readings gives algebraic checks, not independent experimental evidence.

One can fit the addresses inside the stated post-pulse interval by taking $s_0=11\epsilon/64$, $h=\epsilon/160$, $w=h$ and $s_i=s_0+ih$ for $0\le i\le8$. The last exposure ends before $15\epsilon/64$. At fixed $g,m$ and target error probability, $N=O(h^{-4})$ per address suffices by the displayed bound. The construction assumes a bank large enough at a material point, independent blank qubits, prescribed sharp field sensitivity and a classical source driven only by the mean. A narrower trigger can require larger instantaneous coupling. The bound on qubit count is not a bound on total physical cost.

## 5. If the decision alone matters, how much exposure is necessary?

The direct independent readout above has a large price. For the **illustrative** choice $\epsilon=1/8$, $h=\epsilon/160$, $m=0.75$, $M_{\max}=1.5$, $g=0.5$, and target failure $0.01$, the sufficient count from the union bound is about $1.41\times10^{20}$ qubits per address. This is an estimate for the prescribed exposure histories. The small-launch existence argument for the post-pulse core does not establish a numerical cutoff including this particular $\epsilon$.

For just the three alternatives one can do better. Here is a matched upper and lower **scaling** under a specific phase-access restriction. Let the known amplitude bounds and coupling be the same as in the illustration. Take $\epsilon=160h\le1$ small enough for the histories to exist. Grant ideal coherent preparation of local qubits and the inverse preparation after switch-off. Each qubit sees a prescribed real signed weight $v(s)$ with gate

```math
 \exp\!\left[\frac{igZ}{2}\int v(s)M(s)\,ds\right].
```

Count its exposure as $\int|v(s)|ds$. For a protocol sum this exposure over all qubits and all calls. Require the weights to be supported in the post-pulse interval above. Grant arbitrary intervening law-independent gates with additional registers. No other part of the apparatus may report launch time, drift, classical fields or the choice of law to the observer. The input is law-independent. This cost omits preparation depth and stress. The lower bound below is for such circuits with predetermined calls, including controlled gates bounded by the same weight budget.

**Sufficiency.** Let $k_i(s)=k(s-s_i)$ and choose $v=(k_3+k_5)/2-k_4$. Its exposure is at most two. The accumulated relative phase is
$$
                 g Y_4(D_1(4)-1).
$$
Ordinary offsets common to these three exposures cancel. In a block of $n=\lceil h^{-2}\rceil$ qubits use the initial state $(|0^n\rangle+|1^n\rangle)/\sqrt2$. Inverse preparation leaves that phase multiplied by $n$ on a single readout qubit. Every individual $Z$ still has zero mean throughout the sensing interaction. This uses the same expectation-source prescription. The phase is zero for the flat row. In the other two rows it has opposite signs and magnitude lying between
$$
    \tfrac12\cdot0.75\cdot(11/24)
    \quad\text{and}\quad 1\cdot1.5\cdot0.55 .
$$
Indeed $1\le nh^2\le2$, and $|\cosh h-1|, |1-\cos h|\le0.55 h^2$ for $`0<h\le1`$ by the power series. On this phase interval the absolute sine exceeds $0.1$ by $\sin x\ge 2x/\pi$ for $0\le x\le\pi/2$. Repeat on $B$ independent blocks and threshold the average of the negative Pauli $Y$ outcomes at $\pm0.05$. The variance bound gives probability of error at most $400/B$. For $`B=40\,000`$ this is at most one percent. At $h=1/1280$ the sufficient total is $`65\,536\,000\,000`$ qubits, before accounting for gates and storage. This much smaller bound buys a sign decision, **without the nine numerical records**. Neither count is an experimental estimate or an optimal prefactor.

**Necessity in this channel.** It suffices to compare the admissible equal-gain signals $M=1$ and $M=\cosh s$. Throughout the usable interval $`0<s\le37.5h\le1`$. Their pointwise difference is at most $0.55(37.5)^2 h^2<774h^2$. For each gate the operator norm difference is therefore at most $(g/2)774h^2\int|v|$, by $|e^{ix}-e^{iy}|\le |x-y|$. Telescoping the products of unitaries gives the sum bound even with an arbitrary prior entangled input independent of the label. A purification allows mixed states. The final trace distance is at most that norm bound, since for normalized vectors the trace distance of the pure states is at most their vector distance and tracing out registers cannot increase it. A decision with error at most $p<1/2$ on each row requires at least $1-2p$ trace distance, by taking the event that the first row was declared. Consequently the total exposure $Q$ satisfies
$$
                Q\ \ge\ \frac{2(1-2p)}{774g h^2}.
$$
This gives $Q=\Theta(h^{-2})$ at fixed target error and coupling for the restricted phase decision. The allowed amplitudes include these unit-gain signals for sufficiently small $h$. The argument has made the choice of branch easier than recovering the underlying continuous profile. A coherent contrast has large fluctuations of its signed generator even when the mean source is zero. Counting only the mean would hide that cost.

**What remains.** Can the same measurement be implemented with finite local storage density, bounded coupling and pressure fluctuations allowed to create records in other degrees of freedom? Test the ideal local ratio interaction against a realization made from two separate angular channels. The first failure to look for is a loss of phase coherence or a drift in their relative calibration of order $h^2$. The interaction here effectively supplies the nonlinear comparator. Its derivation from simpler matter remains open.

## Reproduction

Use the [R66 environment](../../../R66/Checks.md) with NumPy and Mathlib. Run these commands in this directory.

```text
lean -j4 -DwarningAsError=true Exposure.lean
python -B check_exposure.py
python -B verify.py
```

[Lean transcript](Exposure.log) · [Numerical output](exposure_results.txt)

The three Lean statements check the cancellation, derivative identity and recurrence implication. The stability estimate, the ideal quantum reader and the matched exposure scaling are written arguments. The [verifier](verify.py) compares local files against a [manifest](SHA256SUMS.txt) and repeats the calculations and proofs. The script checks the two example profiles by numerical integration and checks the finite difference bound over a selected interval. It also tests the phase and classification inequalities for selected settings. This working note is separate from the frozen R66 archive.
