# What is the least chance of missing a flip at the first reading?

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Written proof for review**

[Record](Main.md) · [Readers](readers.txt) · [Lifetime](Window.md)

A detector can miss a flip that happened very recently. It can also miss two flips close together, even if both happened long ago. These two possibilities determine the leading error at a specified first reading. All higher event counts together can be made smaller in order. We obtain the leading constant when both the spectral width and the number of pointer levels are limited.

## 1 · Experiment and result

Fix a first inspection at time $`0<T\le1`$. Fresh $Z$ flips occur at Poisson rate $\lambda>0$, unchanged by the detector. The port starts plus. Its sign alternates at each flip, which leaves the pointer unchanged. Between flips the sign sectors are invariant and the pointer evolves by the time-independent Hamiltonian $C_+$ or $C_-$ of the current sector. Set $\hbar=1$.

The pointer starts in a unit vector $u$ which is an eigenvector of $C_+$. In both sign sectors the blank effect gives probability one on $u$. Thus the record starts blank, remains blank without any event, and cannot report a jump by just reading the port sign. No measurements occur before $T$. Write

```math
 J=\Pr\{\text{at least one event by }T\text{ and blank at }T\}.
```

This is an unconditional probability. For failure conditional on at least one event divide by $1-e^{-\lambda T}$.

Allow at most $m$ pointer levels in the minus sector and spectral width at most $B$ there. In a tagged implementation one can count the invariant pointer space containing the ready state. Extra registers, controls, a gap to the plus ground state and unused dimensions of a physical realization are separate resources. Let $`J_*(B,m)`$ be the infimum of $J$ in this model. Define
$$
 c_{\lambda,T}=\lambda e^{-\lambda T}(1+\lambda T).
$$

For all $h>0$ we have

```math
 \boxed{J_*(B,m)\ge
 c_{\lambda,T}\max\left\{
 \frac{T}{2m},\
 \frac{\pi}{B+2h}\left(1-\frac{4}{\pi Th}\right)_+^2
 \right\}.}
```

Here $z_+=\max(z,0)$. Even if only the full laboratory dimension $d$ is known, the first term gives $J\ge c_{\lambda,T}T/(2d)$ since $m$ can be bounded by $d$.

As both $B$ and $m$ grow without bound, with no restriction on their ratio,

```math
 \boxed{J_*(B,m)=
 (1+o(1))\,c_{\lambda,T}\max\left\{\frac{\pi}{B},\frac{T}{2m}\right\}.}
```

The leading cost applies to a detector tailored to the specified first reading. The finite lower bound also applies to missing any one of several required readings starting at $T$, if the first blank counts as a failure. The attaining family below can revive beyond $T$. The [record argument](Main.md) addresses persistence.

## 2 · The first two event counts

Write $f(s)=\langle u|e^{-is C_-}|u\rangle$. Any blank effect $0\le F\le I$ satisfying $\langle u|F|u\rangle=1$ dominates $|u\rangle\langle u|$. Hence the probability of blank is at least the squared ready amplitude. Equality is possible by reading the ready line in either sector.

For exactly one event the time $s$ spent in the minus sector runs from zero to $T$ with unconditional density $\lambda e^{-\lambda T}$. For exactly two events $s$ is the gap between them. Integrating the first event over $[0,T-s]$ gives unconditional density $\lambda^2 e^{-\lambda T}(T-s)$. The final plus evolution preserves the modulus of the ready amplitude because $u$ is an eigenvector. Thus
$$
 J\ge\lambda e^{-\lambda T}\int_0^T [1+\lambda(T-s)]|f(s)|^2 ds
 \ \ge\ c_{\lambda,T}\int_0^T(1-s/T)|f(s)|^2 ds. \tag{1}
$$
The first integral with its prefactor counts both event classes exactly when the blank effect projects onto the ready line. The second inequality drops a nonnegative contribution since $1+\lambda(T-s)-(1+\lambda T)(1-s/T)=s/T$.

## 3 · A positive kernel gives two obstructions

Shift the minus energies into $[0,B]$ by a common scalar, which preserves $|f|$. Their probability distribution in $u$ is $\mu$ with at most $m$ atoms, and $f$ is its Fourier transform up to a phase. Use the triangular time weight with Fourier transform
$$
 K(x)=\int_{-T}^T (1-|s|/T)e^{isx}ds
     =T\left(\frac{\sin(Tx/2)}{Tx/2}\right)^2.
$$
The value at zero is $T$. For distributions $\mu,\nu$ on energies let

```math
 E(\mu,\nu)=\iint K(x-y)\,d\mu(x)d\nu(y).
```

This is the weighted inner product of their Fourier transforms, so it satisfies Cauchy–Schwarz. In particular $E(\mu,\mu)$ equals twice the last integral in (1). Since $K$ is pointwise nonnegative, keeping only the diagonal terms gives
$$
 E(\mu,\mu)\ge T\sum_j p_j^2\ge T/m
$$
for atomic probabilities $p_j$.

To get a dimension-independent bound, use $\int_{\mathbb R}K(x)dx=2\pi$ by Fourier inversion at zero of the triangular weight. Its transform is integrable since $K(x)\le4/(Tx^2)$ for $x\ne0$. The integral over $|x|>h$ is at most $8/(Th)$. Let $\nu$ be uniform on $[-h,B+h]$. For each $x\in[0,B]$ the translated integration interval for $K(x-y)$ contains $[-h,h]$, so

```math
 E(\mu,\nu)\ge\frac{(2\pi-8/(Th))_+}{B+2h},
 \qquad E(\nu,\nu)\le\frac{2\pi}{B+2h}.
```

Apply $E(\mu,\mu)\ge E(\mu,\nu)^2/E(\nu,\nu)$ and then (1). This proves both finite inequalities. Taking $h=\sqrt{B/T}$ as $B$ grows gives the stated leading lower bound.

## 4 · Placing the first recurrence beyond the reading

For sufficiently large budgets set

```math
 r=\min\{m,\lfloor BT/\pi\rfloor+1\},\qquad
 b=\min\left\{\frac{B}{r-1},\frac{2\pi}{T(1+r^{-1/3})}\right\},\qquad
 P=2\pi/b.
```

Use $r$ equally weighted levels $a+kb$ for $`0\le k<r`$, with any fixed $a>0$. Their width is at most $B$. Set $C_+=a(I-|u\rangle\langle u|)$, and read the ready line in both sectors. The period of the squared return satisfies
$$
 T(1+r^{-1/3})\le P\le 2T,\qquad
 |f(s)|=\left|\frac{\sin(\pi r s/P)}{r\sin(\pi s/P)}\right|.
$$
The value at zero is one. Orthogonality over a period and symmetry give $\int_0^{P/2}|f(s)|^2ds=P/(2r)$. On $[P/2,T]$ the bound $|f(s)|\le P/[2r(P-s)]$ gives
$$
 \int_0^T |f(s)|^2ds\le\frac{P}{2r}+
 \frac{P^2}{4r^2(P-T)}
 =\frac{P}{2r}+O_T(r^{-5/3}).
$$
The exact contribution of one and two events is at most $c_{\lambda,T}$ times this integral. From the definition of $b$,

```math
 \frac{P}{2r}=\max\left\{\frac{\pi(r-1)}{Br},
                        \frac{T(1+r^{-1/3})}{2r}\right\}
 \sim\max\left\{\frac{\pi}{B},\frac{T}{2m}\right\}.
```

Indeed if $r=m$ the relation is immediate. If $`r<m`$ then $r\sim BT/\pi$ and the first term dominates. In both cases $P/(2r)$ is of order $1/r$.

## 5 · Why the remaining events do not change the constant

Fix $n\ge3$ events, hence $j=\lceil n/2\rceil\ge2$ minus intervals with lengths $y_1,\ldots,y_j$ summing to $S$. The initial and final plus intervals, when present, contribute only a phase to the ready amplitude. Each intervening plus evolution, after removing its scalar phase, is $I+\alpha |u\rangle\langle u|$ with $|\alpha|\le2$. Expand the $j-1$ such factors.

A term with a ready projector splits the neighboring minus evolutions into separate groups. Adjacent minus periods without this projector combine by adding their durations. Every term therefore contains a product of $f$ evaluated at consecutive group durations totaling $S$. The sum of the absolute coefficient bounds is $3^{j-1}$. At least one group has duration $s\ge S/j$, and all other return factors have modulus at most one.

For $s\le P/2$ the long group gives $`|f(s)|\le\min\{1,Pj/(2rS)\}`$. For $P/2\le s\le T$ it gives $|f(s)|\le P/[2r(P-T)]\le r^{-2/3}$. Thus the squared ready amplitude is at most

```math
 9^{j-1}\left[
 \min\left\{1,\frac{T^2 j^2}{r^2(y_1+y_2)^2}\right\}
 +r^{-4/3}\right].
```

Interpret the minimum as one at zero. The ordered jump times have unconditional density $e^{-\lambda T}\lambda^n$ on their simplex. Use the interval lengths as coordinates, eliminating the initial plus length. The Jacobian has absolute value one. At fixed $y_1,y_2$ the remaining volume is at most $T^{n-2}/(n-2)!$. The first term inside the brackets integrates over $y_1+y_2\le T$ to at most

```math
 j^2\int_0^T z\min\{1,T^2/(r^2z^2)\}\,dz
 =\frac{j^2 T^2}{r^2}\left(\tfrac12+\log r\right).
```

The other term integrates to $T^2r^{-4/3}/2$. The series in $n$ converges after multiplication by the density, the remaining volume bound and $9^{j-1}$, even with the factor $j^2$. The entire contribution of $n\ge3$ is consequently
$$
 O_{\lambda,T}\left(\frac{1+\log r}{r^2}+r^{-4/3}\right)=o(1/r).
$$
Together with Sections 3 and 4 this proves the joint leading constant.

## 6 · The cost of the triangular spectrum used for persistent records

For the triangular spectrum in [Readers](readers.py), $m=2M-1$, $B=2\pi(M-1)$ and the weights are the convolution of two length-$`M`$ uniform distributions. The squared return has exact integral
$$
 \int_0^1|f(s)|^2ds=\sum_j p_j^2
 =\frac{2M^2+1}{3M^3}.
$$
This follows by integrating the cosine terms at nonzero integer multiples of $\pi$. The return modulus obeys $`|f(s)|\le\min\{1,(Ms)^{-2}\}`$ on $`0<s\le1`$. For fixed $T$ the omitted integral from $T$ to 1 is at most $1/(3M^4 T^3)$, and $\int_0^T s |f(s)|^2ds=O(M^{-2})$. In Section 5 the longest group now bounds the squared ready amplitude by

```math
 9^{j-1}j^4\min\{1,[M(y_1+y_2)]^{-4}\}.
```

The integral of $`z\min\{1,(Mz)^{-4}\}`$ over the positive half-line is $M^{-2}$. Hence the higher counts contribute $O_{\lambda,T}(M^{-2})$. The first integral of (1) for the line readout yields
$$
 J_{\rm triangular}=\frac{2c_{\lambda,T}}{3M}+O_{\lambda,T}(M^{-2}).
$$
This is a factor $4/3$ above the leading optimum at its width and level count for this one reading. The triangular spectrum also addresses the different task of preserving the message across later readings.

At $\lambda=1$, $T=0.7$ the limiting $M J_{\rm triangular}$ is approximately $0.562797$. The [saved calculation](readers.txt) gives $48\times0.01176598\approx0.56477$ at $M=48$ for the first reading. Its column headed “one-jump floor” includes only the first event count. The additional contribution of two events is required for the leading constant. The later readings in that calculation are a separate intervention.

These results assume the same external jump statistics for every detector and a specified first inspection time. They are written proofs under those conditions, with no claim of physical validation or formal verification of the full optimization.
