# Three rates, one exact range

[Guide](README.md) · [Main theorem](Records.md) · [Lean scope](Kernels.md) · [Calculations](test.py) · [Output](test.txt)

What would a particular sign do beside a protected record if **every available record is moving**? In the real two-level model three measurements suffice to give a sharp worst-case answer.

## 1. Count changes

Use two real two-level systems. The unknown operation on them is a real completely positive trace-preserving channel. In the exchangeable two-level hierarchy the existence of such a completion follows from [the main theorem](Records.md). This section can also be used at a single pair without any larger hierarchy, if a channel model is supplied.

* **Individual readings.** On each system independently choose a fair $X$ or $Z$ axis and a fair eigenvalue. Prepare both and read each on its chosen axis after the call. If $H$ of the two answers changed, record $H/2$ and the indicator of $H=2$. Their means are $u$ and $v$.
* **Relative reading.** In a separate group start with the fully mixed pair. Measure the symmetric sign $Y\otimes Y$ with the ideal projection update, expose both systems, and read that same sign again. Let $m$ be the probability of disagreement and put $l=m/2$. Here $Y=iXZ$, so the measured product is the real matrix $-XZ\otimes XZ$.
* **Protected challenge.** If protection is available, measure the relative sign between a uniformly chosen active slot and a protected companion, initially fully mixed together. Keep the other active slot in the fully mixed state during the call. Let $p$ be the change probability. This third setting tests the prediction. The first two settings alone give the three input means.

Use the same operation throughout. In the protected trial the call extends by identity on the companion. None of the measurements accesses a microscopic jump label. The first two settings require only real preparation and readout.

## 2. A finite-time test

At every duration,

```math
\boxed{l\le p\le l+\min\{4v,\ 4(u-v)-2l\}.}
```

To see this, expand the channel in Pauli words as in [the majority calculation](Majority.md#1-two-settings). Independent uniform real Pauli masks before the call and their inverses afterward preserve these means. Equivalently the means are diagonal transfer entries or their linear combinations, so the off-diagonal terms cancel without applying masks. To check the latter for the first setting, average over the two independent preparation signs on chosen axes. This leaves the single-axis response at each site and their product-word response. The relative comparison on a tracial start reads the diagonal transfer on $Y\otimes Y$. The protected test reads the mean diagonal single-$`Y`$ transfer with untested slots mixed. The probability of a sign change is half of one minus the corresponding transfer.

In the resulting distribution over error words mark $X$ and $Z$, which reverse $Y$. Let $K$ be the number of marked sites. Then
$$
p=\mathbb E K/2,\quad 2l=\Pr(K=1),\quad p-l=\Pr(K=2),\quad p+l=\Pr(K\ge1).
$$
When both sites are marked, both local signs change with probability $1/4$. If at least one is marked, exactly one local sign changes with probability $1/2$. Therefore $p-l\le4v$ and $p+l\le2\Pr(H=1)=4(u-v)$. No independence of errors was assumed.

A finite-sample excess challenges the channel, control or protection assumptions jointly. For example, predeclare one duration and three groups of $N$ independent trials each. Use independent histories for the three groups. From the three groups estimate $p,l$ and both $u,v$ using the scoring above. Four simultaneous error allowances follow from [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). Use $h=\sqrt{\log(8/0.05)/(2N)}$ for $p,u,v$ and $h/2$ for $l$. A sharper check for the last bound uses $u-v$, whose per-trial score is half the indicator of exactly one change. Use this mean in place of $u$ in the four allowances, with radius $h/2$. The three resulting one-sided tests on the estimates have joint false rejection probability at most 5% when one flags
$$
\hat l-\hat p>1.5h,\quad
\hat p-\hat l-4\hat v>5.5h,\quad\text{or}\quad
\hat p+\hat l-4\widehat{(u-v)}>3.5h .
$$
At $N=100{,}000$ these thresholds are about 0.00756, 0.02771 and 0.01763. Use the unrounded formula. Count every trial, characterize losses and calibration separately, and account for multiple durations if more are tested. No protected trial has been run here.

## 3. At short times the bounds are exact

Assume differentiable motion from identity. Capital letters $U,V,L,P$ denote the respective right derivatives of $u,v,l,p$ at zero. These are probabilities per unit time. In a continuous real one-system semigroup the hidden gain is $e^{-2Ps}$. The observable rates are possible exactly when $L,V\ge0$ and $2L\le4(U-V)$. The full range is

```math
\boxed{L\le P\le L+C,\qquad C=\min\{4V,\ 4(U-V)-2L\}.}
```

**Every point is attained even under exchangeability and consistent disposal at all sizes.** Fix the three visible rates. Use four independent sources of motion in a real Poisson model. All rates in the following table are nonnegative. The last column is each source's contribution per unit rate in the order $(U,V,L,P)$.

| Motion | Rate | Contributions |
|---|---:|---|
| Independent local reflections $X$ or $Z$ with equal probabilities on each slot | $L$ per slot | $(1/2,0,1,1)$ |
| A single common event applying $R=XZ$ to every slot | $V-C/4$ | $(1,1,0,0)$ |
| A common event, choosing one of the two channels below for every slot | $C$ | $(1/2,1/4,0,\theta)$ |
| Independent local $R$ turns | $U-V-L/2-C/4$ per slot | $(1,0,0,0)$ |

At the third type of event choose the equal mixture of $X,Z$ conjugations with probability $\theta$ and the equal mixture of $I,R$ conjugations otherwise. Use the same channel choice everywhere, then draw its internal errors independently across the slots. The two choices preserve identity, erase $X,Z$ and act on $Y$ by opposite signs. Every real symmetric Pauli word contains an even number of $Y$ letters. Consequently their actions on all those words agree exactly. All four processes give legitimate real channel semigroups at all finite sizes and are consistent under disposal. Their sum has the required rates and $P=L+\theta C$.

Thus even complete internal observations can fail to improve this interval for some families. The statement is sharp for the three input slopes. Extra observations on a specific apparatus can reduce the ambiguity, as in [the orientation classification](Jumps.md). These two qualifications are compatible because the worst-case family above has been chosen explicitly.

**Two distinct ways to reach one answer.** The interval collapses if and only if either $V=0$ or $2L=4(U-V)$. In the first case simultaneous flips have no initial rate. In the second, the relative changes account for all the available single-flip budget. This second case can hold with frequent simultaneous disturbances.

As a numerical example choose $U=0.40,V=0.10,L=0.20$. The protected change rate can be anywhere from $0.20$ to $0.60$. At duration one the endpoints give probabilities $(1-e^{-0.4})/2$ and $(1-e^{-1.2})/2$, about 16.48% and 34.94%. Their ordinary records agree for all durations. These are synthetic predictions, with the time unit fixed by the example. A derivative is not a finite-time probability.

## 4. Exact finite-duration test with exchangeability

Here we impose extension to all finite sizes at a **single duration**. The check below is necessary for the continuous model and sufficient for the static model using only these four measured means. It improves on the elementary bounds of section 2 for that class.

Write $a=1-2u$ and $B=1-4u+4v$. For nonnegative $m=2l$, set $r=1-4l$. In one directing channel put $w=(x+z)/2$ for the average visible diagonal gain, $y$ for the other gain and $c=(1-y)/2$. Pauli averaging gives a simplex of letter probabilities
$$
(\pi_I,\pi_R,\pi_S)=((1-c+w)/2,(1-c-w)/2,c)
$$
where $S$ combines $X,Z$. All are nonnegative. Conversely any such triple is realized by assigning half the last probability to each of $X,Z$. By the [representation theorem](Records.md), the measured constraints are
$$
\mathbb E w=a,\quad\mathbb E w^2=B,\quad \mathbb E c=p,\quad
\mathbb E c^2=p-l,\quad \mathbb E y^2=r.
$$
Only $k=\mathbb E(cw)$ is missing from the degree-two moments.

**With the protected reading**, feasibility is exactly

```math
\begin{aligned}
&B\ge a^2,\qquad p-p^2\ge l\ge0,\qquad B\le1-p-l,\\
&\max(0,|a|p-l)^2\le (B-a^2)(p-p^2-l).
\end{aligned}
```

To prove this, the moment matrix of $(1,w,c)$ is positive semidefinite exactly when its covariance is, which adds $|k-ap|\le\sqrt{(B-a^2)(p-p^2-l)}$ to the first two variance tests. Changing coordinates to the simplex probabilities preserves positive semidefiniteness. The three off-diagonal moments must be nonnegative. They are $(1-p-l-B)/4$ and $(l\pm k)/2$. The two intervals for $k$ intersect exactly at the last displayed inequality.

For sufficiency, any three-by-three positive semidefinite matrix with nonnegative entries admits a decomposition into outer products of nonnegative vectors. Here is a short proof. Remove zero diagonal rows, then normalize the diagonal to one. Of the three off-diagonal correlations choose a largest, say the one between rows two and three. It is at least the product of the other two, each lying in $[0,1]$. Eliminate row one with the outer product of its nonnegative first column. The remaining two-by-two block is positive with nonnegative entries, and another such elimination completes the proof, including zero pivots by deletion. Undo the scaling. For each resulting vector take the square of its coordinate sum as probability and normalize the vector to have sum one. These probabilities sum to one since the simplex moment matrix has entry sum one. This constructs the required ensemble of at most three Pauli channels, covering all singular cases.

**Without the protected reading**, put $z_+=\max(0,z)$. The exact static criterion reduces to

```math
a^2\le B\le1,\qquad (2\sqrt B-1)_+^2\le r\le1.
```

Indeed $y\ge2|w|-1$, so Jensen's inequality applied to the convex function $`(2\sqrt x-1)_+^2`$ on $[0,1]$ gives necessity. For sufficiency take $w=\pm\sqrt B$ with probabilities giving the mean $a$ (take $w=0$ if $B=0$) and give both components $y=\sqrt r$. This constructs a mixture meeting the constraints. It also minimizes $p$ at $(1-\sqrt r)/2$. The full feasible set in $p$ is an interval by mixing. Test the protected inequalities to find its upper endpoint. Boundary estimates require uncertainty propagation, especially near singular moment matrices.

The static criterion does not test composition across durations. In particular a sign reversal that fits a late snapshot can fail the semigroup requirement. [The worked example](Stress.md#3-a-late-snapshot-can-mislead) shows precisely that failure.
