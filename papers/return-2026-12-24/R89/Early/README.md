# How much transfer is possible before the perfect time?

Daniel John Murray · Bounded Observer programme · R89 · Working research

[Overview](../README.md) · [Standard-library checks](check.py) · [Results](results.txt)

If a target is $h$ steps away, the first possible **perfect** transfer and the best **early** signal are different optimization problems. Already at three steps the equally spaced spectrum that attains the earliest perfect transfer can be beaten at a shorter time. At $WT/\hbar=2\pi$ its success probability is $`42.1875\%`$. Changing the three couplings raises that probability to $`46.5751\%`$, the optimum under the assumptions below. Both designs use the same spectral width.

## 1 · Exact question and answer

Take any finite Hermitian Hamiltonian $H$, normalized input $\psi$ and orthogonal target projector $Q$. Assume a positive integer $h$ with

```math
QH^j\psi=0\qquad(0\le j<h).
```

A static nearest-neighbour chain with its endpoints $h$ edges apart has this property. The condition can also arise by interference. It makes no assertion about a distance measured in physical space.

Let $W$ bound the range of eigenvalues with nonzero input weight. Set $B=WT/\hbar$, $A=B/2$ at elapsed time $T\ge0$. Subtract the midpoint energy and multiply by $T/\hbar$ to obtain the dimensionless generator $X$. The translation changes only the global phase, the zero moments persist and the input spectrum lies in $[-A,A]$.

**The sharp maximum amplitude over all such finite systems** is

```math
\boxed{\displaystyle
\mathcal E_h(A)=
\min_{\deg p<h}\ \max_{|x|\le A}|e^{-ix}-p(x)|.
}
```

The polynomial may have complex coefficients. The maximum success probability is $\mathcal E_h(A)^2$. At zero width or zero time the answer vanishes. At $B\ge h\pi$ the maximum is one. Below that threshold the first three answers are

| Steps $h$ | Best amplitude for $`0<B<h\pi`$ |
|---|---|
| 1 | $\sin A$ |
| 2 | $\sin^2(A/2)$ |
| 3 | $\sin t-t\cos t$, with $(A+t)\cos t=\sin t+\sin A$ and $`0<t<\min(A,\pi/2)`$ |

Each of these optima has an explicit real nearest-neighbour path realization. The optimization permits the couplings to depend on the requested reading time. The theorem does not imply that one fixed device maximizes every early reading.

## 2 · Why a polynomial approximation is a physical optimum

**Upper bound.** Every allowed polynomial satisfies $Qp(X)\psi=0$. The spectral theorem gives

```math
\|Qe^{-iX}\psi\|=\|Q(e^{-iX}-p(X))\psi\|
\le\max_{[-A,A]}|e^{-ix}-p(x)|.
```

This also gives a robust one-sided bound if the zero moments are imperfect. For $p(x)=\sum a_j x^j$ and $`\|QX^j\psi\|\le\epsilon_j`$, add $\sum |a_j|\epsilon_j$ to the right side.

**Attainment.** Suppose $A>0$. A best polynomial exists because a uniformly bounded sequence of degree less than $h$ has bounded coefficients by interpolation at $h$ fixed distinct nodes. The error $E$ is positive, since the exponential cannot equal such a polynomial on an interval. Let $r(x)=e^{-ix}-p(x)$ for a minimizer. On the compact set where $|r|=E$, form vectors in $\mathbb R^{2h}$ from the real and imaginary parts of

$$
(\overline{r(x)},x\overline{r(x)},\ldots,x^{h-1}\overline{r(x)}).
$$

Their convex hull contains zero. To see this, any finite convex combination with more than $2h+1$ points can lose a point without changing its value. Take an affine dependence of its points and move the weights along that dependence until a positive weight vanishes. The hull is therefore compact, as the continuous image of at most $2h+1$ points and their simplex of weights. If the hull missed zero, its closest point to zero would supply a real separating functional, strictly positive throughout the hull. Equivalently some polynomial $q$ of degree less than $h$ would satisfy $\mathrm{Re}(\bar r q)>0$ uniformly on the active set. The strict lower bound persists on a neighbourhood. Replacing $p$ by $p+\varepsilon q$ for small positive $\varepsilon$ decreases the squared error there, and on the compact complement the old error has a strict margin. This contradicts minimality.

Thus there are at most $2h+1$ nodes $x_i$ with probabilities $w_i$ on the active set such that $\sum_i w_i\overline{r(x_i)}x_i^j=0$ for all $`j<h`$. Use

```math
X=\mathrm{diag}(x_i),\qquad
\psi_i=\sqrt{w_i},\qquad
\phi_i=\sqrt{w_i}\,r(x_i)/E,\qquad Q=|\phi\rangle\langle\phi|.
```

The two states have norm one, the required moments vanish and $\langle\phi,e^{-iX}\psi\rangle=E$. This proves the sharp result with a finite spectrum and a one-dimensional target. For $T>0$ recover a physical Hamiltonian by multiplying by $\hbar/T$ and adding an arbitrary constant energy.

If the occupied width must be **exactly** $W$, the general formula still gives the supremum. Mix arbitrarily small positive mass onto the two endpoints. For any spectral probability measure the distance of $e^{-iX}\psi$ from the span of $\psi,\ldots,X^{h-1}\psi$ is the least weighted root mean square polynomial error. Retaining mass $1-\varepsilon$ on the old atoms keeps this distance at least $\sqrt{1-\varepsilon}E$. Choose the new target along the orthogonal residual. The explicit cases below already attain the stated width without taking this limit.

**At and beyond perfect transfer.** Take $h+1$ nodes $x_j=a+j\pi$ with binomial probabilities $2^{-h}\binom hj$. The evolved state lies perpendicular to each of the first $h$ moment vectors because the $`h`$th forward difference annihilates lower-degree polynomials and the phases alternate. Use the evolved state as the target. When $2A>h\pi$, mix the left-aligned and right-aligned copies of the grid on $[-A,A]$. The zero moments are linear in the weights for this choice of target. This still gives exact transfer with both endpoints occupied.

## 3 · One and two steps

For one step choose $p=\cos A$ up to $A=\pi/2$. The squared error $1+\cos^2 A-2\cos A\cos x$ is maximized at the endpoints. Their residuals are purely imaginary with opposite signs, so equal weights on $\pm A$ give the attaining state.

For two steps take $`0<A<\pi`$ and set

$$
d=\frac{1-\cos A}2,\qquad m=\frac{1+\cos A}2,\qquad
b=\frac{\sin A}{A},\qquad p(x)=m-ibx.
$$

The residual is $d$ at zero and $-d$ at both endpoints. Probabilities $1/2$ at zero and $1/4$ at each endpoint kill the two residual moments. To bound the full interval let $f(x)=\sin x/x$ with $f(0)=1$. The squared error $D$ is even and

$$
d^2-D(x)=x^2[2b f(x)-m f(x/2)^2-b^2].
$$

The bracket vanishes at $A$. Its derivative multiplied by $x^3$ is

$$
-2b x(\sin x-x\cos x)+2m[2(1-\cos x)-x\sin x].
$$

Here $m/b=(A/2)\cot(A/2)\le1$. The square bracket is nonnegative on $[0,\pi]$, by the half-angle formula and $\tan z\ge z$ on $[0,\pi/2)$. The difference of $x(\sin x-x\cos x)$ and that bracket starts at zero and has derivative $x^2\sin x\ge0$. This proves the derivative sign and $D(x)\le d^2$ throughout. Hence the attainable amplitude is $d=\sin^2(A/2)$.

## 4 · Three steps

Let $`0<A<3\pi/2`$. The function $G(t)=(A+t)\cos t-\sin t-\sin A$ starts positive, decreases strictly up to $\min(A,\pi/2)$ by $G'(t)=-(A+t)\sin t$, and is negative at that endpoint. Its unique zero there satisfies $`0<A-t<\pi`$. For $A>\pi$ this last assertion follows from $G(A-\pi)=-(2A-\pi)\cos A>0$.

Define

$$
b=\cos t,\qquad m=\frac{b-\cos A}{A^2-t^2},\qquad
\rho=\sin t-bt,\qquad
p(x)=b-m(x^2-t^2)-ibx.
$$

The real part interpolates $\cos x$ at $t,A$. The residuals at $t,A$ are $-i\rho,+i\rho$, with conjugates at the negative nodes. Give each of $\pm t$ mass $A/[2(A+t)]$ and each of $\pm A$ mass $t/[2(A+t)]$. The even residual moments vanish by symmetry. The first moment vanishes by the balance of the two masses times their radii. Thus amplitude $\rho$ is attainable and only the uniform upper bound remains.

**Keeping the complex residual inside the disk.** Put $y=x^2$, take $x\ge0$ and define

$$
C(y)=\frac{\cos t-\cos x}{y-t^2},\qquad
C(t^2)=\frac{f(t)}2,\qquad
D(y)=|e^{-ix}-p(x)|^2 .
$$

The function $C$ averages $f(\sqrt z)/2$ between $t^2$ and $y$. The equation for $t$ and the sum and difference formulas give

$$
\frac{2m}{b}=
\frac{\tan((A-t)/2)}{(A-t)/2}>1 .
$$

This uses $b>0$, $\sin t+\sin A=(A+t)b>0$ and $`0<A-t<\pi`$. Differentiating the squared real and imaginary errors gives

$$
D'(y)=(y-t^2)F(y),\qquad
F(y)=(2m-b)(m-C(y))+m(b-f(x)).
$$

Indeed the real error equals $(y-t^2)(m-C(y))$ and $\cos x-b=-(y-t^2)C(y)$.

* For $0\le x\le4\pi/3$, $f$ decreases strictly. The numerator of $f'$ is $x\cos x-\sin x$. It decreases from zero up to $\pi$, then increases but is still negative at $4\pi/3$. The average $C(y)$ therefore also decreases on this interval in $x$, and $F(y)$ increases. At $y=t^2$ one has $`m=C(A^2)<f(t)/2`$ because all later values of $f$ up to $A$ are below $f(t)$, including any part beyond $4\pi/3$ where $f$ is negative. Also $`b<f(t)`$. Hence $F(t^2)<0$.
* If $4\pi/3\le x\le A$, then $y-t^2\ge55\pi^2/36$ and $-f(x)\ge\sqrt3/(3\pi)$. Here $`0<C(y)\le(1+2m)/(y-t^2)`$. Expanding the two terms in $F$ gives

$$
\frac{F(y)}m\ge 2m-\frac{2(1+2m)}{y-t^2}-f(x)
\ge -\frac{2}{y-t^2}-f(x)>0 .
$$

Consequently $D$ increases up to $t^2$, then decreases and can change back to increasing at most once. Its maximum is at $t^2$ or $A^2$. Both values are $\rho^2$. This proves the sharp formula for the entire pre-transfer interval, including $A>\pi$.

## 5 · Real paths attaining the bounds

Use zero diagonal and only nearest-neighbour couplings in the dimensionless generator $X$. Start at the left endpoint and test the right endpoint. Any power below $h$ has zero endpoint matrix element. For $h=1$ take edge weight $A$. For $h=2$ use equal edge weights $A/\sqrt2$. Its eigenvalues are $-A,0,A$ and the endpoint amplitude has magnitude $(1-\cos A)/2$.

For $h=3$ use the three couplings

$$
\boxed{\qquad\sqrt{At},\quad A-t,\quad\sqrt{At}.\qquad}
$$

Under reversal of the four sites the even and odd blocks both have off-diagonal $\sqrt{At}$, first diagonal entry zero and second diagonal entry respectively $A-t$ and $t-A$. Their eigenvalue pairs are $(A,-t)$ and $(t,-A)$. The end-to-end amplitude is half the difference of the two endpoint return amplitudes on these blocks. It equals

$$
i\frac{A\sin t-t\sin A}{A+t}=i\rho.
$$

The spectral width is exactly $2A$. At $A=3\pi/2$ take $t=\pi/2$ to recover the equally spaced perfect-transfer spectrum.

For comparison, three independent spins with dimensionless generator $(A/3)\sum_{j=1}^3 \sigma_x^{(j)}$ transfer all-up to all-down with amplitude magnitude $\sin^3(A/3)$. Restricting to the permutation-symmetric subspace gives the four-site path with edges $(\sqrt3,2,\sqrt3)A/3$. At $A=\pi$ the sharp path instead has $t\simeq1.351816804$ and amplitude $0.682459571$ against $0.649519053$ for the equally spaced choice. The [replay](results.txt) compares probabilities as well as amplitudes.

## 6 · Small budgets for any number of steps

With $x=Az$, $|z|\le1$, define

$$
L=\frac{A^h}{2^{h-1}h!},\qquad
J=\frac{A^{h+1}}{(h+1)!},\qquad
R=\frac{A^{h+2}}{(h+2)!}.
$$

Then

```math
\max(0,L-R)\le\mathcal E_h(A)\le
\min\!\left(1,\sqrt{(L+R)^2+(J+R)^2}\right).
```

Indeed $2^{1-h}T_h$ is the least-norm monic polynomial on $[-1,1]$ where $T_h(\cos t)=\cos(ht)$. Its leading coefficient follows by cosine recurrence. A smaller real monic polynomial would differ in alternating signs at the $h+1$ extrema, requiring at least $h$ roots of a polynomial of degree below $h$. Taking real parts gives the same lower bound for complex coefficients.

Rotate the exponential by $i^h$ and expand through degree $h+1$. The remainder is bounded by $R$ by the integral Taylor formula on the real segment. The degree-$`h`$ coefficient is real and the degree-$`(h+1)`$ term purely imaginary. Projecting to the real part yields the lower bound. For the upper bound remove all lower Taylor terms, then subtract the lower-degree correction replacing the monomial $z^h$ by $2^{1-h}T_h(z)$. The residual's two components are bounded by $L+R$ and $J+R$. In particular at fixed $h$ the leading early amplitude is $A^h/(2^{h-1}h!)$ with an error of order $A^{h+2}$.

The [script](check.py) checks extremal nodes, transfer through each path by a separate matrix exponential series, grids, and the translated binomial moment identities. It uses floating point for the trigonometric cases and exact fractions for the binomial checks. The continuous minimax results are written proofs. They do not establish which Hamiltonians occur in nature, how to prepare the spectral weights inside a given apparatus or that every permitted polynomial witness can be realized using the angular interactions of the finite room.
