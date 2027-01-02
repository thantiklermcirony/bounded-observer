# Which observers can send a bit at the edge of a wave?

**Bounded Observer R587 · A one-excitation result for a chain of paired switches**  
[Calculation](cone.py) · [Synthetic results](cone.txt)

Every link can retain its measured strength while **the speed ranges continuously from zero to twice the hopping scale**. The missing datum is interference between consecutive links. In the model below two short-time occupation coefficients recover the speed, and a third tests the rank assumption used in the inverse.

Even agreement about the speed has two meanings. Between the two limiting cases, any two nonzero polarizations see the same outer edge in the distribution of a point launch. To send a bit to a narrow receiver placed at that edge, it matters which polarizations the sender and receiver can use. We compute the optimal one-shot contrast, including pairs for which it vanishes.

## 1. What the graph supplies

Consider qubits with number-preserving exchange. In the vacuum and one-excitation experiment the vacuum is stationary, and a particle can move between two switches with amplitude per unit time $z$. The Hamiltonian term is $`z\,|10\rangle\langle01|+\bar z\,|01\rangle\langle10|`$ on the pair. Its sum of squared Pauli coefficients is $|z|^2/2$, by taking the normalized trace of its square.

Suppose the recovered interaction graph is a chain of pairs. Each member has links to both members of each neighbouring pair and to no other switch. On the infinite graph, switches with identical neighbour lists are precisely the pairs. Collapsing each pair to a cell gives a line, hence integer labels up to shift and reversal. Between different cells the graph distance is the absolute label difference. This also works on long finite open chains. Use the infinite line to define speeds, or grow the samples faster than the experiment. A single fixed register cannot supply an infinite-time speed.

Assume homogeneous dynamics in calibrated rail bases, just the exchange terms above, and no other on-site generator except a common scalar on the one-particle space. Removing that scalar, write

```math
 (H\psi)_n=T\psi_{n-1}+T^\dagger\psi_{n+1},\qquad T\in\mathbb C^{2\times2}.
```

Here $\hbar=1$ and time uses one calibrated clock. The **rank-one case** is $T=Jab^\dagger$, with $J>0$, unit vectors $a,b$ and $r=|a^\dagger b|$. A cell-dependent scalar phase can make the overlap real and nonnegative without changing occupation counts or polarization projectors. In a common internal basis take $a=(1,0)^T$, $b=(r,\sqrt{1-r^2})^T$. This basis is for calculation. The physical switches can instead be

```math
 a=(1,1)^T/\sqrt2,\qquad
 b=r a+\sqrt{1-r^2}\,(-i,i)^T/\sqrt2 .
```

In this realization **every edge has weight $J^2/8$ for every $r$**. The graph and all squared strengths by support in R586, *Distance*, agree exactly. Interventions that measure axes or phases can still distinguish the laws. The chain, its repeated generator and access to the one-particle preparation are additional conditions.

At $r=0$ one has $T^2=0$ and $H^2=J^2I$ on the line. A single excitation never gets more than one cell from its starting support. At $r>0$ a point launch with $b^\dagger g\ne0$ sends amplitude to cell $n>0$ beginning with $(-it)^nT^ng/n!$, nonzero since $T^n=J^{n-1}r^{n-1}T$ in the chosen phase. Thus there is generally no strict finite-speed cutoff. The speed derived below separates appreciable transport from exponentially small tails.

## 2. Three short-time coefficients and a rank test

Launch at cell zero with the rail chosen uniformly at random. Read whether the excitation occupies cell $j$ at time $t$, ignoring the rail. In terms of the Frobenius norm,

```math
 p_j(t)=\tfrac12\|(e^{-itH})_{j0}\|_F^2,\qquad
 p_1=\tfrac S2 t^2+O(t^4),\quad p_2=B t^4+O(t^6),\quad
 p_0=1-S t^2+C t^4+O(t^6).
```

For any $T$ one has

```math
 S=\|T\|_F^2,\qquad 8B=\|T^2\|_F^2,\qquad
 \boxed{S^2+10B-3C=2|\det T|^2.}
```

Indeed the first possible rightward paths give $S,B$. Paths to a given cell all have the same parity. With $D=T^\dagger T+TT^\dagger$, the return blocks at powers two and four are $D$ and $D^2+T^2(T^\dagger)^2+(T^\dagger)^2T^2$. Squaring the return amplitude gives $`C=\mathrm{tr}(D^2)/6+\|T^2\|_F^2/12`$. Expand $`\mathrm{tr}(D^2)=2\,\mathrm{tr}((T^\dagger T)^2)+2\|T^2\|_F^2`$ and use the two-dimensional trace identity $\mathrm{tr}((T^\dagger T)^2)=S^2-2|\det T|^2$. Only cells through distance two enter these coefficients.

For $S>0$, zero defect is equivalent to rank one. Then

$$
 J=\sqrt S,\qquad r=\sqrt{8B}/S.
$$

The two-step count measures the overlap of the internal state arriving at a cell with the one that can leave it in the same direction. A control with $`T=\tfrac12\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)`$ has the same link weights as the $J=1$ example and would suggest $r=1/\sqrt2$. Its defect is $1/2$. Its two energies are $\pm\sqrt2\cos k$, giving speed $\sqrt2$ where the rank-one inference would give $0.89071$.

**Finite uncertainties.** Conditional on rank one and $J\le J_{\max}$, the leading amplitudes for $d=1,2$ satisfy

```math
 \left|\sqrt{p_d(t)}-\frac{(Jt)^d r^{d-1}}{\sqrt2\,d!}\right|
 \le R_d=\frac{(J_{\max}t)^d}{d!}
 \left(e^{(J_{\max}t)^2/(d+1)}-1\right).
```

For $d=1$ the factor $r^0$ means one. At order $d+2m$ there are at most $\binom{d+2m}{m}$ paths, each with operator norm at most $J^{d+2m}$. Sum $m\ge1$ using $(d+m)!\ge d!(d+1)^m$. The reverse triangle inequality and $`\|M\|_F/\sqrt2\le\|M\|_{\rm op}`$ finish the bound, also on an open chain with the rightward sites present.

Take square roots of simultaneous probability intervals, enlarge by $R_d$ on both sides and intersect with nonnegative values. The first interval bounds $J$, the second $J^2r$. Use interval division and $0\le r\le1$ with the monotone formula below. For the synthetic $J=1$, $r=\sqrt{5/8}$, $t=0.2$, $J_{\max}=1.05$ and absolute error $10^{-6}$ on each mean, this encloses the speed in $[0.8875,1.3505]$ after outward rounding. The error is an assumed budget. With independent Bernoulli trials per setting a conservative sufficient count per setting is $\lceil\log(4/\delta)/(2\epsilon^2)\rceil$ for joint failure at most $\delta$ at radius $\epsilon$, by [Hoeffding’s inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound. Precise short-time measurements can be expensive. A finite interval containing zero for the defect cannot establish exact rank one.

## 3. Which speed the coefficients recover

For $`0<r<1`$ put $q=\sqrt{1-r^2}$ and $D_k=\sqrt{1-r^2\sin^2 k}$. Fourier transformation using $e^{-ikn}$ gives

```math
 H(k)=J\begin{pmatrix}2r\cos k&q e^{-ik}\\q e^{ik}&0\end{pmatrix},
 \qquad E_\pm(k)=J(r\cos k\pm D_k).
```

These periodic, dispersive bands have group velocities $E_\pm'=-Jr\sin k(1\pm r\cos k/D_k)$. The maximum positive velocity is

$$
 \boxed{c=J\sqrt{x}(1+x),\qquad x+x^2-x^3=r^2,\quad 0\le x\le1.}
$$

To maximize, set $y=r|\cos k|/D_k$ and choose the faster sign and $\sin k<0$. The squared velocity in units of $J^2$ is $(r^2-y^2)(1+y)/(1-y)$ on $[0,r]$. Its derivative has the sign of $r^2-y-y^2+y^3$. Since $1+2y-3y^2>0$ for $0\le y<1$, the unique maximum is at $x$ and is nondegenerate. Substitution gives the formula, strictly increasing in $r$. The left speed is the same. The endpoints follow directly. At $r=0$ motion is confined, while $r=1$ gives the bright energy $2J\cos k$ and a stationary orthogonal rail. The results about all polarizations below require the open interval.

**Point source, broad detector.** Let $g,d$ be arbitrary unit launch and detection spinors and $P_s(k)$ the two band projectors. At each cell $n$ measure the probability $`|d^\dagger(e^{-itH})_{n0}g|^2`$. As a measure of $n/t$ these counts converge weakly to

```math
 \sum_{s=\pm}\int_{-\pi}^{\pi}
 |d^\dagger P_s(k)g|^2\,\delta_{E_s'(k)}\,\frac{dk}{2\pi}.
```

This is a subprobability measure because the detector selects one polarization. In its characteristic function, Parseval pairs Fourier amplitudes at $k$ and $k-h/t$. The diagonal terms give $e^{ih E_s'(k)}$ and the weights above. Cross terms oscillate with phase $\pm2JtD_k$ times a smooth factor converging uniformly after the $h/t$ correction. Exclude small intervals about the finitely many critical points of $D_k$ and integrate by parts elsewhere. Then shrink the excluded intervals. This proves the limit.

Each weight is positive except at isolated momenta. A rank-one projector gives a product of overlaps. If either vanished identically, the eigenline would be constant in two dimensions, impossible since the matrices at $0,\pi/2$ do not commute. Real analyticity excludes an interval of zeros. Consequently **every fixed pair sees positive limiting mass in every interval strictly inside $(-c,c)$**. A detector summing distant cells sees a common front.

For any $v>c$ there is exponential suppression beyond $vt$. The gap permits analytic continuation of the energies and projectors to a thin strip with bounded projectors. Shift the inverse Fourier integral up by $i\eta$ for $n>0$. For small $\eta>0$, $`\max_{k,s}\mathrm{Im}\,E_s(k+i\eta)\le\eta(c+O(\eta))`$. Thus the matrix kernel is bounded by a constant times $\exp[-\eta(n-t(c+O(\eta)))]$. Sum its squared bound and use the opposite shift on the left. This argument also excludes transport faster than $c$ between windows of sublinear width.

## 4. One message, two finite windows

Now send zero by leaving the vacuum alone, or one by preparing a single normalized excitation in a window of $W$ consecutive cells. Read a second window of the same width, translated by $N=\mathrm{round}(ct)$. Evolve freely in between. A fixed launch polarization $g$ permits any coherent scalar envelope on the first window. A detector of polarization $d$ checks whether the particle is present in that polarization anywhere in the second window. Vacuum gives zero hits. The maximum hit probability $F_t(g,d)$ is the squared operator norm of the $W\times W$ transfer matrix with entries

```math
 d^\dagger(e^{-itH})_{N+i,j}g,\qquad 0\le i,j<W.
```

This is also the best contrast for distinguishing the two preparations on those collected modes. The reduced one-particle state there is a mixture of vacuum and a one-particle component with weight equal to the hit probability. With equal priors the success probability is $(1+F_t)/2$. Full two-rail access allows both polarizations at each end.

**Window theorem.** Fix $`0<r<1`$. For $W=o(t^{1/3})$ the optimum tends to zero even with full access. For $W/t^{1/3}\to\infty$ and $W/t\to0$,

$$
 \boxed{\lim F_t(g,d)=\max_{i=1,2}|d^\dagger P_i g|^2,}
$$

where $P_1=P_+(k_{\star})$, $P_2=P_-(-\pi-k_{\star})$ and $k_{\star}\in(-\pi/2,0)$ satisfies $r\cos k_{\star}/D_{k_{\star}}=x$. Full access gives limit one. No limit at a fixed multiple of $t^{1/3}$ is asserted.

**Small windows.** The two indicated momenta are the only maximizers of rightward velocity. Both maxima are quadratic because the maximum in $y$ is nondegenerate and $dy/dk\ne0$ there. A kernel entry at $n=N+i-j$ has phase $t(kn/t-E_s(k))$. Near each maximum remove an interval of radius $A t^{-1/3}$ for a sufficiently large constant $A$. Its integral is $O(t^{-1/3})$. Outside that interval the phase derivative divided by $t$ has magnitude at least a constant times $t^{-2/3}$ since $n/t-c=o(t^{-2/3})$. Split into finitely many monotonicity intervals of $E_s'$. Integration by parts on each gives $O(t^{-1/3})$ using bounded variation of the smooth amplitude and monotonicity of the reciprocal derivative. The full matrix has norm $O(Wt^{-1/3})$ by its Frobenius bound.

**Upper bound for all sublinear windows.** Retain disjoint small momentum neighbourhoods of the two maxima with smooth cutoffs in $[0,1]$ equal to one near their centres, one for each active band. The remainder has phase derivative uniformly separated from zero after dividing by $t$ for every window entry, so its kernel is $O(1/t)$ and its window norm $O(W/t)$. On the retained patches the norm of the unrestricted scalar Fourier multiplier is at most the largest $|d^\dagger P_s(k)g|$ there, since the patches are disjoint. Window projection cannot increase it. Shrink the patches after taking the upper limit.

**Attainment.** Modulate the flat, normalized $W$-cell envelope by the selected maximizing momentum $k_i$. Its Fourier mass outside $|k-k_i|\le L/W$ is $O(1/L)$ for fixed large $L$, from the geometric sum and the sine bound. On this central interval the retained projector tends uniformly to $P_i$. Since $E_s'(k_i)=c$ and $E_s''(k_i)=0$, the phase after removal of a constant and translation by $N$ has error $O(L/W+tL^3/W^3)$. This tends to zero. The other retained patch has vanishing input mass and the remainder already has vanishing window norm. Let $L$ grow after the time limit. The selected output approaches the translated envelope times $d^\dagger P_i g$ up to a phase. Choosing both spinors on its eigenline gives the full-access result.

## 5. A common speed and its failure

In the internal basis of section 1 the two extremal projectors have unit Bloch vectors

$$
 (q\cos k_{\star},\ \pm q\sin k_{\star},\ r\cos k_{\star})/D_{k_{\star}}.
$$

Their eigenvectors have overlap magnitude $\rho=\sqrt{\mathrm{tr}(P_1P_2)}=x/r<1$. The smaller eigenvalue of $P_1+P_2$ is $1-\rho$. Hence

```math
 \min_{\|g\|=1}\lim F_t(g,g)=\left(\frac{1-\rho}{2}\right)^2>0.
```

Indeed the larger expectation of $P_1,P_2$ is at least half the expectation of their sum. The lower eigenvector of the sum equalizes the two expectations by the displayed symmetry and attains equality. Thus a fixed matched polarization guarantees some one-shot advantage, possibly small. Choose instead $g\in\ker P_1$ and $d\in\ker P_2$. Both terms in the maximum vanish, one at each momentum. **These crossed observers see the same broad front but cannot transmit with any fixed positive contrast at its edge.** The upper bound works also for centres with $N/t\to c$, so shifting the target by any sublinear distance does not repair the loss.

For $J=1$ and $r=\sqrt{5/8}$, $x=1/2$ and $c=3/(2\sqrt2)$. The worst matched limit is about $0.03377$. The [finite-ring calculation](cone.txt) at $t=16{,}384$ with $194$ cells per window gives hit probabilities $0.99972$ with both rails, $0.04118$ for that matched pair and $0.00070$ for the crossed pair. The last column instead counts the crossed point-launch probability beyond $0.9ct$. The ring has $16t$ cells in these runs. For the window-to-window transfer entries, paths differing from the infinite-line displacement by a nonzero multiple of the circumference take at least $14t$ hops. Their total block norm is bounded by $\sum_{m\ge14t}(2t)^m/m!$ from the two choices per hop, before roundoff. The broad tail, counted only to the half-ring, can use the same sum starting at $8t$ to bound the omitted amplitude norm and separately the wrapped amplitude norm. These finite numbers illustrate the experiments. They do not establish the limits.

Even full access within each carrier species need not give a common speed. Place two copies with different $r$ on the same cell labels and add nonzero couplings $\lambda n_{A,j}n_{B,j}$ between corresponding switches, where $n$ is occupation. The interaction graph is connected. These couplings vanish on the one-excitation sector, leaving both distinct speeds intact. Equal squared link strengths and graph connectivity alone cannot force a universal cone.

## Scope and comparisons

The calculation uses coherent preparation across a growing window, a timed read, and collection of the window records. It charges propagation time alone. It does not construct those controls, synchronize clocks, guarantee a point-to-point bit with fixed local apparatus, or bound signals in higher particle sectors. Distances are still interaction counts. The result gives neither a Lorentz transformation law nor a conversion to metres.

R578, *Front*, used a scalar recurrence for discrete unitary walks. R579, *Edges*, considered continuum affine generators and singular arrivals. Here the data are continuous-time **lattice occupation counts**, with a separate optimal finite-window decision. For related work see [Bermudez, Schaetz and Porras on interference in a ladder](https://arxiv.org/pdf/1104.4734#page=3), [Cedzich, Joye, Werner and Werner on velocity limits and exponential tails](https://arxiv.org/abs/2408.02108) and [Osborne and Linden on cube-root packet widths in spin communication](https://arxiv.org/pdf/quant-ph/0312141#page=6). No priority claim is made. These are written arguments and synthetic numerical checks.

