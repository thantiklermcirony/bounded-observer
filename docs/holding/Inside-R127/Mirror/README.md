[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R127/Mirror/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A long-lived record that depends on exact symmetry

**Daniel John Murray · Bounded Observer R127 · 25 December 2026 · Research draft**

[Rational and numerical checks](../../../../papers/records-2026-12-25/Inside-R127/Mirror/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R127/Mirror/check.txt) · [Lean inequalities](../../../../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R127/Mirror/Mirror-log.txt)

## 1. What an untimed sample can show

A device writes on entering the long middle part of a reflecting interval. Its opposite end undoes the writing. Can a sample of the complete stationary history show the correct writing with high probability?

**Yes, for a specially paired Hamiltonian.** In the example below the joint probability of finding the system in the middle region and recovering the intended internal state exceeds **99.9939999%**. This includes samples near the ends as failures. No clock label is selected. An arbitrarily small generic splitting of the paired energies sends the stationary probability of a written flag to **one half**, even if the first transit is almost unchanged.

The model deliberately puts the desired operation into the material coupling. It tests a possible mechanism for retention and its fragility. It cannot establish that the operation arises from separate, additive contributions of two systems. It also gives no irreversible first-arrival memory.

## 2. The imposed operation

Let $W=W^\dagger$, $W^2=I$ on a finite internal space, with projections $\Pi_\pm=(I\pm W)/2$. A useful example for any prescribed unitary $U$ is

```math
 W=\begin{pmatrix}0&U^\dagger\\ U&0\end{pmatrix}.
```

The two blocks label a degenerate ready and written flag. For input $\xi=|0\rangle x$, $W\xi=|1\rangle Ux$. Here $U$ might copy an already available symbol to a clean reporter. If $U$ uses a direct interaction, that resource has been supplied. The theorem also permits a normalized general $\xi$ and a reference factor on which $W$ acts trivially.

Use the same homogeneous constrained dynamics as in the positive-volume clock calculation. Put $P=2^{40}$, $Q=1024$, $L=100000$ and use Dirichlet conditions at $0,L$. The proper lapse constraint multiplied by the positive scale gives
$$
 q+H=0,\qquad H=\frac{\partial_a^2}{4P}+P G(a),\qquad
 G(a)=2I+\frac{C}{P}[f(a)-f(L-a)]W,\qquad C=\frac{\pi}{\sqrt 2}.
$$
Here $q$ is the radiation clock offset and $f(a)=140u^3(1-u)^3$ for $u=a-2$ in $[0,1]$, zero elsewhere. The bump has unit area and two continuous derivatives at the joins. Its first and second derivatives are bounded by $12(35/16)$ and $120(35/16)$, respectively. The storage interval is $J=[3,L-3]$.

The two scalar restrictions $H_\pm$ are exactly conjugated by reflection $a\mapsto L-a$. On a finite interval these real, smooth bounded perturbations of the Dirichlet Laplacian have discrete spectrum. Each scalar eigenspace is simple by uniqueness of initial data at the left endpoint. Each scalar eigenvalue therefore occurs in **both** sectors when both are present. The proof will keep the coherence between them.

For the constitutive checks define $`z_*=35C/(32P)`$, $`m=1-Q/(2P)-z_*`$. On either line write $G=2(1+z)$. With dots in $\log a$ we have $`|\dot z|\le12L z_*`$ and $`|\ddot z|\le(12L+120L^2) z_*`$. The rational check gives $m>|\dot z|$, $4m>5|\dot z|+|\ddot z|$ and $8m>2|\dot z|+|\ddot z|$. With $g=1+q/(2P)+z$ the line law is $\rho=2Pa^{-4}g$, $p=2Pa^{-4}(g-\dot z)/3$. The inequalities give decreasing density, $`0<p<\rho`$ and $`0<dp/d\rho<1`$ for $|q|\le Q$. The distant compensator costs a factor $L^2$ in the derivative check. Taking $L$ arbitrarily large at fixed $P$ and fixed pulse width is unjustified. One controlled family does exist. Keep $Q$ fixed and let $L$ grow with $P=L^3$. Then the largest second log derivative is of order $1/L$, the phase and variation errors below are of order $1/P$, and the leading stationary loss in the retained band is bounded by $(6+o(1))/L$. This pays for increasing reliability with increasing volume and background. The fixed rejection bound for the specified launch remains separate.

## 3. Launch and stationary average

Use the compact carrier $\psi(a)=e^{-2iP\sqrt2 a} h(a-1)\xi$ with $h(x)$ proportional to $\cos^{20}(\pi x)$ on $|x|\le1/2$ and zero elsewhere. Normalize $h$ in squared integral. The launch lies wholly in the free region before the first bump. Through order 20 its derivative norms satisfy $`\|h^{(j)}\|\le(20\pi)^j`$ by the finite Fourier expansion on an interval of length one and the zero boundary derivatives through order 19. After removing the carrier, the free Hamiltonian acts as $-i\sqrt2\partial_a+\partial_a^2/(4P)$. Consequently the spectral theorem and the norm of $H^{10}\psi$ bound the probability outside $|H|\le Q$ by
$$
 b^2=\left[\frac{\sqrt2(20\pi)+(20\pi)^2/(4P)}Q\right]^{20}<10^{-21}.
$$
One can retain the normalized band or count all rejected weight as a failure. Let $P_E$ denote the projector on the complete energy eigenspace. For the normalized band launch $\psi_{\rm b}$ the stationary state is
$$
 \rho_{\rm stat}=\sum_E P_E|\psi_{\rm b}\rangle\langle\psi_{\rm b}|P_E .
$$
This is the infinite-time Cesàro mean since the finite sum of oscillations with nonzero differences averages away. It is also the reduced state after tracing an exact finite clock with one level at $-E$ per distinct occupied energy in the history $\sum_E|-E\rangle P_E\psi_{\rm b}$. There is no conditioning on a particular time. A measurement distinguishing the two sectors within a common energy would give a different state.

## 4. Comparing standing waves without integrating a huge carrier

Fix an occupied $E=-q$. Write $k_\pm=2P\sqrt{2+q/P\pm C[f(a)-f(L-a)]/P}$ and $k_0=2P\sqrt{2+q/P}$. Take $y_\pm''=-k_\pm^2 y_\pm$ with $y_\pm(0)=0$, $y_\pm'(0)=k_0$. They also vanish at $L$. In each scalar channel put
$$
 y=r\sin\theta,\qquad y'/k=r\cos\theta,\qquad r(0)=1,\quad\theta(0)=0 .
$$
The two coordinates never vanish together, so a continuous angle exists. Differentiating gives
$$
 (\log r)'=-\frac{k'}k\cos^2\theta,\qquad
 \theta'=k+\frac{k'}{2k}\sin(2\theta).
$$
Since the two disjoint bumps have total absolute variation $4(35/16)$, each $`\int|k'/k|\le\lambda=2z_*/m`$. Hence $e^{-\lambda}\le r\le e^\lambda$. On $J$ only the first bump has contributed to the phase difference. Rationalizing the two square roots shows that $k_+-k_-$ on this bump is $\pi f$ times the reciprocal of the mean of $\sqrt{1+q/(2P)\pm Cf/(2P)}$. The factor differs from one by at most $(1-m)/m$. The angle remainders in both channels combined contribute at most $\lambda$. Therefore
$$
 |\theta_+-\theta_--\pi|\le\alpha=\pi(1-m)/m+\lambda<1.48\times10^{-9}.
$$
This is a relative sign reversal through the entire middle region.

For any interval of length $d$, put $k_{\min}=2P\sqrt{2m}$ and $\delta=(1+\lambda)/k_{\min}$. Then

```math
 (d-\delta)/2\le \int\sin^2\theta\,da\le(d+\delta)/2 .
```

Indeed $\sin^2\theta-1/2+(\sin(2\theta)/k)'/4$ equals $k'\sin(2\theta)(\cos(2\theta)-1)/(4k^2)$. Integrating costs at most $\lambda/(2k_{\min})$ in the remainder and $1/(2k_{\min})$ at the endpoints. In particular, writing $N_\pm^2=\int_0^L y_\pm^2 da$, the fraction outside $J$ in either normalized mode is bounded by
$$
 O=e^{4\lambda}\frac{6+2\delta}{L-\delta}<0.00006000001 .
$$

## 5. The coherence that makes the memory work

Reflection of $y_+$ has derivative $-y_+'(L)$ at zero. Its magnitude is $k_0 r_+(L)$, so $c=N_+^2/N_-^2=r_+(L)^2$ lies between $e^{-2\lambda}$ and $e^{2\lambda}$. On the launch support $y_+=y_-=\sin(k_0 a)$ exactly. Their inner products with the scalar carrier before normalizing are thus identical. Removing a common scalar, the projection onto this energy is
$$
 Y(a)=y_+(a)\Pi_+\xi+c y_-(a)\Pi_-\xi
     =\tfrac12(y_+-c y_-)W\xi+\tfrac12(y_++c y_-)\xi .
$$
With weights $`p_\pm=\|\Pi_\pm\xi\|^2`$, the total mode mass is $N_+^2(p_++c p_-)\ge e^{-4\lambda}(L-\delta)/2$. The two orthogonal internal sectors give an outside fraction bounded by the same $O$.

Inside $J$, the sine Lipschitz inequality gives
$$
 |y_++c y_-|\le B=e^{3\lambda}\alpha+e^{3\lambda}-e^{-\lambda}.
$$
For the phase term use $c r_-\le e^{3\lambda}$. For the amplitude difference use $c r_- - r_+\le e^{3\lambda}-e^{-\lambda}$ and $r_+ - c r_-\le e^\lambda-e^{-3\lambda}\le e^{3\lambda}-e^{-\lambda}$. The squared component orthogonal to $W\xi$ is $p_+p_-(y_++c y_-)^2\le B^2/4$. Its integrated probability on $J$ after normalization is at most
$$
 D=\frac{e^{4\lambda}L B^2}{2(L-\delta)}<2\times10^{-18}.
$$
All bounds hold in each occupied energy and hence in their stationary mixture. With the input rejection counted, the joint success probability for $J$ and projection onto $W\xi$ is at least $1-O-D-b^2>0.999939999$. If $W\xi$ lies in a designated correct output subspace, reading that subspace alone is at least as successful. The sharper $D$ bounds the joint mass of interior and error, before any conditioning.

## 6. Why an almost perfect device can fail at infinite time

For the block flag example add $\varepsilon W$ to $H$. This leaves the two scalar eigenfunction families unchanged. It moves opposite energies by $\pm\varepsilon$. Avoid the countable set of $\varepsilon$ with $2\varepsilon=F-E$ for any pair of scalar eigenvalues. Arbitrarily small nonzero choices exist. Every surviving eigenspace is then wholly in a single sector. A normalized vector in either sector has equal populations in the ready and written blocks, by the explicit form of $W$. Consequently the full stationary probability of a written flag is **exactly $1/2$**. An additional demand that the system lie inside $J$ can only lower it. This remains true if the band is filtered again using the new energies.

On the same initial state, the two evolutions differ in norm by at most $|\varepsilon T|$ because $W$ commutes with $H$. The short experiment can therefore look arbitrarily similar. Over an averaging interval of duration $T$ even one formerly paired off-diagonal term acquires the factor $e^{-i\varepsilon T}\sin(\varepsilon T)/(\varepsilon T)$. The infinite-time limit and the limit of zero splitting do not commute. This failure concerns perturbations that destroy the pairing. Reflection-preserving modifications need their own phase and variation estimates.

The passive record therefore owes its success to an exact symmetry, the prepared carrier and the long storage interval. The second pulse and the reflecting boundary allow rewriting and erasure on later traversals. A high stationary probability does not establish a permanent memory of the first crossing or a preferred arrow of time.

## 7. Reproduction

Run **python -B check.py** with NumPy and SciPy. The large-carrier bounds use rational arithmetic, $e^x\le1/(1-x)$ for $0\le x<1$ and $e^{-x}\ge1-x$. The second calculation integrates both smooth pulses in five smaller continuum eigenmodes at $P=8,L=64$, matches the end conditions and checks the reflection normalization and plateau integrals. It tests the mechanism without pretending to resolve the $2^{40}$ carrier numerically. The Lean file checks the local polar identities, cancellation, scalar mass and probability inequalities, mixture and splitting algebra. The spectral construction, smooth propagation, band estimate and physical interpretation use the written proof.
