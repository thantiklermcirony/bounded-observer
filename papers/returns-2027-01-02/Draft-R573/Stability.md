# How many readings recover a period metric?

**R573 · Conditional stability and a stopping rule.** A known winding diagram and a particular Gaussian experiment suffice to estimate the period Gram matrix. In three dimensions six scalar settings determine the population answer. Four dimensions need ten. One extra setting checks a relation that a fitted matrix must satisfy. A calibrated error in the detector can leave different metrics indistinguishable forever.

## 1. What has to be measured

Orient each edge of a finite connected quotient once. Let $D$ be the edge difference matrix after pinning one vertex, $h$ the matrix of integer winding rows and $W$ the diagonal matrix of positive conductances. Loops and parallel edges retain separate rows. Assume the cycle windings span $\mathbb R^d$. Define

```math
 t^\top H t=\min_v \|Dv+ht\|_W^2,\qquad
 \|a\|_W^2=a^\top W a .
```

This gives $H>0$ since a periodic difference cannot cancel a nonzero winding around every cycle. For the geometric interpretation assume fixed Euclidean Voronoi conductances, the harmonic placement and the isotropic moment of [R572, Contour §3](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/scales-2027-01-02/Draft-R572/Contour.md). If $G$ is the period Gram matrix and $V=\sqrt{\det G}$ then $H=VG^{-1}$. Indeed in fractional coordinates the harmonic displacements realize the minimum. Mapping their weighted second moment to physical coordinates gives $VI$.

**Free jumps.** Allow the lifted scalar at $(i,k)$ to be $v_i+k^\top z$, with a *random* vector of jumps $z$. Assume a joint density in ordinary pinned coordinates proportional to

```math
 \exp\!\left(-\frac{\kappa}{2}\|Dv+hz\|_W^2\right),\qquad \kappa>0.
```

This boundary operation is an **additional assumption**. An ordinary periodic scalar has zero jump across full periods. Completing the square in $v$ leaves $z$ centered Gaussian with covariance $C=\kappa^{-1}H^{-1}$. Only one linear combination of the $d$ jumps needs to be read on each draw. For $d>2$,

$$
 \boxed{G=\kappa^{-2/(d-2)}(\det C)^{-1/(d-2)}C.}
\tag{1}
$$

This follows from $\det H=V^{d-2}$. Unknown overall coupling leaves an undetermined scale. At $d=2$ even known coupling loses the scale.

**An equivalent cut experiment.** Choose vertex lifts so a spanning tree has zero winding. For each edge carrying a nonzero winding replace its head by a fresh leaf. Retain the difference $g_e$ between the leaf and the original head. Write $J$ for the inclusion of these coordinates into the full edge list and $U$ for their winding rows, so $h=JU$. In the cut graph with the **same conductances**, use the ordinary pinned Gaussian with energy $`\|Dv+Jg\|_W^2`$ and coupling $\kappa$. Its covariance $S$ for $g$ is positive definite because the tree remains. Gaussian elimination gives $`g^\top S^{-1}g=\kappa\min_v\|Dv+Jg\|_W^2`$. Restrict the resulting quadratic form to $g=Uz$. Thus

$$
 C=(U^\top S^{-1}U)^{-1},\qquad
 t^\top C t=\min_{U^\top y=t}y^\top S y .
\tag{2}
$$

The minimizer is $S^{-1}UCt$. This is the minimum-energy principle behind [network reduction](https://arxiv.org/abs/1102.2950). A relative matrix bound $aS_0\preceq S\preceq bS_0$ passes unchanged to $aC_0\preceq C\preceq bC_0$ by taking minima. No separate edge estimates enter. Cutting must keep the given weights. Recomputing a new Voronoi geometry after cutting changes the experiment. The cut route may require many more settings to estimate $S$.

## 2. From binary counts to a simultaneous uncertainty region

For one fresh draw per trial let a detector click with ideal conditional probability $`(1+\eta\cos(s\,t^\top z))/2`$. Gain $s>0$ and visibility $0<\eta\le1$ are calibrated. The Gaussian characteristic function gives the nominal click rate

$$
 p_t=\frac{1+\eta\exp(-s^2 v_t/2)}{2},\qquad v_t=t^\top Ct .
$$

Allow the actual mean of each independent binary reading to differ from $p_t$ by at most $\rho$. For $m$ settings with $n$ trials each, choose $u>0$ such that $2m\exp(-2nu^2)\le\alpha$. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound give simultaneous coverage of at least $1-\alpha$. From each observed fraction $f_t$ form

$$
 [l_t,r_t]=\frac{2f_t-1+[-2(u+\rho),2(u+\rho)]}{\eta}\ \cap\ [0,1].
$$

On the coverage event the true exponential lies in this interval. For a nonzero probe reject the joint model if the interval misses $(0,1)$. If it touches 0 or 1, this conservative procedure reports unresolved and can change the gain. Otherwise

$$
 -2\log(r_t)/s^2\ \le v_t\le\ -2\log(l_t)/s^2 .
\tag{3}
$$

Use $e_i$ and $e_i+e_j$ for $`i<j`$. The covariance is linear in the $d(d+1)/2$ variances since $C_{ij}=(v_{i+j}-v_i-v_j)/2$. The extra probe $e_1-e_2$ must satisfy $v_{1-2}+v_{1+2}=2(v_1+v_2)$. Disjoint intervals for the two sides reject the combined premises. A disagreement could arise from the sampling law, detector calibration or geometry. Agreement alone cannot identify the physical mechanism.

Let $C_0$ use the interval midpoints. Check $C_0>0$ and, at every corner of the variance box, check

```math
 aC_0\preceq C_{\rm corner}\preceq bC_0,\qquad 0<a\le b.
```

By convexity these inequalities hold throughout the box. The corner test is exact for this box and tests at most 1,024 corners for $d=4$. Failure to certify a positive lower bound leaves this procedure unresolved. The same procedure on cut differences can supply the premise of (2).

## 3. Metric error and the stopping decision

Let $G_0$ be (1) evaluated at $C_0$. For fixed calibrated $\kappa$ the sharp bounds from the relative covariance interval alone are

$$
 \boxed{\left(\frac{a^{d-3}}{b^{d-1}}\right)^{1/(d-2)}G_0
 \preceq G\preceq
 \left(\frac{b^{d-3}}{a^{d-1}}\right)^{1/(d-2)}G_0 .}
\tag{4}
$$

Indeed each eigenvalue $r_i$ of $C_0^{-1/2} C C_0^{-1/2}$ lies in $[a,b]$. The corresponding relative Gram eigenvalue is $r_i^{(d-3)/(d-2)}\prod_{j\ne i} r_j^{-1/(d-2)}$. Taking one endpoint for $r_i$ and the opposite endpoint for every other eigenvalue attains each bound. This statement concerns the matrix interval. The original counts can constrain the answer further.

Call the multipliers $L,U$. Every period length is between $\sqrt L$ and $\sqrt U$ times its estimate, simultaneously. Stop when $\sqrt{U/L}$ meets the chosen tolerance. A separately determined period metric outside the band contradicts the combined premises at the stated error level. For repeated looks use fresh batches, choose settings before each batch and allocate failure probability $\alpha/[j(j+1)]$ to batch $j\ge1$. The total probability of a false exclusion stays at most $\alpha$ even with adaptive stopping.

## 4. Two exact limits

**Too few settings.** For a fixed list of fewer than $d(d+1)/2$ single-projection settings on separate draws, some nonzero symmetric $T$ satisfies $t^\top Tt=0$ in every measured direction. For sufficiently small $\epsilon>0$, $C\pm\epsilon T$ are both positive definite and give identical click laws at all gains on this list. Equation (1) gives different metrics. Small period perturbations of a strictly Delaunay example preserve its incidence pattern by the strict empty-sphere inequalities and local finiteness. This lower bound assumes no further prior metric constraints. Joint readings on one draw have a different information budget.

**A detector floor.** Compare $C$ and $rC$ with $r>1$. Allow the bias to vary by setting within the stated bound. Across *all* gains and probes the largest separation of the nominal rates is

$$
 \frac{\eta}{2}\max_{x\ge0}(e^{-x}-e^{-rx})
 =\frac{\eta}{2}(1-1/r)r^{-1/(r-1)} .
$$

The maximum occurs at $x=\log(r)/(r-1)$. If this separation is at most $2\rho$, midpoint rates are admissible in both worlds at every setting, including adaptive choices. No number of repetitions can distinguish them uniformly. Above that threshold some setting separates their admissible rates. Their metric ratio is $r^{-2/(d-2)}$.

## 5. Reproduction

Run `python stability.py` with NumPy and SciPy. The [script](stability.py) computes Voronoi facets of two synthetic lattices, checks both experiments and simulates aggregate binomial counts with alternating biases. It uses $50{,}000{,}000$ trials per setting, $\eta=0.98$, $\rho=1/20{,}000$, $u=3/10{,}000$, gains $7/5$ in 3D and $11/5$ in 4D. Each example has failure bound below 1%. These are synthetic counts at a large measurement budget.

The [transcript](stability.txt) gives covariance radii $0.021$ and $0.047$. Rounding outwards, (4) gives Gram bands $[0.95928,1.04337]$ and $[0.91122,1.09986]$ times the fitted matrices. For the recorded counts the logarithm bounds use a rational series with a geometric remainder. Integer Schur complements certify all corner inequalities after floating point proposes a radius. Geometry, simulated draws and displayed decimal estimates use floating point. A changed holdout count fails the test in both examples. The work combines standard Gaussian, network and concentration arguments. It makes no claim of priority or physical confirmation.
