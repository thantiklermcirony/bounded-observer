# Five settings separate two rules for the same gravitating clock

**R192 · Analytical working result · Daniel John Murray · 26 December 2026**

[Working guide](README.md) · [Numerical stress test](gravity.py) · [Transcript](gravity.txt) · [The earlier homogeneous model](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R186/Main.md)

**Question.** If we give two halves of a clock equal and opposite changes of energy, so the total mean stays fixed, can we tell whether the clock runs from the mean or from each energy separately? The two models in R186 make a surprising prediction. A fourth difference of a measured variance vanishes in the first and is strictly positive in the second. The distinction survives an arbitrary common change of basis and does not require the energy operator and the applied change to commute.

This is a theorem about **two supplied homogeneous dynamics**. The assumption of an independently calibrated affine source is essential. No physical measurement is reported here.

## 1. Common preparation and a phase-free observable

Take the positive dimensionless matter matrix $M(s)=A+sB$ on $n$ states, Hermitian with $M(s)>0$ for $-2h\le s\le2h$, $h>0$, $B\ne0$, $\mathrm{tr}(B)=0$. Write $\langle C\rangle=\mathrm{tr}(C)/n$ and $m=\langle A\rangle$. Include a second register with degenerate internal states. Use the coherent preparation $n^{-1/2}\sum_j|j\rangle|j\rangle$. Within the measurement window the matter operator acts as $M(s)\otimes I$. Include any common scalar energy of the reference in $A$. The active marginal is maximally mixed and remains so under either branch. Thus $\langle M(s)\rangle=m$ throughout the pulse even if the common rate is set by the quantum state. This is one specified joint preparation. Substituting a classical lottery of pure inputs into a state-dependent law can give a different answer.

In the R186 homogeneous model at a constant density profile over the probed interval, use dimensionless duration $t$ absorbing the common generator factor. Up to a scalar, the respective generators are

$$
 G_{\rm mean}(s)=\frac{M(s)}{2\sqrt m},\qquad
 G_{\rm root}(s)=\sqrt{M(s)} .
$$

For the first, multiply the internal matter rate by the density clock conversion proportional to $1/\sqrt{\langle M\rangle}$. For the second take the positive branch of the rescaled constraint before evolution. A fixed extra positive calibration factor on either generator simply multiplies its variance by the square of that factor. Changes in timing as a function of $s$ are outside the test.

Read the probability of **leaving** the joint preparation,

$$
 p_s(t)=1-|\langle e^{-itG(s)}\rangle|^2,\qquad
 V(s)=\lim_{t\to0}p_s(t)/t^2
 =\langle G(s)^2\rangle-\langle G(s)\rangle^2 .
$$

The equality follows by expansion in eigenvectors. Adding even a setting-dependent scalar to the generator changes no reading. If the generator spectrum at a setting has diameter at most $L$, averaging the scalar cosine over all ordered eigenvalue pairs gives $0\le V(s)-p_s(t)/t^2\le t^2 L^4/24$. With a common probability error bound $\epsilon$, the five-reading statistic below has absolute error at most $16(\epsilon/t^2+t^2 L^4/24)$. An unbounded hidden frequency invalidates this finite-time estimate.

## 2. The discriminating theorem

Define

$$
 J=V(2h)+V(-2h)-4V(h)-4V(-h)+6V(0).
$$

For the common rate, $V(s)=(\langle M(s)^2\rangle-m^2)/(4m)$ is quadratic, so $J=0$. For the reduced positive square root, $V(s)=\langle M(s)\rangle-\langle\sqrt{M(s)}\rangle^2$ and **$J>0$**. The second assertion works for any Hermitian $B$ not proportional to $A$. The trace condition is used to keep the common rate fixed and to exclude that proportional case.

### Proof for noncommuting sources

Use the tensor product only as a calculation. Put $L_s=M(s)\otimes I$, $R_s=I\otimes M(s)$. For $u>0$ set $K_s=L_s+uR_s$ and

$$
 P_s(u)=L_s-L_s K_s^{-1} L_s .
$$

At a fixed setting the two tensor factors commute. Their positive scalar eigenvalue pairs $a,b$ have $P_s$ eigenvalue $uab/(a+ub)$. Substituting $u=(a/b)v^2$ in the integral verifies

```math
 \langle\sqrt{M(s)}\rangle^2=
 \frac{1}{\pi n^2}\int_0^\infty u^{-3/2}\mathrm{tr}\,P_s(u)\,du .
```

All integrals here converge separately. Only finite differences of those integrals are used. No commutation between different settings is needed.

At fixed $u$ write $K=K_0$, $L=L_0$, and let primes mean derivatives in $s$. Define

$$
 C=K^{-1/2}K'K^{-1/2},\qquad E=L'-K'K^{-1}L,\qquad F=K^{-1/2}E .
$$

Substitute $L_s=K_s K^{-1}L+sE$ on the right in $L_sK_s^{-1}L_s$ and use its adjoint on the left. Only one term is non-affine. Consequently $P_s(u)$ is an affine matrix minus $s^2 F^\dagger(I+sC)^{-1}F$. The endpoint positives imply $`\|2hC\|<1`$. Pairing the two signs of $s$ and subtracting gives the exact certificate

```math
 J=\frac{24h^4}{\pi n^2}\int_0^\infty
 \mathrm{tr}\!\left[F^\dagger C^2
 (I-4h^2C^2)^{-1}(I-h^2C^2)^{-1}F\right]\frac{du}{u^{3/2}} .
```

Every term is nonnegative, with strict positivity whenever $CF\ne0$. To prove strictness, let $L'=B\otimes I$, $R'=I\otimes B$ and $R=R_0$. As $u\downarrow0$,

$$
 E/u\longrightarrow L'L^{-1}R-R',
 \qquad
 K'K^{-1}E/u\longrightarrow
 (BA^{-1})^2\otimes A-(BA^{-1})\otimes B .
$$

For $B$ not proportional to $A$, apply a linear functional on the second factor with value zero at $A$ and one at $B$. The resulting matrix is $-BA^{-1}\ne0$. Since $CF=K^{-1/2}K'K^{-1}E$, strict positivity holds for a whole interval of small positive $u$. Conversely a proportional source scales the matrix by a scalar affine in $s$, and its root variance is affine. This proves the assertion with its equality case.

## 3. A simpler finite-duration qubit test

For $A=I$ and $B=\mathrm{diag}(1,-1)$ no derivative or unknown phase unwrapping is needed. At the same duration for each load,

$$
 p_s^{\rm mean}=\sin^2(ts/2),\qquad
 p_s^{\rm root}=\sin^2\left(\frac t2[\sqrt{1+s}-\sqrt{1-s}]\right).
$$

The common-rate law gives the exact relation $p_{2h}=4p_h(1-p_h)$ for **every** common timing gain. The reduced law generally violates it. At $h=2/5$ and $t=10\pi$ both mean predictions are zero. The root predictions are approximately 0.018 and 0.992. The difference $p_{2h}-4p_h(1-p_h)$ is above 0.91. An absolute error at most $\epsilon$ on each probability in $[0,1]$ changes this difference by at most $5\epsilon$, since the quadratic has derivative of magnitude at most four. This bound concerns readout error. It assumes the two loads are related by exact doubling and the timing is shared.

The contrast was designed to be large. The predicted rates and the double-setting identity are model-specific. Arbitrary nonlinear controls or another nonlinear clock can also violate the identity. Agreement would not select the mean law either, since some root durations give equality.

## 4. How the experiment can fail

* A nonlinear calibration of the source can copy the response. In the qubit example replace the control amplitude in the mean model by $\sqrt{1+s}-\sqrt{1-s}$ instead of $s$. This reproduces the phase exactly wherever that rescaled matter law is admissible. At $s=0.8$ the replacement exceeds one, so positivity would fail for that particular unit background. Doubling the common clock gain and halving the relabelled amplitudes restores positivity throughout the example. The separate calibration of the physical control is a real requirement.
* The reference must actually remain degenerate and isolated during the pulse. A preparation or readout operation with its own gravitating energy can bias the result. A measurement of the active marginal alone always sees the same state and cannot perform this experiment.
* Within the R186 current ansatz a flat profile in the measurement interval gives radiation-like pressure for each positive component. This local fact does not certify the approach, switching, readout or kinetic terms of a finite device. No claim of a complete source or quantum gravity experiment follows.
* The distinction tests how a specified homogeneous constraint is turned into evolution. It does not derive that constraint. All finite Hermitian generators still pass R191. R188 already supplies imitations of some earlier signatures. Independent physical bounds on what can act on the clock remain essential.
