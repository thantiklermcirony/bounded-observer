[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/TwoTimes.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When two observation times determine every return

[Lean proof of the discrete test](../../collection/Inside-Returns/ReturnTest.lean) · [Generator test](Test.md) · [Collision readout](Device.md) · [Spin pulses](Modes.md)

Measure the **whole complex return matrix** after one step and **one real number** after two. If the second reading reaches a definite lower bound, those data fix every later return to the observed space. With a time-independent Hamiltonian and a known bound on its frequencies, they also fix every return *between* the samples.

The test needs no proposed collision gate or generator moments. It does require a common phase reference, a fixed finite unitary and the same preparation and readout each time. Two times can mean many measurement settings. No claim about nature's choice of dynamics follows from passing a finite model check.

## 1. The lower bound and its equality case

Let $J$ be an isometry from a $d$-dimensional input space, $d\ge1$, to the apparatus. Call its range the clean port. Let $W$ be one unitary step and set

$$
F_n=J^\dagger W^nJ,\qquad B=F_1,\qquad
X=W+W^\dagger,\qquad S=B+B^\dagger=J^\dagger XJ.
$$

The second reading is $a=\Re\mathrm{tr}(F_2)/d$. It can be obtained by sampling a uniform input basis vector, interfering two uninterrupted steps with an idle arm and averaging the signed control result. No reset, measurement or projection occurs between the steps. Return probabilities $`|(F_n)_{ij}|^2`$ alone lose phase information.

Write $`\|Y\|_{\rm av}=\|Y\|_F/\sqrt d`$ for the root mean square column norm. Since $X^2=W^2+(W^2)^\dagger+2I$, the following excess is always nonnegative,

```math
\boxed{\quad
\delta=2+2a-\frac{\mathrm{tr}\, S^2}{d}
       =\|XJ-JS\|_{\rm av}^2.
\quad}
```

Indeed $E=XJ-JS=(I-JJ^\dagger)XJ$ and $E^\dagger E=J^\dagger X^2J-S^2$. The unnormalized trace identity and the exact recurrence below are proved in [ReturnTest.lean](../../collection/Inside-Returns/ReturnTest.lean). This equality mechanism is the elementary compression case of [Choi's Schwarz inequality and its multiplicative domain](https://doi.org/10.1215/ijm/1256051007). The continuous-time and error bounds below are paper proofs.

If $\delta=0$, then $XJ=JS$. Since $X$ is Hermitian, the clean port and its orthogonal complement are both invariant under $X$. Multiplying $W^nX=W^{n+1}+W^{n-1}$ on the left by $J^\dagger$ and right by $J$ gives

$$
\boxed{\ F_0=I,\qquad F_1=B,\qquad F_{n+1}=F_n S-F_{n-1}\quad(n\ge1).\ }
$$

Negative times use $F_{-n}=F_n^\dagger$. Conversely even the matrix recurrence at $n=1$ implies $\delta=0$ by taking the real trace. The return through the port can obey this law while the state itself leaves the port. When $B$ is Hermitian the prediction reduces to the [Chebyshev walk](Device.md) $F_n=T_n(B)$.

**What a smaller observer loses.** The calibrated reflection walk on its full configuration port saturates this bound. [ReturnTest.enough](../../collection/Inside-Returns/ReturnTest.lean) shows that matching its $B,a$ is equivalent to matching all integer returns, even with a different unitary and apparatus dimension. Now keep the same walk but restrict the port to the $N$ individual-spin pulses of [Modes](Modes.md), orthonormalized by $G^{-1/2}$ for spin covariance $G$. The new first matrix is $G^{-1/2}M_1G^{-1/2}$, Hermitian, and the second is $G^{-1/2}M_2G^{-1/2}$. With $\Lambda$ the diagonal site activations and $Z_{\rm res}$ the conditional residual Gram matrix there, the restricted port has

$$
E^\dagger E=2G^{-1/2}(M_2-\widehat M_2)G^{-1/2}
=4G^{-1/2}\Lambda Z_{\rm res}\Lambda G^{-1/2}.
$$

Indeed $E^\dagger E=2(F_2-T_2(B))$ here. With full support, zero field and positive activations, the smaller port saturates exactly when every site has at most two nonzero incident couplings. Thus an observer can see a positive excess on a junction even when the larger apparatus obeys its return law perfectly.

### What saturation says about the apparatus

At equality $BS=SB$, because $W$ commutes with $X$ and $XJ=JS$. Thus $B$ must be a normal contraction. Conversely **every normal contraction can occur at equality** in a sufficiently large apparatus. Diagonalize $B$. For an eigenvalue $b=x-iy$ with $|x|<1$, use two eigenphases $\exp(\mp i\phi)$, $\phi=\arccos x$. Embed the corresponding input eigenvector with squared weights

$$
w_\pm=\frac{1\pm y/\sin\phi}{2}.
$$

These weights are nonnegative because $|b|\le1$. The average phase is $b$ and both components see the same $X$ eigenvalue $2x$. For $x=\pm1$, use that single phase. Distinct input eigenvectors may use orthogonal blocks. This proves the converse and shows how a single observed mode can contain two opposite frequencies. A quick necessary check in the noisy case is $`\|BB^\dagger-B^\dagger B\|_{\rm av}\le2\sqrt\delta`$, since $BS-SB=E^\dagger WJ-J^\dagger WE$.

### If the lower bound is missed

Here are two scalar ports with the same $B,a$ but different later predictions. Use equal weights on opposite phases at each chosen value $x=\cos\phi$. In one case let $x=\pm1/2$ equally. In the other let $x=0$ with probability $1/2$ and $x=\pm1/\sqrt2$ with probability $1/4$ each. Both have $B=0$, $a=-1/2$, $\delta=1$. Their fourth returns are $-1/2$ and $0$ by $T_4(x)=8x^4-8x^2+1$. All angles lie within $3\pi/4$. The ambiguity survives a frequency bound.

## 2. Integer times with error bars

Let $\widetilde B$ be an estimate, $\widetilde S=\widetilde B+\widetilde B^\dagger$, and assume $`\|\widetilde S\|_{\rm op}\le2`$. Let $\widetilde F_n$ be the recurrence prediction initialized by $I,\widetilde B$. Use

```math
\epsilon=\|B-\widetilde B\|_{\rm av},\qquad
\eta=\|XJ-J\widetilde S\|_{\rm av},\qquad
\eta^2=\delta+\|S-\widetilde S\|_{\rm av}^2.
```

The last identity follows from $J^\dagger E=0$. For $n\ge1$,

```math
\boxed{\quad
\|F_n-\widetilde F_n\|_{\rm av}\le n\epsilon+\binom n2\eta .
\quad}
```

For exact $B$ this is $\binom n2\sqrt\delta$. To prove it put $\widetilde E=XJ-J\widetilde S$. The true recurrence with $\widetilde S$ has the additional term $J^\dagger W^n\widetilde E$ at the step from $n$ to $n+1$. Iterating that difference gives

```math
F_n-\widetilde F_n=
(B-\widetilde B)U_{n-1}(\widetilde S/2)
+\sum_{k=1}^{n-1}J^\dagger W^k\widetilde E\,U_{n-1-k}(\widetilde S/2).
```

Here $U_j$ is the [Chebyshev polynomial of the second kind](https://dlmf.nist.gov/18.5#E2). Its value at $\cos\theta$ is $\sin((j+1)\theta)/\sin\theta$, a sum of $j+1$ unit phases, with endpoints by continuity. Hence each operator norm is at most $j+1$, proving the bound.

The square root of the excess is unavoidable, even with exact $B$. Take one port with equal weights on antipodal unitary eigenvalues $\pm z$, $z=u-i\sqrt{1-u^2}$, $`0<u<1`$. Then $B=0$, $\delta=4u^2$ and the predicted second return is $-1$. The actual error $|z^2+1|=2u=\sqrt\delta$ attains the bound.

**From measured quantities.** Suppose $|a-\widetilde a|\le\epsilon_2$ and the matrix error is at most $\epsilon$. With $`\widetilde\delta=2+2\widetilde a-\|\widetilde S\|_{\rm av}^2`$, one can use

```math
\eta^2\le
\widetilde\delta+2\epsilon_2+4\epsilon\|\widetilde S\|_{\rm av}.
```

Expand $\eta^2=\widetilde\delta+2(a-\widetilde a)+2\mathrm{tr}((\widetilde S-S)\widetilde S)/d$ and use Cauchy–Schwarz. A negative right side signals inconsistent error bars or a broken assumption. Bounds on individual data must hold jointly, including any corrections to the estimated matrix. Clipping the eigenvalues of its Hermitian part to a known admissible interval cannot increase the Frobenius error. In that eigenbasis the true Hermitian part has diagonal in the interval, and the off-diagonal and anti-Hermitian errors are unchanged.

## 3. Between samples

Assume $W=e^{-itH}$ for one fixed Hermitian $H$, $t>0$, in units with $\hbar=1$. Require $`t\|H\|_{\rm op}\le\alpha<\pi`$ with $0<\alpha$. Define

```math
Z=tH,\quad \Phi=\arccos(S/2),\quad
D=\frac{B^\dagger-B}{2i}=J^\dagger\sin Z\,J,\qquad
g_r(\phi)=\frac{\sin(r\phi)}{\sin\phi},\quad g_r(0)=r .
```

Here $\Phi$ has spectrum in $[0,\alpha]$. At saturation, for **every real** $r$,

```math
\boxed{\quad
J^\dagger e^{-irtH}J=\cos(r\Phi)-iD\,g_r(\Phi).
\quad}
```

Indeed $X/2=\cos Z$ and $`\cos Z\,J=J(S/2)`$, so applying any function on these finite spectra gives $f(\cos Z)J=Jf(S/2)$. The bandwidth bound makes $\arccos(\cos Z)=|Z|$. For either sign of a frequency, $`\sin(rZ)=\sin Z\,g_r(|Z|)`$. Apply the intertwining first to the cosine and then to $g_r(|Z|)$ on the right of $\sin Z$. This proves the formula. In the common eigenbasis of $S,D$, the two possible frequency signs have precisely the weights in section 1. The measured imaginary part resolves their relative weights, including the case when they cancel.

The [generator test](Test.md) uses an independent calibration of low moments to compare against a prescribed collision Hamiltonian. Here the frequency magnitudes, weights and compressed dynamics follow directly from the time samples at saturation, with the bandwidth assumption. For example, the inferred first and second compressed generator moments in dimensionless units are $`J^\dagger ZJ=D\,\Phi/\sin\Phi`$ and $J^\dagger Z^2J=\Phi^2$, taking the removable limit at zero. An interpolation of the discrete reflection walk need not have the same generator as the separate static experiment.

**Aliasing.** At the boundary, $H=\pi I/t$ and $H=-\pi I/t$ both produce $W=-I$ and saturate the test. At time $t/2$ their amplitudes are $-i$ and $+i$. No number of integer samples distinguishes them. Even below the bound the result fixes only the compressed evolution. Extra unobserved degrees of freedom and choices of basis outside the port remain free. A sequence of unrelated gates at successive times or an arbitrary time-dependent interpolation is outside this claim.

## 4. Continuous-time stability

For estimates require $\sigma(\widetilde S/2)\subset[\cos\alpha,1]$, using the clipping above if needed. Set $\widetilde\Phi=\arccos(\widetilde S/2)$, $\widetilde D=(\widetilde B^\dagger-\widetilde B)/(2i)$ and $c=\sin\alpha/\alpha>0$. No commutation of the estimates is assumed. Keep the displayed multiplication order. Then

```math
\boxed{\begin{aligned}
&\left\|J^\dagger e^{-irZ}J-
\left[\cos(r\widetilde\Phi)-i\widetilde D\,g_r(\widetilde\Phi)\right]\right\|_{\rm av}\\
&\hspace{1em}\le
\frac{|r|}{c}\epsilon+
\frac{\eta}{2}\left(\frac{r^2}{c}+\frac{\alpha|r|}{3c^2}\right).
\end{aligned}}
```

*Scalar estimate.* Take an eigenvalue $\lambda$ of $Z$ and an eigenvalue $\phi$ of $\widetilde\Phi$. Compare $e^{-ir\lambda}$ first with $y(r)=\cos(r\phi)-i\lambda\sin(r\phi)/\phi$. Since $iy'-\lambda y=i(\lambda^2-\phi^2)\sin(r\phi)/\phi$, integration from zero gives error at most $r^2|\lambda^2-\phi^2|/2$. Now replace $\lambda$ in $y$ by $`\sin\lambda/\mathrm{sinc}\,\phi`$, with $`\mathrm{sinc}\, u=\sin u/u`$ and value one at zero. This adds at most

```math
|r|\,|\lambda|\frac{|\mathrm{sinc}\,\lambda-\mathrm{sinc}\,\phi|}{\mathrm{sinc}\,\phi}
\le\frac{|r|\alpha}{6c}|\lambda^2-\phi^2|.
```

The inequality follows by integrating $`\mathrm{sinc}\, u=\int_0^1\cos(zu)\,dz`$ and using $|\cos a-\cos b|\le |a^2-b^2|/2$. Also $|\cos\lambda-\cos\phi|\ge c|\lambda^2-\phi^2|/2$ by integrating $\sin u\ge cu$ between $|\lambda|$ and $\phi$. Combining these gives

```math
|e^{-ir\lambda}-\cos(r\phi)+i\sin\lambda\,g_r(\phi)|
\le\left(\frac{r^2}{c}+\frac{|r|\alpha}{3c^2}\right)|\cos\lambda-\cos\phi|.
```

*Matrix estimate.* Write $J$ in the eigenbases of $Z$ on the left and $\widetilde\Phi$ on the right. Multiply each scalar inequality by the magnitude of the corresponding entry of $J$, square and sum. The norm on the right uses $`\cos Z\,J-J\cos\widetilde\Phi=\widetilde E/2`$. Applying $J^\dagger$ on the left cannot increase the norm. Finally $`\|D-\widetilde D\|_{\rm av}\le\epsilon`$ and $`\|g_r(\widetilde\Phi)\|_{\rm op}\le|r|/c`$. This proves the bound.

The deterioration near $\alpha=\pi$ reflects the loss of the frequency sign. The bounds control an average over input columns, with a possible factor $\sqrt d$ for a worst-case input. At late times or for large errors the estimates can become uninformative. Exact equality is an algebraic statement. Finite data support a tolerance on the forecasts.
