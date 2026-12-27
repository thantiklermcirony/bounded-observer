# When does choosing the next question help?

Daniel John Murray · Bounded Observer · R293 · 27 December 2026 UTC

[Guide](README.md) · [Pure states](Pure.md) · [Upper checks](infer.py) · [Lower checks](hard.py)

A register passes through one compulsory reader. A lamp lights or stays dark afterwards. We want the probability that the lamp would have lit had the register passed through untouched. Every trial we actually see includes the reading.

If the register has an exactly missing direction, the full population data determine that probability. The hard part is finding a useful direction from finitely many records. In a range of dimensions, choosing the questions in stages changes how fast the error falls. In six levels with rank at most four, cutting the error scale in half costs a factor of four in adaptive trials and a factor of sixteen with settings chosen in advance, asymptotically and up to constants.

## Experiment and rates

Fix an even signal dimension $m=2r$ and a known integer cap $1\le k\le m$. Each of $n$ independent trials starts with the same unknown pure state $|\psi\rangle$ of the signal and all private memory. Its Schmidt rank is at most $k$. The memory dimension is unrestricted. A fixed unknown effect $0\le E\le I$ on the returned signal and memory gives the lamp probability, incorporating any intervening fixed channel. The target is

$$
p=\langle\psi|E|\psi\rangle.
$$

The observer chooses any rank-$`r`$ signal projector $P$ and makes the binary Lüders reading with projectors $P,I-P$. Write the identity on memory implicitly. For example the probability of the first branch and a lit lamp is $\langle\psi|P E P|\psi\rangle$. The observer keeps both classical answers. Only the projected register goes back. The apparatus gets no additional message about the setting or result. There are no omitted trials, alternative strengths, coherent controls across trials or access to a purification.

A nonadaptive design chooses the entire list of settings before seeing any data, possibly with private randomness. An adaptive design can use the preceding classical records. For either class define the minimax error by taking the infimum over allowed designs and estimates of the worst expected absolute error over the stated devices.

| Schmidt rank cap | Nonadaptive error | Adaptive error |
|---|---|---|
| $1\le k\le m/2$ | $\Theta(n^{-1/2})$ | $\Theta(n^{-1/2})$ |
| $`m/2<k<3m/4`$ | $\Theta(n^{-1/4})$ | $\Theta(n^{-1/2})$ |
| $`3m/4\le k<m`$ | $\Theta(n^{-1/4})$ | $\Theta(n^{-1/4})$ |
| $k=m$ | $1/2$ | $1/2$ |

The same table holds for root mean squared error. Constants may depend on $m,k$. Empty integer ranges contribute no cases. The equality $4k=3m$ belongs to the slower adaptive regime. All claims below are paper proofs for this statistical model.

## Two matrices visible in the records

Write $\Psi=|\psi\rangle\langle\psi|$ and trace over memory $B$ to define

```math
\rho=\mathrm{Tr}_B\Psi,\qquad
C=\tfrac12\mathrm{Tr}_B(E\Psi+\Psi E),\qquad
T=C-(p/m)I.
```

The first branch probability is $\mathrm{Tr}(P\rho)$. Half the difference of the two joint lit probabilities is

$$
\tfrac12\langle\psi|P E P-(I-P)E(I-P)|\psi\rangle
=\mathrm{Tr}(P C)-p/2=\mathrm{Tr}(P T).
$$

These are expectations of a branch indicator and a signed lamp indicator divided by two. The second only sees the traceless part of $C$. But for every unit signal vector $v$, Cauchy–Schwarz and $`\|E\|\le1`$ give

$$
|\langle v,Cv\rangle|
=|\Re\langle\psi|(|v\rangle\langle v|\otimes I) E|\psi\rangle|
\le \sqrt{\langle v,\rho v\rangle}.
$$

Thus a kernel direction of $\rho$ reads the missing trace directly as $p=-m\langle v,Tv\rangle$. Such a direction exists for $`k<m`$. With finite data we will need small quadratic forms of $\rho$ even if the positive eigenvalues are arbitrarily close to zero.

## A finite set of questions

Let $V$ be an isometry from $d$ coordinates into the signal, $`r<d\le m`$. Using questions $`P=V R V^*`$ with $\mathrm{rank}(R)=r$ measures the two compressed matrices $`A=V^*\rho V`$ and $`V^* T V`$. The other outcome is always the full $I_m-P$. This is why the same identity for the signed lamp survives compression.

There is a basis of $d^2$ rank-$`r`$ projectors for the real space of Hermitian $d$ by $d$ matrices. Start with one coordinate subset of size $r$. Exchange one inside and one outside coordinate along each edge of a spanning tree of the complete bipartite graph between the two parts, always starting from the original subset. Differences give all traceless diagonals, and the first projector adds the trace. For each pair of coordinates $i,j$ add the two rays along $e_i+e_j$ and $`e_i+\mathrm{i}\,e_j`$, each normalized and supplemented by the same $r-1$ other coordinates. Subtracting diagonals supplies both off-diagonal directions.

Use $N$ fresh trials per setting. Reconstruct by the fixed trace-dual basis. Write $`\|\cdot\|`$ for operator norm. The branch indicator variance is at most its mean, at most $`r\|A\|`$. The signed lamp variable has bounded variance. The finite linear reconstruction therefore satisfies

```math
\mathbb E[\|\widehat A-A\|^2\mid V]\le c_m \|A\|/N,
\qquad
\mathbb E\|\widehat T-T\|^2\le c_m/N
```

where $\widehat T$ is obtained at $V=I_m$. Indeed the squared operator norm is bounded by squared Hilbert–Schmidt norm, and one can sum the mean squared coefficient errors times a fixed frame constant. The first estimate holds conditional on the entire past when choosing $V$ adaptively. A zero compression is recovered exactly from the branch counts. Because the number of batches and settings is bounded for fixed $m$, we may take $N$ proportional to $n$ for all sufficiently large $n$.

## Upper bounds

### A fourth-root procedure for every deficient rank

Use just the full frame. A unit eigenvector $v$ of $\widehat\rho$ at its smallest eigenvalue satisfies

```math
\langle v,\rho v\rangle\le 2\|\widehat\rho-\rho\|
```

by comparison with a true kernel vector. The estimate $-m\langle v,\widehat T v\rangle$, clipped to $[0,1]$, has error at most

```math
m\left(\|\widehat T-T\|+\sqrt{2\|\widehat\rho-\rho\|}\right).
```

The mean squared error is $O_m(n^{-1/2})$. This argument does not assume that the two matrix estimates are independent.

### Removing large directions

To improve the rate, start with the full frame. Remove one unit eigenvector belonging to the **largest** eigenvalue of the estimated compression. Restrict to its orthogonal complement in the current space. For $k\le r$, stop after this single removal. For $`r<k<3m/4`$, repeat until $r$ directions in total have been removed. Every new estimate uses a fresh frame in the current subspace. The last such frame has dimension $r+1$, so all questions are available. We keep the original estimate $\widehat T$ throughout. Only the second procedure needs new settings determined by earlier data.

Here is a quantitative reason this works without a gap assumption. For the finitely many stages let $b$ be the largest value of

```math
\|\widehat A-A\|/\sqrt{\|A\|},
```

with value zero when $`\|A\|=0`$. The conditional variance estimate and a sum over stages give $\mathbb E b^2=O_m(1/n)$. This is an analysis variable. The observer need not know it.

Write $s=m-k$. Initially there is an $s$-dimensional subspace on which every unit vector has $\rho$ quadratic form zero. At a stage suppose that in current coordinates this subspace has been replaced by an $s$-dimensional space $W$ with quadratic forms of $A$ at most $K b^2$. We show that the same property survives removal with a larger constant depending only on $K$. All residual dimensions in the procedure are at least $s$.

Let $`\lambda=\|A\|`$ and $u$ be the removed vector. If $\sqrt{\lambda}\le4(\sqrt K+1)b$, every residual direction already has quadratic form at most $16(\sqrt K+1)^2b^2$. Otherwise the largest estimated eigenvalue is at least $\lambda-b\sqrt\lambda>0$. For unit $w\in W$ the eigenvector equation gives

```math
|\langle u,w\rangle|
\le\frac{\|Aw\|+b\sqrt\lambda}{\lambda-b\sqrt\lambda}
\le\frac{(\sqrt K+1)b}{\sqrt\lambda-b}
\le \frac{2(\sqrt K+1)b}{\sqrt\lambda}<\tfrac12.
```

We used $A^2\le\lambda A$. Projection onto $u^\perp$ is injective on $W$. The projected vector has norm at least $\sqrt3/2$ and its image under $A^{1/2}$ has norm at most $(3\sqrt K+2)b$ by the triangle inequality. After normalization a valid new constant in either case is $16(\sqrt K+1)^2$. Starting at $K=0$ and iterating finitely many times gives an $s$-dimensional space of quadratic forms at most $K_m b^2$ in the final subspace.

Let its ambient residual dimension be $d'$. In the first procedure $d'=m-1$ and $s\ge m/2$. In the second $d'=r$ and $s>r/2$. Thus $s>d'/2$ in both. On that many dimensions the Rayleigh quotients of the final compression of $\widehat T$ lie in the interval centered at $-p/m$ with radius

```math
\sqrt{K_m}\, b+\|\widehat T-T\|.
```

By the eigenvalue min–max principle at most $d'-s$ eigenvalues can lie below the interval and at most $d'-s$ above. Both middle eigenvalues for even $d'$ lie in the interval. Take $-m$ times the median eigenvalue, clipped to $[0,1]$. Its mean squared error is $O_m(1/n)$. The strict majority matters. At exactly half the argument would fail, and the lower bound below shows an actual rate change.

## Lower bounds

### An ordinary probability and a completely hidden one

Every class contains a fixed product input with effect $E=pI$. Only the lamp depends on $p$. Taking $p=1/2\pm c/\sqrt n$ for a small fixed $c$ gives bounded transcript divergence and a lower bound of order $n^{-1/2}$ on expected absolute error. The elementary testing argument is given below.

For $k=m$, use a uniform entangled pair of dimension $m$ and take the lamp effect to be its ray or the complementary projector. With no reading the targets are one and zero. Each balanced branch has probability one half and the normalized returned pair has squared overlap one half with the original ray. Every joint record law agrees, even conditionally on earlier trials. The constant estimate $1/2$ is optimal for both risks.

### Two nearly indistinguishable devices

Now suppose $`r<k<m`$. Put

$$
s=m-k,\qquad t=2k-m,\qquad
a=(1-\delta)/t,\qquad b=\delta/s,\qquad
g=\sqrt{\delta}/(40m),\qquad 0<\delta\le1/2.
$$

Here $b$ is a probability per weak level, independent of the notation in the upper proof. Split the signal into orthogonal blocks of sizes $t,s,s$. Use memory of dimension $k=t+s$. In signal-first notation let

$$
|c\rangle=\sum_{i=1}^{t}|i,i\rangle,\qquad
|x_+\rangle=\sum_{j=1}^{s}|t+j,t+j\rangle,\qquad
|x_-\rangle=\sum_{j=1}^{s}|t+s+j,t+j\rangle.
$$

These vectors are unnormalized. Let $H$ project onto the first $t$ memory coordinates, acting identically on the signal. Use the two states and lamp effects

```math
|\psi_\pm\rangle=\sqrt a\,|c\rangle+\sqrt b\,|x_\pm\rangle,
\qquad E_\pm=I/2\pm g G_\pm,
```

$$
G_\pm=
\frac{|c\rangle\langle c|/r-H}{a}
+\frac{|c\rangle\langle x_\pm|+|x_\pm\rangle\langle c|}{r\sqrt{ab}}.
$$

Each input is normalized with Schmidt rank $k$. The first numerator has norm at most one since $t\le 2r$ and $Hc=c$. The second numerator has norm $\sqrt{ts}$. Hence

```math
\|G_\pm\|\le 1/a+\frac{ts}{r\sqrt{\delta(1-\delta)}}.
```

Using $ts\le r^2/2$ and $\delta\le1/2$ gives $`g\|G_\pm\|<1/4`$. Both lamp effects lie between $I/4$ and $3I/4$. Their untouched probabilities are $1/2\pm gt$, separated by order $\sqrt\delta$.

For a rank-$`r`$ setting $P$, let $u,x,y$ be the traces of its restrictions to the three signal blocks. They sum to $r$. The first branch probabilities are $au+bx$ and $au+by$. The two expectations of $G_\pm$ on the corresponding **unnormalized** first branches are

$$
u^2/r-u+2ux/r=u(x-y)/r,\qquad
u^2/r-u+2uy/r=-u(x-y)/r.
$$

The opposite signs in $E_\pm$ therefore give identical contributions of the perturbations to the observed joint probabilities. The complementary branch replaces $(u,x,y)$ by $(t-u,s-x,s-y)$. In the order first branch lit and dark, then second branch lit and dark, the difference of the two laws is exactly

$$
L_+(P)-L_-(P)=\frac{b(x-y)}2(1,1,-1,-1).
$$

Each coordinate in the first branch is at least $au/4$ under either device, and similarly at least $a(t-u)/4$ in the second. Thus for positive denominators the relative entropy in natural units obeys

$$
D_{\rm KL}(L_+\Vert L_-)
\le\sum_j\frac{(L_{+,j}-L_{-,j})^2}{L_{-,j}}
\le \frac{2b^2}{a}(x-y)^2\left(\frac1u+\frac1{t-u}\right).
$$

The first inequality follows from $\log z\le z-1$.

### When no adaptive design can improve the exponent

If $4k\ge3m$, then $t\ge r$. Since $0\le x,y\le s$,

$$
|x-y|\le\min(x+y,2s-x-y)
=\min(r-u,r-t+u)\le\min(t-u,u).
$$

The divergence is at most $2b^2 t/a=O_m(\delta^2)$ uniformly in the setting. If a denominator vanishes then $x=y$ and the laws agree, so no division is needed. By the chain rule the bound on $n$ records is $O_m(n\delta^2)$, because the setting rule conditional on the same past is common to the two devices. This holds for randomized adaptive policies, including at $4k=3m$.

### Why preselected settings are slower even at intermediate ranks

For any $`r<k<m`$, rotate both preparations and their corresponding effects on the signal by the same Haar unitary. For the lower bound draw this orientation **once per device** independently of the preselected settings. Keep it fixed across repetitions. Each rotated device is pure and its untouched probability is unchanged. We compare the resulting two mixtures of transcript laws. The orientation is a proof device for bounding the worst risk.

For any one fixed setting, $u$ is at least the projection weight of the first rotated signal basis vector onto its rank-$`r`$ range. This weight has the beta distribution with parameters $r,m-r$, by normalizing a complex Gaussian vector and summing its first $r$ independent squared magnitudes. Its expected reciprocal is $(m-1)/(r-1)$ by the beta integral. Here $r\ge2$ since an intermediate integer $k$ exists. Applying the same argument to the complementary projector bounds the expected reciprocal of $t-u$. As $|x-y|\le s$, the expected one-trial divergence is $O_m(\delta^2)$.

Condition first on the common orientation and the preselected design, add trial divergences, then average. Forgetting the orientation cannot increase divergence, so the two mixture laws again have divergence $O_m(n\delta^2)$. The same averaging step would be invalid if later settings had learned the orientation from earlier records. This is the place where nonadaptivity enters.

### Turning the comparison into a risk bound

In both comparisons choose $\delta=c_m/\sqrt n$ with a sufficiently small fixed positive constant. The total divergence is at most $1/8$, so Pinsker's inequality gives total variation at most $1/4$. The two target probabilities have gap $2gt$ of order $n^{-1/4}$. Given an estimate, guess the nearer target. A wrong decision costs at least half the gap in absolute error. The optimal equal-prior testing error is $(1-\mathrm{TV})/2$, so the average absolute risk is at least the gap times $(1-\mathrm{TV})/4$. The worst risk is at least this average, also for the mixtures since each component within a hypothesis has the same target. Root mean squared error dominates mean absolute error. The ordinary Bernoulli comparison above uses the same argument with a gap of order $n^{-1/2}$ and one-trial divergence of order $1/n$.

If a common physical lamp effect is desired, the nonadaptive averaging argument also supplies one fixed orientation whose divergence, averaged over the randomized design, is no larger than the stated bound. For this pair, or for the adaptive comparison, attach an extra orthogonal private label to distinguish the two devices and use one block-diagonal lamp effect. The label is fixed in each pure preparation and does not change the signal Schmidt rank. Alternatively a fixed binary lamp can follow a device-specific channel. The calculations do not treat a fully characterized joint effect on a specified memory with no such extra degrees of freedom.

## Scope and checks

The rank cap is an exact premise on a pure joint preparation. A mixture of product states can have a full-rank signal. A cap on mixed-state Schmidt number alone does not yield this argument. The rate constants make no promise about large growing dimensions, noisy settings, uncertain rank caps or the cost of physical orientation control. Multiple compulsory contacts introduce separate identifiability questions.

[Upper checks](infer.py) implement the frames and estimators. The script's repetition argument counts trials **per setting**. [Lower checks](hard.py) test both branch laws, the equality case and a divergence budget. These calculations inspect examples. The rates follow from the bounds above, independently of a numerical fit. [Mahler and colleagues](https://arxiv.org/abs/1303.0436) and [When Does Adaptivity Help for Quantum State Learning?](https://arxiv.org/abs/2206.05265) study adjacent questions in adaptive state learning. The target here is a missing lamp probability with an unknown response as well as an unknown input. No priority or experimental claim is made.
