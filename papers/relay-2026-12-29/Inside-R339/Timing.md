# One inspection without knowing the elapsed time

**Bounded Observer · R339 · Conditional theorem on paper and an integer certificate**

[Guide](README.md) · [Check](timing.py) · [Results](timing.txt)

An observer arrives after the apparatus starts. The observer can read a bank of pointers once but does not know how long it has been running. Can that one reading estimate what a single pointer would show on average over a very long time?

**Yes, throughout a specified finite window.** The example below accepts any arrival from $4\pi/g$ to $1800\pi/g$, a factor of 450. With 6,144 probes the fraction of flipped pointers differs from the target by at most 0.05 with probability above 0.999. It works for every finite carrier spectrum, with no upper bound on the gaps. At a later time an explicit recurrence defeats the same apparatus.

For fixed accuracy and confidence the number of probes needed to cover a growing window scales **logarithmically** with its duration in this architecture. The example is a certificate of feasibility, without an optimality claim for its constants.

## What runs autonomously

One probe contains two identical $d$-level carriers, in independent maximally mixed states, and a pointer initially in the $+1$ eigenstate of Pauli $Z$. Write $H_1,H_2$ for the carrier generators on their separate factors and $\Delta=H_1-H_2$. The generator at rate $r$ is

```math
K_r=(H_1+H_2)\otimes I+r(\Delta\otimes Z+g I\otimes X),
\qquad 0<r<1,\quad g>0 .
```

Use $N$ independent probes with the same carriers and fixed rates $r_j$. The whole device has one constant generator, the sum of the $K_{r_j}$ on their respective factors, and dimension $(2d^2)^N$. The apparatus needs a common preparation, the ability to reproduce the carrier coupling and to scale **both** gap and flip terms together. It needs no switching or sampling between preparation and inspection.

Take a gap $\delta$ from the two independent carrier energies, counted with multiplicity. Set $\Omega=\sqrt{g^2+\delta^2}$ and $a=g^2/\Omega^2$. The commuting energy sum contributes only an overall phase in each energy sector. Squaring the remaining pointer generator gives $r^2\Omega^2 I$, so the flip probability is $a\sin^2(r\Omega t)$. The target and the finite bank's expectation are therefore

$$
\mu=\tfrac12\mathbb E_\delta a,\qquad
\mathbb E\widehat\mu(t)=\mu-\tfrac12\mathbb E_\delta[a F(\Omega t)],
\qquad F(x)=\frac1N\sum_j\cos(2r_j x).
$$

Here $\widehat\mu$ is the observed fraction of flips. The first expression is exactly the infinite-time mean for a single positive rate. The bank estimates it by spreading the phases across space.

## A checkable device

The [script](timing.py) specifies a fixed list of rates $r_j=b_j/8192$ with integer $`0<b_j<8192`$. Its seed only specifies the list. Verification makes no randomness assumption about the list.

* $F$ is even and periodic with period $8192\pi$. At grid points $x=\ell\pi/16$ from $4\pi$ through $4096\pi$ the script bounds $|F|$ by 0.041870. It reduces angles to one quadrant and uses a rational Taylor polynomial, a remainder bound and exact integer sums.
* Between grid points linear interpolation costs at most $(\pi/16)^2\max|F''|/8$, with $\max|F''|\le4\sum_j r_j^2/N$. This adds less than 0.005176. Reflection thus gives $|F|<1/20$ throughout $[4\pi,8188\pi]$.
* For $4\pi\le gt\le1800\pi$, either $\Omega/g\le\sqrt{20}$ and $\Omega t$ lies in that interval, or $a<1/20$. In both cases $|aF(\Omega t)|\le1/20$.

The absolute bias is at most $1/40$. At any fixed inspection time the pointer readings are independent, though their means can differ. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds the chance of another $1/40$ of sampling error by $2\exp(-2N/40^2)<0.001$. This holds uniformly for the choice of a single inspection time, including an independent random arrival. It is not a promise that an observer can select an extreme fluctuation after watching the pointers continuously.

## How the cost grows

Let $0<\beta<1/4$ be a bias allowance, $s>0$ a sampling allowance and $\eta$ the permitted failure probability, with $0<\eta<1$. Choose

```math
k=\lceil\log_2(1/\beta)\rceil,\qquad
T_0=2k/g,\qquad T\ge T_0,\qquad
X_*=\frac{gT}{\sqrt{2\beta}},\qquad
G=1+\left\lceil\frac{8(X_*-2k)}{\beta}\right\rceil .
```

Some fixed rational array works throughout $[T_0,T]$ with total error at most $\beta+s$ except with probability at most $\eta$ whenever

```math
N\ \ge\ \max\left\{
\frac{8}{\beta^2}\log(4G),\,
\frac{\log(2/\eta)}{2s^2}
\right\}.
```

The logs in the bound are natural. Here is a construction by finite design followed by verification.

1. For the design argument draw each rate as the mean of $k$ independent uniforms on $[0,1]$. Integrating one exponential and multiplying gives $\mathbb E e^{2irx}=e^{ix}(\sin(x/k)/(x/k))^k$. Its magnitude is at most $2^{-k}\le\beta$ for $x\ge2k$.
2. Use $G$ equally spaced points on $`[2k,X_*]`$. At each point Hoeffding for variables in $[-1,1]$ bounds the probability that $F$ misses its design mean by over $\beta/2$ by $2e^{-N\beta^2/8}$. A union bound gives probability at least $1/2$ of meeting all grid tests. Keep one such design.
3. Since $|F'|\le2$, extending the grid bound to the interval adds at most $\beta/4$. Round each rate to the nearest midpoint of $`M=\lceil4X_*/\beta\rceil`$ equal subintervals of $[0,1]$. The extra error is at most $`X_*/M\le\beta/4`$. This gives $|F|\le2\beta$ on the interval using only $O(\log M)$ bits per rate. One can check a rounded design directly by a grid and interpolation, as above.
4. For $`\Omega t>X_*`$ the factor $a$ is at most $2\beta$. The bias is thus at most $\beta$ throughout the inspection window. The second term of the probe bound pays for sampling, independently of the one-time design argument.

This prices probes and rate resolution separately. It does not bound the computational cost of finding the best array. For an implemented rate error at most $\kappa$ the extra probability bias is at most $gT\kappa$, since $a\Omega t\le gT$. A skew of at most $u$ between individual reads and the intended common inspection adds at most $gu$ for rates at most one. These follow from $|(\sin^2 x)'|\le1$. They do not cover independent distortions of the gap and flip terms.

## Reading and retaining the result

A single inspection of the joint count needs $N+1$ outcome labels. An ideal reversible readout can add the count into an initially blank register of $\lceil\log_2(N+1)\rceil$ bits modulo its capacity. If the register is then isolated with a Hamiltonian diagonal in that basis, the stored count can be copied or read repeatedly in the same basis. This assumes a readout interaction at inspection. The autonomous bank alone does not write a permanent result.

A weaker kind of repeatability also holds **on the running bank**. Suppose a threshold lies more than $\beta+s$ from $\mu$. The correct side is fixed across the window. At $R$ preselected times, ask only which side the count falls on, by a coherent two-outcome projection that preserves states within each side. The chance of any wrong answer is at most $4R\eta$, even though the probes are reused. This is [Gao's sequential projection bound](https://arxiv.org/abs/1410.5688).

For completeness let $P_j$ be the correct projections in the initial frame, $\psi$ a purification and $v_0=\psi,\ v_j=P_jv_{j-1}$. With $e_j=v_{j-1}-v_j$ the failure probability is $`L=1-\|v_R\|^2=\sum_j\|e_j\|^2`$. Since $`\|(I-P_j)\psi\|^2\le\eta`$,

```math
L/2\le1-\mathrm{Re}\,\langle\psi,v_R\rangle
=\sum_j\mathrm{Re}\,\langle(I-P_j)\psi,e_j\rangle
\le\sqrt{R\eta L}.
```

Reading all individual pointers and then discarding their labels is a different measurement. The reuse bound requires the coarse projection and a threshold with a margin.

## Why a finite window is necessary

Take identical zero-energy carriers. All gaps vanish and the target is $1/2$. For $N$ fixed rates, form the $Q^N+1$ points with coordinates $j r_i gT_0/\pi\bmod1$ for integers $0\le j\le Q^N$. Two lie in the same one of $Q^N$ equal boxes. Their index difference gives a time $t$ in $[T_0,Q^NT_0]$ at which **every** flip probability is at most $\sin^2(\pi/Q)$ for $Q\ge2$.

An error guarantee $\epsilon<1/2$ with failure at most $\eta$ would force the mean to be at least $(1/2-\epsilon)(1-\eta)$. Choose a fixed integer $Q$ with $\sin^2(\pi/Q)$ below that number. A successful window must have $`T/T_0<Q^N`$. This proves the logarithmic lower bound for this rate-bank estimator. For the explicit list the failure is exact at $gt=8192\pi$, when every pointer in the zero-gap model returns to its starting state.

The general issue is [recurrence in a finite isolated quantum system](https://doi.org/10.1103/PhysRev.107.337). A fixed readout whose initial statistics are wrong cannot become reliably correct at every sufficiently late time under such dynamics. The construction trades elapsed-time knowledge for physical copies, calibrated couplings and a stated arrival window. It supplies no estimate of which spectrum produced the reading.

Run `python timing.py` with Python 3 and NumPy. Rational bounds and integer arrays certify the finite example. Printed decimals are for readability.
