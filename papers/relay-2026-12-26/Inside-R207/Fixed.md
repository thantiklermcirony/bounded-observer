# One fixed angular bit can recover every even partial wave

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md) · [Locality and spectator proof](Cluster.md) · [Calculations](fixed.py) · [Results](fixed.txt)

A detector can ask the same yes-or-no question in every trial. For example, is the absolute cosine of the internal angle greater than one half? In the massive scalar experiment of [Cluster](Cluster.md), one fixed threshold suffices to recover complex two-particle amplitudes, even with loss into other channels. The source must change and the required precision increases. A second, randomized rule gives an explicit lower bound on every comparison.

## 1 · Keep the tag and the detector fixed

Use the assumptions and preparations of Cluster §§1–5. Accept only the specified outgoing three-particle sector. At total invariant mass $M$ and common particle mass $m$, the unique active pair must satisfy $s_{12}>(M^2-m^2)/2$, where $s_{12}$ is its squared mass. Any failure to find this pair scores zero acceptance. The formula is the same for every mass setting. In the pair rest frame let $x$ be the cosine between a pair member and the spectator. Exchange sends $x$ to $-x$.

Take $F_k(x)=\sqrt{2k+1}P_k(x)$ with $P_k$ the Legendre polynomial. Fix an even target $j$ and choose a higher even reference $\ell$. Use the same normalized mass profile with density $\rho(w)$ for both and spectator displacement $L$. Prepare the balanced incident sum of the reference and $\lambda$ times the target for $\lambda=1,-1,-i,i$. On tagged events accept with a fixed even probability $d(x)$. Keep the unconditional frequencies $p_\lambda$ and form

```math
 R=p_1-p_{-1}+i(p_{-i}-p_i),\qquad
 c_{\ell j}=\int_{-1}^1(2d(x)-1) F_\ell(x) F_j(x)\,\frac{dx}{2}.
```

The constant term in the gain integrates to zero. The comparison in Cluster §5 applies to every bounded measurable $d$ in $[0,1]$, since the spectator limit holds on square-integrable packets including $d F_\ell$. The four frequencies cancel both diagonal intensities. Replacing the incident reference by its free outgoing counterpart costs at most twice their norm difference, because acceptance has operator norm at most one. With $`r_\ell=\int\rho(w)(1-\mathrm{Re}\,S_\ell(w))\,dw`$ this gives

```math
 \limsup_{L\to\infty}\left|R-c_{\ell j}\int\rho(w)S_j(w)\,dw\right|
 \le 2\sqrt{2r_\ell}.
```

Only the reference must approach undisturbed propagation. The target may have $|S_j|<1$. Cluster §4 makes $r_\ell$ smaller than any inverse power of $\ell$ for the fixed smooth mass envelope. Thus **any known gain bounded below in magnitude by an inverse power along a subsequence** permits recovery by dividing by its signed value. Take the displacement limit first for each reference, then increase the reference index. Varying the mass profiles recovers the amplitude almost everywhere.

## 2 · A response that never vanishes

Use $d(x)=(1+|x|)/2$. Put $A_k=k(k+1)$. For every even $\ell>j\ge0$,

```math
 \boxed{\displaystyle
 c_{\ell j}=\int_0^1 x F_\ell F_j\,dx
 =-F_\ell(0) F_j(0)\,
 \frac{A_\ell+A_j}{((\ell-j)^2-1)(\ell+j)(\ell+j+2)} .}
```

To prove this, subtract the two [Legendre equations](https://dlmf.nist.gov/14.2#E1) multiplied by the opposite polynomials and integrate. For even $\ell$ and odd $k$ the endpoint at one vanishes and parity gives

```math
 (A_k-A_\ell)\int_0^1P_\ell P_k\,dx=P_\ell(0)P'_k(0).
```

The [recurrences and derivatives](https://dlmf.nist.gov/14.10#E3) give

```math
 (2j+1)xP_j=(j+1)P_{j+1}+jP_{j-1},\quad
 P'_{j+1}(0)=(j+1)P_j(0),\quad
 P'_{j-1}(0)=-jP_j(0).
```

Omit the lower index when $j=0$. After normalization the factor multiplying $F_\ell(0)F_j(0)$ is

$$
 \frac1{2j+1}\left[
 \frac{(j+1)^2}{A_{j+1}-A_\ell}
 -\frac{j^2}{A_{j-1}-A_\ell}\right].
$$

Combining the fractions gives the formula above. At $j=0$ the first term alone is $1/(2-A_\ell)$, the same result.

The recurrence at zero gives $F_{2n}(0)=(-1)^n\sqrt{4n+1}\binom{2n}{n}/4^n$. Successive squared magnitudes have ratio $1+1/((4n+1)(2n+2)^2)$ and start at one. Since $2(A_\ell+A_j)=(\ell+j)(\ell+j+2)+(\ell-j)^2$, we obtain

$$
 |c_{\ell j}|>\frac{1}{2((\ell-j)^2-1)} .
$$

## 3 · Even a single hard threshold works

Fix any $`0<a<1`$ and take $d(x)=\mathbf 1_{|x|>a}$. This requires no randomization. The same integration identity gives, for $\ell>j$ even,

```math
 c_{\ell j}=2\int_a^1 F_\ell F_j\,dx
 =\frac{2(1-a^2)(F'_\ell(a)F_j(a)-F_\ell(a)F'_j(a))}{A_\ell-A_j}.
```

Some gains vanish. For example $j=0,\ell=4,a=\sqrt{3/7}$ gives zero. Nevertheless for every fixed $j,a$ there are infinitely many even $\ell$ with $|c_{\ell j}|>\ell^{-5}$.

Indeed these gains are the high-degree coefficients of the even function $(2d-1)F_j$ in the normalized Legendre basis. Suppose they were eventually at most $\ell^{-5}$ in magnitude. The bound $|P_k|\le1$ follows from the [spherical harmonic addition theorem](https://dlmf.nist.gov/14.30#E9). Subtracting the two adjacent derivative formulas in [DLMF §14.10](https://dlmf.nist.gov/14.10#E4) gives $`P'_{k+1}-P'_{k-1}=(2k+1)P_k`$. Telescoping from $`P'_0=0,P'_1=1`$ yields $`\|P'_k\|_\infty\le k(k+1)/2`$. The series and its derivative therefore converge uniformly, since the derivative terms are $O(\ell^{-5/2})$.

Completeness would give a continuously differentiable representative. On each open interval away from the threshold, continuity forces exact agreement with the corresponding polynomial. At $a$ there is a jump if $F_j(a)\ne0$. If $F_j(a)=0$ the derivative jumps, since an interior double root would force the polynomial to vanish identically by uniqueness for its differential equation. Both cases contradict the representative. The explicit endpoint formula lets one select useful references before collecting any data.

## 4 · Two consecutive references suffice

We can sharpen the subsequence argument. For each fixed $j,a$, at least one of $\ell,\ell+2$ has absolute gain at least $C_{j,a}(\ell+2)^{-9/2}$ with $C_{j,a}>0$ independent of $\ell$. Away from a root of $F_j$ the exponent improves to $5/2$.

Write $f=F_\ell$, $g=F_{\ell+2}$, $h=F_j$ and evaluate all functions at $a$. Twice applying the recurrence for $xP_n$ shows that $x^2 F_n$ involves only $F_{n-2},F_n,F_{n+2}$. Its upper coefficient $b_n$ is positive and at most one by normalization. The lower coefficient equals $b_{n-2}$ by symmetry. Differentiate this recurrence, multiply by $F_n$ and subtract the original recurrence multiplied by $`F'_n`$. Summing over even $0\le n\le\ell$ cancels all interior terms, leaving

$$
 b_\ell(g'f-f'g)=2a\sum_{n=0,2,\ldots,\ell}F_n(a)^2\ge 2a .
$$

Set $T_v=v'h-vh'$ for $v=f,g$. Then $f T_g-g T_f=h(g'f-f'g)$ and $f'T_g-g'T_f=h'(g'f-f'g)$. The first identity gives

$$
 \max(|T_f|,|T_g|)\ge \frac{a|h|}{\sqrt{2\ell+5}} .
$$

When $h=0$, the second gives the lower bound $2a|h'|/(A_{\ell+2}\sqrt{2\ell+5})$ by the derivative estimate above. Multiply either bound by $2(1-a^2)/(A_{\ell+2}-A_j)$ to obtain a bound for the larger absolute gain. Both gains are computable in advance, so only the better reference need be prepared. The constant can deteriorate near the ends of the angular interval.

## 5 · What remains expensive

As [Readout §4](Readout.md) shows by Bessel's inequality, each fixed detector's direct gain to a fixed target tends to zero. [Resolution §5](Resolution.md) likewise finds vanishing contrast for fixed effects in a different comparison protocol. Here the theoretical reference error falls faster than the usable angular gains. This permits inversion in the ideal limit. It does not provide a fixed experimental tolerance.

If each probability has error at most $\epsilon$, its contribution to the recovered complex error is bounded by $`2\sqrt2\,\epsilon/|c_{\ell j}|`$. At $j=0,\ell=128$ the randomized rule has gain about $-0.00006835$. Keeping this bound below $0.01$ requires $\epsilon$ below about $2.4\times10^{-7}$, before charging spectator or reference errors. Threshold blur can also change the gain. The proof requires a calibrated response, increasingly accurate probabilities and coherent incoming waves, even though the angular question and the tag never change.

The [numerical replay](fixed.txt) compares the analytic gains to independent quadrature over 2,080 even pairs through $\ell=128$ and five hard thresholds. The 960 complex reconstructions use simulated leakage and an ideal free reference. They test the angular inversion alone. Locality, the spectator limit and experimental preparation remain separate parts of the argument.
