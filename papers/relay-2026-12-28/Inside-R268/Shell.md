# Reading a fixed walk from its positions

**Daniel John Murray · R268 · Mathematical draft**

[Guide](README.md) · [Calibration](Counts.md) · [Computation](shell.py) · [Output](shell.txt) · [Two carriers](Meeting.md)

## 1 · A position measurement with a clock hidden in it

Launch a localized quantum walk with its two directions equally mixed. At tick $t$ read its displacement $x$. Form $v=x/t$ and $b=(-1)^{t+x}$. Use the **same walk** on journeys of all lengths. A fixed coarse velocity bin eventually reports equal amounts of both signs, even though the signs continue to carry a clock signal.

There is a way to predict that signal using only probabilities from the first two ticks. The phase is identical across walks with the same rest calibration. Their speed ranges and signal strengths can differ.

This statement concerns [a particular two-state walk](Counts.md) with an external tick, translation symmetry, coherent propagation and a position reference. There is no supplied physical mass, continuum spacetime metric, boost symmetry or additional clock register in the input rule. The exact result concerns the **phase function and an asymptotic statistical measurement**. Individual site probabilities can still oscillate for other reasons.

## 2 · Two angles from three counts

Use the uniform initial mixture, the shift and stay matrices of [Counts](Counts.md), and the magnitudes obtained there. Let $p$ be the one-step stay probability and $f,o$ the probabilities of ending two sites and one site away after two undisturbed ticks. Set

$$
a=\sqrt{f/(1-p)},\qquad
d=\sqrt{o/[4(1-p)]-pf/[2(1-p)^2]} .
$$

Thus $a=c\sqrt{1-p}$, $d=\sqrt p\sqrt{1-c^2}|\cos\chi|$. A change of stay sign makes the offset positive without altering positional probabilities. Assume $a,d>0$, $a+d<1$. Define

$$
B=\tfrac12[\arcsin(a+d)+\arcsin(a-d)],\qquad
M=\tfrac12[\arcsin(a+d)-\arcsin(a-d)] .
$$

Then $a=\sin B\cos M$, $d=\cos B\sin M$, with $B,M>0$ and $B+M<\pi/2$. The elementary feasibility condition $d^2(1-p)\le p(1-p-a^2)$ factors as

$$
(p-\sin^2 M)(\cos^2 B-p)\ge0 .
$$

In particular the observed phase can be shared by walks with different $B$ and different $p$. The calibrated $M$ is an angle per tick. Assigning it a physical mass in kilograms would require additional evidence.

## 3 · The measurement theorem

For $|v|<\sin B$ write

$$
r=\sqrt{1-v^2},\quad E_M=\arcsin(\sin M/r),\quad
P_M=\arcsin(v\tan M/r),\quad A_M=E_M-v P_M .
$$

Define

```math
\mu_B(dv)=\frac{\cos B\,dv}{\pi(1-v^2)\sqrt{\sin^2 B-v^2}},
```

$$
J_B=\frac{\cos B}{r^2\sqrt{\sin^2 B-v^2}},\qquad
J_M=\frac{\sin M}{r^2\sqrt{\cos^2 M-v^2}},
$$

$$
C=1-\frac{(p-\sin^2 M)(\cos^2 M-v^2)}{\cos^2 M(\cos^2 M-\sin^2 B)},\qquad
V=C\sqrt{1-(J_M/J_B)^2}.
$$

Here $0\le V\le1$ and $V>0$ except possibly at rest. Compute $\theta=2t A_M(v)$ modulo $2\pi$. Clip $v$ to the speed band for this calculation if necessary. The choice of extension is immaterial in the limit.

**Theorem.** The weak limiting probability of $(v,\theta,b)$, for each choice $\beta=\pm1$ of the sign, is

```math
\mu_B(dv)\,\frac{d\theta}{2\pi}\,\frac{1+\beta V(v)\cos\theta}{2}.
```

Phases become uniformly spread at each macroscopic speed. The position sign is correlated with the phase. The statement applies to fixed bins with zero limiting boundary mass. Do not interchange the limit with conditioning on an individual lattice site.

* The raw sign has mean tending to zero. Multiplying it by $\cos\theta$ gives limiting mean $`\frac12\int V\,d\mu_B`$.
* Record just $`b\,\mathrm{sgn}(\cos\theta)`$ and the limit is $`\frac2\pi\int V\,d\mu_B`$. This is optimal among multipliers in $[-1,1]$ that are fixed, almost everywhere continuous functions of the scaled velocity and phase. For each phase the sign of the conditional mean maximizes the integrand. Computing the multiplier can require increasing resources.
* Replace $M$ in the phase rule by **any fixed different** $N\in(0,\pi/2-B)$ and the limiting sign correlation is zero. Using $2tM\sqrt{1-v^2}$ in place of $\theta$ also gives zero. This comparison keeps the actual launch unchanged. No rate of convergence uniform in small $M$ or small $|M-N|$ is intended.

## 4 · What is universal in the phase?

Direct substitution gives

$$
\cos E_M=\cos M\cos P_M,\qquad
\mathcal E=\sin E_M,\quad \mathcal P=\cos M\sin P_M,
$$

$$
\mathcal E^2-\mathcal P^2=\sin^2 M,\qquad
\mathcal P=v\mathcal E .
$$

This is a familiar discrete Dirac dispersion relation and its change of coordinates. See [Apadula, Bisio, D’Ariano and Perinotti, equations 11–15](https://arxiv.org/pdf/1806.03940#page=4). Here it is obtained for a **pair of interfering stationary contributions** to a position probability. A single band of the original walk need not have this dispersion. No equivalence of full dynamics, spin, interactions or gravitational coupling follows.

The distinction between coordinates and a measurement is testable in the model. The combination $`\mathcal E-v\mathcal P=\sin M\,r`$ has the familiar square root exactly. The phase in the probability uses $A_M=E_M-vP_M$. Its expansion on compact speed intervals inside $(-1,1)$ is

$$
A_M(v)=M r-\frac{M^3 v^2}{6r}+O(M^5).
$$

Indeed $\partial_M A_M=\sqrt{1-v^2/\cos^2 M}$ by differentiation, with $A_0=0$. At rest $A_M=M$. Away from rest the derivative decreases strictly as $M$ increases. Thus $`A_M/M<r`$ and even the **rest-normalized rate** separates two distinct positive $M$ at every common nonzero velocity. With $tM^3$ small the linear approximation is accurate on compact speed sets. At fixed positive $M$ it eventually loses the correlation. [Recovery](Recover.md) examines another scaling with a different calibration.

## 5 · Proof by resolving the four stationary contributions

The site asymptotics of walks can have oscillations in addition to the weak velocity law. See for example [Sunada and Tate](https://arxiv.org/abs/1108.1878) for a standard coined walk. We give the calculation needed for this three-block symbol and the phase-dependent measurement.

### The roots

The positive-real-part band has phase $\omega(k)=\arcsin(a\sin k+d)$. Its stationary equation at velocity $v$ is $a\cos k=v\cos\omega$. Squaring gives

$$
(\sin\omega-d)^2+v^2(1-\sin^2\omega)=a^2 .
$$

Its reduced discriminant is $(\sin^2 B-v^2)(\cos^2 M-v^2)$. In the interior the two solutions, with continuous momentum lifts, are

$$
\omega_\eta=E_M+\eta D,\qquad k_\eta=P_M+\eta Q,\qquad \eta=\pm1,
$$

$$
D=\arccos(\cos B/r),\qquad Q=\arccos(v\cot B/r).
$$

Substitution in both original equations verifies the signs. For example $\cos(E_M+D)>0$ follows from $\cos^2 B>\sin^2 M$ and $r^2>0$. There are no faster rays. For any momentum, $w=\sin\omega$ satisfies

```math
(\sin^2 B-v^2)(1-w^2)=(\cos B\,w-\sin M)^2
```

by the quadratic. The opposite band contributes $(\pi-\omega_\eta,\pi-k_\eta)$. With $H=D-vQ$ the actions are consequently $A_M+\eta H$ and $\pi(1-v)-A_M-\eta H$. The phase $t\pi(1-v)$ is exactly the observed parity in the complex exponential.

### Stationary amplitudes

Write $P_\eta^+$ for the band projector at $k_\eta$ and $P_\eta^-$ for the opposite projector at $\pi-k_\eta$. Here $P_\eta^\pm$ is a matrix, distinct from the scalar momentum $P_M$. Differentiation gives $P_M'=J_M$, $Q'=-J_B$, $A_M'=-P_M$, $H'=-Q$ with derivatives in velocity. In particular $J_B>J_M$ everywhere inside the band. Set $j_\eta=J_B-\eta J_M$. The first stationary point in each pair has curvature sign $-\eta$ and inverse absolute curvature $j_\eta$. Its partner has reversed curvature sign.

Fourier inversion and stationary phase therefore give the site matrix, up to $O(t^{-3/2})$ on compact interior intervals, as

$$
\sum_{\eta=\pm1}\sqrt{\frac{j_\eta}{2\pi t}}
\left(
e^{it(A_M+\eta H)-i\eta\pi/4}P_\eta^+
+b e^{-it(A_M+\eta H)+i\eta\pi/4}P_\eta^-
\right).
$$

The error is uniform there by smoothness, separation and nonzero curvature. One may use the local quadratic change and Fourier estimate in [Fixed §4](Fixed.md). The probability is half the squared Frobenius norm. The four diagonal terms give $J_B/(\pi t)$. The associated velocity density integrates to one by changing variable $v=\sin B\sin y$. The standard velocity limit follows directly by the Fourier shift of [Meet §1](Meet.md), or by the averaging argument below. It permits discarding thin edge layers for all bounded tests.

The two pairs with opposite band and opposite $\eta$ have equal stationary phase shifts and phase difference $2t A_M$ after taking out $b$. Their projector overlap is

$$
\mathrm{tr}(P_\eta^+P_{-\eta}^-)
=\frac{(1-p)\cos^2 P_M-\sin^2 D}{\cos^2 D-\sin^2 E_M}=C .
$$

To check it write $`U(k)=i\sin\omega\,I+\cos\omega(2P^+-I)`$. At $\pi-k_{-\eta}$ the sign of the traceless part reverses when written using $P_{-\eta}^-$. The real part of the normalized trace of $U(k_\eta)^\dagger U(\pi-k_{-\eta})$ is $p-(1-p)\cos(2P_M)$ by the shift and stay blocks. Solving for the trace overlap gives the quotient. Thus the two cross terms together contribute $b\cos(2tA_M) V J_B/(\pi t)$. Other terms still need to be excluded under the actual measurement.

### Why no further term survives sampling

For any smooth compactly supported weight in the speed interval, a normalized lattice sum of $e^{itF(x/t)}$ tends to zero if the analytic derivative $F'$ is not identically a multiple of $2\pi$. On the compact support remove arbitrarily small neighbourhoods of the finitely many resonances. Elsewhere divide by the difference factor $e^{it(F((x+1)/t)-F(x/t))}-1$, bounded away from zero with bounded variation, and telescope. The omitted part costs at most a constant times its length in the limit.

Test with $b^j e^{2int A_N}$ for $j=0,1$ and integer $n$. Besides a multiple of $\pi(1-v)$ the phases in the squared expression are sums of $2l A_M$, $2k H$, $2n A_N$ with $`k,l\in\{-1,0,1\}`$. The multiple of $\pi(1-v)$ has parity $j+l$. The second derivatives of the three functions are $-J_M,J_B,-J_N$ respectively. For distinct $M,N$ these three are linearly independent. Multiply by $r^2$ and expand the inverse square roots around zero. The first three even coefficients form a rescaled Vandermonde matrix at the three distinct reciprocal squared endpoints. The square-root replacement works by the same argument, since $(M r)''=-M/r^3$ supplies endpoint 1.

Consequently only the diagonal terms with $j=n=0$ remain for a mismatched phase. With $N=M$, the additional cases have $j=1$, $k=0$, $l=-n=\pm1$. These are precisely the two cross pairs calculated above. No alias survives accidentally, since an odd multiple of $\pi(1-v)$ alone has slope outside $2\pi\mathbb Z$. Fourier approximation in the phase, the velocity cutoff and then the zero boundary mass of the sign comparator give the theorem.

## 6 · How precisely must the observer calibrate?

The phase comparison is possible without tuning the walk as the journey length changes. It needs **increasing accuracy at the reader**. For test settings $N_t\to M$, set $z_t=t(N_t-M)$. If $z_t\to z$ is finite then the mean of $b\cos(2t A_{N_t})$ tends to

```math
\frac12\int V(v)\cos\!\left(2z\sqrt{1-v^2/\cos^2 M}\right)\,\mu_B(dv).
```

If $|z_t|\to\infty$ the limit is zero. The other oscillatory terms still vanish by the preceding lattice argument on compact intervals because the phase functions converge smoothly. For the matched pair the difference quotient in $N$ converges smoothly to the stated nonconstant derivative. Its lattice sum differs from the integral by $O((1+|z_t|)/t)$ on each such interval. Delete a small neighbourhood of the zero derivative in velocity at rest and integrate by parts to get the second conclusion. Remove the cutoffs last. Clipping both templates to the same nominal speed band changes no interior calculation.

At a fixed nondegenerate walk, elementary counting of $p,f,o$ to precision proportional to $1/t$ with fixed success probability is possible using order $t^2$ independent short trials, by bounded variance and smooth inversion. That is a sufficient procedure. It does not bound the cost of alternatives, including phase estimation using long coherent flights. The filtered score also uses the endpoint and tick at the necessary resolution. One recorded bit does not imply a fixed-cost observer.

## 7 · Finite checks

The [script](shell.py) constructs the walk, checks the inferred angles, propagates by matrix powers on a ring longer than $2t$, and compares 32 short arrays with real-space propagation. It also tests the projector identity against 1,024 random spectral points. From [the numerical output](shell.txt), at tick 131,072 and $p=0.15$, $M=0.33$ radians,

| Spread angle | Raw sign | Matched cosine | Predicted limit | Binary score | Wrong angle | Square root |
|---|---:|---:|---:|---:|---:|---:|
| 0.65 | 0.007269 | 0.458786 | 0.459055 | 0.583902 | −0.001279 | 0.005059 |
| 0.92 | 0.004741 | 0.426649 | 0.427529 | 0.541082 | 0.000297 | −0.004809 |

The wrong-angle column uses $M+0.06$. The visibility changes with the walk. The calibrated phase rule does not. These are synthetic expectation values. There are no experimental counts here.
