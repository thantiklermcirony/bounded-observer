# What one local probe can learn about all allowed energies and momenta

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Guide](README.md) · [Generic probe in Lean](Probe.lean) · [Numerical checks](spectrum.py) · [Results](spectrum.txt) · [Two mass models](Limits.md)

The two-mass experiment begins by naming the sought particle. Can we ask where the energy and momentum spectrum lies **without** specifying a list of particles, a mass law or a preferred metric?

**Conditional result.** In the vacuum representation of [Laboratory](Laboratory.md), one suitably chosen local Hermitian contraction suffices in principle. Its translated two-point readings determine the entire closed joint translation spectrum. Moreover, every open set meeting that spectrum admits a **strictly positive witness using a bounded range of translations**. In any prescribed open set disjoint from the spectrum all such witnesses are nonpositive. Each positive result can be certified to a stated confidence under the measurement assumptions below. The required resources depend on the signal, potentially without any useful uniform bound.

The joint spectrum is a set of allowed translation frequencies in the vacuum sector. It can include continua. It does not count how many states have the same frequency, specify the interactions or cover sectors invisible to vacuum observables. For the broader operator-valued energy-momentum transfer formalism see [Alazzawi and Dybalski, §3](https://arxiv.org/pdf/1509.03997#page=10). We use scalar vacuum spectral measures here.

## 1 · A single probe with full spectral support

Let $E(S)$ be the joint projection-valued measure of the four commuting translation generators and $\Sigma$ its support. Choose a small open room strictly inside the available one. Its self-adjoint bounded observables form a real Banach space. For each rational open ball $D$ meeting $\Sigma$, consider the bounded real-linear map

$$
 B\longmapsto E(D) B\Omega .
$$

It is nonzero. Otherwise its complex span would vanish under that projection and vacuum cyclicity for the small room would give $E(D)=0$. Each kernel is a closed proper linear subspace, with dense open complement. There are only countably many balls. By Baire the simultaneous complement is dense, including in every positive norm budget around zero. [The Lean proof](Probe.lean) covers this functional-analytic step. For any such $B$ the measure of $B\Omega$ gives positive weight to every open set meeting the spectrum. This is generic in the sense of category. It assigns no probability of success to a manufactured device.

We can also arrange an arbitrarily small positive **upper budget** on the unnormalized mean energy of the probe vector. Choose an interior clock with generator $H$ and a short duration $d>0$ so translated small rooms stay inside the larger room. Replace $B$ by the weak integral

```math
 A=\int_0^d \frac{e^{-t/d}}{d(1-e^{-1})}\,\alpha_{te}(B)\,dt .
```

Here $e$ denotes the chosen clock vector in the displacement subscript. This preserves Hermiticity and locality in the larger room and does not increase the norm. On the vector $B\Omega$ the multiplier is

$$
 m(E)=\frac{1-\exp(-1+iEd)}{(1-\exp(-1))(1-iEd)} .
$$

It has no real zeros. The support is unchanged, and $|m(E)|\le3/\sqrt{1+(Ed)^2}$. Hence $`\int E\,d\mu\le9\|B\|^2/(2d)`$ for the measure $\mu$ of $A\Omega$. Choose the initial norm small enough to meet the energy budget and $`\|A\|\le1`$. This does not bound the cost of building or controlling the instrument.

## 2 · A sign test with a bounded displacement range

Choose a basis of displacements and the dual reporting coordinates $p$. Write $`F(x)=\langle A\Omega,U(x)A\Omega\rangle=\int\exp(i p(x))\,d\mu(p)`$. Any spatial minus signs are absorbed in the dual coordinates. The squared coordinate length below just draws search regions. Changing the basis changes their shapes, with the same underlying topology.

For an open ball of center $q$ and radius $r>0$, use $y=p-q$, $T=4/r$ and integer $n\ge1$. Define

```math
 K_n(y)=\left(1-\frac{\sum_j y_j^2}{r^2}\right)
 \prod_{j=1}^4 \mathrm{sinc}^{2n}(T y_j),\qquad
 W_n(q,r)=\int K_n(p-q)\,d\mu(p).
```

Use $\mathrm{sinc}(u)=\sin(u)/u$ with value one at zero. The sign gives a simple inference. **If $W_n>0$, the ball contains spectrum.** In fact $W_n$ lower-bounds the weight of that ball since the integrand is at most one inside and nonpositive outside. This direction requires no genericity of the instrument.

A finite displacement suffices despite the quadratic factor. Put $h_j=\mathrm{sinc}(Ty_j)$ and use

$$
 K_n=\prod_j h_j^{2n}
 -\frac1{32}\sum_j (1-\cos(2Ty_j))h_j^{2n-2}\prod_{k\ne j}h_k^{2n}.
$$

The formula follows from $u^2\mathrm{sinc}^2(u)=\sin^2 u$. The first term is the characteristic function of a sum of $2n$ independent uniforms on $[-T,T]$ in each coordinate. Each correction uses two fewer uniforms in coordinate $j$. The cosine adds a fair shift $\pm2T$ there. No displacement exceeds $2nT$ per coordinate.

For each trial choose the first recipe with probability $4/5$, or each of the eight other recipes with probability $1/40$. Assign a minus sign only for the four unshifted correction recipes. Measure $\mathrm{Re}(e^{-iq(x)}F(x))$ by the randomized sign and failure procedure of [Limits §3](Limits.md), replacing the clock phase by $q(x)$. Multiply the output by the recipe sign and $5/4$. Its expectation is $W_n$ and it lies in $[-5/2,5/2]$. This statement assumes access to the ordered correlation or its ideal sequential instrument implementation. Abstract membership of an operator in a spacetime room does not guarantee that the controlled operation can be applied in that order for overlapping translated rooms.

## 3 · Why the family is complete for detecting support

Let an open set meet $\Sigma$. Choose a rational ball inside the set with a spectral point at distance strictly below $r/8$ from its center. Denote the weight of this smaller concentric ball by $a$. By §1, $a>0$.

In the smaller ball every $|Ty_j|\le1/2$, so each sinc is at least $23/24$. The prefactor is at least $63/64$. Outside the radius $r$ at least one $|Ty_j|\ge2$, so its sinc has magnitude at most $1/2$. Bound the negative part of $K_n$ by the four correction terms using $0\le1-\cos\le2$ and retaining at least $2n-2$ powers of that small sinc in each term. Their total is at most $4^{-n}$. The intervening annulus contributes nonnegatively. Thus

$$
 W_n\ge \frac{63}{64}a\left(\frac{23}{24}\right)^{8n}-4^{-n}.
$$

Since $(23/24)^8>1/4$, some finite $n$ gives a strictly positive answer, even for singular spectral measures. This argument uses no particle pole or density assumption.

Consequently an open set meets $\Sigma$ **if and only if** some rational subball and some finite $n$ give $W_n>0$. The criterion concerns subballs. The test at the original center can fail even when the edge of the ball contains spectral weight. The list of open sets intersecting a closed set determines that closed set. For example, a point is in it precisely when all its neighborhoods intersect it.

## 4 · Finite settings and trials for a positive witness

Use the interior clock from §1 as first basis vector and choose three independent spatial basis vectors $b_j$ scaled so the clock plus or minus each $b_j$ is stable. This is possible by interiority, without choosing a metric. Then $|p_j|\le E$ for all coordinates, where $E$ is the clock frequency. Let $M$ be a known upper bound on $`\int E\,d\mu`$.

Use a block of 40 independent trials, 32 base trials and one for each correction recipe. Take the signed mean multiplied by $5/4$. This implements the exact weights without sampling a coin of probability $1/40$. In each uniform use one of $2^b$ midpoint bins with equal probability. Each displacement coordinate moves by at most $2nT/2^b$. The difference of complex exponentials has magnitude at most the argument change. Accounting for all absolute coefficients gives the bias bound

```math
 \epsilon_b=\frac54\,\frac{2nT}{2^b}\big(4M+\|q\|_1\big).
```

With $N$ a multiple of 40, one-sided error allowance $\alpha$ and any additional certified mean bias $\eta$, report a positive result only when the observed scaled mean exceeds

$$
 \epsilon_b+\eta+5\sqrt{\log(1/\alpha)/(2N)}.
$$

The bounded-variable estimate in [Limits §4](Limits.md) applies to independent, possibly different recipes. For the preselected test the false-positive probability is at most $\alpha$. To search over many tests, allocate summable error budgets before looking, for instance $\alpha/[k(k+1)]$ for test $k\ge1$. Repeat the countable list of candidates in a fixed schedule with increasing precision, using enough trials for the sampling allowance to tend to zero. Under ideal unbiased instruments, any strictly positive witness can then be detected with arbitrarily high probability. There is no assurance of a practical cost or an effective stopping time for a negative answer.

## 5 · The physical limit

A laboratory need not start with a table of particle names or a Euclidean physical interval to ask where the translation spectrum has support. In the ideal full-support case it also recovers the stable directions by the inequalities $p(v)\ge0$ for every detected spectral point in the reconstructed set. With the [additional geometric hypotheses](Gap.md), isolated mass shells then give invariant ratios. With no independent calibration the common scale remains free.

The inference is asymmetric. **One credible positive result can rule out a proposed empty region.** Silence might be small weight, wrong coupling, poor resolution, or an actual gap. For example a probe acting only on the first of two independent fields leaves the second in its vacuum. It can give the same correlation at every displacement for both worlds in [Limits](Limits.md). Even a full-support probe can be rescaled to make the useful weight arbitrarily small. The Baire argument grants existence and density, with no finite certification of genericity from the probe's past performance.

Finally, two independent copies of a free field of the same mass have the same joint spectral **set** as one copy. Sums of on-shell momenta do not depend on the number of labels available. The isolated one-particle branch has twice the multiplicity. The next step is to distinguish coincident modes using cross-correlations of several probes and to separate such multiplicity from unresolved nearby frequencies. Inferring why nature selects any particular content is a further problem.
