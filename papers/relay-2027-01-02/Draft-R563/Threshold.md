# Three records separate at a calculable stack height

**R563 · The original R560 whole determinant · Written proof for review**  
[Model and scalar chart](../Draft-R560/Microscopic.md) · [Pair estimates](../Draft-R560/Crossover.md) · [Checks](threshold.py) · [Output](threshold.txt) · [Readout](Response.md)

## Result and predictions

Take exactly the two-site five-door ensemble of R560, product Haar reference measure, $q=3$, $r=5$, $b=1/2$, spin size two, the original unmarked tables, one copy of the whole open determinant and the six-step ring S. Its density is proportional to $e^{-\beta S}|\det W_L|$. Fix the fifth door to identity. Let $L/\log_2\beta\to\alpha$ with $0\le\alpha<1/4$. The assertion concerns this joint limit with integer $L\ge1$.

There is a threshold $`\alpha_*`$ defined by a compact variational problem below, with

```math
 0.01485752 < \alpha_* < 0.01498241 .
```

| Limit | Relative doors | Limiting law of $\beta S$ | Scale of waiting for the observer |
|---|---|---|---|
| $`\alpha<\alpha_*`$ | All approach scalar matrices | Gamma, shape 8, rate 1 | $\sqrt\beta$ |
| $`\alpha_*<\alpha<1/4`$ | Near commuting triples of joint eigenvalues with positive separation | Gamma, shape 9, rate 1 | $\beta$ |

At $`L=\alpha_*\log_2\beta+O(1)`$ the first row still applies. A ratio limit alone at equality provably permits either row. Waiting refers to the [specified reader](Inside.md) with all five doors and gate rates fixed positive. Below the time scale by a vanishing ratio, its occupation tends to zero. Above it by a diverging ratio, occupation tends to $m/(m+3)$. The separated phase retains three distinct records in its limiting commuting geometry. Arbitrarily small generic transverse errors still defeat an **exact** common alphabet at every finite temperature.

[Lean](Threshold.lean) verifies scalar inequalities used below, including the row product estimate and intermediate collision bound. The matrix and probability arguments are written proofs. For the quartic integral we use [Austing and Wheater](https://arxiv.org/abs/hep-th/0101071). Related work includes [weak coupling in single-site adjoint models](https://arxiv.org/abs/1305.1279). No priority claim is made.

The table concerns an equilibrium distribution of frozen networks. No phase transition has been measured. Neither the integer three nor the tables or the layer law are derived here. A single extra layer corresponds to an enormous change in $\beta$ on the threshold curve. This limit does not give a practical finite-size operating point.

## 1. Periodic growth and the price of an open end

Use natural logarithms except where marked. At commuting doors, a color has four phases $x_a\in\mathbb T^4$, with fifth phase zero. Each ordered pair of colors gives the [R560 sector](../Draft-R560/Crossover.md) with phase difference $\theta=x_a-x_b$. Its per-layer symbol for the **periodic** comparison is

```math
 A(\theta,z)=\begin{pmatrix}B-zI&C\\-C^\dagger&B-\bar z I\end{pmatrix},\qquad
 g(\theta)=\int_0^{2\pi}\log|\det A(\theta,e^{it})|\,\frac{dt}{2\pi}.
```

Here $B,C$ are the four-by-four matrices in R560 §1. The inverse bound in R560 §3 away from zero applies also to a scalar shift z of modulus one. At zero the low and high values are $1/2$ and $10.5$, a positive distance from the circle. Thus the symbol is uniformly invertible by compactness and g is real analytic. Replacing the integral by the L-point circular sum gives log determinant $Lg+O(1)$ uniformly by bounded first derivative. The periodic and open matrices differ by bounded rank and norm. On compact sets away from zero both inverses are uniformly bounded, so factoring either out and applying the finite-rank determinant bound gives for the **open** sector

$$
 \log|\det W_L(\theta)|=L g(\theta)+O(1).
$$

The upper bound continues uniformly through zero by factoring out the periodic matrix. At coincidence the open log determinant is exactly $L f_0$, where

$$
 f_0=4\log(5.25),\qquad g(0)=4\log(10.5)=f_0+4\log 2.
$$

Near zero a more useful upper estimate follows by factoring out the open zero sector. By R560 §4 its inverse is a uniformly bounded term plus rank four of norm $O(2^L)$. First factor out the bounded perturbation, then estimate the rank-four determinant. This gives

$$
 \log|\det W_L(\theta)|\le L f_0+C L|\theta|+4\log(1+C 2^L|\theta|).
$$

The inverse is uniformly $O(2^L)$ for all phases. For $|\theta|\le c2^{-L}$ use a Neumann series at zero with sufficiently small c. Outside that range use the $O(1/|\theta|)$ estimate away from coincidence. Consequently perturbing any commuting tuple in norm by $\rho$ changes its log determinant by $O(L2^L\rho)$ whenever $2^L\rho$ is small. This estimate works on the full matrix via the direct sum over ordered sectors and the layer-independent Lipschitz bound on its entries in operator norm.

## 2. A compact variational threshold with analytic bounds

Define

```math
 H(x)=\sum_{a\ne b}[g(x_a-x_b)-f_0],\qquad
 H_*=\max_{x\in(\mathbb T^4)^3}H(x),\qquad
 \alpha_*=\frac{\log 2}{H_*}.
```

For $a>11$ put $J(a)=(a+\sqrt{a^2-121})/2$. The mean of $\log(a-11\cos t)$ is $\log J(a)$ by factoring out $J(a)$ and integrating the log of a squared modulus with its zero outside the circle. Set

$$
 g_{\rm hi}=4\log J(37.5),\qquad
 g_{\rm test}=2\log[J(31.25)J(43.75)].
$$

**Upper bound.** Write $p=|\sum_j e^{i\theta_j}|$ including the fifth phase. Rotate the site basis as in R560 §3. In the two site combinations B has eigenvalues $5.5\pm p$. Each row of C and of its adjoint has squared norm $(25-p^2)/4$ from the real Clifford table identity applied to real and imaginary phase parts. For $c=\cos t$, the eight rows of A therefore have squared norms

$$
 37.5-11c+0.75p^2\ \pm\ 2(5.5-c)p
$$

four of each. Hadamard bounds the log modulus by twice the log of their two-value product. That product decreases in $p^2$ on $[0,25]$ since its derivative is at most $1.5(56.25-11c)-4(5.5-c)^2<0$ on $[-1,1]$. This gives $g\le g_{\rm hi}$.

**Lower witness.** Choose the colors $0,v,2v$ with $v=(2\pi/5)(1,2,3,4)$. Each difference gives all five fifth roots. Thus $p=0$ and $B=5.5I$. The real and imaginary coefficient vectors are orthogonal with equal squared length $5/2$ and zero sum. Their Clifford images X,Y each have squared norm $25/8$ as scaled unitaries. The normalized $X^\dagger Y$ is skew Hermitian, traceless by the displayed R560 quaternion basis, and unitary. It has eigenvalues $i,-i$. Hence each $X\pm iY$ has squared singular values $0,12.5$. The symbol determinant reduces to $\det(|5.5-z|^2 I+C^\dagger C)$, which yields $g_{\rm test}$ exactly.

It follows that

```math
 6(g_{\rm test}-f_0)\le H_*\le6(g_{\rm hi}-f_0).
```

These inequalities give the bracket above. **All maximizers have distinct colors.** A coincidence costs at least two ordered terms at $g(0)$, and $4g_{\rm hi}+2g(0)<6g_{\rm test}$. By compactness the maximizing set has a positive separation floor. No exact optimizer is assumed.

## 3. Exhausting the collision scales

Set $s=\beta^{-1/4}$, $t=s^2$, and $u=\log\beta$. The complement of $S\le u^2/\beta$ has negligible unnormalized weight relative to every power of $\beta$, since the bounded per-layer norm gives at most exponential growth in L. In the finite Hermitian logarithm charts of R560 all pair commutators then have norm $O(ut)$. Use the maximum traceless Frobenius norm of the four logarithms as radius R. It is comparable to distance to the scalar locus up to fixed chart constants, by the uniform chord-to-angle comparison. Scalar parts and orientations have bounded volume.

Here is the needed three-color version of [the multiscale argument](Phase.md). If $R\le s$ the volume is $O(s^{32})=O(\beta^{-8})$. Otherwise split at a largest eigenvalue gap of a largest traceless matrix. It is at least a constant times R. This gives one line and a plane. In dyadic R bins the four relative block centers cost $O(R^4)$ in volume. The rotating plane gives a Jacobian at most $C R^4$ from the two complex cross-block eigenvalue differences. The other three off-blocks have twelve real entries of size $O(ut/R)$ by the commutator equation. The resulting factor is at most $C u^{12}t^{12}R^{-4}$. The compressed plane commutators are $O((u+u^2)t)$, including products of off-block errors. The plane itself contributes at most $t^6$ times a power of $\log\beta$. Indeed below s it has twelve traceless coordinates. Above s its analogous two-color split at radius r costs $O(r^2 r^4(t/r)^6)$ times a polynomial in u per bin. Summing dyadic bins is harmless for powers. This gives, for $R>s$,

$$
 {\rm volume\ per\ bin}\ \le\ C(\log\beta)^C\beta^{-9}R^{-4}.
$$

The Jacobians here use only the relative orientations of the split subspaces. Within each child one retains the entire Hermitian block. Setting small blocks to their scalars and deleting the indicated off-blocks produces a simultaneous diagonal approximation at error $O(s(\log\beta)^C)$. Since $\alpha<1/4$, §1 allows its use in the determinant with uniform log error $o(1)$. The ring action itself is kept on the original matrices.

Compare with the scalar reference size $Z_s=\beta^{-8}\exp(9Lf_0)$. A fixed scaled box about the scalar locus realizes at least a constant times this size by the quartic bound, positive density and §1. A compact regular separated patch has volume scale $\beta^{-9}$ by the eighteen normal coordinates of R560 §4. Its determinant is $\exp(9Lf_0+L H(x)+O(1))$ within bounded scaled normal distance by §1. Small fixed patches arbitrarily close to a maximizer therefore attain relative power arbitrarily close to $`-1+\alpha H_*/\log 2`$.

For an upper bound consider any sequence of bins and pass to subsequences. At radii bounded below, §1 gives at most that same relative power, using the periodic upper estimate for all six off-diagonal sectors even for an incipient collision. At $R\to0$ with $-\log R/\log\beta\to\gamma\in[0,1/4]$, the near-zero bound instead gives relative power at most

$$
 -1+4\gamma+24\max(\alpha-\gamma,0).
$$

The function is convex. Its endpoint values are $-1+24\alpha$ and zero. The former is strictly below $`-1+\alpha H_*/\log 2`$ for $\alpha>0$. At $\alpha=0$ both large-radius bounds are negative. Bin counts and all polylogarithmic losses are subpower. This proves

```math
 \lim\frac{\log(Z/Z_s)}{\log\beta}=\max(0,-1+\alpha H_*/\log 2).
```

In particular, above threshold weight concentrates on separated configurations approaching the maximizing set. Outside any neighborhood of the maximizing set, the diagonal approximations also stay outside a slightly smaller neighborhood for large enough β. Thus the upper bound there uses a strictly smaller maximum by compactness. Below threshold, choose $\alpha<\gamma_0<1/4$. Outside $R\le\beta^{-\gamma_0}$ the relative exponent is strictly negative. Inside, comparison with the exact open scalar matrix gives determinant ratio $1+o(1)$ uniformly. Hence the rescaled R560 scalar law and shape 8 apply.

**Bounded displacement at equality.** The same strict losses apply outside the scalar window and a compact separated neighborhood of the maximizers. There the normal Gaussian volume bound removes the polylogarithmic loss. On a fixed regular tube the normal cost is bounded below by a constant times squared normal distance. Up to normal distance $O(t\log\beta)$ the determinant differs by a factor $1+o(1)$ from its value at the foot. Beyond it the tail is negligible. The separated contribution relative to $Z_s$ is at most a constant times the integral of $`\exp(L(H-H_*))`$ over a fixed compact set of tangential variables. H is real analytic and nonconstant, so its maximizing level has Lebesgue measure zero. Dominated convergence proves the assertion.

**Why a ratio alone does not decide equality.** Take a maximizing triple and remove a common translation by fixing its first color. There remain eight real phase coordinates. The smooth function H is at least $`H_*-C/L`$ on a ball of radius $L^{-1/2}$ about that point by Taylor expansion. Keep a fixed patch of common translations and rotations and a bounded scaled normal box. Uniform open determinant control and positive regular volume give a contribution relative to the scalar reference of at least

```math
 c L^{-4}\exp(H_*[L-\alpha_*\log_2\beta]).
```

Hence displacements at least $`(4+\epsilon)\log L/H_*`$ for fixed positive $\epsilon$ suffice for separation at the same limiting ratio. The scalar window still costs only $O(Z_s)$ and the remaining region outside the two neighborhoods is power suppressed. Here $4$ is sufficient. The exact crossover within this logarithmic window would require the local geometry of the maximizing set.

## 4. Two checks using the same reader

Above threshold, on that compact separated neighborhood the conditional normal variables divided by t have a uniform Gaussian limit with density proportional to the exponential of minus the positive quadratic part of the ring. This follows by Taylor expansion, the determinant estimate just given and Gaussian domination. The limiting covariance varies continuously with the foot. There are $3\binom32=9$ complex normal directions, so $\beta S$ tends to Gamma with shape 9 and rate one. This result needs no limiting distribution of the tangential maximizers. Below threshold the quartic law of R560 gives shape 8. [The seven-step response](Response.md) reads exactly this ring variable after rescaling and summing ten conditional probabilities.

To bound the longer wait, choose coordinates at the regular commuting foot. Let B be identity at s, zero at the bank, and the projector onto the span of diagonal matrix vectors in **both** pairs at the two ordinary sites. It contains e and is killed by the readout projector, since diagonal matrices commute. All pulses at the foot preserve B. On a bounded normal box the changes of B under pulses are $O(t)$ in norm. The leakage estimate of Response §2 yields $p_k\le C k t^2$.

For the other direction repeat the gap argument of Response §3. In converging regular coordinates write $U_i=D_i+tK_i+o(t)$, with diagonal foot matrices $D_i$ allowed to vary along the sequence. The fifth door is identity. Suppose a unit traceless field has energy $o(t^2)$. Its ordinary blocks agree to $o(t)$ and commute with each $U_i$ on the first carrier to $o(t)$. The limiting block is diagonal on that carrier with entries $X_a$ on the other factors. The off-diagonal blocks of the fields are $O(t)$ by joint separation. Passing to a subsequence and writing $Z_{ab}$ for their limits after division by t, the off-diagonal equations read

```math
 (D_{i,a}-D_{i,b}) Z_{ab}+(K_i)_{ab}(X_b-X_a)=0
```

using limiting coefficients. For each pair the vector of entries $`(K_i)_{ab}`$ is almost surely not proportional to the vector of diagonal differences. Proportionality is precisely an infinitesimal simultaneous conjugation on that pair. The opposite entry is then fixed by unitarity. The remaining three complex transverse directions have a nonsingular Gaussian law. Thus all $X_a$ agree. Pair exchange, launch and readout then force a constant scalar as before, a contradiction.

Compact subsets with bounded normals and positive distance from the exceptional linear spaces have arbitrarily high conditional probability uniformly over the compact separated base, by uniform Gaussian bounds. The subsequence proof gives a uniform gap lower bound $c t^2$ there. This proves the second waiting-time scale. The first follows directly from Response. The [numeric checks](threshold.txt) use the original matrices and smaller link commutator gaps on fixed expanding or shrinking perturbations. They do not simulate an equilibrium transition or verify the entire spectral proof.
