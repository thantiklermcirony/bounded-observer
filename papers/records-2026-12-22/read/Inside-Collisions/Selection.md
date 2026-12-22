[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Collisions/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When does keeping a local average suffice?

**The Bounded Observer · Daniel John Murray's research programme · 22 December 2026**  
[Guide](README.md) · [Lean proof](../../collection/Inside-Collisions/Contact.lean) · [Branch test](../../collection/Inside-Collisions/Junction.lean) · [Reversible gate](../../collection/Inside-Collisions/BathMove.lean) · [Enumeration](../../collection/Inside-Collisions/selection.py) · [Results](../../collection/Inside-Collisions/selection.txt)

**Question.** Two physical systems have the same equilibrium and conserve the same quantity. What demand on a reader could distinguish their motion?

Ask a reader to retain the mean of each binary sign, with no record of their joint fluctuations. Wherever two preparations give the same retained data, the next predicted means must agree. This is an exact prediction requirement for **every** initial distribution. It gives a stringent test. For a class of independent local contacts on a line, it fixes the relative rates. For a genuine three-way junction with binary pair interactions, it fails. The recovery of a line and the failure at a branch come from the same calculation.

## 1. Derive the geometry allowed by the record

Take a finite graph of signs $x_i=\pm1$, with positive equilibrium probability on every configuration. A contact at site $i$ changes only that sign. It leaves the whole equilibrium distribution invariant **even when applied alone**. This models the freedom to address contacts separately. Assume both signs can be reached for every configuration of the other sites. Write $r_+(\eta)$ for the probability to flip a positive sign given the rest $\eta$ and $r_-(\eta)$ for the reverse. A continuous-time version uses rates. Invariance within each two-state fibre gives

$$
c(\eta)=r_+(\eta)+r_-(\eta)>0,\qquad
f(\eta)=E_\pi[x_i\mid\eta]=\frac{r_-(\eta)-r_+(\eta)}{c(\eta)},
\qquad L_i x_i=c(\eta)[f(\eta)-x_i].
$$

Here $L_i=T_i-I$ per contact or the local generator per unit time. This derivation uses no preselected redraw rule.

**Lemma.** The expectation of a function on a finite binary cube is determined by all the one-site means for every preparation exactly when the function is affine in the signs. Indeed, expand in the basis of products $\chi_S=\prod_{j\in S}x_j$. For each $|S|\ge2$ the laws $2^{-N}(1\pm\chi_S)$ have identical means. Their difference measures twice the coefficient of $\chi_S$. Conversely the expectation of an affine function uses only the means.

Subtract the two possible values of $L_i x_i$ at a fixed environment. The difference is $-2c(\eta)$, so affinity forces **constant** $c_i$. Taking their average then forces $f(\eta)$ affine. These conditions also suffice. For an independently chosen schedule of contacts, the resulting finite equations for the means compose. An unobserved schedule chosen from the current configuration would require a new analysis.

### Why a larger fixed tuple size does not generally rescue this requirement

Suppose a reader keeps all products through order $r\ge1$ and the same prediction rule must remain valid after adjoining $r-1$ passive reference signs with arbitrary initial correlations. If $L_i x_i$ has a nonzero coefficient of order $d\ge2$, the change of $x_i$ times the product of those references has a coefficient of order $d+r-1>r$. Use the two parity laws in the lemma on that enlarged set of indices. Every retained product agrees and the next retained product differs. For affine drift, updating a single sign in any product of order at most $r$ preserves that bound on degree. This proves equivalence for **each finite order under this extension requirement**. Without it, or with a different encoding of correlations, there is no such general conclusion. Exact means themselves require precision. This is a bound on correlation order, with no claim of a fixed bit capacity for real numbers.

### Pairwise equilibrium

Take a binary pair model
$`\pi(x)\propto\exp(\sum_i h_i x_i+\sum_{i<j}J_{ij}x_i x_j)`$.
This is a substantive equilibrium assumption. Then $f_i=\tanh(h_i+\sum_j J_{ij}x_j)$. Consider two nonzero couplings. Set their neighbours initially to minus. At fixed remaining signs let $z>0$ be the conditional odds of a positive central sign. Turning each neighbour to plus multiplies those odds by $A=e^{4J_{ij}}$ or $B=e^{4J_{il}}$. For $F(z)=(z-1)/(z+1)$ the mixed difference is

$$
F(zAB)-F(zA)-F(zB)+F(z)=
\frac{-2z(A-1)(B-1)(ABz^2-1)}
{(z+1)(Az+1)(Bz+1)(ABz+1)} .
$$

It must vanish for an affine function. Thus $ABz^2=1$. A third nonzero neighbour multiplies $z$ by $C\ne1$, so the equality cannot hold on both faces. With exactly two neighbours it holds precisely at $h_i=0$. With zero or one neighbour the conditional mean is always affine. The [Lean algebra](../../collection/Inside-Collisions/Junction.lean) checks the identity, both-face obstruction and symmetric example.

**Classification.** Under the stated assumptions, each connected component of the graph of nonzero interactions is an isolated site, a path or a cycle. Interior sites of degree two have zero field. Degree-one sites can carry a field. The converse follows by using a constant clock at each site and the conditional mean above. For discrete contacts use a rate small enough to give legal probabilities, for example $c_i=1$. Couplings can be signed and unequal. Neither common speeds nor uniform spacing follow. Fixed external spins count as fields after conditioning.

For an equal-strength three-arm star at zero field, set $v=\tanh J$. Choose the three neighbours uniformly subject to their product being positive or negative. Use the same independent central sign in both preparations. All single-site and pair marginals agree. For a rate-one conditional redraw the new central means are opposite, with the positive-product value

$$
[\tanh(3J)-3\tanh J]/4=-2v^3/(1+3v^2).
$$

At $v=24/25$ this gives $-0.470004\ldots$ versus $+0.470004\ldots$. A reader of the three-way product can immediately see the missing datum. This result concerns an interaction graph for a particular type of record. It cannot set the dimension of physical space.

## 2. Which relative rates survive on a line?

Use the wall variables of the [earlier chain](../Inside-Comparison/Gap.md). For three consecutive signs $l,x,r$ a bit is one where adjacent signs differ. The two wall bits flip together when $x$ flips. Denote the four flip probabilities in order $00,01,10,11$ by $u,h,h,d$. Equal middle entries follow for a homogeneous, separately stationary contact. Direct substitution on the eight triples yields

$$
L x=\frac{d-u}{2}(l+r)-\frac{u+d+2h}{2}x-\frac{u+d-2h}{2}lxr.
$$

Consequently $u+d=2h$ is necessary and sufficient. [Contact.closure](../../collection/Inside-Collisions/Contact.lean) proves this using just a zero-mean preservation test in this odd drift family. The four equiprobable triples of product $+1$ are enough to force the coefficient to vanish. [The one-bit experiment](Discriminate.md) directly measures the normalized coefficient via a parity contrast.

Let the [earlier comparator](../Inside-Comparison/Potential.md) have unequal sizes $m>n\ge2$ and overlap $v=2mn/(m^2+n^2)$. Fresh sum and difference measurements conditional on readiness give independent wall bits with

$$
a=P(0)=(1+v)/2,\quad b=P(1)=(1-v)/2,\quad s=a^2+b^2=(1+v^2)/2.
$$

This requires fresh, matched instruments and an unbiased readiness filter. Product equilibrium within each parity sector gives $a^2 u=b^2 d$. The two requirements together imply the full family

```math
\boxed{(u,h,h,d)=t\,(b^2,s/2,s/2,a^2).}
```

The common multiplier $t$ remains free. The site response is $t[v(l+r)/2-sx]$. This recovers the linear Glauber response. We next derive a time unit per available contact by specifying an actual finite supply.

## 3. What fixes the fastest clock?

Give the contact two independent bath bits from the same comparator, any additional controls with zero occupation cost, and no other source or sink of occupied bits. Require conservation of the number of ones and preservation of target parity. A transition $00\to11$ needs **both** bath bits occupied. Its probability cannot exceed $b^2$. Similarly $11\to00$ is bounded by $a^2$. This bound applies also to quantum unitaries commuting with the total number and target parity on basis input with the specified bath occupations. The initial component capable of reaching the desired target has at most the stated squared norm. A bath of fewer than two such bits cannot accomplish either transition.

Thus $0\le t\le1$. Maximize the sum of the two even transition probabilities per available contact. Under mean closure the same choice maximizes the odd rate and fixes a unique target population kernel. Maximality is an additional selection principle. An upper bound alone provides no reason a physical world must attain it.

**Attainment by a reversible permutation.** If the bath pair is odd, keep both pairs. Otherwise swap the pairs when the target is even. When the target is odd and the bath even, exchange the two target entries on heads of an independent fair coin. Keep the coin. Each branch is its own inverse since its predicate survives the operation. Conditional on even bath, both target sectors redraw from their equilibrium conditional weights. The [gate proof](../../collection/Inside-Collisions/BathMove.lean) checks reversibility, parity, conservation and the probabilities. It also proves the ceiling and equality criterion given the two capacity bounds. [SharedLaw.optimum](../../collection/Inside-Collisions/SharedLaw.lean) includes the uniqueness of the maximizing population kernel within the stated class.

At equilibrium a fair draw of the new sign at an odd pair consumes entropy only if the resulting information leaves the reusable apparatus. [Resources](Resources.md) distinguishes storage, returned reserves and disposal. A fair control is a resource even at zero occupation energy. Enumerating all **768** two-pair permutations that preserve occupation and target parity gives 24 different reduced patterns. In the odd sector the probability of changing $01$ must be $i a^2+j ab+h b^2$ where $`i,h\in\{0,1\},j\in\{0,1,2\}`$. Matching $s/2$ for all biases needs half-integer coefficients on the equal-bit pairs. Thus a deterministic permutation of these four bits alone cannot implement the fastest closed rule universally. A fair coin suffices. The [enumeration](../../collection/Inside-Collisions/selection.txt) also checks four particular adjacent-size cases. Coherent mixing with a subsequent readout changes the resource model.

**What counts as a clock tick?** In the [static clock device](Clock.md) each attempt uses two fresh blank instruments. Let $R$ be each instrument's ready probability at the calibrated exposure. The effective transition probabilities per attempt are multiplied by $R^2$. Choosing one of $k-1$ adjacent pairs uniformly gives one-attempt transition matrix $`I-R^2s\,H_{\rm loss}/(k-1)`$, where $H_{\rm loss}$ is the earlier sum of negative backward generators at unit local redraw rate. Its slowest nonconstant eigenvalue within a parity sector is

$$
1-\frac{R^2}{k-1}\left[s-v\cos(\pi/k)\right].
$$

With Poisson contacts of rate one per edge, ready pairs supplied, the exponential decay rate is instead $s-v\cos(\pi/k)$. The normalizations follow from the [full spectrum](../Inside-Comparison/Gap.md). A count of logical attempts is distinct from the elapsed time of a static quantum computation.

## 4. Two ways the inference can fail

* Exchange the target with the bath whenever their parities agree. This reversible rule retains the equilibrium and the optimal even transitions. The odd rate is now $ab$, so $u+d-2h=v^2$. The two uniform triple-parity preparations differ in their mean drift by $-v^2$. This also gives an efficiency tradeoff. The extra coin can be avoided at the expense of the simple predictive record.
* Require stationarity only under the sum of contacts. On a periodic homogeneous chain take flip rates $[1-\gamma x_i x_{i-1}]/2$, $\gamma=2v/(1+v^2)$. The mean equation is directed and closes. Each site fails separate balance. To see total balance, sites with equal neighbours satisfy the local balance ratio. At sites with opposite neighbours, the incoming minus outgoing flux divided by the configuration weight is $\gamma x_i x_{i-1}$. Its sum vanishes by writing each term with the opposite-neighbour indicator as $\gamma x_i(x_{i-1}-x_{i+1})/2$ and shifting the index. See [Godrèche's directed chain](https://arxiv.org/abs/1102.0141).

The conditional classification supplies a precise route from an observer's prediction requirement to relative rates. It also identifies why simply requiring a finite observer is weaker. A bounded observer can store the missing parity, accept a biased approximation or encounter interactions outside this class.

## Literature

The linear chain is the setting of [Glauber’s original solution](https://doi.org/10.1063/1.1703954). [Sahoo and Ganguly](https://arxiv.org/abs/1401.5412) study best linear approximations for general kinetic Ising interactions. Here exact closure on every distribution and stationarity under separately addressed updates lead to the two-face criterion. For the general role of energy-conserving thermal gates see [Lostaglio, Alhambra and Perry](https://arxiv.org/abs/1607.00394). The occupation restriction here is a specific finite supply model. No assertion of priority for the classical chain or for linear closure is intended.
