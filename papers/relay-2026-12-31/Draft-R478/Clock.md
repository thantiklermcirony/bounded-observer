# Which relations between clocks carry a record?

**R478 · [Guide](README.md) · [Device](../Draft-R477/Main.md) · [Ten angles](../Draft-R477/Angles.md) · [One hidden tick](../Draft-R477/Time.md) · [Check](clock.py) · [Transcript](clock.txt)**

Use three copies of the R477 apparatus with elapsed ticks $T,U,T+U$. The hidden integers $T,U$ are independent. In the long-window limit **even the best reader of any pair of devices learns nothing about the source. A reader of three ordinary signs can learn something.** No hidden tick occurs in all three formulas. Conversely, four devices all driven by one hidden tick at rates $1,2,4,8$ lose the distinction entirely.

The difference is an equality of sums of durations. We can classify exactly which integer clock arrangements permit access in this model.

## 1. A test on the clocks alone

Take a static source $\sigma=\pm1$ and reference $+1$ shared by all the copies. Conditional on the source, the devices operate independently. Each carrier starts at vertex zero in route $v$ and is discarded. Allow arbitrary spin and display preparations independent of the source and clock, including entanglement across devices and passive references. Only the displays and passive references remain available. There is no intermediate intervention.

Use a fixed finite number of devices. Let the hidden counts $T_1,\ldots,T_h$ be independent and uniform on consecutive nonnegative integer windows with arbitrary starts and lengths tending to infinity. Give device $j$ the elapsed count

$$
 t_j=r_j\cdot T+b_j,
$$

where each $r_j$ is a nonzero row of nonnegative integers. The $b_j$ are fixed integer delays independent of source and time, with all elapsed counts nonnegative.

**Theorem.** At zero delays the two limiting channels on the accessible systems differ **if and only if** two distinct subsets of the rows have the same sum. Equivalently there is a nonzero relation

```math
 \sum_j d_j r_j=0,\qquad d_j\in\{-1,0,1\}.
```

Without such a relation the limiting channels agree for all delays. With a relation, a reader can choose a delay before the run to recover a signal even if there are known pre-existing delays. The positive claim allows a different local preparation from the ready $++$ experiment. Section 3 supplies one fixed choice for all sizes.

| Counts at zero delay | Smallest group that can distinguish the sources in the limit |
| --- | --- |
| Independent $T_1,\ldots,T_n$ | None |
| $T,2T,4T,8T$ | None, by uniqueness of binary expansion |
| $T,U,T+U$ | Three |
| $T,4T,6T,9T$ | Four, since $1+9=4+6$ with no smaller relation |

In particular two devices require identical rate rows. Merely counting a common hidden tick twice as fast on one device loses the entire limiting two-device distinction. Engineering the elapsed counts is a resource. This theorem does not explain how a device would enforce such relations autonomously.

## 2. Why the classification works

Write the single-device reduced channel as

```math
 {\cal C}_\sigma(t)=\sum_k C_{\sigma,k}\exp(i\omega_k t),
 \qquad \omega_k=k\cdot\theta,\qquad k=0\ \text{or}\ \|k\|_1=2,\quad k\in\mathbb Z^{10}.
```

The ten entries of $\theta$ are indexed by the ten R477 eigenvalues $\lambda$, with $\cos\theta_\lambda=(8+\lambda)/16$ and $0<\theta_\lambda<\pi$. The [launched amplitudes](../Draft-R477/Main.md) use single signed angles. Density matrices pair two amplitudes, giving the displayed support, with absent coefficients set to zero. The [phase proof](../Draft-R477/Angles.md) excludes every nontrivial integer relation modulo $2\pi$. The [one-device theorem](../Draft-R477/Time.md) gives $C_{+,0}=C_{-,0}$ as maps.

Take the tensor product of the maps before averaging. Independent geometric sums leave exactly the frequency tuples satisfying

$$
 \sum_j r_j\otimes k_j=0 .
$$

The delay contributes a factor $\exp(i\sum_j b_j\omega_{k_j})$. A nonzero tuple would give a nonzero relation on the rows. Indeed choose a sign vector $`x\in\{-1,1\}^{10}`$ with $k_j\cdot x\ne0$ for some $j$. These vectors span the space. Each $d_j=k_j\cdot x/2$ is $0$ or $\pm1$. Thus if all subset sums are distinct only the identically zero tuple survives. Its channel is common to the sources, including on entangled inputs.

For the converse, take a relation with minimal support $J$ and discard all devices outside it. Put $m=|J|\ge2$. On $J$ the relation is unique up to sign. Two inequivalent full-support sign relations would give a smaller one by taking half their difference. Projecting a surviving frequency tuple against *every* sign vector $x$ now gives zero or $\pm d$. Since the sign vectors span, the entire tuple has the form

$$
 k_j=d_j k,\qquad j\in J
$$

with a single common $k$. All such tuples satisfy the equation. Only the one delay $L=\sum_{j\in J}d_j b_j$ enters the average.

Use independent copies of the binary readout of Section 3. Its conditional sign mean is zero for $\sigma=-1$ at every tick. For $\sigma=+1$ it is a real even sum of 16 nonconstant modes with real coefficients $a_{-k}=a_k$. Hence the product of all $m$ signs has limiting means

$$
 M_-(L)=0,\qquad M_+(L)=\sum_{k}a_k^m e^{i\omega_k L}.
$$

In particular $M_+(0)>0$ for every $m\ge2$. Even powers are immediate. The [integer enclosures](clock.txt) place two coefficients above $0.0866$, two between $-0.0846$ and $-0.08$, and the other twelve below $0.0172$ in magnitude. For odd powers use $866^3>846^3+6\cdot172^3$ and the fact that both ratios to $866$ get smaller on raising the exponent. This proves sufficiency. For the four rates $1,4,6,9$ the limiting moment lies between $0.000215229196$ and $0.000215229197$.

All nonempty proper products have zero limiting mean by minimality and the absent constant mode. Expanding the indicators of specified signs $y_j$ gives the complete classical law for this reader,

$$
 \Pr_\sigma(y)=2^{-m}\left(1+M_\sigma(L)\prod_j y_j\right).
$$

At equal priors the best accuracy using these particular signs is $1/2+|M_+(L)|/4$. This need not optimize over quantum measurements or preparations. For known delays one can increase an appropriate count to set $L=0$, since the relation has both signs. Alternatively, among 16 consecutive extra waits on any one participating device **some wait works**. Otherwise the Vandermonde matrix on the 16 distinct unit phases would annihilate a vector with all entries nonzero. The setting can be chosen from the known clock law without access to the source.

## 3. One sign with a useful spectrum

Work in a fixed two-component spin sector with $\chi=X$, $\alpha_4=Z$. Write

$$
 K=(7X+\sqrt5 Z)/3,\quad \beta=\sqrt{5/54},\quad
 c=\sqrt{(1+\beta)/2},\quad s=\sqrt{(1-\beta)/2},
 \qquad u=(c,s)^t,\quad w=(-s,c)^t .
$$

Then $Ku=\sqrt6u$, $Kw=-\sqrt6w$ and $\langle u|\chi|w\rangle=\beta$. Set display $b$ to its $X_b=+1$ eigenstate. Prepare display $a$ and the spin in

$$
 (|X_a=-1\rangle u+|X_a=+1\rangle w)/\sqrt2 .
$$

Read just $Z_a$, the ordinary first sign. Use the real flip basis in which $Z_a$ exchanges the two $X_a$ eigenstates. If $W_L,W_R$ denote the steps at flip pairs $(-,+),(+,+)$, the sign mean is

```math
 F_\sigma(t)=\mathrm{Re}\,\langle u,0|V^\dagger (W_L^t)^\dagger W_R^t V|w,0\rangle .
```

Here $|u,0\rangle$ means spin $u$ at vertex zero. The two route involutions differ by the sign of route 1 only, so $V^\dagger S_L S_R V=3I/4$. On the left, $V^\dagger S_L V$ has eigenvalue $h=\sqrt6/8$ on $|u,0\rangle$. On the right let $P_\lambda$ project to eigenvalue $g=\lambda/8$ of $V^\dagger S_R V$. Set $p=\sqrt{1-(1+h)^2/4}$ and $q=\sqrt{1-(1+g)^2/4}$.

The coefficient at phase $e^{i\epsilon\theta_{\sqrt6}t}$ on the left is $(fV+jS_L V)|u,0\rangle$ where

$$
 j=\frac{\epsilon(1+i)}{4p},\qquad
 f=\frac12-\frac{\epsilon(1+i h)}{4p}.
$$

This follows by expanding $W^t=\cos(t\theta)I+\sin(t\theta)(W-\cos\theta I)/\sin\theta$ on the launched plane. Use the same expression with $g,q,\eta,S_R$ on $P_\lambda|w,0\rangle$ on the right. The overlap factors into $\langle u,0|P_\lambda|w,0\rangle$ times

$$
 \left(\frac12+\frac{\epsilon(h-1)}{4p}\right)
 \left(\frac12+\frac{\eta(g-1)}{4q}\right)
 +\frac{\epsilon\eta(3/4-hg)}{8pq}.
$$

For $\sigma=-1$ the operator $(7\chi+\sqrt5\alpha_4 Z_z)/3$ commutes with $\chi X_z$ and hence each $P_\lambda$. The two launch vectors have different eigenvalues of this operator. Thus $F_-(t)=0$ for every tick.

For $\sigma=+1$, diagonalize the vertex flip $X_z$ with sign $\delta=\pm1$. Then $\lambda=\pm\sqrt{2/3}$ for $\delta=+1$ and $\pm\sqrt{58/3}$ for $\delta=-1$. The projector

$$
 P_\lambda=\frac14(I+\delta X_z)\left(I+\frac{K-2\delta\chi}{\lambda}\right)
$$

gives $\langle u,0|P_\lambda|w,0\rangle=-\delta\beta/(2\lambda)$. Taking the real part averages the two terms related by simultaneous reversal of $\epsilon,\eta$. Thus $F_+(t)=\sum_k a_k e^{i\omega_k t}$ with exactly the 16 modes

$$
 k=-\epsilon e_{\sqrt6}+\eta e_\lambda,\qquad
 a_k=-\frac{\delta\beta}{2\lambda}
 \left(\frac14+\frac{\epsilon\eta(5/2-h-g-hg)}{16pq}\right),
 \qquad \epsilon,\eta=\pm1 .
$$

The $e_\lambda$ are the angle coordinate vectors. This calculation supplies the coefficients used in Section 2.

**A preparation with no entanglement.** Independently on each device choose $\zeta$ uniformly from $1,-1,i,-i$. Prepare the spin as $(u+\zeta w)/\sqrt2$ and display $a$ as $(|X_a=-1\rangle+\bar\zeta |X_a=+1\rangle)/\sqrt2$. Forget the choice. Expanding and using $\mathbb E\zeta=\mathbb E\zeta^2=0$ gives sign mean $F_\sigma(t)/2$. The product signal is reduced by $2^m$. This option uses local classical coordination and needs no retained preparation label.

## 4. A finite test with two independent clocks

Take $t_1=T,t_2=U,t_3=T+U+b$. Let $T,U$ be independent uniform windows of length $`N=65\,536`$ each. The sign of the effect reverses with a delay of two ticks. The table gives outward bounds for the coherent preparation of Section 3, valid for **any** two window starts. Each pair of entries in a cell brackets the product mean for the positive source in units of $10^{-12}$. The negative-source product mean vanishes exactly.

| Extra ticks $b$ | Infinite windows | Finite windows |
| ---: | ---: | ---: |
| 0 | 87,730,490 to 87,730,491 | 84,666,593 to 90,794,388 |
| 1 | 60,357,699 to 60,357,700 | 57,293,802 to 63,421,597 |
| 2 | −21,798,398 to −21,798,397 | −24,862,294 to −18,734,500 |
| 25 | 2,485,754,584 to 2,485,754,585 | 2,482,690,687 to 2,488,818,482 |

For $z_k=e^{i\omega_k}$ expand the third sign first. Each of the two independent remaining averages has the form $\sum_l a_l\mathbb E (z_l z_k)^T$ or its counterpart in $U$. Its difference from $a_{-k}$ is bounded by

$$
 E_k=\sum_{l\ne-k}\frac{2|a_l|}{N|1-z_l z_k|}.
$$

Hence the finite product differs from $\sum_k a_k^3 z_k^b$ by at most $\sum_k |a_k|E_k(2|a_k|+E_k)\le 0.000003063897$. The [check](clock.py) rounds intervals outwards with integer arithmetic in units of $2^{-192}$, using integer square roots. It computes $|1-z|$ via $`\sqrt{2-2\mathrm{Re}\, z}`$ for a unit phase. An independent floating-point simulation of all five routes, both vertices and the two active spin components checks the sign formula at ticks 0 through 256. The finite result is a small predicted statistical effect in this model. Exact pairwise erasure refers to the limit.

## 5. Random drift and general spectra

**Accumulating slips.** Use the same three counts with windows starting at zero. Add to the third count $J_T$, the sum of $T$ independent steps in $`\{-1,0,1\}`$ with probabilities $p_N/2,1-p_N,p_N/2$, independent of source and counts. Take $0\le p_N\le1/2$. The third count is still nonnegative. With the third mode $k$ each power in the $T$ average acquires a factor $\rho_k^T$ with $\rho_k=1-p_N(1-\cos\omega_k)$.

* If $Np_N\to\infty$, the two entire limiting channels agree, uniformly in the fixed delays. Every nonzero third mode has average modulus bounded by $1/[Np_N(1-\cos\omega_k)]$. With third mode zero, independence of $T,U$ removes the remaining nonzero modes.
* If $Np_N\to A<\infty$, the limiting positive-source sign product becomes

```math
 \sum_k a_k^3 z_k^b\int_0^1 e^{-A(1-\cos\omega_k)x}\,dx .
```

Indeed off-resonant averages vanish by the geometric sum, since their ratios tend to a phase different from one. The remaining averages converge by Riemann sums. All 16 multipliers are strictly positive. By the same Vandermonde argument, some delay $b$ from 0 through 15 retains a signal for each finite $A$.

The governing scale here is the expected number of slips, of order $Np_N$ for the stated uniform windows. A fixed delay and accumulating random timing errors have different effects even though neither provides a time label.

**Arbitrary time laws and different devices.** For any finite spectral expansions, combine identical phase points within each device first. Denote the resulting maps by $C_{j,\sigma,\omega_j}$, using the union of both sources' frequencies and zero for missing terms. Put

$$
 \Delta_{\boldsymbol\omega}=
 \bigotimes_j C_{j,+,\omega_j}-\bigotimes_j C_{j,-,\omega_j},
 \qquad H(\boldsymbol\omega)=\mathbb E\exp(i\sum_j \omega_j t_j).
$$

For any joint integer count law independent of the source, the accessible channel difference is exactly

$$
 \sum_{\boldsymbol\omega} H(\boldsymbol\omega)\Delta_{\boldsymbol\omega}.
$$

At a fixed clock law, a nonzero sum is necessary and sufficient for *some* allowed preparation and readout to distinguish. Density operators span the input matrix space, and unequal output states can be separated by a binary event. For a specified preparation and event, first contract the sum with them. The resulting number can vanish even when the map is nonzero.

If independent extra integer delays can be set before launch, some setting works exactly when at least one weighted coefficient $H(\boldsymbol\omega)\Delta_{\boldsymbol\omega}$ is nonzero. Scanning delays from zero to one less than the number of local phase points on each device gives a tensor product of invertible Vandermonde matrices. This also works with limiting weights whenever they exist.

For a common long uniform count and unequal device spectra only tuples with $\sum_j\omega_j=0\bmod 2\pi$ survive. In particular two devices with common zero modes for the two sources and no opposite nonzero frequencies lose the distinction completely. With two nearly matched frequencies whose sum is $\delta\ne0\bmod 2\pi$, the length-$`N`$ weight has modulus $|\sin(N\delta/2)/(N\sin(\delta/2))|$. The exact subset test in Section 1 uses the special common spectrum and accessible coefficients of R477. General frequency matching alone does not guarantee observable contrast.

For related use of spectral gaps in finite quantum time averages see [Short and Farrelly](https://arxiv.org/abs/1110.5759). The question here is which hidden clock laws still allow a static source to be read from the reduced displays. The construction grants a fixed local step, preparation control and clock correlations. It supplies neither a universal clock nor a physical derivation of time.
