# A test for an unobserved clock

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Written characterization and proposed experiment**

[Guide](README.md) · [Numerical checks](wait.py) · [Output](wait.txt) · [Pair algebra](Pair.lean)

We used exponential waiting times to calculate pointer readings. Can observers test that assumption when they have no timing records? **In a calibration experiment, yes.** Put the energy difference at zero, randomize the drive and compare two fresh signs. A correlation specifies the whole distribution in the limit of exact statistics. Every finite menu of drive settings leaves exact alternatives.

## 1. What the observer has to control

Assume an almost surely finite nonnegative wait $T$ of **arbitrary** distribution, the same across drives, axes and preparations. In a calibration mode remove the detuning term and use the qubit Hamiltonian $l X/2$, $l>0$. Keep the same stopping mechanism. Prepare the Bloch vector $(0,l,r)/\sqrt{l^2+r^2}$ for a proposed rate $r>0$, and measure the sign of $Y$. Its mean is

$$
 f_r(l)=\frac{l C(l)-r S(l)}{\sqrt{l^2+r^2}},\qquad
 C(l)+iS(l)=\phi(l)=\mathbb E e^{ilT}.
$$

Choose a drive from any law giving positive probability to every nonempty open subinterval of $(0,L)$ for some $L>0$. Use that **same** drive for two conditionally independent launches. Record the product of their signs. Fresh waits and independent readout errors conditional on the setting matter. Here the calibrated readout is ideal. The product has mean

$$
 K_r=\mathbb E_l f_r(l)^2,\qquad
 \boxed{K_r=0\quad\Longleftrightarrow\quad T\sim\mathrm{Exp}(r)}.
$$

A continuous uniform law works, as does a countable dense menu with positive weights. This is a finite number of sign statistics with potentially infinitely many distinct settings. A finite sample can refute the null with controlled risk. A small estimate alone cannot confirm the distribution exactly. Reusing the same wait within a pair would measure the mean of a square before averaging over time, which can be positive even for an exponential clock.

## 2. Why a narrow band reaching zero suffices

The relation $S(l)=\alpha l C(l)$ for all frequencies has a direct precedent in [Meintanis and Iliopoulos, 2003, equation (4) and first theorem](https://dml.cz/dmlcz/135531). Their theorem there treats smooth nonnegative densities with extra regularity. Here is a self-contained proof for any nonnegative probability law, including atoms, from an interval abutting zero. We make no claim of historical priority.

Suppose $S(l)=\alpha l C(l)$ for $`0<l<L`$ with $\alpha$ real. Define

$$
 F(z)=(1-i\alpha z)\phi(z).
$$

The nonnegative support makes $\phi$ bounded by 1 and analytic for $\Im z>0$, continuous on the closed upper half-plane. Exponential damping on compact interior sets justifies differentiation. By conjugation symmetry $F$ is real on $(-L,L)$. Schwarz reflection extends $F$ across this interval, hence $\phi$ is analytic near zero since the multiplier is nonzero there.

This step actually forces an exponential tail bound. The Laplace transform $M(s)=\phi(is)$ is analytic near zero. For $s>0$, $(-1)^n M^{(n)}(s)=\mathbb E(T^n e^{-sT})$. By monotone convergence as $s$ decreases to zero, all moments are finite and equal to the corresponding signed derivatives there. Evaluating the convergent Taylor series at a sufficiently small negative argument $-b$ shows $\mathbb E e^{bT}<\infty$ by nonnegativity of the terms.

Therefore $F$ extends throughout $\Im z>-b$. In the strip $`|\Im z|<b`$, $F(z)$ and $\overline{F(\bar z)}$ agree by the identity theorem. This gives real boundary values on the whole real axis. Reflecting the upper half-plane to the lower gives an entire function growing at most as $1+|\alpha||z|$. Cauchy estimates force an affine polynomial. It is real and even on the real line by conjugation symmetry, hence constant, with value 1.

A negative $\alpha$ would make the multiplier vanish inside the upper half-plane, impossible. If $\alpha=0$, the wait vanishes almost surely. Otherwise $\phi(l)=1/(1-i\alpha l)$, the characteristic function of an exponential with mean $\alpha$. Uniqueness of characteristic functions finishes the proof. Conversely that exponential satisfies the relation by direct integration. For $K_r=0$, continuity and full support give the stated relation with $\alpha=1/r$.

## 3. No rate supplied

Use units of a fixed reference drive $b>0$. Prepare $+Y$ and read $Y$ or $Z$, with respective means $C(l)$ and $S(l)$. Define

$$
 v(l)=\frac{(l C(l), b S(l))^\mathsf T}{\sqrt{b^2+l^2}},\qquad
 H=\mathbb E_l v(l)v(l)^\mathsf T .
$$

Each of its three entries is a bounded weighted product of two signs from independent launches at the same drive, using axes $YY,YZ,ZZ$ respectively. The upper left entry is strictly positive because $C(0)=1$. Thus

$$
 \det H=0\quad\Longleftrightarrow\quad
 T=0\ \text{almost surely, or } T\text{ is exponential}.
$$

Indeed the mean square of $v_2-(H_{12}/H_{11})v_1$ is $\det H/H_{11}$ with indices starting at 1. Its vanishing forces the straight-line relation with $\alpha=H_{12}/(b H_{11})$. The positive-rate case has $H_{12}>0$ and rate $b H_{11}/H_{12}$. This is the same zero-variance argument as the [rate test](Tilt.md), now applied to observable functions of a randomized control. The two experiments require different assumptions.

## 4. How the experiment can fail

**A band separated from zero.** Given a minimum drive $l_0>0$, pick $`0<4c<l_0`$. Take an independent positive delay $V$ with density proportional on $t>0$ to

$$
 t\left(\frac{\sin(ct)}{ct}\right)^4 .
$$

The expression is integrable and nonnegative there. Its odd extension has Fourier transform supported in $[-4c,4c]$. Indeed the fourth power is the characteristic function of a sum of four uniforms on $[-c,c]$. Fourier inversion and differentiation are justified by integrability of the fourth power and its product with $t$. The density of that sum is zero outside the stated interval, as is its derivative. Thus $\mathbb E\sin(l V)=0$ for $l\ge l_0$. Add $V$ to an independent exponential of rate $r$. The new characteristic function is the exponential's multiplied by a real number for every such drive. The relation $l C=r S$ still holds there. This delayed clock is nonexponential and has larger mean. This counterexample concerns the tilted sign and rank test. The full complex response can distinguish the laws.

**Any finite menu, even with full outputs.** At $k$ frequencies collect all cosine and sine values of one wait into a vector in $\mathbb R^{2k}$. The mean under the exponential is in the relative interior of the closed convex hull of this curve. Otherwise a nonconstant supporting affine functional would be maximal almost surely and, by continuity and the strictly positive density, everywhere, a contradiction in the affine hull. An interior point belongs to the ordinary convex hull too. Surround it by a small simplex in the affine hull and approximate the vertices by points of the ordinary convex hull, retaining inclusion. Removing affine dependences reduces the convex combination to at most $2k+1$ times. This discrete law agrees on **all** pointer inputs and axes at the chosen drives. It has total variation distance one from the exponential. The same reasoning covers finite predetermined nonzero detunings by using the corresponding rotation frequencies. An adaptive tree with finitely many possible frequencies has the same limitation under fresh draws.

**Finite accuracy.** Even a continuous bounded band cannot control total variation from a small error. Couple the exponential to its truncation at time $A$, rounded to a finite grid of spacing $h$ with errors at most $h$ before truncation. The characteristic functions differ by at most $Lh+2e^{-rA}$ throughout $[0,L]$. The total variation distance is still one.

## 5. A small falsification example

In units with $r=1$, draw $l=\pi$ half the time and otherwise uniformly in $(0,\pi)$. For the rival deterministic wait $T=1$, which has the same mean as the exponential, $K_1\ge\pi^2/[2(1+\pi^2)]>0.45$. With 200 independent pairs reject the exponential if the average product is at least 0.225. Each product lies in $[-1,1]$. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) gives each error probability at most $\exp[-200(0.225)^2/2]<0.00634$ for this comparison. The uniform component gives the ideal characterization. The point mass gives power against this one specified rival.

The [script](wait.py) checks this calculation, the unknown-rate matrix, a delayed clock and a finite discrete alias. None of the experiments has been run on apparatus. A calibration pass concerns the marginal wait seen in that mode. Turning on the energy coupling can change the wait or correlate it with the source. See [the dependence obstruction](Blind.md) and [the finite writer](Record.md). No law of nature requiring exponential waits follows.
