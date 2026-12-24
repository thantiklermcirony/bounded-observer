# The time a short experiment can miss

[R86 overview](../README.md) · [Verification](../Checks.md)

[R85 timing witness](../../R85/Flight/README.md) · [Point contacts](../../R85/Contact/README.md) · [Replay](check.py) · [Output](results.txt)

A single weakly coupled internal mode can change the mean arrival time by a fixed amount while the outgoing quantum state approaches the original one. Waiting longer or making more copies helps with any known mode width. There is no uniform finite sample size for estimating that mean across the allowed contacts. A bounded early-arrival event avoids the difficulty.

## 1 · A hidden mean with exactly the same spin readings

Use $E=k^2$ initially, $k>0$, and the reflection rule $s=(k-i\beta)/(k+i\beta)$. Fix $K>0$. Multiply both original constant Robin reflections, with possibly different coefficients $b\ge0$, by the same factor

$$
B_\gamma(k)=\frac{k^2-K^2-2i\gamma k}{k^2-K^2+2i\gamma k}
=\frac{h-2i\gamma}{h+2i\gamma},\qquad
h=k-K^2/k,\quad\gamma>0.
$$

The relative spin phase is unchanged at every energy. Each modified reflection still has a nonnegative realization with **one extra coupled mode**. Direct multiplication gives

$$
t=K^2+2b\gamma,\quad b_0=bK^2/t,\quad
\beta(E)=b_0+(b+2\gamma-b_0)\frac{E}{E-t}.
$$

The three contact coefficients $t,b_0,b+2\gamma-b_0$ have the required signs. The choice $b=0$ realizes the common factor alone.

**Small change to any fixed wave packet.** For normalized incoming momentum density $p_k$ bounded above by $M$, the squared norm difference between the old and new outgoing packets obeys

$$
d^2=\int_0^\infty p_k(k)|B_\gamma-1|^2dk
\le 4\pi M\gamma.
$$

Indeed $|B_\gamma-1|^2=16\gamma^2/(h^2+4\gamma^2)$ and $dk/dh=(1+h/\sqrt{h^2+4K^2})/2$. The odd part integrates to zero. The constant is sharp in the limit, since $d^2/\gamma\to4\pi p_k(K)$ for bounded densities continuous at $K$. For any fixed integrable density even without a bound, dominated convergence gives $d\to0$.

Every event probability changes by at most $d$. To see this, diagonalize the difference of the two rank-one projectors in their span. Its eigenvalues are $\pm\sqrt{1-|\langle\psi,\phi\rangle|^2}$, with magnitude at most $d$. This includes arbitrary timing windows and coherent joint measurements with a reference system. For $N$ independent packets, overlaps multiply. Thus the event bound is $\sqrt{4\pi\gamma\sum_j M_j}$ even when the detector can jointly inspect all the outputs. For arbitrary fixed normalizable packets use $\sqrt{\sum_j d_j^2}$. An adaptive circuit of a fixed finite number of calls also has a vanishing bound by telescoping the output states, with each input taken from the unmodified run and subsequent unitaries preserving norms. A fixed packet here cannot be narrowed in response to prior knowledge of the unknown $\gamma$.

**Finite extra mean.** Let $\rho(E)$ denote a bounded continuous energy density with compact support in $E>0$, positive at $E_0=K^2$, arising from a continuously differentiable envelope. At a fixed phase origin, the extra mean time in the R85 Fourier convention is

```math
\Delta\bar\tau=\int \rho(E)\,\tau_\gamma(E)dE,\qquad
\tau_\gamma(E)=\frac{4\gamma\, h'(E)}{h(E)^2+4\gamma^2},
\qquad
\Delta\bar\tau\longrightarrow 2\pi\rho(E_0).
```

Here $h'$ differentiates with respect to energy. The substitution $h=2\gamma\tan z$ makes $`\tau_\gamma dE=2\,dz`$ for $`-\pi/2<z<\pi/2`$. This proves the limit and the sharp single-factor upper bound $2\pi\sup\rho$. The same substitution gives

```math
\gamma\int \rho\,\tau_\gamma^2\,dE\longrightarrow
\pi\rho(E_0)h'(E_0)=\pi\rho(E_0)/K .
```

By Parseval the second time moment is the squared norm of the derivative of the outgoing spectral amplitude. The original derivative has fixed finite norm, so its cross term with the new phase derivative disappears after multiplication by $\gamma$. The mean remains bounded. Thus the time variance has the same $1/\gamma$ leading term. For any fixed finite time window the contribution to the first moment inside that window converges to its old value, since it is the expectation of a bounded observable. The extra mean lies outside every fixed window in this limit.

For example, at $K=1$ and density $(8/3)\cos^4(\pi(E-1))$ on $[1/2,3/2]$, the change approaches $16\pi/3$. The [replay](results.txt) evaluates the transformed integrals even for $\gamma=10^{-6}$. An estimator uniformly accurate to less than half the limiting gap with success probability bounded above one half by a fixed margin would distinguish the two outputs by thresholding. Their event bound rules this out for any fixed number of uses. This counterexample concerns **estimating the mean**, not whether all bounded discrimination tasks fail.

## 2 · A bounded observable for the singlet

Collect a single elastic singlet channel with the calibrated phase origin of [R85](../../R85/Flight/README.md). Use Fourier kernel $e^{-iEt}/\sqrt{2\pi}$ with $\hbar=1$, and write $P_{\rm out}(\tau)$ for the probability of arrival up to time $\tau$ in this ideal temporal readout. A nonnegative point contact obeys

$$
P_{\rm out}(\tau)\le P_{\rm in}(\tau)\quad\text{for every }\tau.
$$

Here the input is the constant-phase reference with identical propagation and source phases. This inequality applies to a channel with a bounded analytic continuation to the upper energy half-plane of modulus at most one. The [passive contact proof](../../R85/Rival/README.md) provides this in the upper momentum half-plane. The maps $k=\sqrt{E-E_{\rm th}}$ and $k=\tfrac12\sqrt{E-2m}\sqrt{E+2m}$, using the upper branch with positive roots above threshold, both send the upper energy half-plane there. The latter is the inversion of $E=2m\cosh(u/2)$ and $k=m\sinh(u/2)$.

**Contraction proof.** Extend the input spectrum by zero outside its physical band. Multiplication by the extended reflection is an $L^2$ contraction by Parseval. The time-domain operator maps inputs supported after $\tau$ to outputs supported after $\tau$. At $\tau=0$, test the output from a smooth compactly supported positive-time input against a smooth compactly supported negative-time test. In the energy integral the input transform and the conjugated test transform both extend into the upper half-plane with exponential decay in height and rapid inverse-power bounds by integration by parts. Closing the contour above gives zero. Approximation in $L^2$ and translation give the stated support property. Consequently the output before $\tau$ depends only on the input before $\tau$, so its squared norm is bounded by that of this restricted input. The truncated input used in the proof need not itself be a physical launch.

For a normalized real nonnegative envelope $f(E)$ the reference has $P_{\rm in}(0)=1/2$. For a real differentiable phase $\theta$ in the interior of the band, write $S=e^{i\theta}$. Integration of the Fourier density over the negative time axis gives

```math
P_{\rm out}(0)=\frac12-\frac1{2\pi}\iint f(E)f(F)
\frac{\sin(\theta(E)-\theta(F))}{E-F}\,dE\,dF.
```

For a direct derivation insert $e^{\eta t}$ at $t<0$ and send $\eta\downarrow0$. The real diagonal kernel tends to half the total mass. The remaining real integral has the displayed minus sign. The formulas below have at worst an integrable inverse square-root singularity at threshold. Every strictly decreasing phase spanning less than $\pi$ gives a strictly positive excess over one half for any such nontrivial envelope.

## 3 · Quantitative bare phase and a finite gate

Keep the particular **bare** relativistic matrix of [Nakayashiki and Takeyama, section 2.1](https://arxiv.org/pdf/math-ph/0105040#page=2) with the signs of [R85 Flight](../../R85/Flight/README.md). For $z=u/(2\pi i)$ the singlet amplitude simplifies by gamma recurrence to

$$
S(u)=\frac{\Gamma(3/2+z)\Gamma(1-z)}
{\Gamma(3/2-z)\Gamma(1+z)} .
$$

By the [digamma series](https://dlmf.nist.gov/5.7.E6), with $a=u/(2\pi)$,

```math
-\pi\,\theta'(u)=\sum_{n=1}^\infty [g_a(n)-g_a(n+1/2)],\qquad
g_a(x)=\frac{x}{x^2+a^2}.
```

For $0\le u\le\pi$, $g_a$ is decreasing and convex on $x\ge1$. Every difference decreases with $a^2$, since $x/(x^2+a^2)^2$ decreases with $x$. At $a=0$ the sum is $2-2\log 2$. At $a=1/2$ retain the first four differences and at least $g_{1/2}(5)/2$ for the tail by convexity on each unit interval. The [rational checks](check.py) yield

$$
0.145<-\theta'(u)<0.196,\qquad
\frac{\sin v}{v}>0.936\quad (|v|\le0.196\pi)
$$

with the second expression extended continuously at zero. This pertains to the singlet including its scalar phase. A common multiplier can change the first inequality without changing a single spin exchange probability.

Take $A=2m$, $W=2m(\cosh(\pi/2)-1)$, $x=(E-A)/W$ and $f(E)=\sqrt{8/(3W)}\sin^2(\pi x)$ on $0\le x\le1$, zero elsewhere. The divided difference of $u(E)$ averages $u'(E)=2/\sqrt{E^2-4m^2}$ along the segment joining $E,F$. Under any nonnegative weight symmetric about the band midpoint in both arguments together, the mean location of each interpolated point is that midpoint. Convexity of $u'$ and Jensen's inequality bound the average divided difference below by $u'(A+W/2)$. With $C=\cosh(\pi/2)$,

$$
W u'(A+W/2)=4\sqrt{\frac{C-1}{C+3}}>2.09.
$$

Using the product weight $f(E)f(F)$, of mass $2W/3$, gives

$$
P_{\rm out}(0)-\frac12 >
L\frac23,\qquad L=\frac{0.145\cdot0.936\cdot2.09}{2\pi}.
$$

The bare packet has $W^2\mathbb E[t^2]<15$. Indeed, differentiating $f S$ contributes $4\pi^2/3$ from the envelope, with zero cross term. The phase part is at most $(8/3)(0.196)^2(W/m)\pi^2/2$, since $(dE/du)^2\ge m(E-A)$ and $`\int_0^1\sin^4(\pi x)\,dx/x\le\pi^2/2`$. Thus the single event

$$
-128/W\le t\le0
$$

has probability **above 0.529** for this bare singlet and **at most 0.500** for every stated contact. The finite lower cutoff costs at most $15/128^2$ on the bare side. Cutting the window can only decrease the contact upper bound, so no contact tail estimate is needed.

## 4 · An independent reference packet removes the time origin

Prepare a second, independent packet with the same energy envelope and a constant reflection, matched emission epoch and equal path phase. Denote detection times by $t_S,t_R$. The order event $`t_S<t_R`$ has probability at most one half for every contact by the cumulative inequality at each reference time, followed by averaging. This remains true for a common unknown emission-time shift. For the bare phase, averaging the early integral at the random reference threshold adds the real nonnegative factor

```math
h(d)=\int f(E)f(E+Wd)\,dE,\qquad d=|E-F|/W,
```

the characteristic function of the reference time evaluated at the energy difference. For $0\le d\le1$ direct integration gives

$$
h(d)=\frac23\left[(1-d)(1+\tfrac12\cos(2\pi d))+
\frac{3}{4\pi}\sin(2\pi d)\right].
$$

The new weight still has midpoint symmetry. Its mass is $`2W\int_0^1 h(d)^2\,dd=W(1/3+35/(24\pi^2))>0.48 W`$. Therefore the excess over one half is greater than $0.48 L$ before a finite gate. Independence and zero reference mean give $W^2\mathbb E[(t_R-t_S)^2]<29$. The binary event

```math
0<t_R-t_S\le160/W
```

has probability **above 0.520** for the specified bare singlet and **at most 0.500** for the contacts. The lower bound subtracts $29/160^2$. Uncut probabilities from [numerical integration](results.txt) are about 0.5391 for the one-packet and 0.5281 for the independent-packet experiment.

The second event needs no absolute arrival epoch. Its duration bound is on the gap between detections. It does not bound the wait until the first detection. Count every launched pair, including timeout and loss. Discarding late events from the denominator invalidates the contact ceiling. Known loss of magnitude $\ell$ can reduce the bare probability by up to $\ell$. A shifted reference path or a correlated source may defeat the comparison. This calculation assumes a singlet preparation and a calibrated prompt path, not an automatic construction of those resources. It gives a bounded alternative to the mean under the stated hypotheses. Neither apparatus has been physically tested here.
