# Comparing clocks without changing the amount of either species

**R267 · A local exchange experiment and a sharp sampling cost**

[Guide](README.md) · [Numerical replay](exchange.py)

Two kinds of carrier can have identical signed clock readings on every band and still respond differently to the same pulse. How could an observer test the physical operation itself if the two kinds carry different conserved charges?

Take one carrier of each kind. Put them in two lanes. Let the carriers exchange which lane they occupy, expose just one lane to the pulse, then let them meet again. A particular outcome at the meeting tests the difference between the **whole** generators, including a relative scalar. A generator reaching $m$ sites in each direction needs $m+1$ choices of where to meet in this experiment. There is a sharp price for sampling only one of those places on a run.

## 1 · What has to be available

For species $s=A,B$ write the perturbed step as

$$
U_{s,\lambda}(k)=V_s(\lambda,k)U_{s,0}(k),\qquad
V_s(0,k)=I,\qquad \partial_\lambda V_s(0,k)=iG_s(k).
$$

Both have the same physical direction space of dimension $d$ and the same site coordinates. The free steps may differ. The Hermitian generators are translation invariant. The derivative is uniform in momentum. Write $`[M]_j`$ for the transition matrix from site zero to site $j$, so $`M(k)=\sum_j e^{ijk}[M]_j`$. Use the line or a periodic ring. A finite range $m$ means $`[G_s]_j=0`$ for $|j|>m$. On a ring require at least $2m+1$ sites and take the corresponding sampled symbols.

Here are the apparatus assumptions.

* Each lane carries exactly one particle. The two species counts are fixed at one each. At a common site the device can exchange the **species assignments** between lanes while leaving the direction labels at their lanes. Thus $|A,\alpha\rangle_1|B,\beta\rangle_2$ becomes $|B,\alpha\rangle_1|A,\beta\rangle_2$. This is an interaction between carriers. A swap of both entire particles would exchange the direction labels as well.
* The observer can shift the reference lane by a chosen number of sites without leaving a record of the species order. Each lane permits the calibrated inverse free step followed by the step under test. The net operation on the active lane is $V_s$. On the reference lane the control is zero so the net operation is identity. Equivalent calibrated preparation of the inverse images suffices.
* The physical phase of the pulse relative to zero control is reproducible. No apparatus learns which order was used. There is no uncontrolled species-dependent phase from routing, baseline inversion, storage or the two exchanges. This is a statement about the complete implementation. A channel specified only by its action on density matrices supplies no such phase convention.

The exchange $S$ is a Hermitian involution in the species registers. Its tests $P_\pm=(I\pm S)/2$ commute with each total species number and even with $Q\otimes I+I\otimes Q$ for a common one-particle species operator $Q$. The other apparatus operations here are required to conserve the diagonal species counts. A further charge mixing species would impose extra restrictions on the preparation, free steps and pulses. No assertion about their implementation under that further symmetry is needed.

No isolated particle has to change charge coherently. The experiment does require the alternatives $AB,BA$ to interfere **inside** the single joint charge sector. If the species in each lane is separately superselected even when they meet, this resource is absent. For charged matter with additional field degrees of freedom the field records also need to be recombined. Global charge conservation alone supplies no such device.

## 2 · One local measurement

Place both carriers at the origin. Starting from order $AB$, a successful $P_+$ test prepares $(|AB\rangle+|BA\rangle)/\sqrt2$ with probability $1/2$. Count launches after this preparation. Choose the active direction $e_a$ uniformly among the $d$ basis vectors and give the other lane a fixed normalized direction $\eta$. The directions belong to the lanes. Shift the reference to $j$, apply the two calibrated operations and inspect only this reunion at the end. Intermediate encounters are transparent.

At site $j$ the coincidence amplitude is

```math
\frac{1}{\sqrt2}\left(
 |AB\rangle \otimes [V_A]_j e_a+
 |BA\rangle \otimes [V_B]_j e_a\right)\otimes\eta .
```

The probability of coincidence **and** the antisymmetric result, per prepared launch, is therefore

```math
D_j(\lambda)=\frac{1}{4d}\|[V_A(\lambda)-V_B(\lambda)]_j\|_F^2 .
```

Average over the directions before conditioning on anything. Failure to meet counts as zero. Normalizing by the meeting rate would change the answer. The probe is a single comparison of the implemented steps with a scheduled reunion. R263 used a detector that removes every earlier encounter.

## 3 · How many addresses suffice?

Put $Q_m=2m+1$, $\Delta=G_A-G_B$ and

```math
E=\frac1d\int\|\Delta(k)\|_F^2\,\frac{dk}{2\pi}
=\frac{1}{d}\sum_{j=-m}^{m}\|[\Delta]_j\|_F^2 .
```

Use the normalized momentum sum on the ring. Choose address zero with probability $1/Q_m$ and each of $1,\ldots,m$ with probability $2/Q_m$. Write $D$ for the resulting unconditional dark probability. Hermiticity gives $`[\Delta]_{-j}=[\Delta]_j^\dagger`$. Consequently

$$
\boxed{\lim_{\lambda\to0}\frac{4Q_m D(\lambda)}{\lambda^2}=E.}
$$

Zero in this test is equivalent to equality of the two matrix generators everywhere. For three species the two pairs $AB,BC$ suffice. The scalar difference contributes its own nonnegative squared norm. A common scalar added to both clocks remains invisible.

**Sharpness within this apparatus.** Allow any distribution $p_j$ of the single reference address, concentrating on the displacements $-m,\ldots,m$. The worst-case ratio of $4D/\lambda^2$ in the limit to $E$ for nonzero differences is exactly

```math
\min\left(\{p_0\}\cup
\left\{\frac{p_j+p_{-j}}{2}\ \middle|\ 1\le j\le m\right\}\right).
```

Indeed the ratio is a weighted average of these numbers with the squared generator norms as weights. Each number is attained by a difference supported at that radius alone. Their average with multiplicities $1,2,\ldots,2$ is $1/Q_m$. The displayed choice maximizes the worst case. It uses the fewest addresses possible for a strictly positive guarantee. A reference wave with site probabilities $p_j$ gives the same weighting as classical randomization when different meeting sites are recorded separately.

There are exact counterexamples if one radius is absent. For two directions put

```math
H_j(k)=\begin{pmatrix}0&e^{ijk}\\e^{-ijk}&0\end{pmatrix}
\quad(j>0),\qquad H_0=I.
```

Compare equal pulses $e^{i\lambda H_j}$ on both species with opposite pulses $e^{i\lambda H_j}$ and $e^{-i\lambda H_j}$. In the latter pair the difference is $2i\sin(\lambda)H_j$. All the retained dark probabilities vanish in both cases, at **every** strength. This lower bound concerns localized inputs, a single reference address per trial and the stated measurement. It places no such restriction on a coherent global comparison.

## 4 · A finite-strength version

A single nonzero control setting cannot determine a derivative for an arbitrary differentiable family. For example an extra rotation $e^{i\lambda(1-\lambda^2/\lambda_0^2)H_0}$ vanishes as a difference at both $\pm\lambda_0$ while changing the derivative. An extra assumption makes a finite test possible.

Suppose $V_s(\lambda)=e^{i\lambda G_s}$ with $`\|G_s(k)\|_{\rm op}\le B`$ and $0<|\lambda|B<\pi/2$. Randomize the sign of the control with equal probabilities, independently of the address. Denote the averaged score by $D_{\pm}$. Then

```math
\boxed{\cos^2(|\lambda|B)\,E
\ \le\ \frac{4Q_mD_{\pm}}{\lambda^2}\ \le\ E .}
```

This remains valid even though the exponential may move further than $m$ in the pulse. In particular one comparison probability at a single absolute control strength suffices in the ideal experiment. The two generators need not commute.

**Proof.** Use the integrated matrix norm of §3, with inner product $`\langle X,Y\rangle=\int\mathrm{Tr}(X^\dagger Y)\,dk/(2\pi d)`$. Let $P_m$ retain the coefficients with $|j|\le m$. For $W=V_A(\lambda)-V_B(\lambda)$ sign reversal gives $W^\dagger$. Thus $`4Q_mD_{\pm}=\|P_mW\|^2`$. The exponential difference formula gives $`\|W\|\le|\lambda|\|\Delta\|`$ by integrating the derivative of $e^{i(1-t)\lambda G_A} e^{it\lambda G_B}$.

For the other direction take $\lambda>0$. At each momentum use spectral projectors $P_x$ of $G_A$ and $R_y$ of $G_B$. Then

```math
\begin{aligned}
\Im\mathrm{Tr}(\Delta W)
 &=\sum_{x,y}\mathrm{Tr}(P_xR_y)(x-y)(\sin(\lambda x)-\sin(\lambda y)) \\
 &\ge \lambda\cos(\lambda B)
 \sum_{x,y}\mathrm{Tr}(P_xR_y)(x-y)^2\\
 &=\lambda\cos(\lambda B)\mathrm{Tr}(\Delta^2).
\end{aligned}
```

The overlap weights are nonnegative and the derivative of the sine on this interval supplies the lower bound. Since $P_m\Delta=\Delta$, the integrated inner product against $W$ sees only $P_m W$. Cauchy–Schwarz finishes the proof.

In particular, with zero dark events in $n$ independent prepared trials the one-sided $1-\alpha$ binomial upper limit on $D_{\pm}$ is $1-\alpha^{1/n}$. Under the stated assumptions this bounds $E$ above by $4Q_m(1-\alpha^{1/n})/(\lambda^2\cos^2(|\lambda|B))$. Also $`\sup_k\|\Delta(k)\|_{\rm op}\le\sqrt{dQ_m E}`$ by summing the Fourier coefficients. These statements assume ideal preparation and detection. A null finite sample does not prove equality.

## 5 · Two ways a comparison can fail

**Equal exposure.** If the pulse is global and both particles always receive it, changing the generator of species $s$ by a scalar $b_sI$ multiplies the pair operation by $e^{i\lambda(b_A+b_B)}$ for exponential pulses. This is common to both orders. The phase cancels under arbitrary fixed-count repetitions, intermediate species-preserving operations and final measurements, provided each interfering alternative has the same total exposure per species. An adaptive choice based on a classical record changes nothing within each record. Moving a particle between two identically driven lanes cannot test the offset. Likewise a control-dependent unknown differential phase of the active apparatus is indistinguishable from a scalar change in the generator. The one-lane protocol measures the local response to switching on a pulse. It cannot determine an additive origin of free energy for a separately conserved species.

**Identical clock readings.** In the two-direction family of R266 choose $H=H_1$ and

```math
W_\perp(k)=\begin{pmatrix}0&i e^{ik}\\-i e^{-ik}&0\end{pmatrix}.
```

The expectation of $W_\perp$ vanishes in either band of every unperturbed coin. In fact the off-diagonal entries of a band projector are real multiples of $e^{ik}$ and its conjugate. Therefore $H$ and $H+W_\perp$ give exactly the same signed first derivatives of all band phases. They are different generators and the exchange experiment detects them. This separates a shared reading from a shared physical operation.

[The replay](exchange.py) evolves two lanes on finite rings using the inverse free steps, preserves both species orders and applies the exchange projection only at coincident sites. For coin parameters $0.6,0.8$, range one and $|\lambda|=\pi/6$ it gives the following probabilities per prepared launch.

| Active generators | Reference control | Dark probability |
|---|---|---|
| $H,H$ | Zero | $0$ |
| $H,H+I$ | Zero | $(2-\sqrt3)/12\approx0.0223291$ |
| $H,H+I$ | Same as active | $0$ |
| $H,H+W_\perp$ | Zero | $0.0203710$ |

It also checks 72 noncommuting random finite-ring pairs and 21 missing-address controls. The bounds above are analytic. The examples are simulations.

## Context

[Andersson, Jex and Barnett](https://arxiv.org/pdf/quant-ph/0208153#page=2) compare unitaries interferometrically, including the relative phase. [Araújo and colleagues](https://arxiv.org/pdf/1309.7976#page=2) explain why a circuit given only an unknown operation cannot automatically turn a global phase into a measurement. [Erez](https://arxiv.org/abs/1003.1044) discusses calibration when comparing charge-dependent phases. The additional questions here are how to implement a comparison within one fixed species sector, what a local reunion can determine and how its address budget scales. The result tests a hypothesis of a transferable pulse. It does not force the pulse to exist.
