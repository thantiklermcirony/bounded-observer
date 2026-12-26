# Can a hidden controller imitate the square-root clock?

**R192 working result · Daniel John Murray's Bounded Observer programme · Analytical and synthetic checks only**

[Working guide](README.md) · [Clock comparison](Gravity.md) · [Replay](alternatives.py)

A single rate computed from the total mean energy leaves a signature even when the controller contributes unknown energy. There is a sharper five-setting statistic than the fourth difference for that situation. But **two hidden records with separately calculated rates can copy all five short-time coefficients**. A continuous mixture can copy the entire curve on an interval. Looking at how the clock returns over time separates those alternatives.

These conclusions depend on what counts as the source of a clock rate, and on whether conditioning on a record changes its dynamics. There is no inference here from boundedness alone.

## 1. One mean, even inside a larger apparatus

Let the hidden record $\lambda$ be fixed during a run. Within each record allow arbitrary finite extra degrees of freedom, a launch density matrix $\rho$, a fixed projection $P$ with $P\rho=\rho$, and a fixed positive gain $\kappa$. Read the probability of $Q=I-P$. Allow any affine Hermitian source $M(s)=A+sB>0$ throughout the setting interval. All these objects can depend on the record. Its prior probability must be independent of the setting and duration. A stationary mean-rate branch has

$$
 G(s)=\frac{\kappa M(s)}{2\sqrt{m(s)}},\qquad
 m(s)=\mathrm{tr}(\rho M(s)),\qquad
 V(s)=\lim_{t\to0}\frac{p_s(t)}{t^2}
 =\frac{\kappa^2\mathrm{tr}(Q M(s)\rho M(s))}{4m(s)} .
$$

This follows by expanding $Q e^{-itG}P$ at zero. The mean is conserved. Including every record in one larger density matrix and computing **one global rate** gives just one such quotient. An incoherent average of separately evolved records gives a sum of quotients.

The numerator is quadratic and the denominator is positive affine. A varying denominator can give a strictly positive fourth difference, even for $M(s)=(1+0.1s)I+s Z$ on the active half of a Bell pair, where $V(s)=s^2/[4(1+0.1s)]$. Define instead

$$
 D(a,b)=\frac{(V(a)-V(0))/a-(V(b)-V(0))/b}{a-b} .
$$

For ordered distinct negative $a_i$ and ordered distinct positive $b_j$, form the matrix $D(a_i,b_j)$. **With at most $k$ different normalized mean slopes its rank is at most $k$.** Indeed, each quotient is affine plus a constant times $s^2/(1+cs)$, where $c=m'(0)/m(0)$. Its contribution is a multiple of $1/[(1+ca)(1+cb)]$. No independent check of zero trace or the mean slope is required. The test still needs a fixed launch and an affine physical control.

### Strict separation for the square root

For the coherent reference preparation in [the clock comparison](Gravity.md), with $n$ active levels and $B$ not proportional to $A$, **all these square determinants are strictly positive**, even for noncommuting $A,B$. Thus $2k+3$ settings including zero suffice to reject $k$ slopes in exact data.

Use the integral in that note with $L_s=M(s)\otimes I$, $R_s=I\otimes M(s)$, $K_s=L_s+uR_s$, $u>0$, unmarked matrices at $s=0$ and primes denoting setting derivatives. Put

$$
 C=K^{-1/2}K'K^{-1/2},\qquad
 F=K^{-1/2}(L'-K'K^{-1}L).
$$

The affine terms cancel in the divided difference. With $P_C$ the spectral projection measure of $C$,

```math
 D(a,b)=\int\frac{d\nu(c)}{(1+ac)(1+bc)},\qquad
 \nu(S)=\frac1{\pi n^2}\int_0^\infty
 \mathrm{tr}(F^\dagger P_C(S)F)\,\frac{du}{u^{3/2}} .
```

This measure is finite since $F=O(u)$ near zero and $O(u^{-1/2})$ at infinity. The spectrum lies between the extremes of $T=A^{-1/2}BA^{-1/2}$ by the corresponding inequalities for $K',K$. Every denominator is positive.

Why must there be infinitely many slopes? As $u$ decreases to zero,

$$
 C\to T\otimes I,\qquad
 F/u\to TA^{-1/2}\otimes A-A^{-1/2}\otimes B.
$$

For an extreme eigenvalue $d$ of $T$ with projection $P_d$, the limiting projection of $F/u$ is $P_d A^{-1/2}\otimes(dA-B)\ne0$. Continuity of the spectral projection onto this separated cluster gives positive measure in every neighborhood of $d$. Yet $d$ itself has no mass. If $Cw=dw$, then $v=K^{-1/2}w$ satisfies $(L'-dL)v=(R'-dR)v=0$, since these two matrices have the same semidefinite sign and their positive weighted sum annihilates $v$. Therefore $w^\dagger F=0$. A finite support is impossible.

Expanding the determinant of order $j$ and symmetrizing gives the integral against $\nu^{\otimes j}/j!$ of

```math
 \det[(1+a_i c_\ell)^{-1}]\,\det[(1+b_i c_\ell)^{-1}] .
```

For distinct slopes these two Cauchy determinants have the same nonzero sign. Clearing denominators gives the product of the two Vandermonde factors times $(-1)^{j(j-1)/2}$ in each determinant. The integrand is positive on a set of positive measure, proving the claim.

For the qubit $A=I,B=Z$ put $h=0.4,H=0.8$. The target is

```math
 V_*(s)=\frac{1-\sqrt{1-s^2}}2,\qquad
 R(s)=\frac{4V_*(s)}{s^2}=\frac{2}{1+\sqrt{1-s^2}} .
```

Using rows $-H,-h$ and columns $h,H$ gives determinant $0.0056719743$. Errors of at most $e$ in the five coefficients perturb each entry by at most $w=2e/h^2$ and the determinant by at most $4Mw+2w^2$, with $M$ the maximum absolute starting entry. Here $M=0.3125$ and $e=0.00025$ keeps the determinant positive. For an actual rejection use the measured $M$ and require the measured determinant to exceed the error bound. Higher orders can be poorly conditioned.

## 2. An exact two-record copy and the cost of conditioning

Retain the active qubit and inert Bell reference. Add a two-state controller in $|0\rangle$ with $Z_C|0\rangle=|0\rangle$, and an independent fair record $\lambda=\pm1$. Read return of the Bell pair, ignoring the controller, so $P=|\Phi\rangle\langle\Phi|\otimes I_C$. Suppress identity factors and take

$$
 M_\lambda(s)=I+s(\lambda r Z_C+\gamma Z_A X_C),\qquad
 g^2=r^2+\gamma^2,\qquad \kappa=1 .
$$

The Pauli terms anticommute. The two conditional means are $1+\lambda rs$ and the overall mean is one for **every** setting. For separate rates,

```math
 p_{\lambda,s}(t)=\frac{\gamma^2}{g^2}
 \sin^2\!\left(\frac{tsg}{2\sqrt{1+\lambda rs}}\right),\qquad
 V(s)=\frac{\gamma^2s^2}{4(1-r^2s^2)} .
```

Write $x=R(H)$, $y=R(h)$, $\delta=1-y/x$ and choose

$$
 c=\frac{\delta}{H^2-h^2+h^2\delta},\qquad
 r=\sqrt c,\qquad \gamma^2=x(1-H^2c).
$$

Then $r=0.5710628$, $\gamma=0.9945400$, $g=1.1468315$ and $Hg<1$. The source is strictly positive over the full interval. All five coefficients agree with the square root. At $t=10\pi$ the averaged probabilities at $h,H$ are about $0.350,0.287$, far from the target $0.018,0.992$.

**What an internal observer would need to assume.** On this very same flagged preparation a single global mean gives $V(s)=\gamma^2s^2/4$, only $0.158258$ at $H$ compared with $0.2$ for separate rates. A retained classical flag permits a check of whether conditioning the predictions of the closed device agrees with evolving the independently specified conditional state. Assume block preservation, identical time sampling, the same gain and no physical change of apparatus upon reading the flag. In every branch with nonzero leakage, equality of the two short-time probabilities to second order requires equality of the positive rate multipliers. For the inverse square root this requires the branch mean to equal the global mean.

More generally if that multiplier is $f(m)>0$ and any two active means can be flagged together, agreement requires $f(m_1)=f(pm_1+(1-p)m_2)=f(m_2)$ for $`0<p<1`$. It forces a **constant** multiplier on mutually accessible means. Conversely a constant works for all such flags. Conditional autonomy is a physical assumption. A global field could retain information missing from the conditional state. Direct sums alone do not select the square root, since every fixed spectral rule, including the identity and squaring, respects direct sums.

### Sharp resource bound for hidden alternatives

For general mean-rate branches from section 1, suppose $V(0)=0$ exactly. This forces $QA\sqrt\rho=0$ almost surely. Define in each branch

$$
 m_0=\mathrm{tr}(\rho A),\quad b=\mathrm{tr}(\rho B)/m_0,\quad
 d=\mathrm{tr}(QB\rho B)/m_0^2,\quad
 W=\mathbb E[\kappa^2m_0].
$$

Impose a uniform bound $`\|B\|/m_0\le g<1/H`$. Subtracting $bm_0I$ under $Q$ gives $d\le g^2-b^2$. The observed even combination is

$$
 \frac{2(V(u)+V(-u))}{u^2}=\mathbb E\frac{\kappa^2m_0d}{1-b^2u^2}.
$$

To match $x,y$ at $H,h$, weight the branches by $\kappa^2m_0d/[x(1-H^2z)]$ with $z=b^2$. This defines a probability measure giving mean $\delta$ to $\ell=(H^2-h^2)z/(1-h^2z)$. Thus $c$ above is the inverse image of $\delta$. Under this measure

```math
 W\ge x\,\mathbb E_{\rm weighted}\frac{1-H^2z}{g^2-z}
 \ge x\,\frac{1-H^2c}{g^2-c}.
```

The first inequality uses the bound on $d$, dropping inactive branches. The second uses convexity in $\ell$, since the ratio equals

$$
 \frac{(H^2-h^2)(1-\ell)}
 {g^2(H^2-h^2)-(1-g^2h^2)\ell}.
$$

Consequently $W=1$ requires $g\ge1.1468315$ to the precision shown, and $g=1$ requires $W\ge1.4677675$. Both bounds are attained by the two-record construction with $r^2=c$, $\gamma^2=g^2-c$, $\kappa^2=W$. This is a conditional limit on a calibrated resource. An unconstrained controller need not obey the proposed calibration.

## 3. Even the whole short-time curve can be copied

Use a continuous record $b\in[-1,1]$ in place of $\lambda r$, $g^2=4/3$, $\gamma^2=g^2-b^2$, $\kappa=1$. Choose the record law

```math
 dP(b)=\frac{d\sigma(b)}{g^2-b^2},\qquad
 d\sigma(b)=\frac2\pi\sqrt{1-b^2}\,db .
```

The semicircle integral $\int d\sigma(b)/(1+sb)=R(s)$ follows by $b=\cos\theta$ and the tangent half-angle substitution. Symmetry gives $\int dP=R(1/g)/g^2=1$. Hence $`\mathbb E V_\lambda(s)=V_*(s)`$ for every $|s|<\sqrt3/2$, where every hidden source is positive. This uses an ideal continuous prior and a two-state controller per record.

The norm requirement is sharp for $W=1$ in this class. Matching an interval around zero forces the measure on $b$ weighted by $\kappa^2m_0d$ to equal $\sigma$. Expanding at zero fixes every moment, and polynomials are dense on the compact support. Therefore $g\ge1$ and $1=W\ge\int d\sigma/(g^2-b^2)=2(1-\sqrt{1-1/g^2})$, giving $g\ge2/\sqrt3$.

**Finite settings, finite records.** For any $2k$ nonzero qubit settings $s_i$ strictly inside $(-1,1)$, allow unrestricted gain. Put $D(b)=\prod_i(1+s_i b)$. A $k$-node Gaussian rule for $d\sigma/D$ with nodes $b_j$ and weights $\alpha_j$ integrates each polynomial $D/(1+s_i b)$ exactly. Indeed the monic orthogonal polynomial of degree $k$ has $k$ interior simple zeros, since multiplying by just the factors at sign changes would otherwise contradict orthogonality. Division by it leaves an interpolable remainder for degree at most $2k-1$. Integrating squares of the cardinal polynomials gives positive weights.

With $w_j=\alpha_j D(b_j)$, $R(s_i)=\sum_j w_j/(1+s_i b_j)$. Record probabilities proportional to $w_j$, active sources $(1+b_j s)I+\gamma sZ$ and common gain $\sqrt{\sum_j w_j}/\gamma$ reproduce the coefficients including zero. Choose $\gamma>0$ small enough for positivity on the tested interval. Thus increasing the setting count without bounding the number of possible rates has a precise limitation.

### Exact qubit threshold with a measured zero baseline

For this qubit the first impossible number of *nonzero* settings is exactly $2k+1$ when the zero baseline is also required, the gain is free and there are at most $k$ slopes. From section 2, $4V(s)/s^2=\int d\mu(b)/(1+sb)$ for a positive measure on those slopes. Form $D(b)=\prod_{i=1}^{2k+1}(1+s_i b)$ at distinct nonzero settings. The polynomials $D(b)/(1+s_i b)$ span all polynomials through degree $2k$, by evaluation at $b=-1/s_i$. Matching the target would force

```math
 \int\frac{p(b)}{D(b)}\,d\mu(b)=\int\frac{p(b)}{D(b)}\,d\sigma(b)
 \qquad (\deg p\le 2k).
```

Choose $p$ equal to the square of the product of the linear factors vanishing on the proposed slopes. The left side is zero and the right side is positive. No knowledge of the slopes is needed to implement the test. Compute the integrals of $b^{i+j}/D(b)$ by the stated linear combinations of $4V(s_i)/s_i^2$ for indices $0$ through $k$. This moment matrix is singular for $k$ slopes and positive definite for the target. Thus a single additional distinct nonzero load defeats every two-slope copy of the five qubit readings in exact data.

## 4. A time test against arbitrarily many records

Retain the general model with zero baseline leakage. Add the condition $[\rho,PG(s)P]=0$ for each setting in each branch. It holds for a rank-one launch projection, a uniform launch on its subspace and the controller above. Use the even part of $p_s(t)$, requiring reversal if the original probability is asymmetric. Denote its coefficients by

$$
 p_s^{\rm even}(t)=V_s t^2-U_s t^4/3+O(t^6).
$$

For mixtures assume enough integrability for averaging the coefficients, for example a finite sixth moment of the spectral diameter. In each branch split the generator into blocks on $P,Q$,

```math
 G=\begin{pmatrix}A_0&K^\dagger\\K&D_0\end{pmatrix}.
```

The first three off-diagonal blocks of $G,G^2,G^3$ are $K$, $KA_0+D_0K$, and $KA_0^2+D_0KA_0+KK^\dagger K+D_0^2K$. Substitution into the transition probability, using $[\rho,A_0]=0$ within $P$, gives

$$
 V_{\lambda,s}=\mathrm{tr}(\rho K^\dagger K),\qquad
 U_{\lambda,s}=\mathrm{tr}[\rho(K^\dagger K)^2]
 +\tfrac14\mathrm{tr}[\rho(D_0K-KA_0)^\dagger(D_0K-KA_0)]
 \ge V_{\lambda,s}^2 .
$$

For the target qubit $`U_{*,s}=V_*(s)^2`$. Hence the observable

```math
 T=\sum_{s\in\{-H,h,H\}}
 \frac{U_s-2V_*(s)V_s+V_*(s)^2}{s^4}
```

vanishes on the target. On the alternative it bounds below the sum of mean squared errors in $V_{\lambda,s}/s^2$ relative to $R(s)/4$. Each branch follows a monotone reciprocal $C_\lambda/(1+b_\lambda s)$ with $C_\lambda\ge0$. At least one endpoint is no higher than the middle reading. The target has **both endpoints higher** by $(x-y)/4$. Even the optimal tie costs half the squared difference in those two readings. Therefore

$$
 T\ \ge\ \frac{(x-y)^2}{32}\ =\ 0.0013317862\ldots
$$

for any number of records. The two-record copy gives $0.1457625$. This uses zero baseline leakage and fixed record weights. Without the commutation condition the displayed fourth-order positivity argument requires a replacement.

If every generator has diameter at most $L$, each commutator with it has operator norm at most $L$ times the input norm by centering at the spectral midpoint. Taylor's bound for the even probability after fourth order is $L^6t^6/720$. From readings $p(t),p(2t)$ of the even probability with absolute errors at most $\epsilon$, use

$$
 \widehat V=\frac{16p(t)-p(2t)}{12t^2},\qquad
 \widehat U=\frac{4p(t)-p(2t)}{4t^4}.
$$

The respective error bounds are $17\epsilon/(12t^2)+L^6t^4/108$ and $5\epsilon/(4t^4)+17L^6t^2/720$. Insert these into $T$ by the triangle inequality before interpreting any observed gap. Small durations can make statistical error prohibitive.

## 5. A finite-duration alternative without a frequency ceiling

For a narrower class one can trade the frequency bound for continuous duration randomization. Assume each record has

$$
 p_{\lambda,s}(t)=c_{\lambda,s}\sin^2(\omega_\lambda(s)t/2),\qquad
 0\le c_{\lambda,s}\le1,\qquad
 \omega_\lambda(s)=|s|k_\lambda/\sqrt{1+b_\lambda s}
$$

with $k_\lambda\ge0$. This includes all the constructed copies. Visibility can vary by setting. Frequencies can be arbitrarily high. For $\Omega(s)=|s|\sqrt{R(s)}$, monotonicity of $\omega_\lambda(s)/|s|$ forces a frequency error at one of $-H,h,H$ of at least

$$
 \frac{\sqrt x-\sqrt y}{1/h+1/H}=0.025729\ldots >0.025 .
$$

Choose the setting uniformly from those three. Draw $t$ from an exponential distribution of rate $\eta=0.01$ conditioned on $0\le t\le500$ in the dimensionless units of the comparison. Observe two fresh launches at $t$ and $2t$. Let $X_t=1-2\mathbf1_Q$ and form the score

$$
 Y=\frac{1+X_{2t}}2-2\cos(\Omega t)X_t+\cos^2(\Omega t)\ \in[-1,4] .
$$

The two launches need the same distribution of records. They need not have the same realized record. Averaging gives a mixture of

$$
 c(\cos(\omega t)-\cos(\Omega t))^2+
 (1-c)(1-\cos(\Omega t))^2 .
$$

The target has mean zero. For the untruncated exponential, the cosine average at frequency $z$ is $L(z)=\eta^2/(\eta^2+z^2)$. At the mismatched setting the first square averages to

$$
 1+\tfrac12[L(2\omega)+L(2\Omega)]-L(\omega-\Omega)-L(\omega+\Omega)
 \ \ge\ 1-L(0.025)-L(0.4),
$$

since $\Omega\ge0.4$. The second square obeys the same bound by taking $\omega=0$. Accounting for the other settings and removing the tail gives

$$
 \mathbb E Y\ge
 \frac{[1-L(0.025)-L(0.4)]/3-4e^{-5}}{1-e^{-5}}
 =0.2619614\ldots .
$$

In an ideal independent experiment with 4096 pairs and threshold $0.13$, either one-sided error probability is at most $\exp(-2\cdot4096\cdot0.13^2/25)<0.004$. For a bounded variable of range five, the second derivative of the log moment generating function is a tilted variance at most $25/4$. Integrate twice, multiply the centered bounds for independent trials and optimize the exponential tail inequality to obtain this estimate.

The idealization matters. Exact duration doubling, an independent continuously randomized duration, fixed record weights and calibrated readout are assumptions. Discrete timing can alias high frequencies. A drifting source, setting-dependent postselection or arbitrary time-dependent visibility lies outside this test. The clocks, probabilities and measurement counts here are mathematical designs. No sample was taken from nature.
