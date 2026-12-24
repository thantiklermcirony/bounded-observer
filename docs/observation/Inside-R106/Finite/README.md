[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Finite/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Let the escaping field gravitate too

[R106](../README.md) · [Conditional wave calculation](../Leak/README.md) · [Resource bounds](../../../../papers/observation-2026-12-24/Inside-R106/Finite/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R106/Finite/results.txt)

An external bath on a prescribed trajectory could invalidate an observer calculation simply because it drew more energy than the entire system had. This example puts six pairs into the **same finite reduced constraint** as the geometric variable, scalar trigger, probes and memory. Its error bounds compare the dynamics to the conditional evolution of Leak. We give both the failure of one coupling and a control in which the record survives.

**Scope.** This is a finite-mode extension on the expanding member of a homogeneous model. We retain the spatially integrated energy. We omit the inhomogeneous metric and local constraints of the excited field. A finite mode pair can have inhomogeneous stress. No claim of an exact truncation of all the gravitational field equations is made. The full continuum energy problem is separate.

## 1. Specify every retained energy

Use $x\in[-1,1.25]$, $L=e^x/2$, volume $V=L W$ and conjugate momentum $P_x=-W$. In units where the gravitational coefficient is one, take
$$
W^2=D^2+LW M+(LW)^{2/3} K_{\rm rad}.
$$
This is the positive homogeneous constraint after multiplication by volume. The scalar momentum shifted by the writing gate is $D$, the rest energy is $M$, and $K_{\rm rad}$ is the conformal energy. For commuting variables the positive root is unique since division by $W^2$ makes the right side strictly decreasing from infinity to zero. The quantum ordering below is chosen, not forced.

Set $q=2^{120}$ and $K=2^{64}$. The scalar coordinate $s$ has period $2\pi$. Keep Fourier modes $q+n$, $|n|\le K$, and write $P$ for their diagonal momenta. Each of the two probe qubits starts in the positive $X$ state and its memory bit in computational zero. Use the pulse parameters of [Leak](../Leak/README.md) for the electric response and repeat their definition with exponent 1 in place of $2/3$ for the mass response. Write $b_{a,j}$ for the resulting unit-baseline function in state $j$ of probe $a$. Gains may differ between probes.

Take $M$ diagonal with entries $b_{1,j}$ and let $b$ denote the analogous electric matrix. The copy interaction is $R(s)=f(s-1)\sum_a\pi\Pi_-^{a}\Pi_-^{\mathrm{bit},a}$, $\Pi_-=(I-X)/2$. Each integrated generator flips one target conditional on the probe's negative $X$ state. This is a reversible memory in a chosen basis. It does not reset itself.

For the six travelling pairs in Leak set $\kappa=91\pi/256$. Each pair has a cosine and sine standing oscillator with quadratures $Q_\sigma,p_\sigma$. The energy in units of $q^{1/3}$ is
$$
\mathcal H(b)=\frac{\kappa}2\sum_{\sigma=1,2}
 (b p_\sigma^2+b^{-1}Q_\sigma^2).
$$
The operators on distinct probes and fields commute before compression. Each travelling pair starts in vacuum and remains in the equal-occupation sector $|m,m\rangle$, since cosine and sine are driven identically. Keep $0\le m\le N=4095$ for each pair. Compress the **whole quadratic form** to this sector after forming the quadratures. Use
$$
K_{\rm rad}=q^{1/3}\left(b+\sum_{\rm pairs}\mathcal H(b)\right).
$$
The first term is the stored electric energy. Vacuum energy is included. There is no subtraction. The alternative control replaces only $\mathcal H(b)$ by $\mathcal H(1)$. [Shift](../Shift/README.md) gives a classical material implementation of that choice with homogeneous controls.

Write hats for joint compression including the scalar band. Compute reciprocal material functions before compression. With $D=P+\widehat R$, set
$$
A=L D^{-1/2}\widehat M D^{-1/2},\qquad
B=L^{2/3}D^{-2/3}\widehat K_{\rm rad}D^{-2/3}.
$$
Define $W=D^{1/2}Y D^{1/2}$ and solve
$$
Y=(I+Y^{1/2} A Y^{1/2}+Y^{1/3} B Y^{1/3})^{1/2},\qquad
i\partial_x\psi=W(x)\psi .
$$

## 2. Bound the nonlinear correction in this finite system

Since $1\le b\le 610$ and $\kappa<1.2$, the compressed field energy per pair is bounded by $610\kappa(2N+1)$ by comparison with the unmodified quadratic form. In this interval $L,L^{2/3}<2$. Hence

```math
L\|M\|+ L^{2/3}\|K_{\rm rad}\|/q^{1/3}\le M_*=10^8 .
```

Here and below norms of field operators in such bounds refer to the compressed field factors. The scalar matrices satisfy $p_-I\le D\le p_+ I$ with $p_-=q-K$, $p_+=q+K+200$, since $`\|R\|<200`$. It follows that $`\|A\|+\|B\|\le\rho=(M_*/p_-)(q/p_-)^{1/3}`$.

The fixed point map preserves $I\le Y\le(1+\rho)I$. Powers $X^t$ for $`0<t<1`$ are $t$-Lipschitz on $X\ge I$ by integrating the resolvent representation with kernel $\sin(\pi t) z^{t-1}X(zI+X)^{-1}/\pi$. The difference is bounded by integrating $z/(1+z)^2$ with the scalar weight. Its integral is the scalar derivative at one. Thus the map contracts by at most $\sqrt{1+\rho}\rho/2$. No larger positive solution is possible by the squared equation and the norm bound. Subtract $I+A+B$ from the squared equation. The inner difference costs at most $\sqrt{1+\rho}\rho^2$, giving $`\|Y-I-(A+B)/2\|\le2\rho^2`$.

Put
$$
U=R+\tfrac12 (L M + L^{2/3}q^{-1/3}K_{\rm rad}).
$$
The mass coefficient in the first-order term is exact. The light term is conjugated on both sides by $(q/D)^{1/6}$ which differs from identity by at most $d=z/[6(1-z)^{7/6}]$, $z=(K+200)/q$. Therefore

```math
\|W-(P+\widehat U)\|\le 2p_+\rho^2+ M_*(2+d)d/2.
```

Multiplying this by 2.25 bounds the propagated vector difference by unitarity and integration. This comparison includes noncommuting gates. The momentum scale is chosen for an existence result. It is very far from a claim of practical size.

## 3. Compare to the travelling clock packet

First leave the scalar uncompressed, keeping the field cutoff. Use generator $-i\partial_s+U$. At $x=-1$ the carrier is $e^{iqs}$ times a normalized envelope proportional to $`\cos^4(\pi u/(2b_*))`$ for $`|u|\le b_*=0.006`$, zero elsewhere, where $u=s+1$. Its first two derivative norms after removing the carrier are at most $1100$ and $1100^2$. This follows by the Fourier expansion on its support, with the endpoint derivatives through third order vanishing. The actual finite state is its normalized projection. The offset travels as $u=s-x$. On each characteristic the uncompressed scalar leaves a finite-dimensional equation with generator $U(x,x+u)$. The three pulses end before the copy gate begins and the latter is complete for every supported offset by $x=1.1$.

Uniform bounds on $U,\partial_s U,\partial_s^2 U$ in the field cutoff are $10^8,10^{11},10^{16}$ respectively. For detail, the pulse has peak $4/(3w)$ and derivative factors at most $2\pi/w$ per derivative in the cosine expansion. Including the gain gives $|b'|\le10^5$, $|b''|\le 2\cdot10^7$ and $|(1/b)''|\le 2.1\cdot10^{10}$. Use the same quadratic form comparison as above on each derivative.

Differentiate the vector equation along a characteristic and use the unitary propagator. For $t=2.25$ the first two norms in the translated envelope are bounded by
$$
D_1=1100+t10^{11},\qquad D_2=1100^2+t(2\cdot10^{11}D_1+10^{16}).
$$
By Parseval the norm outside the scalar band is at most $\tau=D_2/(K+1)^2$. The initial normalization and final discarded tail each cost at most $\tau$. Only $U$ couples the two scalar sectors. The accumulated vector error is bounded by $(2+t10^8)\tau$.

## 4. Why six finite pairs suffice

For the linear translation solution before field compression, each arm is a product of independent squeezed pairs at fixed offset. The [interval calculation](../../../../papers/observation-2026-12-24/Inside-R106/Leak/results.txt) bounds the squared Frobenius norm throughout by 132, hence $N(S)\le33$ conservatively at every time for each of the six pairs. Free rotations, including the intervals containing the copy gate, do not change pair occupations. The conditional occupation law is geometric. The norm above cutoff in any one pair is at most
$$
(33/34)^{(N+1)/2}\le e^{-(N+1)/68}.
$$
For the sum over arms the same bound holds before the copy because of orthogonal probe labels and after it because the copy is unitary on the registers and acts when the fields evolve freely. This estimate applies uniformly to the whole packet.

Although the uncompressed energy is unbounded, each term changes $m$ by at most one. In the evolution projected onto the field cutoff only the shell $m=N+1$ in one pair can feed the retained sector. Bounding its coupling by the same quadratic estimate on cutoff $N+1$, the norm error is at most $`(1+2.25\cdot10^8)\sqrt6\,e^{-(N+1)/68}`$, including the discarded tail. This use of the shell avoids a norm bound on the infinite oscillator. The infinite comparison can also be obtained directly from the differentiable squeezed solutions, whose geometric tails put them in the quadratic operators' domains.

Adding all three vector errors gives less than $10^{-6}$, as checked by [rational bounds](../../../../papers/observation-2026-12-24/Inside-R106/Finite/results.txt). Any event probability changes by at most this amount by the pure-state trace distance inequality. The bound holds separately for the interference reading or the path check before the copy. The controls use the same errors or smaller ones. A finite system need not be small. This example uses $16(2K+1)(4096)^6$ dimensions. It has not been simulated as a whole.

## 5. Consequences

* In the branch-dependent kinetic model the electric bit is within $0.001$ of a fair coin. The fixed number rule predicts the computational path with success greater than $0.999$ for an equal prior. The two measurements are different experiments.
* In the control model all six pairs evolve by ordinary rotations. Their vacuum contributes the same common phase to both alternatives at first order. With nominal alignment and ideal calibration the exponential terms cancel on the entire packet. More generally at a fixed offset $u$ the residual phase in units of $\pi$ is bounded by

```math
\frac{e^{0.01+(a+0.01)w+0.006a}2^{-a}}{(e^{ah}+e^{-ah})\cosh(h)^a-2}\,2(\cosh(0.01h)-1)
```

for either exponent $a=1,2/3$. This follows by summing the three translated pulses at each point in their common support. It is below $0.00006$. The chance of any wrong bit is at most $2(0.00006\pi/2)^2+10^{-6}$. In particular the record 00 is restored with probability above 0.99999 on this expanding member.
* The opposing conclusions are for two specified extensions with the same reduced electric energy. Neither establishes that real instruments achieve those bounds. A vacuum phase of the *relative* evolution can rotate the apparent fringe, but a phase adjustment alone cannot overcome the upper bound on visibility.
