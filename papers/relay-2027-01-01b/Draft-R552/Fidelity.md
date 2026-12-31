# How close can a successful route comparison get?

**Bounded Observer R552 · Written mathematics**

[Calculation](fidelity.py) · [Replay](fidelity.txt)

A notebook that rules out one of $m$ routes prevents exact pooling of all $m$ under the equal preparation below. Yet a single successful comparison can reach fidelity $1-1/m$ with probability $1/(m-1)$. For two nearly parallel protected tags, fidelity can approach one at success probability one half even when exact pooling is impossible. The distinction matters because exact pooling must work for arbitrary data, including nearly cancelling inputs.

## 1. The fixed probability question

Use the finite pooling model. The observer controls the route register $L$ and accessible tag register $A$. The protected register $R$ includes all inaccessible purifying systems. Use orthonormal data labels $|i\rangle_D$ as a reference input

$$
 |\Psi\rangle=m^{-1/2}\sum_i |i\rangle_L|\eta_i\rangle_{AR}|i\rangle_D .
$$

All tags are unit vectors. Write $T_i$ for their coefficient matrices with rows on $A$ and columns on $R$, and set $D_i=T_i^\dagger T_i$. The latter is the transpose of the protected density matrix. Fix a unit target $|c\rangle=\sum_i c_i|i\rangle_D$ with all $c_i\ne0$. Write $[v]=|v\rangle\langle v|$.

For a signalled success with unnormalized data state $W$, set $`s=\mathrm{Tr}\,W`$ and $g=\langle c|W|c\rangle$. We maximize the **squared fidelity** $g/s$ at fixed reference success probability $`0<s\le1`$. Discard the observer's output, including any internal outcome labels. No data correction is allowed. This question differs from average recovered visibility across several outcomes, as studied in [Miatto et al. on limited access erasure](https://arxiv.org/abs/1410.2313).

Every successful operation has an effect $0\le E\le I$ on $LA$ and every such effect is available by applying $\sqrt E$ on success. Define

```math
 \Gamma=\frac1m\bigoplus_i T_iT_i^\dagger,\qquad
 C=\frac1{\sqrt m}\begin{bmatrix}\bar c_1 T_1\\ \vdots\\\bar c_m T_m\end{bmatrix},
 \qquad H=CC^\dagger .
```

Tracing $\Psi$ over $RD$ gives $\Gamma$. First projecting the data onto $c$ and then tracing gives $H$. Thus $`s=\mathrm{Tr}\,E\Gamma`$, $`g=\mathrm{Tr}\,EH`$, $0\le H\le\Gamma$, $`\mathrm{Tr}\,\Gamma=1`$ and $`\mathrm{Tr}\,H=1/m`$.

**Optimal curve.** With $X_+$ the positive part of a Hermitian matrix,

```math
 \boxed{\quad G(s)=\max_{E:\ \mathrm{Tr}\,E\Gamma=s}g
  =\min_{0\le t\le1}\left\{ts+\mathrm{Tr}(H-t\Gamma)_+\right\},
  \qquad F_{\max}(s)=G(s)/s .\quad}
```

Indeed $G$ is concave by mixing effects, increasing weakly by adding a fraction of $I-E$, and has slopes at most one since thinning a success by probability $\alpha$ removes at most $\alpha s$ of its score. Also $G(0)=0$, $G(1)=1/m$. At any supporting slope $t$ in $[0,1]$, maximizing $g-ts$ selects all positive eigenvectors of $H-t\Gamma$ and rejects the negative ones. A fraction of the kernel projection fills the required success probability. This proves the formula, including the endpoints by slopes one and zero. This spectral step is the quantum Neyman–Pearson test. See [Jenčová, Lemma 7](https://arxiv.org/pdf/1107.0453). Concavity makes $F_{\max}$ nonincreasing.

## 2. The best fidelity and how long it lasts

Let $P_i$ project onto the range of $D_i$, and let $B$ have orthonormal columns spanning the top eigenspace of $J$ below. A superscript $+$ on a positive matrix denotes its Moore–Penrose inverse.

$$
 J=\sum_i |c_i|^2P_i,\qquad \theta=\lambda_{\max}(J),
 \qquad M=B^\dagger\Big(\sum_i |c_i|^2D_i^+\Big)B .
$$

Then

```math
 \boxed{\quad F_{\max}(s)=\theta\quad\text{exactly for}\quad
 0<s\le s_0=\frac{\theta}{m}\mathrm{Tr}\,M^{-1} .\quad}
```

Work on the support of $\Gamma$. The largest ratio $g/s$ equals the top eigenvalue of $\Gamma^{-1/2}H\Gamma^{-1/2}$, since the corresponding matrix inequality $H\le\theta\Gamma$ bounds all effects and a kernel direction attains it. Its nonzero eigenvalues are those of $C^\dagger\Gamma^+ C=J$. The kernel of $\theta\Gamma-H$ on this support is the column space of $Y=\Gamma^+CB$. Indeed the top eigenspace of the rescaled matrix is spanned by $\Gamma^{-1/2}CB$. Direct multiplication gives

$$
 Y^\dagger\Gamma Y=\theta I,\qquad Y^\dagger Y=m M .
$$

Since $\theta>0$, $M$ is invertible. Equality in the ratio requires support in this kernel. Its full projection $Y(Y^\dagger Y)^{-1}Y^\dagger$ has success probability $s_0$ by the two identities. Scaling the projection covers every smaller probability.

**Check on the exact coefficient.** A weighted average of the projections has eigenvalue one precisely on their common range, since every weight is positive. Then $\theta=1$ and $W=s[c]$. Replacing the reference labels by arbitrary unit data vectors $z_i$ takes $W$ to $ZWZ^\dagger$ for the linear map $Z|i\rangle=z_i$, by linearity on the untouched data. Thus fidelity one on these labels is equivalent to the universal exact pooling condition. Its coefficient is $`\mathrm{Tr}\,M^{-1}/m`$ on the common range, and zero for trivial intersection. The restriction precedes inversion.

## 3. Two explicit notebook curves

**One entry missing.** Take the protected distribution for route $i$ uniform on the $m-1$ entries other than $i$, with an accessible purifying copy. Prepare $k$ of these routes afresh and choose equal target amplitudes, $2\le k\le m$. Define

$$
 a=\frac{m-k}{k(m-1)},\qquad b=\frac m{k(m-1)}.
$$

Then

$$
 G(s)=\min(s,a)+\frac{k-1}{k}\max(0,\min(s,b)-a).
$$

Choose $T_i$ diagonal with square roots of the probabilities. Each occupied coordinate has $\Gamma$ weight $1/[k(m-1)]$. For each notebook entry $H$ has one useful direction, uniform on the routes allowing that entry. The ratio there is one for the $m-k$ entries allowed on every prepared route and $(k-1)/k$ for the remaining $k$. Every other direction gives zero. Taking them in this order gives the curve. With all routes present $a=0$, $b=1/(m-1)$ and the initial fidelity is $(m-1)/m$.

**A noisy exclusion.** Use all $m$ routes, equal target amplitudes and an accessible purification. Give the previously forbidden entry probability $e$ and each other entry probability $h=(1-e)/(m-1)$. For $`0<e<1`$ put

$$
 s_-=\frac{m e h}{h+(m-1)e},\qquad s_+=e^2+(1-e)h .
$$

The curve is

```math
 G(s)=
 \begin{cases}
 s & s\le s_-,\\
 \big(\sqrt{e x}+\sqrt{(1-e)(1-x)}\big)^2/m
   &s_-<s<s_+,\quad x=(h-s)/(h-e),\\
 1/m & s\ge s_+ .
 \end{cases}
```

At $e=1/m$ the middle interval is empty. At $e=0$ use the preceding all-route result. At $e=1$ the protected record identifies the route perfectly, and $G(s)=s/m$.

To verify this, decompose by notebook entry. The $m$ blocks coincide up to permutations, so one may discard off-block effects and use the average relabelled effect in every block. After combining their weights, $\Gamma$ is diagonal with entries $e,h,\ldots,h$ and $H=[v]/m$, where $v=(\sqrt e,\sqrt h,\ldots,\sqrt h)$. The exact formula in section 2 gives $s_-$. Accepting $[v]$ gives $s_+$ and all the available score $1/m$.

Between these endpoints use the first coordinate and the uniform vector on the others. On this plane accept the unit vector $(\sqrt x,\sqrt{1-x})$. Its probability and score give the middle formula. At $s_-$ the direction is proportional to $\Gamma^{-1}v$ and at $s_+$ it is $v$. The score on this arc is concave by the square-root product, with endpoint slopes one and zero since it touches the bounds $s$ and $1/m$ at interior values of $x$. For an interior slope $t$ the vector is stationary for $H-t\Gamma$, hence an eigenvector. Both entries and the off-diagonal matrix element are positive, so it is the upper eigenvector on the plane. Its eigenvalue is positive because $v^\dagger\Gamma^{-1}v=m$ and $t<1$. All other directions in its orthogonal eigenspaces have nonpositive eigenvalues because $H$ has rank one. Section 1 gives optimality.

For three routes at $e=0.01$ exact success reaches only $0.02883$ to five decimal places. Allowing success probability $0.10$ gives fidelity about $0.89739$, compared with $2/3$ for a strict exclusion. The [replay](fidelity.txt) gives other calculated examples.

## 4. Stability and its limits

For two reference preparations at trace distance $`\delta=\frac12\|[\Psi]-[\widetilde\Psi]\|_1`$ with the same target, the optimal curves satisfy

$$
 |G(s)-\widetilde G(s)|\le\delta,\qquad
 |F_{\max}(s)-\widetilde F_{\max}(s)|\le\delta/s .
$$

Indeed $g-ts$ is the expectation of $E\otimes I_R\otimes([c]-tI_D)$, whose eigenvalues lie in $[-t,1-t]$ for $0\le t\le1$. Shifting by $tI$ gives an effect, so the expectation changes by at most $\delta$. Maximizing over $E$ and minimizing over $t$ preserves this bound. For one fixed effect the probabilities differ by at most $\delta$. If both are positive, choosing $t$ equal to either conditional fidelity shows that their difference in fidelity is at most $\delta/\max(s,\tilde s)$.

For **reoptimized** curves one can replace $\delta$ by

```math
 \sqrt{1-\left(\frac1m\sum_i\|\sqrt{D_i}\sqrt{\widetilde D_i}\|_1\right)^2}.
```

Independent label-controlled unitaries on $A$ can be absorbed into the optimization. After padding if needed, maximize each real tag overlap by the singular value decomposition of $\widetilde T_i T_i^\dagger$. Its trace norm equals the summand by polar decomposition. The displayed expression is the pure-state trace distance after this alignment. A fixed uncalibrated instrument lacks this protection. Merely reversing the phase of one of two identical tags leaves both protected states unchanged but takes the usual equal-superposition projection from the plus to the minus output.

**Cancellation.** With two equally weighted routes and pure protected tags of absolute overlap $u$, take $A$ trivial. Then $\Gamma=I/2$ and $H$ has eigenvalues $(1\pm u)/4$. Thus $G(s)=\theta\min(s,1/2)+(1-\theta)\max(0,s-1/2)$ for $\theta=(1+u)/2$. At $u=0.98$ one gets fidelity $0.99$ at $s=1/2$ despite zero exact coefficient.

Choose tag phases for positive overlap. The successful reference data at $s=1/2$ are a mixture of the plus and minus vectors with weights $\theta,1-\theta$. Replace the labels by $z_1=(\epsilon,\sqrt{1-\epsilon^2})$, $z_2=(\epsilon,-\sqrt{1-\epsilon^2})$. The desired sum points along the first axis for $\epsilon>0$, but actual conditional fidelity is

$$
 \frac{\theta\epsilon^2}{\theta\epsilon^2+(1-\theta)(1-\epsilon^2)} .
$$

It tends to zero at fixed $\theta<1$. A quantitative guarantee for other data therefore needs control over the output norm. For $Zc\ne0$ and actual success $s_Z=\mathrm{Tr}(ZWZ^\dagger)>0$, the infidelity is bounded by $`\|Z\|_{\rm op}^2(s-g)/s_Z`$. Indeed the projection perpendicular to $Zc$ kills the component from $c$, and the remaining reference mass is $s-g$. The success rates and curves above refer to the orthogonal reference labels.
