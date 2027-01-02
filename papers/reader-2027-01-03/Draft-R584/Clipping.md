# Replace the forbidden event with a finite price

**Bounded Observer R584 · Written theorem and independent controls**  
[Finite maintenance](Pressure.md) · [Response of the efficient device](Persistence.md) · [Audit of a cartridge](Audit.md) · [Calculation](clipping.py) · [Transcript](clipping.txt)

A never-observed event might simply be rare. The hard cutoff in the earlier selection proof cannot be certified by a finite sample. Here we allow **any** finite interior, including devices that can empty the switch many more times than the target length. A finite fee attached to an actual run of $D$ successes can select the same interaction. This change replaces a structural premise by a specific test and resource contract.

## 1. Claim and limits

Keep the stationary product at the contact and the $m\ge2$ pooled-port work law of [Pressure](Pressure.md). Drop $B^D=0$. Write $B=\langle0|e^{-iH}|1\rangle$ in time units $T$, and let

```math
 s_j=\mathrm{tr}\,\sigma(B^\dagger)^j B^j,\quad p=s_1,\quad
 A_D=\sum_{j=0}^{D-1}r^{-j},\quad K=1-1/A_D,\quad A=m-1.
```

The probability $s_D$ refers to successive loads on a single retained interior. As before $C$ is the mean first load increment in units $\hbar/T$. Choose a price $\lambda$ strictly above onset and use the hard-cutoff value $\Gamma=\Gamma(\lambda)>0$ from [Pressure, sections 3–4](Pressure.md). Then

$$
 \boxed{\lambda p-C\ \le\ \Gamma+H_{\rm fee}s_D}
$$

for all designs, for example at any

$$
 H_{\rm fee}>\frac{\lambda^D K^{D-1}}{A_D\Gamma^{D-1}}.
$$

The tilted ladder still attains equality. With this strict fee margin it is the only optimum up to a hidden basis change and independent silent motion. Write $\epsilon=\Gamma-\lambda p+C+H_{\rm fee}s_D$. The distance to the same ladder for **all** the later experiments of [Persistence](Persistence.md) obeys

$$
 d_t\le O(\epsilon+t\sqrt\epsilon)
$$

as $\epsilon$ tends to zero. Constants can depend on $r,D,m,\lambda,H_{\rm fee}$. Neither the hidden dimension nor the future intervention count enters them. A sharper example below uses $H_{\rm fee}=4$ in the three-level case. This is a choice of incentives. How the laboratory covers repeated loading, renewal and fluctuations is a separate matter in [Audit](Audit.md).

## 2. Clipping a product without preserving its paths

For $0<\delta<1$ split the input spectrum of $Z=B^\dagger B$ at $\delta$. Let $X$ project onto squared singular values at least $\delta$, $`k=\mathrm{tr}\,\sigma X`$ and $`p_{\rm weak}=\mathrm{tr}\,\sigma Z(I-X)`$. The bound we need is

$$
 \boxed{k+p_{\rm weak}/\delta\ \le\ K+\frac{s_D}{A_D\delta^D}.}
$$

A dimension count alone can leave a factor $A_D$ too much on the weak term. A different argument controls both the number of strong directions and the unused part of every weak one.

For a matrix $U$, let $[U]$ replace each singular value by its minimum with one. Put $Y=B/\sqrt\delta$ and $`R_j=\mathrm{tr}\,\sigma [Y^j]^\dagger [Y^j]`$. In particular $R_0=1$ and $R_1=k+p_{\rm weak}/\delta$. Stationarity gives $\sigma Y=rY\sigma$. Clipping $Y^j$ preserves the weight shift by $r^j$ since it multiplies on the right by a function of $(Y^\dagger)^jY^j$ commuting with $\sigma$.

On each source eigenspace of $\sigma$, the intervening and final weights are fixed. On these rectangular maps $[Y][Y^j]$ is $Y^{j+1}$ multiplied by contractions on the left and right. Indeed one may reduce the singular values of $Y$ on its left and of $Y^j$ on its right. Each singular value of the product is bounded by the corresponding one of $Y^{j+1}$, by the variational characterization of singular values, and also by one. Hence the sum of their squares is bounded by the sum for $[Y^{j+1}]$. Multiplying by the input weight and summing gives

```math
 \begin{aligned}
 R_{j+1}
 &\ge \mathrm{tr}\,\sigma [Y^j]^\dagger [Y]^\dagger [Y][Y^j]\\
 &\ge R_j-r^{-j}(1-R_1).
 \end{aligned}
```

The second line uses $[Y^j]\sigma[Y^j]^\dagger\le r^{-j}\sigma$ against the positive loss $I-[Y]^\dagger[Y]$. Summing the recursion yields $1-A_D(1-R_1)\le R_D\le s_D/\delta^D$, proving the claim.

One cannot replace this argument by assuming the product of clipped steps has the same cutoff. On hidden levels of dimensions $1,2,2,1$, use successive blocks $(1,1)^\top/\sqrt2$, $\mathrm{diag}(1,1/2)$ and $(1,-2)/\sqrt5$. They define a contraction $B$ respecting the weight shift with weight proportional to $r^j$ on level $j$. Its cube vanishes, whereas the cube of $[3B]$ has norm $1/\sqrt{10}$. The middle cancellation changes.

## 3. Where every unit of the loss goes

Use the visible block reduction and singular pairs of [Persistence, section 3](Persistence.md). The weighted trace $\tau$ gives a matched pair the same weight $\alpha_i$ on both sides. Pair $i$ has squared transfer $z_i$ and spectral mean distances $X_i,Y_i$ to the lower and upper endpoints. Distinguish the scalar $X_i$ from the projection $X$. Let $u$ be the maximum energy width at any total label and let $d=1+r$. Define

```math
 \phi(u)=\max_{0\le y\le\min(u,\pi),\,0\le a\le1/2}
 [4\lambda a(1-a)\sin^2(y/2)-dya],\qquad
 \widehat\phi=\min\{\lambda,(\Gamma+Au)/K\}.
```

The scalar inequality $\lambda z_i-X_i-rY_i\le\phi(u)$ uses no cutoff. By definition of the hard optimum, $\phi(u)\le\widehat\phi$. Also $\widehat\phi\ge\Gamma/K>0$. Choose $0<\theta<1$ and put

$$
 \delta=\theta\widehat\phi/\lambda,\qquad
 L=K+s_D/(A_D\delta^D)-k-p_{\rm weak}/\delta .
$$

By section 2, $L\ge0$. Keep only strong pairs in the spectral sum and define two nonnegative quantities

$$
 E_0=C-Au-\sum_{\rm strong}\alpha_i(X_i+rY_i),\qquad
 E_1=\sum_{\rm strong}\alpha_i[\phi(u)-\lambda z_i+X_i+rY_i].
$$

The first covers the gap excess and also the endpoint distances of all unused directions, including the weak ones. The second covers each strong spectral and survival deficit as in Persistence. Expanding gives the **exact identity**

```math
 \begin{aligned}
 \epsilon={}&\Gamma+Au-K\widehat\phi + k(\widehat\phi-\phi(u))
         +E_0+E_1+\widehat\phi L\\
 &+(\widehat\phi/\delta-\lambda)p_{\rm weak}
 +\left(H_{\rm fee}-\frac{\widehat\phi}{A_D\delta^D}\right)s_D .
 \end{aligned}
```

The weak coefficient is $\lambda(1/\theta-1)>0$. The fee to beat is at most

$$
 \frac{\widehat\phi}{A_D\delta^D}
 =\frac{\lambda^D}{\theta^D A_D\widehat\phi^{D-1}}
 \le \frac{\lambda^D K^{D-1}}{\theta^D A_D\Gamma^{D-1}} .
$$

For the stated general fee take $\theta$ sufficiently close to one to leave a strictly positive uniform margin. Every term is then nonnegative. In particular $s_D,p_{\rm weak},L,E_0,E_1=O(\epsilon)$ and $k=K+O(\epsilon)$ since $\delta$ is bounded away from zero. For small loss $k\ge K/2$. The first two terms now imply $\Gamma+Au-K\phi(u)\le2\epsilon$. At zero loss we have $s_D=0$ and the exact theorem applies.

## 4. Recovering the full operational estimate

Here are the changes needed to [Persistence, sections 3–5](Persistence.md). They matter because the weak modes can have arbitrarily high rank.

1. Use the strong input and output projections for the active columns throughout. The scalar maximum estimate forces $`|u-y_*|=O(\sqrt\epsilon)`$. The controlled quantities $E_0,E_1$ therefore give the same endpoint and width estimates. In particular
   $`\sum_{\rm strong}\alpha_i(\sqrt{z_i}-\sqrt{z_*})^2=O(\epsilon)`$ where $`z_*=p_\lambda/K`$.
2. In the phase-adjusted polar part $V$ keep only the strong singular vectors. In the off-diagonal estimate the omitted weighted sum of singular values is at most $\sqrt{p_{\rm weak}}$ by Cauchy–Schwarz. The chord factor stays bounded near $`y_*<\pi`$. The inactive squares are still charged by $E_0$. Thus the weighted trace norm of the generator error remains $O(\sqrt\epsilon)$.
3. Let $S$ be the full phased transfer divided by $`\sqrt{z_*}`$ before the polar reduction, as in Persistence. Its weighted squared distance from $V$ is the strong singular error plus $p_{\rm weak}$, divided by $`z_*`$. Further,
   $`\|S^D\sqrt\sigma\|_2^2=s_D/z_*^D=O(\epsilon)`$
   since the label phases depend only on the starting label along each path. Applying the telescoping estimate to $V^D-S^D$ gives $`\|V^D\sqrt\sigma\|_2^2=O(\epsilon)`$. Thus the auxiliary contraction has both the small tail and the small absolute cap discrepancy needed in [Forecast](Forecast.md).
4. The column and adaptive evolution estimates now apply unchanged, giving the stated $O(\epsilon+t\sqrt\epsilon)$ error. These are unconditional distances. A rare outcome can carry a larger conditional discrepancy.

## 5. An explicit fee for the three-level example

Take $r=1/2,D=3,m=2,h=1$ and $\lambda=e$ the break-even price of [Pressure](Pressure.md), so $\Gamma=1$, $A_D=7$, $K=6/7$, $A=1$. The following choices suffice,

$$
 \theta=0.99,\qquad H_{\rm fee}=4.
$$

**Low widths.** First $\lambda<6.45$. At price $6.45$ use $y=2.53,a=0.419$ and the degree-seven lower Taylor polynomial for $\sin(y/2)$. The return exceeds $1.002$. Next, if $u\le1.8$ then
$\lambda p-C\le\phi(u)-u<0.924$
even with no cutoff. Indeed sum the scalar inequality over every pair using total weight at most one. For a fixed $a$, the two-point return net of width cost, divided by $y$, is nondecreasing up to $1.8$. This follows from $y\cot(y/2)\ge2(1-0.9^2/2)>1$ there for $y>0$. Hence a positive return is bounded by its endpoint value at $y=1.8$. Bound $\sin(0.9)$ above by its degree-five polynomial, use $\lambda\le6.45$ and maximize the resulting quadratic in $a$. [Exact rational calculations](clipping.py) give the displayed bound. Both sine bounds follow from the alternating series with decreasing terms. This regime has loss exceeding $0.076$ before adding any fee. In particular it cannot approach equality.

**Other widths.** For $u>1.8$ the penalty coefficient satisfies

```math
 \frac{\widehat\phi}{A_D\delta^D}
 =\frac{1}{7(0.99)^3}
 \max\!\left\{\lambda,\lambda^3\left(\frac K{1+u}\right)^2\right\}
 \le \frac{\max\{6.45,6.45^3(K/2.8)^2\}}{7(0.99)^3}
 <3.71 .
```

Thus four leaves a uniform positive margin throughout the only regime that can have small loss. In particular **all** eligible finite devices, with or without a zero tail, obey

$$
 \boxed{e p-C-4s_3\le1.}
$$

The exact three-level optimum has zero triple rate, so the new test costs it no penalty. For any controller using these resources the intended cash flow is a rebate $e$ on a first success and a separate debit four on a triple. Ignoring the additional physical costs of checking the triple would invalidate the resource interpretation.

## 6. The fee cannot generally be zero

Use the efficient tilt $`y_*,a_*`$ from the $D$-level problem in a **longer** ladder of length $D'>D$. Write $K'=S_{D'-1}/S_{D'}$. Its first return before penalty exceeds $\Gamma$ by $`(K'-K)\phi(y_*)`$. The probability of $D$ successes is $`z_*^D S_{D'-D}/S_{D'}`$. Since $K'-K=S_{D'-D}/(A_D S_{D'})$, a necessary condition for the signed bound is

```math
 H_{\rm fee}\ge \frac{\phi(y_*)}{A_D z_*^D}.
```

At equality these larger alternatives tie, so uniqueness requires strict inequality. In the example this lower limit is about $0.84571$. Four is a sufficient price. Determining the smallest sufficient price over all interiors remains open. The [transcript](clipping.txt) distinguishes the rational example bounds from grid and random-matrix checks. No hardware measurements or formal operator proof are claimed.
