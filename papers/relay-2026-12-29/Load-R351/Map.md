# Recovering a network from within

**Daniel John Murray · Bounded Observer · R351 companion · 29 December 2026 · Research draft**

[PDF](Map.pdf) · [Guide](README.md) · [Weak loads](Weak.pdf) · [Failure and recovery](Stability.md) · [Verification](Checks.md)

## 1. What an observer needs to draw a map

Imagine a panel of switches. Each switch controls one bond in a hidden network. You can choose a bond for a launch and check whether the signal returns. You can increase the strengths of one or two other bonds for the duration of a trial. Nobody tells you how many sites there are, which bonds meet, or how the network is drawn.

**Result.** For a finite simple graph with positive conductances and specified incidence dynamics, these experiments recover the endpoints of every accessible bond, up to renaming, when all bonds are accessible. Isolated sites cannot be found this way. If only a few bonds are accessible, the same test recovers how those bonds share endpoints, even with unknown fixed parts of the network attached.

The ideal result uses short-time limits. It permits unknown, unequal positive increases provided each increase is repeatable when the two controls are used together. The time coordinate may be uncalibrated. The reported probabilities may be passed through the same smooth response function with nonzero slope near certainty.

**Why three bonds?** Every pair can meet without all three sharing a site. A star and a triangle give the same three answers to the pairwise question. A ratio from the experiment tells them apart. Its value for two neighbours of the launch bond is $+1$ for a common endpoint, $-1$ for a triangle and zero for a path.

The result reconstructs incidence. Spatial dimension, a distance between sites, and the physical origin of the wave equation remain unspecified.

## 2. The quantities that survive subtraction

Let $B$ have one row $b_e$ per oriented bond, with entries $+1,-1$ at the endpoints and zero elsewhere. Let $W$ be the diagonal matrix of positive conductances, $D=W^{1/2}B$, and $L=D^\top D$. Take the Hamiltonian to have zero diagonal blocks and off-diagonal blocks $D,D^\top$ in bond then site order.

Write $p$ for the return probability at an unchanged launch bond $e$ of conductance $w$. The amplitude is real. Its even moments are

```math
m_{2j}=[(DD^\top)^j]_{ee}=w\,b_e L^{j-1} b_e^\top,\qquad j\ge1 .
```

Squaring the cosine series gives

$$
p=1-m_2t^2+
\left(\frac{m_4}{12}+\frac{m_2^2}4\right)t^4
-\left(\frac{m_6}{360}+\frac{m_2m_4}{24}\right)t^6+O(t^8).
$$

Increase the conductance of $f$ by $h_f>0$. This adds $h_f b_f^\top b_f$ to $L$. Increasing $g$ works independently. Use $\Delta_f p=p_f-p_0$, with $p_0$ the unloaded reading. Put $a=b_e b_f^\top$, $b=b_e b_g^\top$, $d=b_f b_g^\top$. The leading coefficients are

```math
\begin{aligned}
p_0-1&=-2w t^2+O(t^4),\\
\Delta_f p&=w h_f a^2 t^4/12+O(t^6),\\
p_{fg}-p_f-p_g+p_0&=-w h_f h_g abd\, t^6/180+O(t^8).
\end{aligned}
```

The last subtraction keeps just the two orders of the rank-one additions in $L^2$. All dependence on the unchanged background cancels from that coefficient. Reorienting any bond preserves the triple product.

## 3. A dimensionless test of a common endpoint

With $e$ fixed, take one unloaded curve and one for each separate addition. The limit of $\Delta_f p/(p_0-1)^2$ is $h_f a^2/(48w)$. It is nonzero exactly when $f$ touches $e$. No comparison between clocks at different launch addresses is required.

For two such neighbours take one further curve with both additions present. The joint statistic is

$$
J=\frac58\lim_{t\to0}
\frac{(p_0-1)(p_{fg}-p_f-p_g+p_0)}
{(p_f-p_0)(p_g-p_0)}=abd .
$$

Indeed $a^2=b^2=1$ for distinct neighbours in a simple graph. If all three meet at one vertex, orient them outwards there and all products are positive. If the neighbours touch opposite ends of $e$, they either have no common endpoint, giving zero, or complete a triangle. Orient the triangle cyclically to obtain three negative products.

**What can be miscalibrated?** In each set of exposures allow a common time change tending to zero through positive times. The experiment uses only simultaneous values of the curves and their limit. Also allow the same reported value $y=\phi(p)$ on all four curves, for $\phi$ twice continuously differentiable near one and $\phi'(1)\ne0$. Replace the reference one by $\phi(1)$.

The baseline and the two single differences each acquire the factor $\phi'(1)$ at leading order. For the mixed difference expand at $p_0$. Each perturbation is $O(t^4)$, so the nonlinear remainders are $O(t^8)$. The leading term of order six acquires that same factor. The factors cancel in $J$. The pair limit can change its magnitude and sign, but its zero test survives.

Changes to the clock or gain between settings can imitate a response. A zero slope at certainty also invalidates this derivation.

## 4. Building the endpoints

Here is a reconstruction from the named bonds alone. Each bond has two ends. The question is how to identify ends that belong to one site.

**First find neighbours.** For each launch bond $e$, use the pair limit from Section 3 to find the set of other named bonds meeting it. If this set is empty, add two distinct ends seen only by $e$.

**Then separate the two ends.** Choose one neighbour $f$. Put $f$ in the first group. For each other neighbour $g$, include it in that group exactly when $J=+1$. Place all remaining neighbours in the second group. Append $e$ to both groups. Each resulting set is precisely the list of named bonds incident to one end of $e$.

**Finally join matching lists.** A list with at least two distinct bonds can occur at only one site, since otherwise that pair would be parallel edges. Merge equal such lists. Never merge singleton lists. Each bond now belongs to exactly two sites, restoring the incidence of the named subgraph. The construction also handles a component consisting of just one bond. A site with no named incident bond leaves no endpoint in these lists.

For $m$ named bonds the construction needs at most $m^2+m\max(0,m-2)$ curves. This counts settings. Estimating an entire short-time curve is a separate cost. If every bond is named and the detector slope and time scale are common across launches, the initial losses also give all conductance ratios.

The classical line-graph problem goes back to [Whitney](https://doi.org/10.2307/2371086). Here the controlled triple supplies extra evidence for grouping the actual edge labels. [Burgarth and Maruyama](https://arxiv.org/abs/0903.0612) study a different inverse problem under restricted access with known coupling topology. No priority claim is made.

## 5. If the two controls always move together

The earlier four-site experiment suggests a second version. Only one launch bond is needed. For this version the two loads must be equal. Put $p_j$ for the return when both other conductances increase by $jh$ with $h>0$. Use forward differences in $j$ at zero. Define $k=a^2+b^2$ and $\ell=2k+2abd$.

For $k>0$ the three settings $j=0,1,2$ give

$$
R=\frac54\lim_{t\to0}\frac{(p_0-1)\Delta^2p}{(\Delta p)^2}
=\frac{2\ell}{k^2}.
$$

Indeed $\Delta p$ begins with $`whk\,t^4/12`$. The second difference begins with $`-wh^2\ell\,t^6/180`$ since $\ell=b_e A^2 b_e^\top$ for $A=b_f^\top b_f+b_g^\top b_g$. This gives the integer values one for a triangle, two for a middle launch on a path, three for a star and four for an end launch on a path. No prior estimate of the fixed weights or of $h$ is needed.

In a larger graph an isolated loaded bond can also give four. Adding setting three resolves that case. In the eighth-order probability coefficient only $m_8/20160$ can be cubic in the additions. Thus

$$
\frac{35}{72}\lim_{t\to0}\frac{(p_0-1)^2\Delta^3p}{(\Delta p)^3}
=\frac{b_e A^3 b_e^\top}{k^3}=\frac{(4+d^2)k+8abd}{k^3}.
$$

When $k=1$ this gives five for a path and four for a disjoint loaded bond. If $k=0$ these ratios are outside their domain. Unequal increments can spoil both formulas. For such controls use the separate interventions of Section 3.

## 6. Finite data in place of exact derivatives

The ideal ratios ask for very small differences. A finite alternative is possible under stronger assumptions. Use calibrated probabilities and times. Suppose every Hamiltonian in the measurements has norm at most $\Lambda$. Take a known step $\tau$ with $\Lambda\tau<\pi/2$.

In a spectral decomposition the return amplitude is a convex mixture of phases. The probability is therefore a convex mixture of cosines of frequency differences $|\omega|\le 2\Lambda$. We estimate the coefficient of $t^{2r}$ from values at $0,\tau,\ldots,L_\ast\tau$.

For each frequency put $x=\sin^2(\omega\tau/2)\le q<1$. Then

$$
\frac{(-1)^r\omega^{2r}}{(2r)!}
=\frac{(-1)^r(2/\tau)^{2r}}{(2r)!}
\left(\arcsin\sqrt{x}\right)^{2r}.
$$

The series in $x$ has nonnegative coefficients before the common prefactor, from the binomial expansion of the derivative of arcsine. They sum to $(\pi/2)^{2r}$ at one. Truncate at degree $L_\ast$. Each $x^j$ expands in cosines up to index $j$ with absolute coefficients summing to one. This follows by expanding $(2-e^{i\omega\tau}-e^{-i\omega\tau})^j/4^j$. Their signs alternate with frequency index.

If every measured probability is within $\nu$ of truth, convexity gives the uniform coefficient error bound

$$
E_r=\frac{(\pi/\tau)^{2r}}{(2r)!}\left(\nu+q^{L_\ast+1}\right).
$$

The two pieces pay for sampling error and series truncation. The coefficients of the resulting estimator are explicit in the accompanying code.

## 7. One numerical budget, including its cost

Assume every launch conductance and every applied increase is at least one. For the fourth-order pair difference, distinguish zero from at least $1/12$ with threshold $1/24$. For the sixth-order mixed difference, distinguish zero from either sign of a coefficient of magnitude at least $1/180$. The sign is the negative of the desired product. Use thresholds $\pm1/360$.

For example choose $\Lambda=3$, $\tau=1/3$, $q=0.71$, $L_\ast=48$ and $\nu=5\times10^{-7}$. Here $\sin^2(1)<0.71$. Direct rational upper bounds using $\pi<22/7$ give

$$
2E_2<0.000364<1/24,\qquad 4E_3<0.002153<1/360 .
$$

Hence 49 time values per setting suffice under these assumptions. Every loaded four-site complete graph of the unit experiment is within the stated frequency bound. Larger graphs require parameters appropriate to their own frequencies and weights.

The probability tolerance is severe. With independent binary trials a sufficient sample size for one entry at one percent error risk, from the two-sided [Hoeffding inequality](https://doi.org/10.1080/01621459.1963.10500830), is about $1.06\times10^{13}$ trials. Controlling all entries by a union bound costs more. This is a conservative sufficient budget. It gives no lower bound on the number of trials a better method might use.

The finite calculation uses calibrated noiseless evolution and an absolute bound on each estimated probability. It does not inherit the unknown nonlinear detector or arbitrary reparametrization from Section 3. The two routes spend different resources.

## 8. What the map means

**What was recovered.** The exact calculation returned the nonisolated incidence of every labelled simple graph on one to five vertices, including disconnected cases. It used heterogeneous additions and weights, changes of orientation and a nonlinear detector. The ratio calculation separately checked 3,270 eligible triples. The finite filter recovered all tested signs on the four-site graph after rounding probabilities to six decimal places.

**What would break the inference?** The controls must implement independent additions without changing the launch or the other background parameters. Two parallel edges can share both endpoints. Hidden ports may be physically inaccessible. A detector whose response changes with the setting can generate an apparent correlation. No limit in the proof protects against an arbitrary systematic bias.

**What changed in the programme?** The observer is given names for operations. From their effects it can determine which of them act at the same place, in the precise sense of an endpoint of this graph. No ruler, spatial origin, embedding dimension or orientation is supplied. A drawn network is one representation of the measured incidence.

The model still assumes that a bond is an incidence difference and that evolution follows the specified Hamiltonian. Recovering the endpoints in this model cannot establish that nature is a graph. A stronger derivation would have to explain why these interventions are available and why alternative dynamics cannot produce the same records.

**Test beyond the calculation.** Conceal the incidence, fix the admissible interventions independently of the answers and compare the reconstructed endpoint lists with a separate inspection. Report undetermined pairs, calibration failures and false identifications. The work here contains synthetic calculations and conditional proofs. There has been no such independent hardware test.
