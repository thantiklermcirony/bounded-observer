# Why the exact variance bill contains an extra power of two thirds

**R79 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Mathematical benchmark**

[Finite devices and the inverse test](README.md) · [Numerical checks](check.py) · [Results](results.txt) · [Scalar lemmas](Block.lean)

Suppose the reference is allowed to extend indefinitely in both energy directions. This removes the hard edge obstruction on purpose. The benchmark answers what the transfer rules alone require. The preceding [finite construction](README.md) uses a lower-bounded energy spectrum for its actual implementation.

Let $V_n$ be the infimum of initial variance over normalized nonnegative laws $p$ on $\mathbb Z$ satisfying
$$
A^{n-j} B^j p\ge0,\qquad 0\le j\le n,
\quad A=a-bz,\ B=az-b,\quad
a=\tfrac{1+\sqrt3}2,\ b=\tfrac{\sqrt3-1}2 .
$$
The inequalities are coefficientwise. They are exactly the terminal synthesis criterion of the main note. Energy spacing is one. Then
$$
\boxed{V_n=n/2+\Theta(n^{2/3}).}
$$

The term $n/2$ is the variance removed in making the readings. The additional spread is needed because two possible records move the phase by different *nonlinear* functions. Averaging the expenditure per signal misses that effect.

## 1. The lower bound

Use the convention $p(\theta)=\sum_k p_k e^{ik\theta}$ and $z=e^{i\theta}$. Write
$$
H(\theta)=A(z)A(1/z)=2-\cos\theta,\qquad
C(\theta)=B(z)/A(z)=e^{i\phi(\theta)}.
$$
Here $\phi(0)=0$ and direct differentiation gives $\phi'=\sqrt3/H$. The reference laws $w_j=A^{n-j}B^j p$ have a common variance $`s^2=\mathrm{Var}\,p-n/2`$. Indeed signed convolution by $A$ or $B$ changes the variance by $-ab=-1/2$ and the mean by $-b$ or $a$. Their endpoint means differ by $n\sqrt3$. The centered characteristic functions at the two endpoints thus obey

```math
\widetilde w_n(\theta)=\exp\{i n(\phi(\theta)-\sqrt3\theta)\}\,\widetilde w_0(\theta).
```

No division by a potentially vanishing characteristic function is used.

For $n\ge2$, there is a unique $\theta_n\in(0,\pi)$ with $n(\sqrt3\theta_n-\phi(\theta_n))=\pi$. The difference increases strictly there and $\phi(\pi)=\pi$ since $C=e^{i\theta}\overline A/A$ and $A$ stays in the right half-plane. At this frequency the two centered characteristic functions are opposites. For either one, $1-\Re\widetilde w(\theta)\le s^2\theta^2/2$ by the elementary cosine bound. Adding gives
$$
V_n-n/2\ge 2/\theta_n^2 .
$$
Since $\sqrt3\theta-\phi(\theta)=(\sqrt3/6)\theta^3+O(\theta^5)$ at zero,
$$
\liminf_{n\to\infty}\frac{V_n-n/2}{n^{2/3}}\ \ge\
2\left(\frac{\sqrt3}{6\pi}\right)^{2/3}.
$$
The argument applies to finite variance. Infinite variance already satisfies the lower bound.

## 2. Construction

Take even $n=2m$ first. Set
$$
v=\max(10,2n^{1/3}),\quad \tau=1/(2v),\quad \eta=1/v.
$$
Define

```math
Q(\theta)=\frac{\cosh\tau-1}{\cosh\tau-\cos\theta}
             \exp\{v^2(\cos\theta-1)\},\qquad
p(\theta)=H(\theta)^{-m}Q(\theta).
```

These are probability laws. The first factor of $Q$ is the law proportional to $e^{-\tau|k|}$. The exponential describes the difference of two independent Poisson variables of mean $v^2/2$ each. $H^{-1}$ is the two-sided geometric law of the main note with variance one. The initial variance is
$$
m+v^2+1/(\cosh\tau-1)\le n/2+9v^2.
$$
For $d=j-m$ the required endpoint and intermediate laws have characteristic functions
$$
A^{n-j}B^j p=e^{im\theta} C(\theta)^d Q(\theta).
$$
The outstanding point is positivity of **all** their coefficients. Having the correct first two moments is insufficient. We show it directly below. For odd $n$, use the result for $n+1$ and stop one step early. This is admissible by the prefix property. For small $n$, the simpler convolution in the main note often gives a much smaller upper bound $V_n\le n$.

## 3. Uniform coefficient estimate

Let $h$ be the nearest integer to $\sqrt3 d$ and
$$
T(w)=d(\phi(w)-\sqrt3 w)+(\sqrt3 d-h)w.
$$
The phase has analytic continuation to $|\Im w|\le\eta$ from $\phi'=\sqrt3/(2-\cos w)$, since $\cosh\eta<2$. The exponential $e^{iT}=C^d e^{-ihw}$ is periodic because $h,d$ are integers. It suffices to show that the Fourier coefficients of $Q e^{iT}$ are nonnegative.

The coefficient $Q_k$ is a convolution. For the centered Poisson difference $S$ of variance $v^2$,

```math
Q_k=\tanh(\tau/2)\,\mathbb E e^{-\tau|k-S|}
\ \ge\ \tanh(\tau/2)e^{-\tau|k|}e^{-\tau v}
\ >\ \frac{0.15}{v}e^{-\tau|k|}.
```

Use the triangle inequality, Jensen's inequality and $\mathbb E|S|\le v$. For the last step $\tanh x/x$ decreases on $x>0$ and $\tau/2\le0.025$.

Compare $Qe^{iT}$ with $Q$. In the integral of $Q(w)(e^{iT(w)}-1)e^{-ikw}$ over $[-\pi,\pi]$, shift the contour down by $\eta$ for $k\ge0$ and up by $\eta$ for $k<0$. The vertical sides cancel. There is a single simple pole of $Q$ at the intervening $\pm i\tau$. In the following estimates $w=x\pm i\eta,\ y=v x$.

**Bounds on the phase.** Since $|d|\le v^3/16$, $|2-\cos w|\ge 2-\cosh\eta$ and $|1-\cos w|\le|w|^2\cosh\eta/2$, integration on the straight segment from zero gives

```math
|T(w)|\le \tfrac12|w|+0.30|d|\,|w|^3
\le 0.05(1+y^2)^{1/2}+0.019(1+y^2)^{3/2}.
```

Here $\sqrt3\cosh(0.1)/(6(2-\cosh(0.1)))<0.30$. For the imaginary part integrate vertically from $x$. Use $|1-\cos(x+it)|=\cosh t-\cos x$ for real $t$. This gives
$$
|\Im T(w)|\le\frac{\eta}{2}+
  \frac{\sqrt3|d|\eta}{2-\cosh\eta}
     (1-\cos x+\cosh\eta-1)
\le 0.106+0.11v^2(1-\cos x),
$$
where $v^2(\cosh\eta-1)\le0.501$.

**Shifted integral.** The modulus of the geometric factor of $Q$ is at most
$$
\frac{\cosh\tau-1}{\cosh\eta-\cosh\tau}
=\frac1{2\cosh\tau+1}\le\frac13.
$$
Indeed $|\cosh\tau-\cos(x+i\eta)|^2=(\cosh\eta-\cosh\tau)^2+(1-\cos x)(2\cosh\tau\cosh\eta-1-\cos x)$. Also $\Re(\cos w-1)\le\cosh\eta-1-(1-\cos x)$ and $|e^{iT}-1|\le |T|e^{|\Im T|}$. Since $1-\cos x\ge 2x^2/\pi^2$ on the interval, the shifted integral, including $1/(2\pi)$, has modulus at most

```math
\frac{e^{-\eta |k|}}v\frac{e^{0.607}}{6\pi}
\int_\mathbb R e^{-0.18 y^2}
[0.05(1+y^2)^{1/2}+0.019(1+y^2)^{3/2}]\,dy
<\frac{0.126}{v}e^{-\eta|k|}.
```

For clarity, the two integrals without their weights are below $8.2$ and $44.5$. With $I_j=\int_\mathbb R y^j e^{-0.18y^2}dy$, Cauchy–Schwarz bounds them by $\sqrt{I_0(I_0+I_2)}$ and $\sqrt{(I_0+I_2)(I_0+2I_2+I_4)}$. Use $I_0=\sqrt{\pi/0.18}$, $I_2=I_0/0.36$ and $I_4=3I_2/0.36$.

**Residue.** At the pole $|T(\pm i\tau)|<0.028$ by the same straight-segment bound and $v^2(\cosh\tau-1)<0.126$. After normalization the residue contributes at most

```math
e^{-\tau|k|}\tanh(\tau/2)\,e^{0.126}\,0.028 e^{0.028}
<\frac{0.009}{v}e^{-\tau|k|}.
```

Thus every coefficient changes by less than $(0.135/v)e^{-\tau|k|}$. Coefficients are real by conjugate symmetry. Even the worst decrease leaves a strictly positive value. Translating back by $m+h$ preserves positivity. This proves (3) of the main note for all histories and completes the upper bound.

## 4. Interpretation and checks

The fractional power comes from the first departure of the phase from a translation, which is cubic here. A frequency of order $n^{-1/3}$ distinguishes two outcome sequences even after removing the displacement of their means. A probability law that permits both phases must have residual spread on the reciprocal scale. The smoothing step proves that this scale suffices. The exact best coefficient of $n^{2/3}$ remains open.

[The numerical replay](check.py) checks the constants in the contour estimate and several periodized Fourier series. The sampled series are not a proof of positivity in the tails. [Block.lean](Block.lean) checks the scalar variance shift, equal Fourier moduli and the opposite-real-part lower bound. The analytic continuation and coefficient estimates are written arguments.
