# How much of the world can a moving clock carry?

**Daniel John Murray · Bounded Observer · R180 · Main physics working paper**

[Guide](README.md) · [Continuum inverse problem](Readout.md) · [Calculations](limit.py) · [Transcript](limit.txt) · [Formal scope](Checks.md)

In R179 the same derivative coupling changes both a clock's momentum and the speed of the waves around it. A moving clock could detect a classically quiet field. The derivation retained a finite set of oscillators. What happens if the observer cannot choose which waves exist?

**Result.** In this model the clock keeps a nonzero inverse inertia precisely when the sum of couplings weighted by the vacuum frequencies is finite. A coupling bounded below by one positive constant along an unbounded sequence of frequencies freezes the clock at bounded momentum. Even adaptive experiments lose the ability to distinguish two divergent spectra in bounded total time. An independent reference can still detect that the clock stopped responding.

With cutoff-dependent couplings there are more possibilities. Many sufficiently weak high modes can leave a finite extra inertia. Individual contributions at ever higher frequencies can instead leave a response which no single extra inertia reproduces in the presence of surviving finite modes. Sections 4–6 classify these possibilities. [Readout](Readout.md) studies what an observer can recover.

## 1. Law and access

Use $\hbar=1$. In a static region take one homogeneous scalar coordinate $T$ with bare inertia $M>0$, and real normal modes with positive frequencies $k_i$, derivative couplings $b_i\ge0$ and canonical momenta $P_i$. At finite cutoff the matter Lagrangian is

$$
 L=\tfrac M2\dot T^2+\tfrac12\sum_i[(1+b_i\dot T^2)\dot Q_i^2-k_i^2Q_i^2].
$$

The label counts each real degree of freedom once. Assume $k_i\ge k_{\min}>0$ and only finitely many below each finite frequency. No Euclidean grid is needed. This is a gapped compact model, with no thermodynamic limit assumed.

At conserved clock momentum $p$, eliminate the hidden velocities at fixed clock velocity $v$. Completing their kinetic squares and maximizing the remaining expression gives the R179 Hamiltonian $H_0+D_p$, where $H_0=\sum k_i N_i$ is the free excitation operator with its common rest vacuum constant removed. The clock contribution is a momentum multiplier

$$
 D_p=\max_v\left[pv-\tfrac12 Mv^2
             -\tfrac12\sum_i\frac{b_i v^2 P_i^2}{1+b_i v^2}\right].       \tag{1}
$$

The common subtraction does not remove any speed dependence. The gravitational source would require a separate prescription. The maximum is a choice of convex energy if the classical velocity has several branches. The region $|p|\sqrt{\max_i b_i}<2M$ needs no such choice. Indeed take $p>0$, $f(v)=v(M+\sum b_iP_i^2/(1+b_i v^2)^2)$. At each root $f(v)=p$, setting $x=b_{\max}v^2$ gives

$$
 f'(v)/M\ge1+(p/(Mv)-1)(1-3x)/(1+x).
$$

If $x>1/3$, positivity follows from $p\sqrt{b_{\max}}/M<4x^{3/2}/(3x-1)$, whose right side has minimum 2. Otherwise positivity is immediate. Every root crosses upward, hence is unique. The negative case follows by symmetry. Outside this region our results use (1), including the global estimates in [Cost](Cost.md).

In the free vacuum sector, momentum space is a product Gaussian space with $`P_i=\sqrt{k_i/2}\,Z_i`$ for independent standard real normals $Z_i$. Factor the vacuum wavefunction out, so the vacuum is the constant function 1. The normalized Hermite products with finite occupation support are a complete basis by density of finite-coordinate functions. Extend all cutoffs by free unused modes on this same space.

We consider $`|p|\le p_*`$ and finite total evolution time. Free intervals can be separated by changes of momentum, coherent registers and measurements with feedforward inside this band. Controls operate on visible systems only. The initial hidden state for the operational bounds is the rest vacuum.

## 2. Fixed couplings and a sharp threshold

Put $\gamma_i=b_i k_i$, $S=\sum b_iP_i^2=\tfrac12\sum\gamma_i Z_i^2$ and $`u=p_*/M`$. A maximizer has $|v|\le |p|/M$ since beyond this point the free parabola decreases and the penalty grows. With $\widetilde S=\sum b_iP_i^2/(1+b_i u^2)$, comparing quadratic maxima gives

```math
 \frac{p^2}{2(M+S)}\le D_p\le\frac{p^2}{2(M+\widetilde S)}
 \le C=\frac{p_*^2}{2M}.                                             \tag{2}
```

The inverse inertia of the rest vacuum is $F(M)=\langle(M+S)^{-1}\rangle$. Indeed $2D_p/p^2$ tends uniformly to $(M+S)^{-1}$ for bounded couplings, with error at most $b_{\max}p^2/(4M^3)$ by (2) at $`p_*=|p|`$. The same value is the curvature at rest of the ground energy. For a perturbation bounded by $`\lambda=p^2/(2M)<k_{\min}`$, the free gap gives excited projection norm at most $\lambda/(k_{\min}-\lambda)$ for the perturbed ground state by projecting the eigenvalue equation. The vacuum projection then gives energy $\langle D_p\rangle+O(\lambda^2/k_{\min})$. The discrete free spectrum has finite multiplicities below any given energy, so the bounded perturbation retains compact resolvent.

For nested cutoffs the nonnegative $S$ increases. If $\sum\gamma_i<\infty$, its mean is finite and it is finite almost surely. Otherwise, for every $x>0$,

$$
 \mathbb E e^{-xS}=\prod_i(1+x\gamma_i)^{-1/2}=0 .
$$

The product vanishes either from infinitely many terms bounded away from one or by comparison of $\log(1+x\gamma_i)$ with $\gamma_i$ in the small tail. Thus $S=\infty$ almost surely. The same dichotomy holds for $\widetilde S$ by the frequency floor if infinitely many $b_i$ are large and by comparability otherwise. Consequently

$$
 \boxed{\sum_i b_i k_i<\infty\quad\Longleftrightarrow\quad
 F(M)>0\quad\Longleftrightarrow\quad D_p>0\ \text{almost surely for each }p\ne0.}  \tag{3}
$$

These are the limiting quantities. In the summable case the tail cost in (1) is bounded by $u^2 S_{\rm tail}/2$ uniformly over trial velocities on the relevant compact interval. In the divergent case (2) forces $D_p\to0$. Dominated convergence gives strong convergence of bounded multipliers on the clock band. The free operator plus the bounded perturbation is self-adjoint on the free domain. The unitary propagators converge strongly on bounded time intervals by integrating the generator difference against the limiting evolution. No operator-norm convergence on arbitrary cutoff-dependent hidden states follows.

If the number of actively coupled modes on each dyadic shell $K\le k<2K$ is comparable to $K^d$ and all their positive couplings are comparable to $K^{-\alpha}$, each shell contributes order $K^{d+1-\alpha}$. The threshold is $\alpha>d+1$. In three spatial dimensions the fourth inverse power is borderline and fails logarithmically. The counting assumption is explicit. The theorem uses the actual mode sum even where this shell estimate fails.

## 3. What can an observer tell in finite time?

Compare a cutoff with the limiting law $D=0$, whose visible $T$ coordinate does not evolve during free intervals. In the reference experiment the hidden vacuum is unchanged. For total duration $`T_*`$, the norm error between purified output states is bounded by

```math
 \epsilon=T_*\frac{p_*^2}{2}\sqrt{\mathbb E(M+\widetilde S)^{-2}}.     \tag{4}
```

For each interval use Duhamel's identity with the perturbation applied to the reference state. Visible isometries preserve this bound. A measurement can keep its result in a register, so the estimate covers adaptive controls with the same total time budget, including a common time grid with branch-dependent operations. It also applies to continuous visible controls for which the two unitary evolutions and the momentum band are well defined. Event probabilities differ by at most the norm bound, by the pure-state trace distance inequality. A rare accepted subset has no such conditional guarantee without its acceptance probability.

Two hypotheses with the same accessible clock and control law but different divergent spectra can be compared through this reference. The difference of any event probabilities is bounded by the **sum** of their errors. With equal priors success is at most $(1+\epsilon_1+\epsilon_2)/2$. If times, momentum, the total number of parallel uses or the hidden preparation change with the cutoff, new estimates are needed.

**A finite example.** Use $`M=p_*=1`$, one real mode per integer vector in the cube $`\|n\|_\infty\le N`$, $`k_n=\sqrt{1+\|n\|^2}`$ and $b_n\ge1$. This is one possible counting convention for a real periodic field including the zero vector. For even $N$ the outer shell contains $m=(2N+1)^3-(N+1)^3$ modes with $\widetilde\gamma_i=b_i k_i/(1+b_i)\ge N/4$. Thus $\widetilde S\ge (N/8)\chi_m^2$ in this coupling. Integrating the chi-square density gives $\mathbb E[(\chi_m^2)^{-2}]=1/[(m-2)(m-4)]$ for $m>4$. Equation (4) becomes

```math
 \epsilon\le\frac{4T_*}{N\sqrt{(m-2)(m-4)}} .
```

At $`N=16,T_*=100`$, even two quite different such hypotheses have success probability below 0.501. This is a bound on this apparatus and resource budget. Other measurements, including access to the metric or to the hidden fields, are outside the comparison.

## 4. If the law itself changes with resolution

Let $\gamma_{ni}=k_i b_{ni}$ be a triangular array, padded with zeros. Assume the bare $M$ and the list $k_i$ in increasing order are fixed, and $b_{ni}$ uniformly bounded. Unbounded total weight along a subsequence tending to infinity still freezes the clock along it. This follows without monotonicity from the product bound
$\mathbb E e^{-x\widetilde S_n}\le(1+x\sum_i\widetilde\gamma_{ni})^{-1/2}$, where $\widetilde\gamma_{ni}=\gamma_{ni}/(1+b_{ni}u^2)$. It implies divergence in probability, sufficient for (4).

Now suppose $\sum_i\gamma_{ni}\le L$. Take a subsequence on which the totals tend to $\ell$ and each fixed entry tends to $\gamma_i$. Nonnegativity gives $\sum_i\gamma_i\le\ell$. Split the array at $J_n\to\infty$ increasing slowly enough that $\sum_{i\le J_n}|\gamma_{ni}-\gamma_i|\to0$. This is possible by a diagonal choice. For the remainder, sort the products in decreasing order $\xi_{nj}$, pad by zeros, and pass to a further subsequence with limits $\xi_j$. Define

$$
 a=\tfrac12(\ell-\sum_i\gamma_i-\sum_j\xi_j)\ge0,\qquad
 W=a+\tfrac12\sum_j \xi_j Y_j^2,                                  \tag{5}
$$

with independent standard normal $Y_j$ independent of the retained modes. Call these terms respectively the distributed contribution and the concentrated contributions from frequencies tending to infinity.

The tail vacuum variable $W_n=\sum_j\xi_{nj}Y_j^2/2$ converges in mean square to $W$. Its mean converges by construction. The centered difference has variance $\sum_j(\xi_{nj}-\xi_j)^2/2$, which tends to zero. Indeed $\xi_{nj}\le L/j$ makes the squared tails uniformly small. Sorting is used only for the ground-state integral. It does not relabel the dynamics of the retained modes.

**Classification.** For any fixed finite visible protocol as in §1, with bounded momentum and initially the rest vacuum, the limiting evolution on the retained space has generator $H_0+D_p^{\rm eff}$, where

$$
 \boxed{
 D_p^{\rm eff}=\mathbb E_Y\max_v
 \left[pv-\tfrac12(M+W)v^2
       -\tfrac12\sum_i\frac{b_i v^2P_i^2}{1+b_i v^2}\right],
 \qquad b_i=\gamma_i/k_i .}                                      \tag{6}
$$

The expectation is **outside** the maximum. It is a projected matrix element. It does not represent drawing a different mass for each experiment. The classification describes subsequential limits. Different arrays need not have the same limit.

### Proof of reduction to the high vacuum

Let $P$ project the modes above $J_n$ onto their joint rest vacuum, $Q=1-P$, and $\Omega_n=k_{J_n+1}$. The excitation operator is at least $\Omega_n Q$. The interaction is nonnegative and bounded by $C$ on the entire band. For one free interval with initial state in $P$ and free mean excitation energy $E$, conservation gives $`\|Q\psi(t)\|\le\sqrt{(E+C)/\Omega_n}`$ at every time. The equation for $P\psi(t)$ has source $P D_p Q\psi(t)$ of norm at most $C$ times this quantity. Integrating gives an error at most

$$
 (1+TC)\sqrt{(E+C)/\Omega_n}
$$

from evolution under the compressed generator for duration $T$, including leakage. For $r$ intervals separated by visible isometries the same proof on the true trajectory uses free mean energy at most $E+rC$, since each interval can add at most $C$ and a visible isometry preserves the hidden energy. The projected equation and visible maps can be concatenated before adding the final leakage. The total bound is $`(1+T_*C)\sqrt{(E+rC)/\Omega_n}`$. For finite-energy initial states the estimates extend by approximation. This argument uses the high excitation gap. For related strong-coupling methods see [Burgarth and collaborators](https://arxiv.org/abs/1807.02036).

### Proof of the compressed generator limit

The high vacuum matrix element integrates the momentum multiplier over its high Gaussian coordinates. For the high terms $b_{ni}\le L/\Omega_n$. Replacing their factors $(1+b_{ni}v^2)^{-1}$ by one in the penalty changes the compressed maximum by at most $`u^4 L\,\mathbb E W_n/(2\Omega_n)`$. Thus their only remaining contribution inside the maximum is $W_n v^2/2$. Changing $W_n$ to $W$ costs at most $u^2\mathbb E|W_n-W|/2$.

On retained coordinates, $b\mapsto b/(1+bv^2)$ is 1-Lipschitz on the nonnegative axis. The mean absolute error from replacing the retained array by its limit and adding the missing fixed-law tail is at most

$$
 \tfrac14 u^2\left(\sum_{i\le J_n}|\gamma_{ni}-\gamma_i|
                    +\sum_{i>J_n}\gamma_i\right).
$$

Here the comparison is on a common Gaussian space, extending unused modes freely. These errors tend to zero also after taking a supremum over $`|p|\le p_*`$. Uniform boundedness by $C$ upgrades mean convergence to strong multiplier convergence on that space by density of bounded vectors. Duhamel on fixed reference vectors and concatenation of fixed controls prove (6). For controls chosen separately at each cutoff one needs a uniform estimate such as (4), or additional compactness of the accessible states.

Conversely, any nonnegative summable retained products and concentrated products, with any finite $a\ge0$, can be realized in this mode class. Keep the first $n$ retained entries, put the first $n$ concentrated entries on new indices above $n$, and put product $2a/n$ on each of $n$ further indices. Couplings are products divided by frequencies. This is a construction of arrays. Locality is an additional requirement, examined in [Local](Local.md).

## 5. Three physically different ways to weaken the coupling

1. **Fixed law with summable products.** There is no contribution $W$. Each surviving mode can still be excited. An infinite list alone does not erase the clock.
2. **Distributed high contribution.** For an escaping shell of total product tending to $2a$ with largest product tending to zero, $W=a$. This is exactly an added inertia in (6). With no retained coupling it produces free motion and no hidden record in the limit.
3. **Concentrated high contribution.** For even one nonzero $\xi_j$, $W$ is nonconstant. With no retained coupling there is still just a free clock at fixed $M$ with inverse inertia $\mathbb E[1/(M+W)]$. With retained couplings, replacing $W$ by a fitted constant generally fails.

To prove the last assertion put $f(s)=\mathbb E[1/(M+W+s)]$. The small-momentum inverse inertia in (6) is $f(S)$ by the bound of §2 uniformly in $W$. Since

$$
 \frac{d}{ds}\left(\frac1{f(s)}-s\right)
 =\frac{\mathrm{Var}[(M+W+s)^{-1}]}{f(s)^2},
$$

the apparent extra inertia increases strictly with $s$ if $W$ is nonconstant. Matching at $s=0$ therefore overpredicts the inverse inertia at every $s>0$. This is a comparison of operators with the *same* low modes. Measuring the distribution of $s$ is unnecessary for the separate sum rule in [Readout](Readout.md).

There is also a simple obstruction to one proposed repair of the divergent fixed coupling. At rest subtracting the vacuum mean of $S$ inside the kinetic coefficient replaces $M+S$ by $M+S-\mathbb ES$. For sufficiently large cutoff this is negative on a neighborhood of zero hidden momentum. In a positive bare model the inverse inertia is bounded above by $\mathbb E S^{-1}$ whenever that is finite. For the shell in §3 this upper bound tends to zero even if the positive bare inertia is tuned down. More general changes of the action, new degrees of freedom, or a different vacuum are not excluded.

## 6. What is selected?

The sharp alternative (3) holds for the fixed kinetic law, free vacuum sector and compact spectrum. The classification (6) permits the regulator to redistribute the coupling. It derives neither the couplings nor the regulator from the existence of an observer. In particular a finite detector bandwidth imposed only at readout does not change the vacuum in (1). To change the threshold the physical interaction itself must change, or a premise of the calculation must fail.

The frozen result concerns this coordinate and its visible controls in static geometry. The independent [cost bounds](Cost.md) address preparations outside the vacuum and unbounded momenta. [Shells](Shells.md) tests whether the pairing ambiguity survives a common spatial spectrum. Dynamical volume, local gravitational stress, infinitely large regions, and gauge constraints require new arguments. No conclusion about a smallest length or a finite number of modes in nature follows.
