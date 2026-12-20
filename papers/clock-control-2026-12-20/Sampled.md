# Can a finite wait reveal the hidden frequencies?

[Quiet detectors](Quiet.md) · [Numerical check](Sampled.py)

Two stationary systems can give the same reply to every weak pulse and have different fluctuations before the pulse. Can we decide whether extra fluctuations are present without watching forever or assuming that all frequencies lie on one side of the sampled cycle?

**[P]** For a specified mode, at most seven impulse readings give a lower bound on its idle variance. Equality certifies a single sampled phase, even if the underlying spectrum is continuous. For the twelve planes in [Quiet, section 4](Quiet.md), eleven ticks suffice for every required reading. A single additional number, the average idle variance over the planes, then bounds their mean covariance at **every** separation. The bound can be tight.

This uses calibrated conjugate probes, stationarity and the quantum response rule. The idle measurement is essential. A ground state alone leaves a sampling ambiguity.

## 1. The measured quantity

Use one centred Hermitian probe $B$ in a stationary state with finite variance $V$. Apply the kick $\exp(i\lambda B)$ and read the same probe $j$ ticks later. Write $S_j$ for **half** the derivative of its mean at zero kick. In particular $S_0=0$. With the convention of [Quiet](Quiet.md), there is a positive measure on the phase circle with

```math
 V=\int d\mu(\nu),\qquad S_j=\int\sin(j\nu)\,d\mu(\nu).
```

For a pure stationary state use the spectral weights of $B\Omega$ relative to the state's phase. For a mixed state use the inner product $\mathrm{Tr}(\rho X^\dagger Y)$ on observables, identifying zero-norm vectors. Time translation $X\mapsto U^\dagger X U$ is unitary in this space by stationarity. For eigenvalue convention $e^{i\nu}$ its spectral measure on $B$ gives $\langle B(j),B\rangle=\int e^{-ij\nu}d\mu$. Taking minus the imaginary part yields the stated formula. Assume the derivative exists and equals the commutator response.

**Why energy positivity is insufficient.** In units of one tick and unit $\hbar$, add two excited levels with positive gaps $\pi/2$ and $3\pi/2$ above a unique ground state. Give each the same squared probe matrix element $a$ from that state. Their sine contributions cancel at every integer tick. The variance rises by $2a$. One may tensor this system with the original one and sum the probes. Even a passive ground state permits this example.

## 2. A bound with a unique equality case

Preselect the target phase $0<\theta<\pi$. Put $d=\min(\theta,\pi-\theta)$ and $n=\lceil\pi/(3d)\rceil$. Then $\pi/3\le nd\le 2\pi/3$ by splitting at $d=\pi/3$. Hence $c=\cos(n\theta)$ has $|c|\le1/2$ and $s=\sin(n\theta)$ is bounded away from zero in magnitude. Retain its sign. Form
$$
 a=\frac{1-2c^2}{s^3},\qquad b=\frac{c}{2s^3},\qquad
 L_r=a S_{n+r}+b S_{2n+r}\quad(r=-1,0,1).
$$
The lower bound and deficit are

```math
 F=\tfrac12 L_0+\tfrac14\cos\theta\,(L_{-1}+L_1)
       +\tfrac12\sin\theta\,S_1,\qquad D=V-F.
```

Then

```math
 D\ \ge\ \int \sin^2((\nu-\theta)/2)\,d\mu(\nu)\ \ge\ 0.
```

Equality $D=0$ holds precisely when the measure is supported at $\theta$ modulo $2\pi$, allowing a zero measure. Thus if the idle variance attains the bound, every future half-response equals $V\sin(j\theta)$.

**Proof.** Let $h(\nu)=a\sin(n\nu)+b\sin(2n\nu)$. Its absolute value is $\sqrt{1-x^2}$ times
$$
 \frac{1-2c^2+cx}{(1-c^2)^{3/2}},\qquad x=\cos(n\nu).
$$
The fraction is the tangent to the convex function $(1-x^2)^{-1/2}$ at $c$. It is nonnegative for $-1\le x\le1$ since $2c^2+|c|\le1$. Hence $|h|\le1$ by continuity, and $h(\theta)=1$. By the sine addition formulas $`F=\int H\,d\mu`$, where
$$
 H(\nu)=\tfrac12(1+\cos\theta\cos\nu)h(\nu)+\tfrac12\sin\theta\sin\nu .
$$
Now
$$
 1-H(\nu)=\tfrac12(1+\cos\theta\cos\nu)(1-h(\nu))+\sin^2((\nu-\theta)/2).
$$
Both terms are nonnegative. The neighbouring ticks matter because $h$ alone cannot distinguish $\theta$ from $\theta+2\pi/n$ when $n>1$.

**Error budget.** Combine repeated lags to write $F=\sum_j w_j S_j$. For simultaneous absolute bounds $\eta_j$ on the half-responses and $\eta_V$ on the variance, the error on $D$ is at most $\eta_V+\sum_j |w_j|\eta_j$. A negative upper endpoint contradicts the measurement assumptions. With upper endpoint $u\ge0$, the weight at circular distance at least $\epsilon$ from $\theta$ is at most $u/\sin^2(\epsilon/2)$ for $0<\epsilon\le\pi$. This controls a band, without certifying a single frequency at finite precision.

## 3. Twelve planes, a wait of eleven ticks

Use the normalized plane probes $B_x$ of Quiet and their orthonormal real Fourier combinations. Each index $j=1,\ldots,5$ has a cosine and a sine channel. Indices zero and six have one channel each. For wave number $k=2\pi j/12$, take $m=2-2\cos k$ and $\cos\theta=1-m/8$. The calibrated model gives $S_1=m^2/4$ and $`S_{r+1}=2\cos\theta\, S_r-S_{r-1}`$. The following values are computed from the impulse records. In an experiment use the actual measured samples instead of imposing the recurrence.

| Spatial index | $n$ | Last tick | Variance floor per channel |
| --- | ---: | ---: | ---: |
| 0 | — | — | 0 |
| 1 | 5 | 11 | 0.069938450178 |
| 2 | 3 | 7 | 0.516397779494 |
| 3 | 2 | 5 | 1.511857892037 |
| 4 | 2 | 5 | 2.882306768492 |
| 5 | 2 | 5 | 4.116852740727 |
| 6 | 1 | 3 | 4.618802153517 |

For these records the floor is exactly $2\sqrt{m^3/(16-m)}$ because $H(\theta)=1$. For the uniform channel use the trivial bound zero. Let $F_i$ be the floor for real channel $i$ at wave number $k_i$. Average the twelve individual plane variances to get $\bar V$. With $\bar C_r$ denoting the average connected symmetrized covariance of planes $x$ and $x+r$ over all $x$, one has
$$
 \left|\bar C_r-\frac1{12}\sum_i F_i\cos(r k_i)\right|
 \le \bar V-\frac1{12}\sum_i F_i .
$$
Indeed the symmetric part of a spatial shift is diagonal in this basis with eigenvalues $\cos(r k_i)$. Taking its trace against the covariance gives $12\bar C_r$. Each actual channel variance exceeds or equals its floor. This argument needs no spatial symmetry of the state. For individual plane pairs one can additionally impose translation invariance. With measurement errors use lower confidence endpoints for each floor and an upper endpoint for $\bar V$, all valid simultaneously.

The model gives a minimum mean variance of **1.901125784615** and at equality an opposite-plane covariance of **0.001576090300**, rounded. If the excess is 0.002 per plane, both signs of the covariance remain possible. Putting equal hidden spectral pairs into even or odd spatial channels attains the two endpoints at separation six. If the uniform control is unavailable, apply the same argument to the translated differences $B_x-B_{x+1}$, multiplying each model floor by $m$.

For a single nonuniform real channel in this example, take an extra hidden pair with $a=0.001$ per level. Simultaneous errors of at most $10^{-5}$ on the variance and each half-response still separate its deficit from zero for all six indices. At $10^{-2}$ the same test can be inconclusive. These are illustrative absolute errors in the fixed probe normalization.

At exact equality of the trace every individual deficit is zero. For two centred probes sharing a certified phase, their symmetrized covariance is $`(\chi_{ji}(1)-\cos\theta\,\chi_{ji}(0))/(2\sin\theta)`$, using the full cross derivatives. This follows by resolving the real and imaginary parts of their spectral inner product. Probes at different certified phases are orthogonal. Thus extra cross readings can recover the full matrix.

## 4. An alternative with a coherent reference

With a reference qubit initially zero, apply two kicks $\exp(i\lambda B\otimes X_j)$ one tick apart. Compensate any reference drift. Take Hermitian qubit matrices with zero diagonal and lower left entries $-e^{i\theta}$ and $1$, respectively. To first order the flipped amplitude on a pure input is $i\lambda(BU-e^{i\theta}UB)$ acting on the initial state. By spectral decomposition the probability of a flip divided by $\lambda^2$ tends to

```math
 p=\int |1-e^{-i(\nu-\theta)}|^2\,d\mu(\nu)\le 4D .
```

The formula extends by averaging over stationary eigenstates. A vanishing coefficient certifies the same phase support with a one-tick separation. It requires coherent coupling to the centred probe, calibration of the phase and a weak-kick limit. A finite run with no detected flips does not prove the coefficient vanishes.

[Sampled.py](Sampled.py) checks the rational ring recurrence, evaluates the table at high precision and checks 480 rational phase pairs including both signs and the endpoints. The results are model calculations. These tests address phases modulo a full cycle. They cannot distinguish energies that differ by complete turns, identify all higher correlations or determine which microscopic system is present.

[Illustrated guide](Before-the-Pulse.pdf) · [Calculation transcript](Sampled.txt)

**Next measurement.** [Two meters](Pair.md) compares the joint test with separate controls. [Actuator](Actuator.md) gives a positive source history and [Radiate](Radiate.md) tracks the escaping record. [Soft](Soft.md) treats bounded probes at minimum noise without a restriction on preparation depth.
