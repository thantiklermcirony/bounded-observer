[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Matching.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Matching all the gravitating energy accounts

[Quantum probe](README.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R123/Deposit/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R123/Deposit/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean) · [Axioms](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit-log.txt)

The inputs are the spherical shell model used in R122, two identical gravitating species with distinguishable internal labels and a specified material response. We first derive the transfer law and show that a finite number of label changes balances every site. We then solve the inverse problem with just one receiver.

## 1. Shell stress and transfer

Set $c=\hbar=1$ with positive $G$. The source has fixed areal radius $r$ and flat interior. Receiver radii satisfy $`r<R_1<\cdots<R_{n-1}`$. Outside the last body the mass is constant. Each gap has its own outgoing retarded time $u$, radial coordinate $\rho$ and outgoing Vaidya metric

```math
 ds^2=-f\,du^2-2\,du\,d\rho+\rho^2 d\Omega^2,\qquad
 f=1-2GM(u)/\rho,\qquad T_{uu}=-M_{,u}/(4\pi\rho^2).
```

Use decreasing or constant mass functions. The two species partition this stress along the outgoing rays. The field equations and the thin shell junction rule are physical inputs. For related conventions compare [Baccetti, Mann and Terno, Appendix B](https://arxiv.org/pdf/1610.07839#page=7).

At a static shell of radius $R$ let $x$ and $y_{\rm out}$ be the positive inner and outer values of $\sqrt f$, with $`y_{\rm out}<x\le1`$. Write $z$ for the value on the side in use, $\tau$ for shell proper time and $L$ for local luminosity integrated over the sphere. Then

```math
 d\tau=z\,du,\qquad L=-M_{,u}/z^2,\qquad R\,dz/d\tau=GL.
```

For a shell normal pointing toward increasing radius the mixed angular and time curvatures are

```math
 K^\theta{}_\theta=z/R,\qquad
 K^\tau{}_\tau=(1-z^2)/(2Rz)+GL/(Rz).
```

Indeed the radial unit normal covector is $d\rho/z$. The time curvature is its contraction with the shell acceleration, using $\Gamma^\rho_{uu}=(f_{,u}+ff_{,\rho})/2$. Taking the exterior minus interior jumps gives the proper mass and tangential pressure. Writing $v=y_{\rm out}$,
$$
 m=4\pi R^2\sigma=R(x-v)/G,\qquad
 8\pi GRp=\tfrac12(x-v)(1/(xv)-1)+G(L_o/v-L_i/x).
$$
Thus $\dot m=L_i-L_o$. The supports have nonzero stress and no area work. Across any one gap the same $u$ labels the two boundary events on one ray. Hence a near-side energy element reaches the far side multiplied by $v_{\rm near}/x_{\rm far}$, and luminosity by its square. There is no read before the outgoing front reaches that receiver.

Let each intermediate absorber transmit a constant fraction $k\in(0,1)$ of each local incident power. Prepare $v=kx$ initially. Then $\dot v=k\dot x$ preserves the match. The flux term in the pressure vanishes and $p/\sigma=(1/(xv)-1)/4$. The dominant energy inequality $|p|\le\sigma$ requires $xv\ge1/5$. At the source $x=1$ and $L_i=0$, so require $GL_o\le(1-v)(5v-1)/2$. At the final receiver take $k=0$, $L_o=0$ and constant **positive** outer lapse $v$. For $xv\ge1/5$ the remaining lower pressure bound is $GL_i\le(x-v)(3x+1/v)/2$. These constraints permit a finite time interval of operation. They do not establish material stability.

## 2. The transfer family

Let $F$ increase from zero to $P$ as proper energy leaves the source. Its outer lapse increases from $y$ to $Y=y+GF/r$ and stays below one. Put $a_i=r/R_i$, $`K_i=\prod_{j<i}k_j`$ with $K_1=1$. In a gap the same mass gives $R_{\rm far}(1-x_{\rm far}^2)=R_{\rm near}(1-v_{\rm near}^2)$. Inductively the inner lapse at each receiver satisfies
$$
 x_i(F)^2=b_i+a_iK_i^2Y^2,\quad b_1=1-a_1,\quad
 b_{i+1}=1-R_i/R_{i+1}+(R_i/R_{i+1})k_i^2 b_i.
$$
Accordingly the cumulative deposited proper energy and its slope are
$$
 D_i(F)=(1-k_i)R_i(x_i(F)-x_i(0))/G,\qquad
 D_i'(F)=(1-k_i)K_i^2Y/x_i(F).
$$
The slope is positive and strictly increasing since $b_i>0$. Also count the source expenditure as $D_0(F)=F$. These are several local proper energies, with different clocks. Their simple sum is not an energy balance at infinity.

Change variable to $s=Y^2$ and set $\lambda_0=0$, $\lambda_i=b_i/(a_iK_i^2)$ for receivers. Then
$$
 \lambda_1=(R_1-r)/r,\qquad
 \lambda_{i+1}-\lambda_i=(R_{i+1}-R_i)/(rK_{i+1}^2)>0.
$$
Each $dD_i$, including the source, is now a positive constant multiple of $(s+\lambda_i)^{-1/2}ds$.

## 3. The minimum number of switches

**Theorem.** For $n$ locations including the source under these hypotheses, the two pure species can alternate so that each contributes exactly half the final amount at every site. Exactly $n$ switches are necessary and sufficient, and the minimal schedule in cumulative energy is unique up to exchanging the species. The statement concerns pure labels with finite switches. A mixed beam with equal proportions everywhere would make the question trivial.

Write $\eta(s)=\pm1$ for the current label. The condition is $`\int\eta\,dD_i=0`$ for all sites. For background on simultaneous signed splits see [Lazarev and Lieb on the Hobby–Rice theorem](https://arxiv.org/abs/1205.5059). We give the argument including minimality and uniqueness for this family.

For distinct nonnegative shifts and any $\alpha>0$, a nontrivial combination of $m$ functions $(s+\lambda_j)^{-\alpha}$ has at most $m-1$ zeros counted with multiplicity on our positive interval. Multiply by $(s+\lambda_m)^\alpha$ and differentiate. After removing the common positive factor $\alpha(s+\lambda_m)^{\alpha-1}$ the result is a combination with exponent $\alpha+1$ on the first $m-1$ shifts and coefficients multiplied by $\lambda_j-\lambda_m$. Induction and Rolle's theorem prove the claim. A multiple of just the last term has no zeros.

If a proposed split has $`k<n`$ changes, solve the $k$ homogeneous vanishing conditions at these changes in the first $k+1$ functions. A nonzero coefficient vector exists. Its function has exactly these simple zeros and no others. After a possible sign change it always agrees in sign with $\eta$ away from the cuts, contradicting the integral conditions.

For existence, append a further distinct shift and approximate its function by the span of the original $n$ functions in integrated absolute value. The minimum is attained by finite-dimensional norm coercivity and continuity. The residual has at most $n$ zeros and is nonzero almost everywhere. Differentiating the integral at the minimum in each basis direction is justified by domination by the corresponding basis function. Thus its sign is orthogonal to all $n$ functions. The lower bound forces exactly $n$ changes.

For uniqueness, interpolate any other minimal split by vanishing at its $n$ changes in the augmented family. The extra coefficient cannot vanish by the zero bound, so rescale it to one. The sign of the interpolating residual agrees with the proposed split up to overall sign, hence is orthogonal to the approximating span. The supporting inequality for absolute value makes this another minimizing residual. If two minimizers had opposite signs on positive measure, their midpoint would have strictly smaller norm. Therefore the changes coincide. This also indicates why a strictly linear transfer, or coincident shifts, must be excluded from the count.

### The limit of infinitely many sites

There is a qualitative change if the same two histories must agree for infinitely many distinct shifts. **The final ledgers then determine the entire label history almost everywhere in cumulative expenditure.** This holds even if arbitrary continuously mixed proportions are permitted.

To prove it, let $\eta$ be the difference between the two fractions of species $A$, now any bounded measurable function on the common $s$ interval $[s_0,s_1]$ with $s_0>0$. Ledger equality says

```math
 H(\lambda)=\int_{s_0}^{s_1}\eta(s)(s+\lambda)^{-1/2}\,ds=0
```

for infinitely many nonnegative shifts. If they have a finite accumulation point, real analyticity on $(-s_0,\infty)$ forces $H$ to vanish identically. Local power series under the integral are valid by uniform convergence on sufficiently small closed neighborhoods. Otherwise there is a sequence of zeros tending to infinity. Either way,

```math
 J(z)=\int_{s_0}^{s_1}\eta(s)(1+sz)^{-1/2}\,ds
```

has zeros tending to $z=0$ from above by taking $z=1/\lambda$. This function is analytic for $|z|<1/s_1$. Its Taylor coefficients are the moments $`\int s^j\eta(s)\,ds`$ times nonzero binomial coefficients. All moments vanish. By polynomial density the signed measure $`\eta(s)\,ds`$ is zero, as claimed.

This is an injectivity result with exact real numbers. It supplies neither stable inversion from noisy data nor existence of an infinite gravitating shell solution. Even for a finite family, if each pure segment needs at least $e>0$ source energy then the exact hiding protocol requires $(n+1)e\le P$. Bounded resolution and a finite pulse restrict which arrays can be fooled. The quantum probes in the example recover an order bit that the final scalar records at any one finite array can lose.

## 4. Recovering the coupling from a null balance

Use a separate two-body experiment with one full absorber at $R$ and $a=r/R\in(0,1)$. Then
$$
 X(F)=\frac R G\left(\sqrt{1-a+a(y+GF/r)^2}-\sqrt{1-a+a y^2}\right).
$$
Two switches that split the source evenly must lie at $\beta P$ and $(\beta+1/2)P$. Balance at the receiver means
$$
 X((\beta+1/2)P)-X(\beta P)=X(P)/2.
$$
The left side increases continuously and strictly from below to above the target as $\beta$ runs from zero to one half, by the increasing slope. One can search for the null without knowing $G$ or the starting lapse. Repeat trials must have the same starting state.

Given this null position, the measured total $X(P)$ and calibrated $r,R,P$, define

```math
 h=\sqrt a\,X(P)/P,\quad \delta=1/4-\beta.
```

To derive the inverse, introduce $c_0=ry/(GP)$, $\ell=(1-a)r^2/(a G^2P^2)$ and $W(t)=\sqrt{\ell+(c_0+t)^2}$. Then $`W(t)-W(0)=\sqrt a\,X(tP)/P`$. The chords of lengths one and one half along the horizontal axis have the same slope $`0<h<1`$. For a chord of horizontal length $l$ centered at $m$ in the coordinate $c_0+t$, its endpoint heights $u$ on the right and $v$ on the left satisfy
$$
 u-v=hl,\qquad u+v=2m/h,\qquad
 (1-h^2)(m^2-h^2l^2/4)=h^2\ell.
$$
These follow by taking differences of squares and then squaring the expression for $u$. The centers are $M=c_0+1/2$ and $M-\delta$. Subtracting the two chord identities gives $2M\delta-\delta^2=3h^2/16$, so $\delta>0$. Consequently
$$
 M=\delta/2+\frac{3h^2}{32\delta},\qquad
 \ell=(1-h^2)(M^2/h^2-1/4),\qquad
 G=\frac rP\sqrt{\frac{1-a}{a\ell}},\qquad
 y=(M-1/2)GP/r.
$$
This determines both unknowns within the model. Reject invalid domains, inadmissible pressures, or a failure to reproduce the data on substitution. A known scale for proper energy and radii is essential. As the transfer becomes nearly linear the inversion becomes ill-conditioned. For an exactly affine transfer starting at zero every source-balanced position works. A new run at a different fluence with the same initial preparation gives an overdetermined test, including its predicted balanced position. Additional losses or changes of apparatus are confounders.

## 5. A certified three-body schedule

Take $G=1$, $r=8$, $y=3/4$, $R_1=12$, $R_2=18$, $k_1=9/10$, $k_2=0$. At the start $x_1^2=17/24$, $v_1=0.9 x_1$, $x_2^2=1/3+0.54(17/24)$ and $v_2=x_2(0)-2/18$. The source and final shell each start with proper mass 2. Let $P=1.5$ and $F=P t^2(3-2t)$ with $t=\tau_{\rm source}/50$ between zero and one, extended by constants outside. The source retains proper mass $0.5$. All intervening masses remain positive and all luminosities are at most $0.045$. In particular

- The source lapse is at most $15/16$ and at least $3/4$, so its luminosity allowance is at least $(1/16)(11/4)/2>0.045$.
- The intermediate product $x_1v_1$ is at least $0.9(17/24)>1/5$.
- At the last shell $x_2>0.8$, $v_2>0.68$ and $x_2-v_2\ge1/9$. Both the product condition and the luminosity bound hold with strict margin.

The three cuts are within $10^{-7}$ of $0.207451570799$, $0.725059530727$, $1.267607959928$, respectively. The existence proof in Section 3 does not locate them. Here is the additional certificate in [the calculation](../../../../papers/records-2026-12-25/Inside-R123/Deposit/check.py).

Write $u$ for the printed center vector and $q=10^{-7}$. For cut vector $t$ define
$$
 B_i(t)=2D_i(t_1)-2D_i(t_2)+2D_i(t_3)-D_i(P),\qquad
 J_{ij}(t)=2(-1)^{j-1}D_i'(t_j).
$$
Compute a candidate preconditioner $A$ by rounding a floating inverse of $J(u)$ to eight decimals. Everything used to **accept** it is rational. Integer square roots bracket all needed roots by multiples of $10^{-32}$ one step apart. Monotonicity of the derivatives gives enclosures from the endpoints of each component interval. Interval linear combinations give

```math
 \|A B(u)\|_\infty<q/2,\qquad
 \|I-AJ(t)\|_\infty<1/2
```

throughout the closed cube of radius $q$ in the maximum norm. The map $t\mapsto t-AB(t)$ is a contraction into this cube. Its fixed point is a zero of $B$ because the second bound implies $AJ$ is invertible and hence $A$ is invertible. The cube lies strictly inside the ordered domain. The same enclosures verify both first deposits exceed four probe widths and separate the far deposit from the constant-gain comparator at the veto.

## 6. Replay and limits

Run Python with NumPy installed and assertions enabled using `python -B check.py`. The [transcript](../../../../papers/records-2026-12-25/Inside-R123/Deposit/check.txt) includes separate illustrative transfer arrays of two through eight sites. Those arrays use 97% transmission at every intermediate shell and do not duplicate the three-body example above. Small decimal residuals in these auxiliary arrays are numerical checks of the matching calculation. They do not certify an apparatus at each site. Other checks include 250 synthetic inverse recoveries, 2001 stress samples on the explicit example and the quantum probe calculation. The force integral uses the triangle change of variables in [the quantum argument](README.md) followed by polynomial quadrature.

Run `lean -DwarningAsError=true Deposit.lean` with the project's Mathlib environment. The [Lean file](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean) proves selected algebraic implications in the transfer, inversion, ledger, gate and uncertainty arguments. The [report](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit-log.txt) lists their axiom dependencies. The finite-shell construction uses ideal labels, carefully prepared initial masses and fixed radii. It recovers the coupling conditional on the assumed field equation. Neither the matching theorem nor the inverse selects that equation from bounded observation.
