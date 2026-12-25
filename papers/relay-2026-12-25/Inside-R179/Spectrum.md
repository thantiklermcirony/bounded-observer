# A return curve that resolves overlapping harmonics

**Daniel John Murray · Bounded Observer · R179 · Conditional identification theorem**

[Guide](README.md) · [Energy law](Legendre.md) · [Formal core](ReturnLaw.lean) · [Reconstruction tests](spectrum.py) · [Recorded checks](spectrum.txt)

Two quantum oscillations can share a peak on a frequency plot. One might be twice as fast as the other, or there may be several with the same frequency. Is there a measurement that keeps their contributions separable?

For the clock model below, **one exact normalized return curve determines the entire finite list of active pairs of frequencies and couplings**, counting repetitions. No known spacing, rational independence or common spatial mode list is needed. An upper bound on the number and frequencies gives a sufficient finite sampling rule for the ideal curve.

The word *curve* matters. It is reconstructed from coherent comparisons of clock histories, with calibrated impulses and limits. Each ordinate can be costly. The proof separates three questions. What is the clock physically coupled to? What function of that interaction can the observer infer? Which physical distinctions does the function retain?

## 1. The same clock both drives and records

Set $\hbar=1$. Use the finite model of [Legendre](Legendre.md) with a free homogeneous clock $T$ of inertia $M>0$. There is no separately programmed dependence of the hidden Hamiltonian on position. For hidden mode coordinates $Q_i$, conjugate momenta $P_i$, wave numbers $k_i>0$ and derivative couplings $b_i\ge0$ the Lagrangian is

$$
 L=\frac M2\dot T^2+\frac12\sum_i[(1+b_i\dot T^2)\dot Q_i^2-k_i^2 Q_i^2].
$$

Let $p$ be clock momentum. The clock's translation symmetry makes it conserved during each free interval. At $p=0$ the hidden Hamiltonian is $H_0=\sum_i(P_i^2+k_i^2Q_i^2)/2$ and the initial state used here is its ground state $\Omega$. During a momentum excursion the Hamiltonian is $H_p=H_0+D_p(P)$ with

$$
 D_p=\sup_v\left[pv-\tfrac M2 v^2+
 \tfrac12\sum_i P_i^2\big((1+b_i v^2)^{-1}-1\big)\right].
$$

The supremum agrees with the ordinary unique Legendre transform for $|p|\sqrt{b_{\max}}<2M$ even at arbitrarily large hidden momentum. The limit uses only this interval for each finite candidate. Write $S=\sum_i b_iP_i^2$, $B=M/(M+S)$ and $\lambda=p^2/(2M)$. Then

$$
 0\le D_p\le\lambda,\qquad
 0\le D_p/\lambda-B\le b_{\max}p^2/(4M^2),\qquad p\ne0.             \tag{1}
$$

For clarity, at the maximizing velocity $|v|\le |p|/M$. Replacing the coefficient $M+\sum b_iP_i^2/(1+b_i v^2)$ in the quadratic penalty by $M+S$ gives the lower bound by maximization. The coefficient is at least $M+S/(1+\epsilon)$ at the maximum, with $\epsilon=b_{\max}p^2/M^2$. Optimizing this quadratic gives $D_p/\lambda\le(1+\epsilon)/(1+\epsilon+S/M)$. Subtract $B$ and apply $4a\le(1+a)^2$ at $a=S/M$. Thus the hidden contribution to the inverse inertia is itself an observable operator in this model. The free part of the clock phase must be kept or restored by calibration.

Each $D_p$ is a bounded self-adjoint momentum multiplier. The full $H_p$ is self-adjoint on the domain of $H_0$. No perturbation expansion at arbitrarily large $P_i$ has been assumed.

## 2. Which measurements suffice?

Assume a visible binary register controls impulses that shift clock momentum to $p$ for selected free slots of length $d$ and back, or leave it at zero. All shifts act only on the clock. Assume their phases are calibrated and there is no uncontrolled path record. Prepare a fresh vacuum for each run. The two register quadratures give the complex overlap of any two equally long schedules. The register and impulse source are **assumed instruments**. These controls cost energy and coherence.

A zero momentum eigenvector on the line is an idealization. A normalized initial clock packet supported in $[-\sigma,\sigma]$ works in the limit $\sigma\downarrow0$. Each history ends at its starting momentum. At offset $u$ it uses fibers $u$ and $u+p$. Because a maximizing velocity obeys the bound above, $|D_{x+u}-D_x|\le (|x|+\sigma)\sigma/M$ uniformly for $|u|\le\sigma$. Comparing the maximizers at the two momenta proves this without differentiating a branch. A run of total duration $`T_*`$ changes each final state relative to the ideal fiber calculation in direct-integral norm by at most $`T_*(|p|+\sigma)\sigma/M`$. This estimate includes the phase variation due to motion of the packet. A narrow packet needs a large range of clock position.

Write $U_p(d)=e^{-idH_p}$. The operator

```math
 A_{p,d}=\frac{i}{\lambda d}\big(U_p(d)-U_0(d)\big)
 =\frac1d\int_0^d U_p(d-r)(D_p/\lambda)U_0(r)\,dr
```

is a contraction. For fixed nonzero $p$ it tends strongly to $D_p/\lambda$ as $d\downarrow0$. By (1) the subsequent limit $p\to0$ gives $B$. Products of any fixed number of these contractions converge strongly. The ordered limits avoid subtracting two unrelated finite errors and dividing by zero.

For any real polynomial $P$ of degree $N$, replace $x^j$ by $U_0(d)^{N-j}A_{p,d}^j$ and call the resulting operator $L$. It is a linear combination of words, each of duration $Nd$. It converges strongly to $P(B)$. Compare the states $U_0(t)L\Omega$ and $L U_0(t)\Omega$. Expand the overlap bilinearly. Each term is an ordinary visible register comparison between two schedules of duration $t+Nd$. Only their **numerical combination** requires negative or complex weights. In the limits the result, up to conjugation, is

$$
 \langle P(B)\Omega,e^{-it(H_0-E_0)}P(B)\Omega\rangle,\qquad
 E_0=\tfrac12\sum k_i .
$$

The common vacuum phase cancels. No prior measurement of $E_0$ is required. This procedure does not assume direct access to a hidden observable, a physical projector onto a squeezed state, or coherent addition of unrelated laboratory runs.

Choose one $z>0$ in fixed units. Define $f_z(x)=\exp[-zM(1/x-1)]$ on $`0<x\le1`$, with $f_z(0)=0$. Uniform polynomial approximation on $[0,1]$ yields $f_z(B)=\exp(-zS)$. For example the Bernstein polynomial of degree $N$ has uniform error at most $\sup|f_z'|/(2\sqrt N)$, by viewing it as the expectation at a binomial fraction. For $zM=1$ the supremum is $4/e$. The error in an unnormalized overlap from a uniform function error $\delta$ is at most $2\delta+\delta^2$ by the triangle inequality. A small denominator at $t=0$ can amplify errors on normalization.

The inferred quantity is therefore

$$
 C_z(t)=\langle e^{-zS}\Omega,e^{-it(H_0-E_0)}e^{-zS}\Omega\rangle,
 \qquad V_z(t)=|C_z(t)|/C_z(0).                                    \tag{2}
$$

The packet limit comes first at fixed controls. One then takes the slot limit, the momentum limit and finally the polynomial limit. For a fixed word sum with polynomial coefficients $c_j$, a uniform complex error $\epsilon$ on individual overlaps can cost as much as $\epsilon(\sum_j |c_j|(2/(\lambda d))^j)^2$ on the inferred overlap. The use of limits is a serious sensitivity problem. Section 6 gives a separate finite test.

## 3. Why the fourth inverse power is useful

In the momentum representation, one vacuum wavefunction is proportional to $\exp(-P_i^2/(2k_i))$. Multiplication by $\exp(-zb_iP_i^2)$ changes its Gaussian width. Its norm squared is $(1+2zb_i k_i)^{-1/2}$. Set

$$
 r_i=\frac{z b_i k_i}{1+z b_i k_i},\qquad
 \eta_i=\frac{4r_i^2}{(1-r_i^2)^2}.
$$

The normalized filtered Gaussian is annihilated by a linear combination of annihilation and creation operators with coefficient ratio of modulus $r_i$. This follows by differentiating the Gaussian, whose inverse variance is multiplied by $1+2zb_i k_i$. The number-basis recursion gives zero odd coefficients and probabilities $\sqrt{1-r_i^2}\binom{2m}{m}(r_i^2/4)^m$ at level $2m$. Summing the binomial series yields the single-mode amplitude $[(1-r_i^2)/(1-r_i^2e^{-2ik_i t})]^{1/2}$, with the branch continuous from 1. The normalized modulus is independent of the sign of squeezing. Hence

$$
 \boxed{\displaystyle
 F_z(t)=V_z(t)^{-4}=\prod_{i:\ b_i>0}\big[1+\eta_i\sin^2(k_i t)\big].}
                                                                    \tag{3}
$$

For a finite list $C_z(0)>0$ and the real-time visibility never vanishes. The left side is inferred from real experiments in the specified idealization. It is the right side that extends as an entire function. We do not analytically continue an absolute value.

## 4. Unique inversion including repetitions and harmonics

Suppose two finite lists give the same $V_z$ on a real interval of positive length, or on a set with a finite accumulation point. The entire products in (3) then agree by the identity theorem. No mode with $b_i=0$ affects the product. Each active factor contributes simple zeros at

```math
 t=n\,d_i\ \pm i h_i,\qquad n\in\mathbb Z,\qquad
 d_i=\frac{\pi}{k_i},\qquad
 h_i=\frac{\mathrm{arsinh}(1/\sqrt{\eta_i})}{k_i}
     =-\frac{\log r_i}{k_i}>0 .
```

Indeed $\sin^2(k_i t)$ must be real and strictly negative there. The zero of the factor is simple because both sine and cosine are nonzero. There are no poles or cancellations. At a fixed positive height $h$, the multiplicity over real coordinate $x>0$ counts precisely the periods $d$ at that height for which $x$ is a positive integer multiple of $d$, including repetitions.

If any two such lists differed at that height, choose the **smallest** period with a different count. At its first positive occurrence, smaller periods contribute equally and larger ones have not started. This contradicts equal zero multiplicity. Thus every pair $(d_i,h_i)$ and every repetition is fixed. Recover

$$
 k_i=\pi/d_i,\qquad r_i=e^{-k_i h_i},\qquad
 b_i=\frac{r_i}{(1-r_i)z k_i}.
$$

This proves the converse as well, since identical active multisets plainly give identical curves. The argument allows two different couplings at the same frequency. It still cannot assign several modes with the same coupling to particular physical fields. The finite multiplicity step is formalized as [ReturnLaw.periods](ReturnLaw.lean). The analytic continuation and Gaussian derivation are written arguments.

## 5. Sampling and aliasing

Suppose both lists have at most $N\ge1$ active modes with $k_i\le K$. Each factor in (3) has three exponential terms. A product has at most $3^N$ frequencies $2\sum_i e_i k_i$, $`e_i\in\{-1,0,1\}`$. The union has at most $2\cdot3^N-1$ members including the common constant. Choose $0<\Delta<\pi/(2NK)$. The nodes $e^{i\omega\Delta}$ for distinct frequencies in the union are distinct. Equality at $j\Delta$ for $j=0,\ldots,2\cdot3^N-2$ gives a zero exponential sum. Its first as many samples as distinct nodes force every coefficient to vanish. Indeed subtracting one node times the sequence from its shift eliminates that node. Induct on the node count and recover the final weight at zero. See [invertSamples](ReturnLaw.lean).

Evenness improves the bound to **$3^N$ ideal values including zero**. Cosines with distinct nonnegative frequencies have distinct nodes $\cos(\omega\Delta)$. The first $m$ Chebyshev polynomials span polynomials of degree below $m$, and a Vandermonde system determines the weights on the at most $3^N$ nodes in the union. This improvement is a written argument. Neither bound counts experimental shots.

Without the band restriction, one mode at $k$ and another at $k+\pi/\Delta$ with the same product $bk$ agree at every grid point. Without a lower strength bound the count is unstable. Adding a channel with $b\to0$ changes the whole real curve arbitrarily little. The zeros used for inversion can be far from the real axis.

For a harmonic collision take $z=1$, one mode $(k,b)=(1,1)$ and a competitor that also has $(2,3/2)$. Their filtered visibilities agree at $\pi/2$. At $\pi/4$ their inverse fourth powers are $17/9$ and $(17/9)(625/49)$. The program [spectrum.py](spectrum.py) checks the comparison and recovers repeated and overlapping modes on a rational grid.

## 6. One finite experiment with identical vacuum inverse mass at every bare inertia

This comparison needs **one pulse per path** and no polynomial synthesis. Choose $M=1$ and one hidden mode in the rest vacuum.

| Hypothesis | $k$ | $b$ | $bk$ |
|---|---:|---:|---:|
| Fast | 2 | $1/2$ | 1 |
| Slow | 1 | 1 | 1 |

The hidden momentum in the rest vacuum has the law $`P=\sqrt{k/2}\,Z`$ with $Z$ standard normal. Thus $S=bP^2$ has the same distribution in both cases. The vacuum inverse mass $\langle(M+S)^{-1}\rangle$ agrees for **every** bare inertia if a calibrated mass family is available.

Prepare an equal register superposition and clock momentum supported in $[-10^{-5},10^{-5}]$. Choose momentum increment $p=1$, duration $d=3/5$, rest time $t=\pi/2$. One history adds momentum, waits $d$, removes it and waits $t$. The other waits $t$ before executing the same excursion. The impulse phases are matched. Read the register in its original plus/minus basis. In the central fiber put $\psi=U_1(d)\Omega$. The probability of minus is

```math
 P_-=\tfrac14\|(e^{-it(H_0-E_0)}-I)\psi\|^2 .                     \tag{4}
```

Oscillator parity is conserved because $D_p$ depends on $P^2$. Under Fast every even level has the same rest phase, so (4) vanishes. Under Slow the level 2 term gives $P_-\ge|\langle 2|\psi\rangle|^2$. Both pulse momenta are inside the unique regular interval.

**Lower bound for the full oscillator.** For Slow write $x=P$ and let $v(x)$ be the maximizing velocity. The equation $1=v[1+x^2/(1+v^2)^2]$ gives $1/(1+x^2)\le v\le1$. Choose the second level wavefunction $(2x^2-1)\Omega/\sqrt2$ in momentum space. The envelope derivative is $D_1'(x)=-xv^2/(1+v^2)$. Integration by parts against $\pi^{-1/2}e^{-x^2}$ gives

$$
 |\langle2|D_1|0\rangle|=\frac1{\sqrt2}\mathbb E\frac{x^2v^2}{1+v^2}
 \ge\frac1{\sqrt2}\mathbb E\frac{x^2}{1+(1+x^2)^2}
 \ge\frac{\sqrt2}{29}.
$$

Weight the Gaussian density by $2x^2$, a probability measure with mean of $x^2$ equal to $3/2$. The function $y\mapsto[1+(1+y)^2]^{-1}$ is convex on $y\ge0$. Jensen's inequality gives the last bound.

Subtract $1/4$ from $D_1$, a common phase, giving norm at most $1/4$. In the interaction picture the first-order transition has modulus $\sin(d)|\langle2|D_1|0\rangle|$. Iterating Duhamel twice with a unitary in the final integral bounds the exact remainder by $d^2/32$. The packet changes the minus **amplitude norm** by at most $(t+d)(1+10^{-5})10^{-5}<3\cdot10^{-5}$ by §2. Hence

$$
 \sqrt{P_-^{\rm slow}}\ge (d-d^3/6)\frac{\sqrt2}{29}-d^2/32-3\cdot10^{-5}
 > 1/64,\qquad \sqrt{P_-^{\rm fast}}<3\cdot10^{-5}.
$$

Use 20,480 independent fresh trials and choose Slow if any minus occurs. The probability of missing Slow is below $e^{-5}<0.007$ and that of incorrectly selecting Slow under Fast is below $0.000019$. These are conditional errors for **two specified hypotheses** with ideal preparation, phase control, lossless impulses and readout. Even a small per-run dark count can defeat the rule.

The impulse source supplies the energy. In the central fiber the final hidden excitation energy is the expectation of $D_1$ just after the first kick minus its expectation just before removal, by conservation in between. It lies between zero and $1/2$. [Exchange](Exchange.md) considers a dynamical visible energy source.

## 7. Context

For comparison, [Tufarelli, Ferraro and Bose](https://arxiv.org/abs/1109.2022) investigate oscillator network states using one probe, and [Norris, Paz-Silva and Viola](https://arxiv.org/abs/1512.01575) develop control methods for non-Gaussian noise spectroscopy. Our target is identification of the finite derivative clock model from reciprocal inertia, including exact harmonic collisions. The results make no claim of priority or experimental discovery.
