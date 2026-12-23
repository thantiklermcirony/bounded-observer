# What does an almost perfect bit cost?

**R70 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Classical filter](../Window/README.md) · [Many messages](../Letters/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Quantum.lean) · [Compiler](Lean-log.txt)

A separate quantum calculation replaces the classical pulse by two coherent preparations. The local detector has symmetric sign error below **0.00000032** for the stated large normalization. A finite coherent signal still has nonzero error. The strength of the readout has a price in the state sent and in what the pointer leaves behind.

## The system and its reference

Freeze the area background, use $\hbar=1$ and restrict to the translation-invariant transverse sector. The signal action is

```math
\frac{I}{2}\int t(\theta_t^2-\theta_x^2)\,dt\,dx,\qquad
I=\mathcal A r^2=2^{24}.
```

For the example radius $r=1/4096$ this uses transverse coordinate area $2^{48}$. The cancellation of $\sigma$ from this reduced action is exact. We do not quantize the geometry, enforce the quantum gravitational constraints or assign a finite energy to an ideal point apparatus. A station marker, an orientation, a clock and an external quantum pointer are supplied. This is a test of one aspect of [Wave](../Wave/README.md).

Use zero winding. In a local lift the zero mode has formal expression $q_0+p_0\log t/(2\pi I)$ with integer rotor momentum. Only its derivative and periodic functions of the angle have intrinsic meaning. Choose momentum zero, so the absolute angle is delocalized. The signed measurement below requires no angle operator. Treatment of the zero mode matters in [periodic quantum detector models](https://arxiv.org/abs/1404.5621).

Use independent oscillator pairs for each $n\ge1$. The cosine term is

$$
\frac{u_n(t)a_n+\overline{u_n(t)}a_n^\dagger}{\sqrt{2\pi I n t}}\cos nx,\qquad
u_n''+(n^2+1/(4t^2))u_n=0,\quad u_n(1)=1,\quad u_n'(1)=-in .
$$

Use the same convention for sine. This is a particular choice of oscillator vacuum for the rescaled field. The Wronskian gives the required cosine and sine commutator coefficients $1/\pi$ against the momentum $It\theta_t$. For the real even launch profile $F$ of [Wave](../Wave/README.md) define $F_n=(2\pi)^{-1}\int F e^{-inx}dx$. The signal signs use coherent displacements

```math
\pm\alpha_n=\pm\sqrt{2\pi I n}\,F_n(1+i/(2n))
```

in the cosine modes only. This gives the nonzero-mode initial displacement and zero initial velocity. The signal is a relative phase. The coherent oscillator mean starts as $\pm(F-2\pi)$, so it is constant early at the station. Its derivative there vanishes until the front. No known absolute rotor angle is required.

## Detector evolution

For a detector initially along $+X$ use interaction action $-\gamma Z\int w(\log t)\partial_t\theta(t,0)dt$, with $\gamma=1/8$ and the [signed schedule](../Window/README.md). At finite spatial mode cutoff, completing the momentum square produces a linear interaction plus a contact term proportional to $Z^2=1$. In the interaction picture the time-ordered commutators of the linear terms are also scalar. Discarding the common phase gives the final unitary

```math
U=\exp(-i\gamma Z B),\qquad
B=\int w\partial_t\theta\,dt=\int h\theta\,dt.
```

The two moments of $h$ vanish. The rotor contributes zero, independently of its momentum. The station sees only cosine modes, and the late kernel annihilates every nonzero spatial mode by the arc formula. Thus

$$
B=\sum_{n\ge1}(z_n a_n+\bar z_n a_n^\dagger),\quad
z_n=-\frac1{\sqrt{2\pi I n}}\int h_0(t)u_n(t)t^{-1/2}dt .
$$

This simplification uses a decomposition into global Fourier modes after the whole interaction. The early physical derivative alone conveys no sign. The late evolution supplies a reference to the mean. The exact coherent expectation is $\mu=\pm2\pi$. The variance is $V=\sum |z_n|^2$.

## A cutoff-independent final answer

The oscillator energy is initially $2n^2+1/4$ and decreases, so $|u_n|\le3/2$, $|u_n'|\le3n/2$. The two early ramps have $\int|h_0|=2$ and $\int|h_0'|\le2(1+3/\delta)=26$ from the total variation of $g$. Put $H=h_0/\sqrt t$, then $\int |H'|\le27$. Integrating the mode equation once by parts gives

$$
n^2\left|\int H u_n\right|\le27(3n/2)+3/4,\qquad
\left|\int H u_n\right|\le K/n,\quad K=165/4 .
$$

Hence the smearing defines a Fock quadrature and the final Weyl operators converge strongly up to common phases. Using $\sum n^{-3}\le1+1/8+\int_2^\infty x^{-3}dx=5/4$ gives

$$
V\le\frac{5K^2}{8\pi I},\qquad
\sum n\gamma^2|z_n|^2\le\frac{\gamma^2 K^2\pi}{12 I}.
$$

The second number is the conditional displacement energy in the **initial oscillator norm**, excluding coherent cross terms. The point interaction can still have divergent contact phase or intermediate energy. A finite detector needs a model of its spatial profile and dynamics. A normalized nonnegative spatial smearing supported within $|x|<\pi/2-(\sqrt e-1)$ keeps the early region free of incoming signal. Translation of the arc formula and the triangle inequality for the Fourier coefficients preserve the mean and the variance upper bound. Realizing such a collective sensor locally requires an additional account of the apparatus.

A switch held at one exactly from $1$ to $2$ and abruptly cut off behaves differently. The coefficient contains $u_n(2)/\sqrt2-1$. To bound its magnitude from below use variation of constants against the free oscillator. The perturbation $u_n/(4t^2)$ changes $u_n(2)$ from $e^{-in}$ by at most $3/(16n)$. The magnitude is consequently bounded away from zero for all sufficiently large $n$. The variance diverges as a harmonic sum. The smooth protocol is consequential.

## The probability and a lower bound

The Gaussian characteristic function gives $\langle Y\rangle=e^{-2\gamma^2 V}\sin(2\gamma\mu)$. For the two signs

$$
\epsilon=\frac{1-e^{-2\gamma^2 V}}2\le\gamma^2 V\le3.153\times10^{-7}.
$$

The [256-mode integration](results.txt) estimates $7.522\times10^{-10}$ for the error. The larger number is the analytic guarantee. The two outgoing field states conditional on pointer $Z$ have trace distance $\sqrt{1-e^{-4\gamma^2 V}}=2\sqrt{\epsilon(1-\epsilon)}$. A pointer observed alone records a classical sign. Tracing out the field yields a mixture of pointer rotations weighted by the spectral distribution of $B$, a measure-and-prepare channel for the field input. It cannot coherently transfer an arbitrary unknown qubit.

There is no free limit of perfect coherent sign readout with finite launch number $\mathcal N=\sum|\alpha_n|^2$. Since $\mu^2\le4V\mathcal N$ by Cauchy, a detector calibrated to $\mu=\pm2\pi$ obeys

$$
\epsilon\ge\frac{1-\exp[-\pi^2/(32\mathcal N)]}{2}.
$$

Here $\mathcal N$ is roughly $1.49\times10^{10}$. Other measurements have different bounds. [Letters](../Letters/README.md) considers an unrestricted receiver and shows why a bound on the total amplitude by itself does not limit the alphabet when species are free.

The Lean file verifies the listed scalar reductions, including completion of the square, budgets and the implication from Cauchy. The field construction, operator limits and probability law are analytic arguments. Quadrature comparisons and interval bounds are identified separately in the calculation.
