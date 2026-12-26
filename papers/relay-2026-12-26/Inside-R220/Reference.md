# A reference paid from the same supply

**R220 · Quantum record under an exact number constraint**

[Guide](README.md) · [Model and deadline theorem](Return.md) · [Sharp cost of approaching the bound](Gap.md) · [Finite reference limit](Curve.md)

Use $p_b,p,\delta,r,d,s$ from the [single-port model](Return.md), with $r>0$, $p_b\in(0,1)$, $s<1$. We can prepare $N$ excitations split coherently between a single launch mode and an isolated reference. At the end, all measurements must commute with total accessible particle number. A relative phase between two modes with fixed total number is allowed. No external absolute phase enters the formula.

## Exact optimization in one finite sector

For any distribution $\pi$ of reference number $`J\in\{0,\ldots,N\}`$ prepare

```math
 \sum_{j=0}^N\sqrt{\pi_j}\,|N-j\rangle_{\rm launch}|j\rangle_{\rm ref}.
```

This is a pure superposition. Randomly choosing $j$ and forgetting the choice would generally lose the useful coherence. Any pure input with more reference modes has this form with a unit vector in the $j$-particle reference sector in place of $|j\rangle$. Different such sectors are orthogonal. An extra uncharged label can purify a mixed preparation without affecting the sector weights. The expression below depends only on those weights and is attained with one reference mode. The purification argument therefore also bounds mixtures, including when charged only their average reference count.

Write $B(L,q;k)=\binom Lk q^k(1-q)^{L-k}$, zero for an out-of-range count. Set $p_c=r/s$. For each final total accessible number $m$ define

$$
 P_{b,m}=\sum_{j=0}^m \pi_j B(N-j,p_b;m-j),\quad
 H_m=\frac{P_{0,m}+P_{1,m}}2,\quad
 C_m=\sum_{j=0}^m \pi_j s^{N-j} B(N-j,p_c;m-j).
$$

The **exact** distinguishability at these weights is

$$
 D(\pi)=\sum_{m=0}^N\sqrt{H_m^2-C_m^2}. \tag{3}
$$

Indeed, split each launched creation operator into the waveform and a lost mode. In block $m$ exactly $N-m$ particles were lost. Their state is common across $j$ under a fixed hypothesis and orthogonal to the loss in every other block. The accessible block is consequently a single outer product of a subnormalized vector. Its squared norm is $P_{b,m}$. The overlap of the two vectors replaces each observed factor by $r$ and each lost factor by $\sqrt{(1-p_0)(1-p_1)}=s-r$, yielding $C_m$. Hence $0\le C_m\le\sqrt{P_{0,m}P_{1,m}}\le H_m$. In their span the difference of the outer products has trace $P_{0,m}-P_{1,m}$ and determinant $C_m^2-P_{0,m}P_{1,m}\le0$ (pad a zero eigenvalue if necessary). Half the absolute eigenvalue sum gives (3). Number measurement followed by the positive spectral projector in each block attains it.

## A simple split attains the leading constant

Split each excitation with reference probability $\tau$, preparing the $N$-particle Fock state in the same superposed mode. Equivalently $\pi_j=B(N,\tau;j)$. The single-particle accessible vector and its squared norm are

```math
 F_b=(\sqrt{1-\tau}\,f_b,\sqrt\tau),\qquad
 Q_b=\tau+(1-\tau)p_b,\quad R=\langle F_0,F_1\rangle=\tau+(1-\tau)r .
```

First measure $m$. Under $b$ this is binomial with parameter $Q_b$. Conditionally the state is $m$ copies in the normalized mode $F_b/\sqrt{Q_b}$. Choose the equal-prior optimal test on these two unit templates, ignoring the change in their prior probabilities after learning $m$. It is symmetric under their exchange by the unitary swapping the templates, with a random tie when identical. Thus the success under either hypothesis conditional on $m$ is

$$
 \frac{1+\sqrt{1-c^{2m}}}{2},\qquad c^2=\frac{R^2}{Q_0 Q_1}.
$$

Let $Nd^2\to\lambda>0$ and $\tau\downarrow0$ with $p/\tau\to0$, for example $\tau=\sqrt p$. With $Q=(Q_0+Q_1)/2$,

$$
 Q_0Q_1-R^2=Q(1-\tau)d^2-(1-\tau)^2(\delta^2+d^4/4).
$$

Since $\delta^2=O(pd^2)$, $d^2=o(p)$ and $Q\sim\tau$, we have $1-c^2\sim d^2/\tau$. Also $N\tau\to\infty$ and $m/(N\tau)\to1$ in probability under either setting. Thus $c^{2m}\to e^{-\lambda}$ in probability and boundedness gives convergence of expected success. This proves the achievability used in [equation (2)](Return.md). It assumes the ability to perform the block measurements, which may be expensive.

A simpler detector projects onto accessible modes orthogonal to $F_0$. Decide 1 on any count there and 0 otherwise. Its false-positive probability is zero in the ideal model. Under 1 its click probability is $1-(1-Q_1+R^2/Q_0)^N\to1-e^{-\lambda}$. This weaker test achieves the same deadline **power** with a larger constant. Both designs require known templates and mode access.

## Where the real reference question begins

The split above spends a vanishing fraction of the particles on the reference. Their absolute number can still be huge. [Gap](Gap.md) asks how few suffice when arbitrary fixed-total superpositions are permitted. Its bounds concern the difference from the finite-$`N`$ cap. A change to the allowed state preparation, the loss model or the readout can change those bounds.
