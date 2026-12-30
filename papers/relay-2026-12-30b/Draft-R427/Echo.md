# When is an observer's model of motion complete?

**Daniel John Murray · Bounded Observer R427 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Drift reconstruction](Drift.md) · [Numerical check](echo.py) · [Output](echo.txt)

A model can be correct for everything the observer can manipulate even when it omits a whole system running beside the experiment. A coupling to that hidden system is different. Here a return experiment separates the two, under a precise model of access. We also exhibit two motions that agree for all times on every probe missing even one active part and disagree on a probe using them all.

## 1. A test of a proposed law

Let the active Hilbert space $A$ have dimension $d$, with a spectator $R$ of dimension $r$. Use the normalized trace on each space, with the corresponding Hilbert–Schmidt norm $`\|\cdot\|_2`$. Take actual time-independent Hermitian generator $H$ on $A\otimes R$ and candidate $K$ on $A$. The candidate might be the reconstructed $\widehat H$ of [Drift](Drift.md), now fixed **before** testing. We write $K$ also for $K\otimes I_R$. Use the sign convention
$$
 U(t)=e^{-itK}e^{itH}.
$$
To use the experiment one needs a calibrated comparison with the candidate, a shared wait, normalized trace preparations including a maximally mixed spectator, and suitable joint measurements or the corresponding signed return data. The static control table alone gives none of those resources.

The discrepancy of interest and the measured echo failure are

```math
 e=\min_{L=L^\dagger}\|H-K-I_A\otimes L\|_2^2,\qquad
 E(t)=1-\left\|\frac{\mathrm{Tr}_A U(t)}d\right\|_{2,R}^2 .
```

At zero discrepancy the active Heisenberg evolutions agree for all times. Conversely, agreement for all active probes at all times implies by differentiation that $H-K$ commutes with every active matrix, hence is spectator only. This includes the arbitrary choice of energy origin.

Let $B$ bound the **sum of spectral diameters** of $H$ and $K$. Write $\mathrm{sinc}(x)=\sin(x)/x$ with continuous value one at zero. The following constants are sharp as universal bounds.

* At a fixed lag $`0<t`$ with $Bt<2\pi$,
$$
 t^2\mathrm{sinc}^2(Bt/2)\ e\ \le\ E(t)\ \le\ t^2 e.
$$
* For a uniformly random common wait in $[0,T]$, $T>0$, **with no restriction on the window length**,
$$
 \boxed{\frac{2(1-\mathrm{sinc}(BT))}{B^2}\ e
 \ \le\ \overline E_T\ \le\ \frac{T^2}{3}\ e.}
$$
Use the continuous lower coefficient $T^2/3$ when $B=0$. It is positive for every finite $B$. A small failure probability over the window gives a quantitative upper bound on disagreement when $B$ is known.
* Even without a supplied bandwidth bound, two **exact** zeros at lags of irrational ratio imply $e=0$. At one prescribed time, a nonzero qubit generator with a whole number of turns can pass perfectly. Two noisy readings with no bandwidth information need not control the error either.

### Proof

Let $X$ embed active matrices by tensoring with $I_R$. This is an isometry of the operator spaces. Write $`\mathrm{ad}_H(M)=[H,M]`$ and form

```math
 D(t)=e^{it\mathrm{ad}_H}X-Xe^{it\mathrm{ad}_K},
```

where the second commutator acts on the active space alone. For any matrix $M$ on $A\otimes R$ and a normalized-trace orthonormal basis of active unitaries $P$,

```math
 \frac1{2d^2}\sum_P\|[M,X(P)]\|_2^2
 =\|M-I_A\otimes\mathrm{Tr}_A(M)/d\|_2^2 .
```

Expand both squares and average conjugation by the shift and phase basis. Applying this identity first to $U(t)$ and then to $H-K$ gives

```math
 \frac{\|D(t)\|_F^2}{2d^2}=E(t),\qquad
 \frac{\|D'(0)\|_F^2}{2d^2}=e .
```

For the first equality conjugate the output difference by $e^{-itK}$ and multiply on the right by $U(t)$. For the second, partial averaging is the nearest spectator-only matrix. The Frobenius norm here sums over a whole orthonormal **input** basis.

In eigenbases of the two self-adjoint commutator maps, indexed by $u,v$, each matrix entry is $X_{uv}(e^{it\lambda_u}-e^{it\mu_v})$. The absolute gap difference $\omega=|\lambda_u-\mu_v|$ lies in $[0,B]$. For $\omega\ne0$ the ratio of the squared entry to the squared derivative contribution is $t^2\mathrm{sinc}^2(\omega t/2)$. Terms with $\omega=0$ vanish identically. Monotonicity on the first positive lobe gives the fixed-lag bound. A nonzero frequency cannot make two integer turns at times of irrational ratio. Arbitrarily good approximate simultaneous turns follow by taking integer multiples of the first turn and applying the pigeonhole principle to the fractional multiples of the time ratio.

Averaging the ratio gives $2(1-\mathrm{sinc}(\omega T))/\omega^2$. It decreases in $\omega\ge0$ because
$$
 x(2+\cos x)-3\sin x\ge0,\qquad x\ge0 .
$$
For $0\le x<\pi$ its derivative is $2(1-\cos x)-x\sin x\ge0$ by $\tan(x/2)\ge x/2$. For $x\ge\pi$ the expression is at least $x-3$. This proves the stated bounds by summing with nonnegative weights. For a qubit with $H=aZ$ and $K=-bZ$, $a,b\ge0$, $B=2(a+b)$, every contributing frequency equals $B$. This saturates the lower constants. Taking the actual gap to zero approaches the upper constants for any fixed positive bound. A nonzero average rejects exact agreement in the ideal measurement model even without knowing $B$.

## 2. Which part of the prediction failed?

Use the recovered active factors. Prepare a maximally entangled pair between each active factor and its own reference copy, and the spectator in the maximally mixed state. Apply $U(t)$ to the system, leaving the references untouched. Test each pair for return to its original state. Record the set $S$ of pairs failing in the **same trial**.

Let $\Pi_S$ project onto matrices traceless on exactly the active factors in $S$, identity on the other active factors and arbitrary on the spectator. Then

```math
 p_S(t)=\Pr(\text{failure set }S)=\|\Pi_S U(t)\|_2^2,\qquad
 \Pr(S\ne\varnothing)=E(t).
```

Indeed expand $U$ in a tensor basis of active trace-orthonormal unitaries with spectator matrix coefficients. On a maximally entangled pair the basis takes the initial vector to orthonormal vectors, of which only identity passes. The mixed spectator gives the normalized squared norm of each coefficient. This also proves the global return formula. Implementing the inverse candidate after the true motion fixes the order of this experiment. Moving a global candidate to the references can change the **individual** failure sets if it entangles sites.

An alternative for a chosen set $T$ of factors is the signed return

```math
 f(T,t)=1-\mathrm{Re}\,\mathbb E_P\tau(P^\dagger U(t) P U(t)^\dagger)
       =\sum_{S\cap T\ne\varnothing}p_S(t),
```

where $P$ is an independent uniform shift and phase matrix on each selected site, **including identity**, and identity outside. Averaging projects onto matrices trivial on $T$. Thus the sum of singleton failure rates is between $E(t)$ and $n E(t)$ for $n$ sites. With all subsets available, $1-f(T^c,t)=\sum_{S\subseteq T} p_S(t)$ determines each probability recursively by subtracting the proper subsets. The full failure record from the pair experiment estimates many such events at once.

For nonempty $S$ put $`e_S=\|\Pi_S(H-K)\|_2^2`$. Direct differentiation gives $p_S(t)/t^2\to e_S$. Hence the experiment locates the missing interaction strengths, summed over hidden directions. This cannot separate the signs or identify a microscopic spectator model. A finite lag can mix different supports through successive interactions.

## 3. Put half the comparison on each side

We can make the failure record more accurate without taking an exact derivative. Use a symmetric comparison
$$
 U_s(t)=e^{-itK/2}e^{itH}e^{-itK/2}.
$$
This has the same $E(t)$, since it is conjugate to $U(t)$ by an active unitary. It may have a different distribution $p^s_S(t)$ of failed pairs. Put $`B_s=\mathrm{diam}(H)+2\|K-\tau_A(K)I\|_{\rm op}`$, which is at most $2B$. If $e>0$ and $E(t)>0$, compare the distribution **conditioned on a failure** with the fractions of the true missing squared strength. In total variation,
$$
 \boxed{\frac12\sum_{S\ne\varnothing}
 \left|\frac{p^s_S(t)}{E(t)}-\frac{e_S}{e}\right|
 \le \frac{(B_s t)^2}{2}.}
$$
The bound is independent of the number of sites and the strength of the mismatch. Small mismatches still require many trials to see a failure.

**Proof.** Center $H$ at its spectral midpoint and $K$ at its normalized trace. This changes only phases of the echoes. Put $`L=\mathrm{Tr}_A(H)/d`$, extended by active identity, and $Q=H-K-L$. Then $`\|Q\|_2^2=e`$ and $`\|L\|_{\rm op}\le\|H\|_{\rm op}`$. By differentiating the product of evolutions interpolating between $H$ and $K+L$ we obtain

```math
 \Psi(t)=\frac{U_s(t)-e^{itL}}{it}
 =\int_0^1 e^{it((1/2-u)K+(1-u)L)}
       Q e^{ituH} e^{-itK/2}\,du .
```

The sum of operator norms of the three generators inside the integral is at most $B_s/2$. Thus $`\|\Psi^{(j)}(t)\|_2\le (B_s/2)^j\sqrt e`$ for $j=0,1,2$ by the product rule. In particular $\Psi(0)=Q$.

For $S\ne\varnothing$, $`g_S(t)=\|\Pi_S\Psi(t)\|_2^2=p^s_S(t)/t^2`$ away from zero and $g_S(0)=e_S$. Each function is even since $U_s(-t)=U_s(t)^\dagger$ and support projection respects adjoints. Thus $g_S'(0)=0$. Orthogonality and Cauchy–Schwarz give

```math
 \sum_{S\ne\varnothing}|g_S''(t)|
 \le 2\|\Psi'(t)\|_2^2+2\|\Psi(t)\|_2\|\Psi''(t)\|_2\le B_s^2 e.
```

Integration twice bounds $\sum_S|g_S(t)-e_S|$ over nonempty supports by $(B_s t)^2e/2$. Replacing the common denominator $e$ of $g_S(t)/e$ by their unscaled sum $\sum_S g_S(t)$ costs at most the same error divided by $e$ in the sum of absolute differences. This proves the total variation bound.

For instance choose $B_s t\le0.1$, using an upper bound on $B_s$. For any prespecified event concerning the set of failed pairs, its probability **among failures** differs from its fraction of the missing squared strength by at most 0.005, before counting uncertainty and device errors. Also $E(t)\ge (1-(B_s t)^2/2)t^2 e$ by the same argument. The symmetric sequence requires access to both half operations. A one-sided comparison does not automatically have this evenness.

## 4. How much can smaller probes miss?

Suppose only the means $f(T,t)$ are accessible. In the small-time limit $f(T,t)/t^2$ gives $F(T)=\sum_{S\cap T\ne\varnothing} e_S$. For a nonempty set $A'$,
$$
 \sum_{\varnothing\ne T\subseteq A'}(-1)^{|T|+1} F(T)
 =\sum_{S\supseteq A'}e_S.
$$
This follows by subtracting the alternating sum over subsets disjoint from $S$ from the sum over all nonempty subsets of $A'$. Thus all tests of sizes through $k$ give exactly $\sum_{j=1}^k\binom nj$ independent linear combinations, for $1\le k\le n$. Restricted to weights on supports of size at most $k$ the transformed system is triangular with unit diagonal. It recovers every weight under that promise.

**Even arbitrarily many lags can miss the first forbidden interaction.** Take $n=k+1$ active qubits and a single spectator qubit in the normalized trace state. Put
$$
 A_\pm=|0^n\rangle\langle0^n|\ \pm |1^n\rangle\langle1^n|,\qquad
 H_\pm=(A_\pm-\tau_A(A_\pm)I)\otimes Z_R.
$$
For nonempty $S$, the coefficient of the $Z$ string on $S$ tensored with $Z_R$ is $2^{-n}(1\pm(-1)^{|S|})$. Exactly one generator has an interaction on every active site at once. The other has active order at most $k$.

After averaging the spectator, the evolution of an active matrix multiplies entry $(a,b)$ by $\cos(t(\lambda_a-\lambda_b))$, where $\lambda$ are the diagonal entries of $A_\pm$. These factors can differ only between $0^n$ and $1^n$, in either order. A probe missing any site has both entries zero. Therefore the actual reduced evolution of each such input probe agrees at every lag. This includes the one-sided returns of Section 2 with **any** active comparison $K$ on the output side. At $K=0$, the $X^{\otimes n}$ autocorrelations differ by $2^{2-n}\sin^2 t$ from the two exceptional entries.

This obstruction concerns restricted **inputs**. Preparing an entangling transformation before a proper-support input enters the true evolution can give that input full support. The counterexample does not restrict such an experiment, joint failure records or intermediate interventions.

## 5. First test with an explicit rejection rule

Freeze a candidate and time units on calibration data. Reserve fresh, independent trials and record the whole failure set. For the global test suppose that the idealized wait is uniform on $[0,T]$, and that independent controls bound the absolute change in the **mean binary failure probability** from all apparatus and preparation errors by $\beta$. In $N$ independent identically prepared trials, with observed failure frequency $h$, put
$$
 u=\beta+\sqrt{\log(2/\alpha)/(2N)},\qquad
 L_T=2(1-\mathrm{sinc}(BT))/B^2 .
$$
With probability at least $1-\alpha$, the fixed candidate satisfies
$$
 \frac{3\max(0,h-u)}{T^2}\le e\le\frac{\min(1,h+u)}{L_T}
$$
by the two-sided Hoeffding bound and Section 1. A lower endpoint above zero rejects exact agreement under these assumptions. A zero lower endpoint leaves small couplings possible. Correlated errors, an inaccurate clock distribution or an unverified error cap can invalidate this inference. In the ideal noiseless experiment, zero observed failures instead gives a one-sided upper endpoint $(1-\alpha^{1/N})/L_T$ by the exact binomial zero count.

For a concrete design, take $T=1$, $B=2$, $\beta=0.002$, $\alpha=0.01$, $N=100000$. The threshold $u$ is about 0.00715. At least 715 failed trials reject exact agreement. This is a **prospective calculation**, with no experimental counts reported. For location use a separate short fixed wait and the symmetric comparison, and budget the sampling error among actual failures. The finite-error guarantee for locating the missing strength in Section 3 concerns the ideal conditional probabilities. It does not absorb false failures from the apparatus.

## 6. Earlier methods and scope

The echo and support statistics have established precedents. [Khatri et al.](https://arxiv.org/pdf/1807.00800#page=9) develop global and local Hilbert–Schmidt tests for compiling unitaries. [Chen, Nadimpalli and Yuen](https://arxiv.org/pdf/2207.05898#page=8) use the influence of subsets of qubits on a unitary. [Yu et al.](https://arxiv.org/pdf/2201.00190#page=8) use short-time data for Hamiltonian learning. The subset algebra here is the coverage inversion of [Chakrabarty and Huang](https://arxiv.org/pdf/1205.1587#page=3). See also [Hamiltonian Property Testing](https://arxiv.org/abs/2403.02968) on the significance of the choice of norm.

The questions for this programme are which spectator terms a bounded comparison should ignore, what can still be inferred at finite lag, and which lower-order records are insufficient even with arbitrary timing. We give proofs within the stated finite model. No priority claim, universal resource optimum, physical confirmation or derivation of a distinguished generator is implied.
