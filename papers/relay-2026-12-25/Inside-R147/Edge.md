# Which waves must share the lowest energy?

[Main paper](README.md) · [Scope of checks](Checks.md)

**R147 · Conditional result [D] · Written proof**

At a given momentum, a sharp spectral line can be very easy to read even when other states carry the same conserved quantities for less energy. The distinction matters for the common cone in R146.

## 1. A sector comparison at every momentum

Use an abelian group of additive charges, including all labels needed for the comparison. For charge $a$ let $S_a$ be the closed set of admissible momentum and energy pairs above the vacuum. Include the vacuum in $S_0$. Define $`B_a(p)=\inf\{E:(p,E)\in S_a\}`$, with value $+\infty$ if empty. Energies are nonnegative. Assume separated clusters can be combined with arbitrarily small errors in energy and momentum, so $S_a+S_b\subseteq S_{a+b}$. This is an assumption on the full spectrum being compared. A restricted detector or a truncated radiation channel may miss the very states needed here.

Then

$$
B_a(p)\le B_b(p)+B_{a-b}(0).
$$

Indeed a finite infimum belongs to the closed set. Add a cluster carrying the charge difference and zero total momentum. An arbitrarily soft sequence tending to zero momentum and energy suffices. The comparison needs no actual zero-energy particle.

The charges $h$ with $B_h(0)=B_{-h}(0)=0$ form a subgroup by addition and inversion. Within each coset the entire threshold functions coincide by applying the inequality both ways. The neutral threshold is subadditive by the same argument.

For example, if a wave of charge $b$ carries $p$, a soft partner of charge $-b$ makes a neutral cluster at that momentum in the limit. A soft charge $a$ then puts it in sector $a$. This works in each direction where the momentum-carrying wave exists. A mass gap for the partner or a failure of cluster composition can spoil the argument.

## 2. Which additional measurement would settle the slopes?

For an admissible line of energy $E_i(p)$ and charge $a_i$ set $\delta_i(p)=E_i(p)-B_{a_i}(p)$. The comparison gives

$$
E_i(p)-E_j(p)\le \delta_i(p)+B_{a_i-a_j}(0).
$$

Thus two lines in the same coset with $\delta_i(ru),\delta_j(ru)=o(r)$ must have identical first-order slopes along $u$. A measured slope excess of $c>0$ forces the higher line to lie at least $cr+o(r)$ above the shared threshold. One can refute saturation by finding a cheaper state. Establishing saturation requires a lower bound covering all competitors. Under the other matrix and completeness assumptions of R146, saturation on the required rays would replace its crossing prohibition. The threshold alone need not be quadratic.

There is a work interpretation. In a fixed momentum and charge fibre, suppose its Hamiltonian has infimum $B_a(p)$ and the line is represented by a unit vector. Allow arbitrary cyclic unitary controls in that fibre and count only the decrease in mean system energy. The supremum extractable is exactly $\delta_i$. The lower bound on energy gives one inequality. A rotation into a unit vector arbitrarily near the infimum gives the other. Even restricted controls suffice if some allowed operation recovers at least a fixed positive fraction of $\delta_i$ up to $o(r)$ costs and the best net recovery is $o(r)$. No such access follows from the ability to read a signal. A fibre calculation grants ideal control and supplies no preparation time or apparatus.

## 3. Three ways the inference can fail

* **Perfectly stable line above the threshold.** In one dimension take free bosons of charges $+1,-1$ with energies $x|p|$ and a neutral species with energy $y|p|$, where $x>y>0$. All sector thresholds equal $y|p|$ by the triangle inequality and soft charged spectators. The charged one-particle line remains exact with unit spectral weight for a source creating just that particle. At total momentum $p>0$ the charged and neutral pair has energy $x|k|+y|p-k|$. As $k$ runs negative this ranges from $yp$ to infinity and passes $xp$ at $k=-(x-y)p/(x+y)$. The free law never mixes those states. Coarse sectors here fix total charge and momentum only. Enforcing each species number in the controls removes the comparison.
* **One-sided soft charges.** Take free species of charges $1,2,-1$ with respective energies $x|p|,y|p|,m+y|p|$ and $m>0$. For $`x|p|<m`$ the first two sectors have different thresholds $x|p|$ and $y|p|$. Any negative charge costs at least $m$. Without one, total charge one requires a single species-one particle.
* **Threshold without a line.** Multiplication by $y|p|+s$ on $L^2([0,1],ds)$ at fixed $p$ has infimum $y|p|$ and no eigenvector there. Even a precisely known threshold can have zero spectral weight at the endpoint.

For precedents see [Dereziński, Meissner and Napiórkowski, Theorems 2.1 and 2.4](https://arxiv.org/pdf/1111.0787) on subadditive thresholds and parity sectors, and [Allahverdyan, Balian and Nieuwenhuizen](https://arxiv.org/abs/cond-mat/0401574) on work extraction by cyclic driving. The conditions above still need independent justification for physical record carriers.
