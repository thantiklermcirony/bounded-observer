# Can the same two readings tell us about both the clock and the motion?

**The Bounded Observer · R376 working note · 29 December 2026**

[Exact checks](clocks.py) · [Outputs](clocks.txt) · [Alternative clock](race.py) · [Race predictions](race.txt) · [Nine Lean checks](Squares.lean) · [Axiom report](Squares-log.txt) · [Other clocks](Limits.md)

Imagine a light with two possible colours. Read it, wait for a bell, then read it again. In a separate run wait for two bells between the readings. R375 assumed the bell had one exponential waiting rate. Here the rate can change on every interval according to an unknown probability law. The new question is whether exact data can rule that variation out.

**They can, within this class.** If the two probabilities of matching the initial colour are exactly 75% and 50%, the rate must be constant and the measured frequency must equal it. The actual delays still fluctuate. The absolute unit of time remains free. A different mechanism for making a clock can reproduce every ordinary record and then disagree by over 43 percentage points when two clocks race. Section 5 gives the test.

## 1. Physical premises

As in the stationary case of R375, the full target is finite, with a time-homogeneous norm-continuous unital completely positive evolution $\Phi_t$ on observables. The initial state $\rho$ is faithful and stationary. The same sharp sign $`A=A^*`$, $A^2=I$, is measured twice with the Lüders update. Intermediate bells do not measure or perturb the target. Each interval draws an independent positive finite rate $L$ with any fixed distribution. Conditional on the rate, the wait is exponential. All randomness in the clock is independent of the target and its readout. A race requires fresh independent copies, including a fresh start for the loser each round.

These hypotheses give the signed correlation at fixed delay $t$ as

```math
 f(t)=\mathrm{Re}\,\mathrm{Tr}[\rho A\Phi_t(A)],\qquad f(0)=1.
```

Indeed the signed update takes $X$ to $(AX+XA)/2$. The result only needs the positive definiteness of the even extension $f(|t|)$ until the quantum interpretation of equality. To see it, use the real inner product given by the real part of the state-weighted Hilbert–Schmidt product. Stationarity and the unital Schwarz inequality make each $\Phi_t$ a contraction. At ordered instants embed the Hilbert space isometrically by $V_0=I$ and recursively

```math
 V_{j+1}x=V_j T_jx\oplus (I-T_j^*T_j)^{1/2}x,\qquad T_j=\Phi_{t_{j+1}-t_j},
```

extending old vectors by zero. The Gram matrix of $V_j A$ has entries $f(|t_i-t_j|)$ by the semigroup rule. By [Bochner's theorem, Theorem 18.33](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=177), folding the spectral probability about zero gives

```math
 f(t)=\int_{[0,\infty)} \cos(\omega t)\,d\nu(\omega).
```

The frequency variable $W$ below has distribution $\nu$ and is independent of all rates. Even a finite dissipative system can have a continuous spectral measure in this representation.

## 2. One observed quantity bounds two uncertainties

Let $a,b$ be the **signed** pair correlations after one and two ordinary waits. Agreement is $(1+a)/2$ or $(1+b)/2$. Put $\delta=2+4(b-a)$. For independent copies $L,M$ of the rate,

$$
\boxed{\quad
\mathbb E\left(\frac{L-M}{L+M}\right)^2 +(2a-1)^2\le\delta,\qquad
\mathbb E\frac{(L-W)^2}{L^2+W^2}\le\delta .
\quad}
$$

This is a bounded measure of relative rate spread. A small score does not bound the variance of the raw rates or the mean waiting time. Rare outliers can dominate either.

**Proof.** At fixed $\omega$, the mean complex phase of a wait at rate $l$ is $h=l/(l-i\omega)$. Write

$$
 2h-1=x_l+iy_l,\quad x_l=\frac{l^2-\omega^2}{l^2+\omega^2},\quad y_l=\frac{2l\omega}{l^2+\omega^2}.
$$

Let $X,Y$ denote the respective means at this frequency. Independence gives $`a=\mathbb E_W \mathrm{Re}\,\mathbb E_L h`$, $b=\mathbb E_W\mathrm{Re}[(\mathbb E_L h)^2]$. Thus $2a-1=\mathbb E_W X$ and $\delta=\mathbb E_W[1+X^2-Y^2]$. Since $0\le Y\le1$ this integrand dominates $1-Y$, proving the second bound. For positive $l,m$ the exact remainder is

$$
 1-y_l y_m-\left(\frac{l-m}{l+m}\right)^2=
 \frac{4lm(lm-\omega^2)^2}{(l+m)^2(l^2+\omega^2)(m^2+\omega^2)} .
$$

Average over the two rates, retain the nonnegative square $X^2$, then apply Jensen's inequality in frequency. This proves the first bound. All terms being averaged are bounded. [Squares.lean](Squares.lean) checks the scalar identities and finite weighted inequalities at one frequency. The spectral argument and physical consequences are written proofs.

At $\delta=0$ the relative spread vanishes, so two independent rates are equal almost surely. Independence forces a common constant $\lambda>0$. The second bound then gives $W=\lambda$ almost surely. Hence $f(t)=\cos(\lambda t)$ and $a=1/2,b=0$. Conversely these clock and response laws attain zero. When $\nu$ is diffuse or includes several frequencies the score cannot vanish.

For a direct quantum conclusion, take $\tau=\pi/(2\lambda)$ and $B=\Phi_\tau A$. The correlation $f(2\tau)=-1$ and contractivity imply $\Phi_{2\tau}A=-A$. Every $\Phi_t A$ then has norm one by monotonicity and periodicity on $A$. Equality in Schwarz under a faithful state makes each $\Phi_t A$ a sharp sign, since $I-(\Phi_t A)^2$ is positive with zero expectation. $A,B$ are orthonormal in the real inner product. For $t\ge\tau$, preservation of the inner product between $A$ and $\Phi_{t-\tau}A$ under $\Phi_\tau$ follows from its zero norm defect on $A$. This gives $\langle B,\Phi_t A\rangle=\sin(\lambda t)$, extended to earlier $t$ by periodicity. The squared coefficients sum to one, forcing $\Phi_t A=A\cos(\lambda t)+B\sin(\lambda t)$. Sharpness at $t=\tau/2$ implies $AB+BA=0$. Thus the two signs represent a qubit with possible spectator multiplicity. This conclusion uses the quantum premises of section 1. Positive definiteness by itself yields the cosine law.

## 3. A clock built from a reversible process

A physical way to obtain this family starts with a finite continuous-time Markov process, reversible in a positive probability $\pi$. Let $Q$ be its generator on functions and let a bell ring at a nonnegative rate $k$ depending on its current state. Set $K=-Q+\mathrm{diag}(k)$ and assume $K>0$ in the $\pi$ inner product, so no closed sector is silent forever. At a ring, restart from $\pi_i k_i/\langle 1,k\rangle_\pi$. Make this same preparation initially. The survival is

```math
 S(t)=\frac{\langle K1,e^{-Kt}1\rangle_\pi}{\langle 1,K1\rangle_\pi}
 =\sum_{\eta>0}\frac{\eta\|P_\eta1\|_\pi^2}{\langle 1,K1\rangle_\pi}e^{-\eta t}.
```

Here $P_\eta$ are the spectral projections. The restart kernel has symmetric equilibrium flow $\pi_i k_i\pi_j k_j/\langle1,k\rangle_\pi$ and produces independent intervals. It can count rings that redraw the same state. This uses the familiar complete monotonicity of reversible waiting laws, reviewed by [Aldous and Fill, §3.5](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S5.html). The start distribution matters.

Within this mechanism the equality has a physical meaning. A single spectral rate implies $K1=\lambda 1$, so $k_i=\lambda$ at every state. Conversely a constant hazard works with any reversible internal motion. This identifies the hazard seen by the detector while leaving other internal activity free. The experiment still presumes independent preparation and a way of detecting events.

## 4. What survives measurement error?

In a race of $m\ge1$ clocks stop at the first bell. Repeat for $j\ge1$ fresh races, with no intermediate sign reading. Write $c_{m,j}$ for the stationary signed pair correlation and $`h_* = m/(m-i)`$. Two bounds hold simultaneously.

```math
\left|c_{m,j}-\mathrm{Re}\,h_*^j\right|
\le\min\left\{
\frac{jm}{\sqrt{1+m^2}}\sqrt{\delta},
\frac{jm}{1+m^2}|2a-1|+
\left(\frac{5j}{2}+\frac{j(j-1)}2\right)\delta
\right\}.
```

Divide by two for the probability error. For observed confidence intervals, substitute simultaneous upper bounds on $\delta$ and $|2a-1|$. For example if $a$ is within 0.001 of 0.5 and $b$ within 0.001 of zero, the linear bound at $m=2,j=1$ gives agreement within 0.0104 of 0.90. This is an illustration of precision requirements. Those measurements have not been made. These are pair bounds for the stated ensemble. They do not certify an entire near-ideal device or arbitrary conditional histories.

**Proof.** Conditional on rates, the minimum has rate $Z=\sum_i L_i$. Put $h=Z/(Z-iW)$, $D=Z-mW$, $e_i=(L_i-W)^2/(L_i^2+W^2)$, $E=\sum_i e_i$, $X_0=\sum_i x_{L_i}$. Then

```math
 |h-h_*|^2=\frac{D^2}{(Z^2+W^2)(m^2+1)}
 \le\frac{m E}{m^2+1},
```

by Cauchy–Schwarz and $\sum_i(L_i^2+W^2)\le m(Z^2+W^2)$. Take means and use $|z^j-u^j|\le j|z-u|$ on the closed unit disk with $z=\mathbb E[h\mid W]$. This proves the first estimate.

For a linear bound, $D-WX_0=\sum_i L_i e_i$ and

```math
 h-h_*+\frac{iX_0}{(m-i)^2}=
 \frac{-i}{m-i}\left(\frac{\sum_i L_i e_i}{Z-iW}
 -\frac{X_0D}{(m-i)(Z-iW)}\right).
```

The first term in parentheses has magnitude at most $E$. The second is at most $\sqrt{2}E$ by $X_0^2\le2mE$ and the previous bound. Taking expectations gives a remainder at most $(5/2)\delta$ since $\mathbb E E\le m\delta$. The mean of $X_0$ is $m(2a-1)$. Expand $z^j$ to first order at $`h_*`$ along the straight segment inside the disk. The remaining term is bounded by $`j(j-1)|z-h_*|^2/2`$. Its expectation is at most $j(j-1)\delta/2$, giving the claimed result.

## 5. An exact rival outside the clock assumption

Use the same rotating qubit at angular frequency 1 in both devices. In one, the wait is exponential of rate 1. In the other, draw a number of stages from 9, 10 and 50 with probabilities approximately 0.4730924881, 0.3498511743 and 0.1770563376. Count down that many independent exponential stages of rate 10, then ring. This is a finite directional clock. Its precise probabilities are the unique solution of

$$
 p+q+r=1,\qquad p v^9+q v^{10}+r v^{50}=(1+i)/2,\qquad v=10/(10-i).
$$

[Rational arithmetic](race.py) checks positivity, uniqueness and the equality. With any number $j$ of ordinary waits both clocks give the same mean phase $((1+i)/2)^j$. The conditional transition law after each sharp read depends only on its real part and the previous sign. Hence **all adaptive sign histories using ordinary fresh waits** agree if the same stationary qubit is used. This includes strings of arbitrary finite length. It excludes residual-time experiments, direct timing and extra clock records.

Now restart two independent clocks after every race. Both direct integration of the squared survival and a recursion on the two remaining stage counts give the following [predictions](race.txt).

| Fresh two-clock races between reads | Exponential clock | Stage clock |
|---:|---:|---:|
| 1 | 90.00% | 81.80% |
| 2 | 74.00% | 48.66% |
| 6 | 26.04% | 52.80% |
| **7** | **27.23%** | **70.86%** |
| 8 | 32.73% | 74.19% |

**Proposed comparison.** Read the sign, run seven successive races with fresh starts and no intermediate sign read, then read again. Repeat this pair 48 times. Select the stage clock if at least 24 pairs agree. For the reference hypothesis allow conditional probabilities of agreement up to 31% given every prior history. For the rival allow at least 67%. Coupling each trial to an independent uniform variable bounds the two errors by binomial tails at these endpoints, below 0.461% and 0.485% respectively. The [exact calculations](race.txt) use integer arithmetic. Those error statements require the conditional bounds. Approximate stationary pair results alone do not imply them. Intermediate outcomes can also arise from models outside both hypotheses.

The example was selected by exploring candidate stage counts and race lengths. Its exact arithmetic establishes a separation in two models. No data were used or collected. The protocol would require checking synchronisation, fresh resets, detector disturbance and the preparation model before making an experimental claim.

## What this changes

A finite observer in the specified class can learn that the clock and the measured motion share one scale, with a quantitative limit on hidden rate variation. An observer free to use more general clocks can mistake properties of the instrument for properties of the world. Racing two copies provides an observable way to challenge that mistake. The derivation still assumes a target-plus-clock separation and a common dynamics with a time parameter. A universal theory must explain which of those assumptions can actually be earned.
