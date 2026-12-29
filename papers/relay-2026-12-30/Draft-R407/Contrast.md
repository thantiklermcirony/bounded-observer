# A sharp test of classical memory from qubit contrasts

**Daniel John Murray · Bounded Observer R407 · 30 December 2026 · Research draft for review**

[Full hierarchy](Hierarchy.md) · [Calculation](contrast.py) · [Transcript](contrast.txt)

If a qubit initially carries no preferred direction and the first observed channel gives it one, how well could later observations still read the original input along many different axes? We obtain the exact ceiling on an average of binary readings for a classical explanation. We also construct a single ordered tree of operations attaining that ceiling, even when the first observed channel replaces every input with the same mixed state.

## 1. Observations and statement

Use the classical-memory model of [Beyer et al., equations (1) and (2)](https://arxiv.org/pdf/2611.17268#page=2) with the ordered extension in [Hierarchy](Hierarchy.md). The visible qubit can pass between times. The environment may store the full classical history and condition each operation on it. Each observed channel is the unconditional map from a common preparation to a selected time, measured on a fresh launch. The unknown input and which reading the observer will later choose are unavailable as side information to the simulator.

Write $\sigma_v=v\cdot(X,Y,Z)$ for the Pauli operator along $v$, and $\rho_x=(I+\sigma_x)/2$ for a qubit state with Bloch vector $x$. Take $k=n+1$ observation times $`t_0<t_1<\cdots<t_n`$ after preparation. Thus $t_0$ here is the earliest **observed** snapshot. Let $\mathbf s$ be the Bloch vector of $\mathcal E_{t_0}(I/2)$ and $s=|\mathbf s|$. The subsequent input axes and mean contrast are

```math
 u_j=(\cos(j\pi/n),\sin(j\pi/n),0),\qquad
 W=\frac1{2n}\sum_{j=0}^{n-1}\mathrm{Tr}\big[Z\,\mathcal E_{t_{j+1}}(\sigma_{u_j})\big].
```

Choose $j$ uniformly and a fair sign $b=\pm1$. Prepare $\rho_{b u_j}$, measure $Z$ at $t_{j+1}$ and multiply the outcome by $b$. Its expectation is $W$.

**Theorem.** Put $\theta_j=(j+1/2)\pi/n$ and $d_j=\sin\theta_j$ for $`0\le j<n`$. Every common classical tree satisfies
$$
 \boxed{\ |W|\le h_n(s),\qquad
 h_n(s)=\frac1n\sum_{j=0}^{n-1}\sqrt{1-(1-d_j^2)s^2}\ .\ } \tag{1}
$$
Here $h_n(0)=1$ and $h_n(1)=c_n=1/[n\sin(\pi/(2n))]$ by summing the sines. For example $h_2(s)=\sqrt{1-s^2/2}$ and $h_3(s)=(1+2\sqrt{1-3s^2/4})/3$.

The ceiling is sharp for every $0\le s\le1$. More specifically, the following whole tuple admits a common tree exactly when $|\eta|\le h_n(s)$,
$$
 \mathcal E_{t_0}(\rho_x)=\tfrac12(I+sZ),\qquad
 \mathcal E_{t_{j+1}}(\rho_x)=\tfrac12(I+\eta(u_j\cdot x)Z).
 \tag{2}
$$
For general channels (1) is a necessary test. Two scalars $s,W$ cannot in general decide compatibility of all the other channel entries. The displacement length is the only first-channel datum required for (1).

## 2. The first classical record limits every later contrast

Refine the first operation to individual Kraus operators $K_i$ and retain the label $i$. For each later time, summing all subsequent histories conditional on $i$ gives a completely positive trace-preserving map $\Lambda_{j,i}$, so
$$
 \mathcal E_{t_{j+1}}(\rho)=\sum_i\Lambda_{j,i}(K_i\rho K_i^\dagger).
$$
The same first operators occur for every $j$. Dropping zero operators, write
$$
 K_i^\dagger K_i=p_i(I+r_i\sigma_{v_i}),\qquad
 p_i>0,\quad \sum_i p_i=1,\quad 0\le r_i\le1,\quad |v_i|=1.
$$
The two eigenvalues of $K_iK_i^\dagger$ are $p_i(1\pm r_i)$. Thus $K_iK_i^\dagger/2$ contributes a Bloch vector of length $p_i r_i$ to the first output on $I/2$, and $s\le\sum_i p_i r_i$.

For one branch drop $i$ from the notation. Put

```math
 L_{r,v}=\sqrt{1-r^2}\,I_3+(1-\sqrt{1-r^2})vv^\top.
```

In the eigenbasis of $\sigma_v$, multiplication on both sides by $\sqrt{I+r\sigma_v}$ sends $\sigma_u$ to $r(v\cdot u) I+\sigma_{L_{r,v}u}$. Its eigenvalues have opposite signs or one is zero, since $`\|L_{r,v}u\|^2-r^2(v\cdot u)^2=1-r^2`$ for a unit $u$. Left polar rotations of the Kraus operator preserve the resulting trace norm. Therefore

```math
 \tfrac12\big|\mathrm{Tr}\, Z\Lambda(K\sigma_u K^\dagger)\big|
 \le \tfrac12\|K\sigma_u K^\dagger\|_1
 =p\sqrt{1-r^2+r^2(v\cdot u)^2}. \tag{3}
```

The inequality follows since the adjoint channel sends $Z$ to an operator between $-I$ and $I$. Integrals can replace branch sums for continuous labels by using the trace of the effect measure divided by two as the probability measure.

## 3. Where to point the first measurement

For a fixed $r$ the largest mean of the square roots in (3) occurs at a planar direction. Normalizing the projection of $v$ into the plane can only increase the absolute dot products. Any planar direction improves or ties a zero projection. For azimuth $\alpha$ put
$$
 z_j=1-r^2\sin^2(\alpha-j\pi/n).
$$
For $z\ge0$,

```math
 \sqrt z=\frac1{2\pi}\int_0^\infty t^{-1/2}\log(1+z/t)\,dt .
```

For $z>0$ integrate by parts and substitute $t=z y^2$ in the resulting integral of $2z/(\sqrt t(t+z))$. Both boundary terms vanish. At zero the identity holds directly.

Maximizing the product $\prod_j(t+z_j)$ simultaneously for every $t>0$ therefore maximizes the sum of square roots. For $r>0$ put $a=t+1-r^2/2$, $b=r^2/2$. With $T_n$ the Chebyshev polynomial defined by $T_n(\cos u)=\cos(nu)$,
$$
 \prod_{j=0}^{n-1}(t+z_j)=
 2^{1-n} b^n\left[T_n(a/b)-(-1)^n\cos(2n\alpha)\right]. \tag{4}
$$
Indeed the roots of $T_n(x)-\cos(n\phi)$ are $\cos(\phi+2\pi j/n)$, counting multiplicity by continuity from generic angles. Its leading coefficient is $2^{n-1}$. Take $\phi=2\alpha+\pi$. The case $r=0$ has no angular dependence.

Choose $`\alpha_*=0`$ for odd $n$ and $`\alpha_*=\pi/(2n)`$ for even $n$. This maximizes (4) for every $t$. The absolute cosines $`|\cos(\alpha_*-j\pi/n)|`$ are the list $d_j$ up to permutation. In particular they are all positive. The optimal branch average is $h_n(r)$.

Each term $\sqrt{1-q r^2}$ for $q=1-d_j^2$ is nonincreasing and concave, with second derivative $-q/(1-qr^2)^{3/2}$. Combining (3), the angular maximum and Jensen's inequality gives
$$
 |W|\le\sum_i p_i h_n(r_i)\le h_n\Big(\sum_i p_i r_i\Big)\le h_n(s).
$$

## 4. One classical tree attains the bound

First set $\eta=h_n(s)$. Take the $n$ unit vectors $v_\ell$ at angles $`\alpha_*+\ell\pi/n`$ in the plane, and two signs $\epsilon=\pm1$ per vector. Define positive filters and response directions by

```math
 A_{\ell\epsilon}=\sqrt{\frac{I+\epsilon s\,\sigma_{v_\ell}}{2n}},
 \qquad L_\ell=L_{s,v_\ell},\qquad
 m_{j\ell}=\frac{L_\ell u_j}{\|L_\ell u_j\|}.
```

The filters satisfy $\sum_{\ell,\epsilon}A_{\ell\epsilon}^2=I$. The denominators are positive even at $s=1$ by the optimizing angles above. Choose a qubit unitary $V(q)$ with $V(q)^\dagger Z V(q)=\sigma_q$ for every required unit direction.

For a fixed branch set $V_0=V(\epsilon v_\ell)$ and $V_{j+1}=V(m_{j\ell})$. Include a fair bit $`b\in\{0,1\}`$ in the initial classical label. The first Kraus operator and all ensuing conditional gates are
$$
 K_{\ell\epsilon b}=2^{-1/2}Z^b V_0 A_{\ell\epsilon},
 \qquad G_{i|\ell\epsilon b}=Z^b V_i V_{i-1}^\dagger Z^b
 \quad(1\le i\le n).
$$
The $G$ are unitary. At time $t_i$ the cumulative operator is exactly $2^{-1/2}Z^b V_i A_{\ell\epsilon}$. Summing over $b$ removes the off-diagonal matrix entries at every snapshot. Retaining $b$ permits the conditional evolution to undo the preceding rotation and phase. This is one ordered classical record with $4n$ initial labels.

For an arbitrary unit $q$, the filtered $Z$ reading after $V(q)$ has unnormalized mean

```math
 \mathrm{Tr}(A_{\ell\epsilon}\sigma_q A_{\ell\epsilon}\rho_x)
 =\frac{\epsilon s\,q\cdot v_\ell+(L_\ell q)\cdot x}{2n}.
```

At the earliest time $q=\epsilon v_\ell$ gives total mean $s$, independently of $x$. At the later times $q=m_{j\ell}$ the first terms cancel between the two signs. The mean is $w_j\cdot x$, where

```math
 w_j=\frac1n\sum_\ell\frac{L_\ell^2 u_j}{\|L_\ell u_j\|}.
```

Reflection about $u_j$ permutes the unoriented axes $v_\ell$ because $`2\alpha_*`$ is a multiple of $\pi/n$. Consequently $w_j$ is planar and parallel to $u_j$. Its dot product with $u_j$ is the mean of $`\|L_\ell u_j\|`$, equal to $h_n(s)$ by the same angular list. This verifies every entry of (2).

For smaller or negative $\eta$, include an independent sign of mean $\eta/h_n(s)$ in the first record and multiply all later response directions by that sign. The earliest output stays unchanged. This proves sufficiency on the full interval.

## 5. A linear witness for individual trials

Choose in advance a unit vector $e$ for the first reading and a tangent point $`s_*\in[0,1]`$. Define

```math
 \alpha=-h'_n(s_*)=
 \frac1n\sum_j\frac{s_*(1-d_j^2)}{\sqrt{1-(1-d_j^2)s_*^2}} .
```

This remains finite at $`s_*=1`$. Since $e\cdot\mathbf s\le s$ and $h_n$ is concave,

```math
 W+\alpha\,e\cdot\mathbf s\ \le\ h_n(s_*)+\alpha s_* . \tag{5}
```

With probability $\alpha/(1+\alpha)$ prepare $I/2$ and measure $\sigma_e$ at $t_0$. Otherwise use the signed later test of section 1. The combined outcome is always $\pm1$ with classical mean at most $`\tau=(h_n(s_*)+\alpha s_*)/(1+\alpha)`$. This avoids reconstructing the full displacement. The sign convention, times, tangent and axes should be fixed before testing or chosen on separate training data.

For $M$ independent trials the probability of exceeding $\tau+\delta$ is at most $\exp(-M\delta^2/2)$ for $\delta>0$. Indeed the second derivative of the log moment generating function is the variance under exponential reweighting, at most one. Integration gives the centered log bound $\lambda^2/2$ and exponential Markov at $\lambda=\delta$ gives the stated tail. Calibration errors in the mean must be allowed for before choosing the excess $\delta$.

### Consequence for the hierarchy clock

In the tuple of [Hierarchy, section 5](Hierarchy.md), write $a_0$ for the identity fraction at the first observation and take $e$ along $Z$. Here $e\cdot\mathbf s=1-a_0$ and $W\ge\eta(1-a_0)$. At the endpoint $`s_*=1`$ put $\alpha_n=n^{-1}\sum_j(1/d_j-d_j)$. A sufficient condition for a violation is
$$
 a_0<\frac{\eta-c_n}{\eta+\alpha_n}. \tag{6}
$$
For the midpoint visibility $\eta=(c_n+d_n)/2$ of that construction, where $d_n$ there denotes the threshold after deleting one axis, (6) permits $a_0$ up to approximately $0.09384$ at $n=2$ and $0.01924$ at $n=3$. The threshold scales as $\pi^2/(8n^3\log n)$ for large $n$. Indeed $\csc x-1/x-1/(\pi-x)$ stays bounded on $(0,\pi)$, so $\alpha_n=(2/\pi)\log n+O(1)$ by the harmonic sum. The planar threshold difference is asymptotic to $\pi/(2n^3)$ as computed in Hierarchy. These are sufficient timing conditions within that family.

### A three-snapshot comparison

For (2) with $n=2$, the two input axes are perpendicular. The three-time fidelity expression in [Beyer et al., equations (5)–(7)](https://arxiv.org/pdf/2611.17268#page=2) has minimum $2\sqrt{1-\eta^2}-s$ here. Each binary output comparison on opposite unit inputs $\pm x$ has root fidelity $\sqrt{1-\eta^2(u_j\cdot x)^2}$. Taking the two axes themselves minimizes both terms and maximizes the cross product in that expression. At $s=0.8,\eta=0.85$ the expression is positive, about $0.254$. Equation (1) excludes a common tree since $h_2(0.8)\simeq0.82462$. Equation (5) at $`s_*=0.8`$ gives a single-trial classical ceiling near $0.81658$ and model mean near $0.83367$.

Both reset-plus-one-axis pairs admit the construction above for $n=1$. The two later channels alone admit a classical tree by recording a random-unitary realization of the first, undoing its sampled unitary and applying the second. Thus this is a three-snapshot incompatibility hidden from the individual pairs. This comparison concerns one specified family. The [numerical checks](contrast.py) use synthetic qubit models and ideal probabilities. No physical data or general optimality of one test over other tests is inferred.
