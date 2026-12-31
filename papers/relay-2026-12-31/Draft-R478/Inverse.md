# Recovering clock relations from signs

**Daniel John Murray · R478 · Calibration experiment and proof**

[Main paper](Main.md) · [Clock criterion](Clock.md) · [Code](inverse.py) · [Replay](inverse.txt) · [Selected Lean steps](Recovery.lean)

Suppose we know which bank produced a mark, and can add a chosen delay to a device, yet never see a clock. Can we identify the machinery relating their times? Here is the exact extent to which this works in the [fixed walk](../Draft-R477/Main.md).

## 1. What the data determine

Take a finite list of labelled banks. Bank $j$ has age $r_j\cdot T$, where the nonzero rows $r_j$ have nonnegative integer entries and $T$ consists of independent hidden counters. In each trial the counters are uniform on consecutive nonnegative integer intervals. All replicas use the same counters in that trial. Give each replica its own known nonnegative integer delay $h$. Use the positive input for calibration. Allow arbitrary finite replication at these banks, keeping the step, initial position and route fixed as in [the clock theorem](Clock.md). Compare statistics in the limit as every interval length tends to infinity.

**Reconstruction theorem.** Two such arrangements have the same limiting display statistics for all experiments if and only if they have the same relation set

```math
 \mathcal L=\left\{d\in\mathbb Z^J:\sum_j d_j r_j=0\right\}.
```

The hidden counters may even differ in number. The implication from equal relations to equal data holds for either fixed source, including joint launches with passive references. For the other direction a single positive calibration source, independent preparations and ordinary sign readings suffice.

**From relations to data.** Expand the tensor product of the display channels in the ten angle coordinates of [R477](../Draft-R477/Angles.md). Let $k_{j\ell}$ be the integer frequency vector selected on replica $\ell$ of bank $j$ in a given term. A delay contributes a known phase independent of the hidden counters. Each counter average is a finite geometric sum divided by its length. Rational independence modulo a full turn makes the limiting product one exactly when for every coordinate $c$,

```math
 \left(\sum_\ell k_{j\ell,c}\right)_{j=1}^J\in\mathcal L .
```

Otherwise the product vanishes. All coefficients, launch contractions and delay factors are common between the arrangements. This proves the first implication at the channel level.

**From data to relations.** Take the preparation of [Section 3](Clock.md) with $u$ on the left and $w$ on the right. An ordinary first display sign has conditional expectation
$$
 F_+(t)=\sum_{k\in S} a_k z_k^t,\quad |S|=16,\qquad z_k=e^{i\omega_k}.
$$
The coefficients are nonzero and the phases are distinct. No nonzero power of any one phase equals one. Choose one index $`k_*`$ and write $`z=z_{k_*}`$. Interpolate the polynomial

```math
 B(x)=\sum_{h=0}^{15} b_h x^h
 =\frac{1}{a_{k_*}}\prod_{k\ne k_*}\frac{x-z_k}{z-z_k}.
```

Let $Z_h$ be a fresh replica's sign at age $t+h$. Then $L(t)=\sum_h b_h Z_h$ has conditional mean exactly $z^t$. All signs are classical outcomes. The complex number is a pair of computed sums.

For a proposed $d$, use $|d_j|$ independent copies of this filter on bank $j$. Conjugate their outputs when $d_j<0$. Multiply all the results, using one for the empty product. Conditional independence makes the expected product
$$
 z^{(\sum_j d_j r_j)\cdot T}.
$$
Averaging gives exactly the indicator of membership in $\mathcal L$ in the limit. Thus any one disagreement about the relation set can be exposed by a finite choice of preparations and delays. This proves the converse.

**Scope.** These are identities of limiting distributions. No uniform number of finite trials is asserted for unbounded unknown rates. Clearing denominators gives the rational kernel, hence determines the row configuration up to a rational linear isomorphism of its span. Indeed send each linear combination of the first rows to the same combination of the second. Equal kernels make this map well defined and invertible. For a single counter the primitive two-bank relations recover every rate ratio. Multiplying all rates by the same positive integer remains invisible. No second, absolute age or preferred coordinate system has appeared.

## 2. A finite decision with nine alternatives

Use three banks $T,U,pT+qU$ with unknown $`p,q\in\{1,2,3\}`$. On each trial sample $T,U$ independently from intervals of 256 consecutive ticks with arbitrary starts. Trials are independent. Each bank can supply the same kind of delayed replicas as above. For this calculation we use a longer filter to control noise.

Choose $`k_*=(-1,0,1,0,0)`$ in the coordinate order $\sqrt6,\sqrt{2/3},-\sqrt{2/3},\sqrt{58/3},-\sqrt{58/3}$. The [script](inverse.py) uses numerical least squares to propose 128 complex weights, then rounds each component to a multiple of $2^{-36}$. It checks the actual rounded polynomial using the [outward integer intervals](clock.py) on a grid of step $2^{-192}$. Horner evaluation and the triangle inequality give

```math
 \sum_h |b_h|^2<1.13,\qquad
 \sum_{k\in S}\left|a_k B(z_k)-\mathbf 1_{k=k_*}\right|<\delta=10^{-8}.
```

It also checks $|1-z^j|>0.11$ for $1\le |j|\le32$. No optimality of the weights is assumed.

For each pair $`a,b\in\{1,2,3\}`$ multiply $a$ filters at bank one, $b$ at bank two and the conjugate of one at bank three. **Use different replicas for every factor in the same product.** Reuse prefixes across candidate decisions. Thus seven sets of preparations suffice. Conditional means differ from $z^{(a-p)T+(b-q)U}$ by at most $(1+\delta)^7-1<10^{-6}$. The correct pair has real mean above $0.999999$. A wrong pair has a nonzero difference in at least one coordinate, so a geometric sum bounds its real mean above by
$$
 \frac{2}{256\cdot0.11}+10^{-6}<0.08.
$$

At each delay average fourteen independent signs. Conditional on the counters, a filter's second absolute moment is at most $(1+\delta)^2+1.13/14$ because the independent noise variances add with squared weights. Raising this bound to the seventh power gives less than two. This bounds the unconditional variance of the real part of every product.

In a block of 256 trials vote yes if the real sample mean exceeds $1/2$. The distance to the threshold is at least $0.42$. Chebyshev's inequality bounds a wrong vote by $2/(256\cdot0.42^2)<1/20$. Use majority over thirteen independent blocks and keep the unique majority winner. Count multiple or absent winners as failures. A union bound on seven or more errors, then over nine pairs, gives
$$
 P(\text{any wrong decision})\le
 9\sum_{j=7}^{13}\binom{13}{j}20^{-j}<1/50000 .
$$
No independence between candidate decisions is used. The budget is $7\cdot128\cdot14\cdot256\cdot13=41,746,432$ individual signs.

The [synthetic demonstration](inverse.txt) samples binomial counts from the conditional sign probabilities for $p=2,q=3$. Only that pair received any yes vote, and it received all thirteen. The error bound comes from the inequalities, independently of the seed. The estimate is expensive. A strong statistical guarantee, logical identifiability and a practical apparatus are three separate questions.

[Recovery.lean](Recovery.lean) checks the calibrated finite sum identity, the order of summation, selected algebra and probability margins. The operator expansion, interpolation, interval code and probabilistic argument are available for separate review. The source, the local step and the ability to impose precise delays are supplied. Can the same information be recovered without those delays?
