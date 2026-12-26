# Two speeds from local arrivals with uncalibrated transducers

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md)

A reader touches one wave only. The same electronics may delay both records, blur them and change every amplitude. Even the shapes of the source and receiver patches may be unknown. Can the reader still tell which wave travelled fastest, and infer both mass terms and the mixing?

We give two experiments in three spatial dimensions. Both use finite time windows and receivers local to a short line segment or a few sites. The first uses **30 fixed real integrals** for blind recovery, with a common instrument moved over a short range. The second uses **two separations** or **four paths** and can tolerate separate electronics at each station. It identifies the medium from ideal local traces even if every path has an unknown clock offset. None of the counts is a claim of minimality. The proofs use high precision. The conditioning can be severe.

## 1 · The physics and the unknowns

Let $`0<a<b`$ be two isotropic speeds in the lab chart, with mass coefficients and mixing

```math
 C=\mathrm{diag}(a,b),\qquad M=\begin{pmatrix}\mu_s&-g\\-g&\mu_f\end{pmatrix}>0,\qquad g\ne0 .
```

Use zero initial data, slow input and slow output for $\phi_{tt}-C^2\Delta\phi+M\phi=(J,0)^T$. The instrument has no access to the fast coordinate. Reversing that coordinate changes only the sign of $g$. The target is $\theta=(a,b,\mu_s,\mu_f,|g|)$. We assume length and duration increments in fixed units and repeatability. Lab isotropy, two fields, linear evolution and the specified form of the coupling are real inputs.

We restate the propagation calculation needed from the preceding work. For positive Laplace frequency $p$ put

```math
 v=p^{-2},\qquad
 N(v)=C^{-1}(I+vM)C^{-1}
 =\begin{pmatrix} A+sv & -gv/(ab)\\-gv/(ab)&B+fv\end{pmatrix},
 \quad A=a^{-2},\quad B=b^{-2},\quad s=A\mu_s,\quad f=B\mu_f .
```

Use eigenvalues $\lambda_s>\lambda_f$ and denote the first diagonal entry of each spectral projector by $W_j$. Let $k_j=p\sqrt{\lambda_j}$. For a point source and receiver at separation $r$ the slow transfer is

$$
 \widehat G(p,r)=\frac{1}{4\pi a^2r}\sum_{j=s,f}W_j(v)e^{-r k_j(p)} . \tag{1}
$$

Indeed factoring out $C$ on both sides leaves $-\Delta+p^2N$. Its two scalar inverses have kernel $e^{-k r}/(4\pi r)$, obtained by solving the radial equation away from zero and normalizing the flux through a shrinking sphere.

Take radial nonnegative spatial profiles of integral one for the source and receiver, of bounded support radii $R_1,R_2$ with $`R=R_1+R_2<r`$. These can be smooth finite patches. Each factor $e^{-kr}/r$ in (1) is multiplied by $S_1(k)S_2(k)$, where

```math
 S_i(k)=\int e^{k x_1}F_i(x)\,d^3x,\qquad 1\le S_i(k),\qquad
 S_i(k')/S_i(k)\le e^{(k'-k)R_i}\quad (k'\ge k\ge0).
```

For a shell of radius $`\rho<r`$, angular averaging of $e^{-k|re_1-x|}/|re_1-x|$ gives $e^{-kr}\sinh(k\rho)/(rk\rho)$ by substituting the distance for the angular cosine. Superpose shells twice. This also expresses the response multiplied by $r$ as an average of the exponential factors with $r$ replaced by $r-x_1-y_1>0$.

Write $c=A-B>0$, $D=g^2AB$, $K=D/c>0$, $h=(s-f)/c$. Expanding the two eigenvalues gives

$$
 \lambda_f=B+fv-Kv^2+Kh v^3+(K^2/c-Kh^2)v^4+O(v^5),
 \qquad W_f=(D/c^2)v^2+O(v^3),\quad W_s=1-W_f. \tag{2}
$$

For example, $\ell=\lambda_f-B-fv$ solves $(c+(s-f)v-\ell)\ell=-Dv^2$. The projector weight equals $-\ell/(\lambda_s-\lambda_f)$.

**Meaning of a front in time.** Each term in (1) after multiplication by $r$ is a delay $r/c_j$ followed by an atom and a regular causal tail, with $c_s=a,c_f=b$. To see this, set $z=1/p$. After removing the delay the remaining transform, apart from the constant, is

```math
 W_j(z^2)\exp\!\left[-r\,\frac{\sqrt{\lambda_j(z^2)}-1/c_j}{z}\right] .
```

It is analytic near zero. A series $\sum h_n z^n$ there gives an atom of weight $h_0$ and the tail $\sum_{n\ge1}h_n t^{n-1}/(n-1)!$ for $t>0$. Geometric bounds on the coefficients imply exponential bounds on the tail and justify termwise transformation for large $p$. The bounds are uniform on compact parameter and distance ranges with distinct speeds. The fast tail starts with $(D/c^2)t^3/6$ in elapsed time and is positive just after the first arrival. The finite patches average delayed copies, with earliest possible times $(r-R)/c_j$ when the radii are the actual support radii. The treatment needs no infinite-energy point drive. For instance a spatial $L^2$ profile with an integrable temporal pulse has $`\sqrt{2E}\le\int\|J(t,\cdot)\|_2\,dt`$ for the usual positive wave energy, by multiplying by the field velocities and integrating.

## 2 · A finite blind reconstruction from a short line of receivers

Take one source and the same translated receiver at $r e_1$ for $r$ in any fixed open interval $(r_0,r_1)$, with $r_0>R$. The response can be sampled by an array of translated profiles with a common gain, or by repeated trials. The finite functionals below require spatial weighting over this segment. They are not samples at 30 points. No observations covering the whole wave are needed.

Assume $\theta$ is in a known compact subset of the open parameter class. Use a common bound on the patch radii with strict separation. All unknown temporal filtering, source shape in time and fixed clock offset are shared across $r$. After a common time translation they give a nonzero causal measure $H$ convolved with the finite-patch response. The unknown overall gain can be removed in the argument. For a uniform choice of test frequencies assume that, up to scaling, $H$ is nonnegative with total mass one and $`H([0,t_*])\ge\eta>0`$. Unknown pure delays and smooth pulses are allowed. Choose a smooth time cutoff $\chi$ equal to one through $T_0$, zero after $T>T_0$, with

```math
 T_0> t_*+ r_1\max_\theta(1/b).
```

The records start before any possible response. One can arrange the cutoff to finish before the slow arrival when the speed range, patch sizes and available timing information permit it. The general result does not need this arrangement.

Let $Y(t,r)$ be the recorded output multiplied by $r$. In the receiver interval it obeys

$$
 (\partial_t^4-U\partial_t^2\partial_r^2+V\partial_r^4+
 M_0\partial_t^2-H_0\partial_r^2+D_0)Y=0,
$$

$$
 U=a^2+b^2,\quad V=a^2b^2,\quad M_0=\mu_s+\mu_f,\quad
 H_0=a^2\mu_f+b^2\mu_s,\quad D_0=\mu_s\mu_f-g^2 .
$$

This follows from (1) since each $k_j$ solves $(p^2+\mu_s-a^2k_j^2)(p^2+\mu_f-b^2k_j^2)=g^2$. Every filter and patch factor is independent of $r$.

Choose a nonzero nonnegative smooth weight $\psi$ compactly supported in the receiver interval. For $p=P,2P,3P,4P,5P$ use $\varphi_p=\psi(r)\chi(t)e^{-pt}$. The weights can be cut off before recording starts. Form the following six measurements at each frequency by integrating **the output itself** against known weights,

```math
 \left\langle Y,\,
 (-\partial_t^2\partial_r^2,\ \partial_r^4,\ \partial_t^2,\
 -\partial_r^2,\ 1,\ -\partial_t^4)\varphi_p
 \right\rangle . \tag{3}
```

By integration by parts, the first five entries of each row times $(U,V,M_0,H_0,D_0)^T$ equal the last entry. In particular one never differentiates the measured trace.

**Theorem.** For all sufficiently large fixed $P$ the five rows give an invertible system, uniformly over the bounded family after factoring out the common gain. The positive roots of $x^2-Ux+V$ give $a^2,b^2$ in order. Then

$$
 \mu_s=(H_0-a^2M_0)/(b^2-a^2),\qquad
 \mu_f=M_0-\mu_s,\qquad |g|=\sqrt{\mu_s\mu_f-D_0}.
$$

**Proof of rank.** First replace the time cutoff by one for analysis only. Divide each row by $`p^4\int\psi(r)\widehat Y(p,r)\,dr`$. The denominator is nonzero. For each branch integration by parts in $r$ multiplies by $k_j^2$ or $k_j^4$. The relative size of the slow branch is bounded by a constant times $p^4\exp(-(r_0-R)(k_s-k_f))$ by (1), (2) and the bounds on $S_i$. The exponent is uniformly negative of order $p$. Thus, up to exponentially small errors, the normalized first five entries are

$$
 (-\lambda_f,\ \lambda_f^2,\ v,\ -v\lambda_f,\ v^2).
$$

Restoring the actual finite cutoff preserves this estimate. Indeed the unnormalized discarded pairings are at most $C_1 p^4 e^{-pT_0}$ for large $p$, by the front expansion, the bounded receiver interval, the finite mass of $H$ and the bounded derivatives of the cutoff. The absolute normalizing factor is at least $`C_2 e^{-p(t_*+r_1\max_\theta(1/b))}`$ by $S_i\ge1$, the fast weight in (2) and the early mass of $H$. Both constants are positive and independent of the particular profiles and filter. The division is only for the proof.

The determinant of the five rows of Taylor coefficients of these five functions, for powers $0$ through $4$ in that order, is $-ABK^3/c$. To verify the rank, the characteristic equation expresses $\lambda_f^2$ in the basis $1,\lambda_f,v,v\lambda_f,v^2$ with constant coefficient $-AB$. Removing powers $0,1,2$ leaves the two columns $\lambda_f,v\lambda_f$ at orders 3 and 4 with determinant $K^3/c$ by (2). Evaluation at $v_j=j^{-2}P^{-2}$ now gives determinant

```math
 P^{-20}(-ABK^3/c)\prod_{i<j}(j^{-2}-i^{-2})+O(P^{-22}).
```

Indeed the lowest distinct powers in the determinant expansion are $0,1,2,3,4$. Exponential errors are smaller than every power. This proves the claim by compactness.

For a concrete check take $a=1,b=2,\mu_s=\mu_f=2,g=1$. The first five coefficients of $\lambda_f$ are $(1/4,1/2,-1/3,2/3,-32/27)$ and the Taylor determinant is $-1/81$. The linear system returns $(5,4,4,10,3)$. As $g$ decreases the Taylor determinant shrinks proportionally to $g^6$ at fixed speeds. Late arrivals also cost an exponential attenuation in these tests. Existence at finite $P$ gives no assurance of a useful error tolerance in an apparatus.

## 3 · Eliminate individual instruments with path comparisons

The spatial weighting in (3) fails with unmeasured gain drift along the line. Here is another experiment.

- **Two separations.** Use the same emitter and receiver at distances $r_2>r_1$ with unchanged profiles and temporal filters. Put $x=Y_1$, $y=Y_2$, $\Delta=r_2-r_1$.
- **Four paths.** Two emitters and two receivers may each have their own profile, filter, gain and clock origin. Each device is repeatable on both of its paths. Write $Y_{ij}$ for a record multiplied by its separation $r_{ij}$. Use causal time convolution to form $`x=Y_{12}*Y_{21}`$ and $`y=Y_{11}*Y_{22}`$. Choose the layout or relabel so $\Delta=r_{11}+r_{22}-r_{12}-r_{21}>0$.

Take temporal filters to be locally finite causal measures. They may be cut off beyond the windows used here before forming transforms, by causality. Each record can have an additional unknown nonzero scalar factor or a time shift. Assume the clocks have the same rate. Start each record before its first response. The comparison requires a portion of the fast arrival uncontaminated by the slow arrival on every path. For nonnegative causal temporal responses up to overall signs, this portion always exists if the first supports are recorded. In fact its available duration on a path is at least $(r-R)(1/a-1/b)$ after its observed onset. Use the minimum duration across all paths. Actual radii and filter onsets may be unknown. The positivity near the first support follows from the fast tail in §1 and the positive profile averages. A gain sign can be absorbed into the overall comparison.

Align each record to its own first support. For the exact trace result this uses ideal onset information. Write $\beta=1/b$ and define the analytic function

$$
 q(v)=\sqrt{\lambda_f(v)}-\beta=\sum_{j\ge1}q_jv^j .
$$

Over the common early interval,

```math
 y=\gamma\,R_\theta*x,\qquad
 \widehat R_\theta(p)=\exp[-\Delta q(p^{-2})p],\qquad
 \gamma\ne0 . \tag{4}
```

Indeed each path's fast branch in Laplace space is the product of a common projector, transmitter and receiver factors, a scalar and $\exp(-r p\sqrt{\lambda_f})$. The finite patch factors at each device also appear once on each side of the four-path comparison. The difference of summed fast travel times is $\Delta\beta$ before adding clock shifts, since the radii and filter onsets cancel. Aligning the records removes the entire linear delay term, including arbitrary per-path shifts. Equation (4) follows for the fast parts and the actual early records then agree with those parts by causality. This is an identity of convolution kernels. It does not require division by a noisy spectrum.

The kernel $R_\theta$ consists of a unit atom and a regular entire tail by the same series argument as in §1. If two models fit the same two early records, the difference of their weighted kernels convolved with $x$ must vanish there. A nonzero atom cannot cancel a bounded tail at the start. For example the cumulative size of the tail convolution through time $t$ is at most $Ct$ times the cumulative mass of $x$ for nonnegative $x$. With no atom, the first nonzero Taylor coefficient gives a regular tail of fixed strict sign near zero. Its convolution with $x$ again cannot vanish since $x$ has support beginning at zero. Thus the gains agree and the analytic kernels agree.

This last argument also permits a signed $x$ once the early support condition is known. If the atom coefficient is nonzero, the total variation of $x$ on a short interval is bounded by a constant times the interval length times that same variation. If only the analytic tail is present, differentiate the causal convolution one more time than the order of the first nonzero tail coefficient. This produces a nonzero atom plus bounded tail, giving the same contradiction. These are distributional operations in the uniqueness proof.

## 4 · Recovering speed even when its direct delay was removed

If time shifts come only from devices and cancel in the comparison, the unaligned onset difference gives $\Delta\beta$. With $\beta$ known, just $q_1,\ldots,q_4$ recover $\theta$. Form the first five coefficients of $\lambda_f=(\beta+q)^2$. In the notation of (2) these give $B,f,K,h$ and the fourth coefficient $L_4$. Then

$$
 c=K^2/(L_4+Kh^2),\quad A=B+c,\quad s=f+ch,\quad D=Kc,
 \qquad (\mu_s,\mu_f,g^2)=(s/A,f/B,D/(AB)).
$$

For the numerical example in §2 the four coefficients are $(1/2,-7/12,5/4,-1199/432)$. To check them directly using the two point traces, divide their delay-removed fast power series after cancelling the common $z^4$ factor, with $z=1/p$. At separations 3 and 1, in that order, the logarithm of the ratio has coefficients $-2q_j$ at powers $2j-1$. Any overall constant is divided out first.

Even with arbitrary per-path time shifts, **the first eight coefficients of $q$ determine all five parameters**. The result uses dispersion within this two-field class. It has no analogue for a single purely delayed, dispersionless trace. The coefficients are encoded in the series through $z^{15}$ of (4) by taking its logarithm at the unit constant term. Equality of ideal traces on any open initial interval suffices by §3.

**Proof.** The four roots in $u$ of

$$
 F_\theta(u,v)=\det((u+\beta)^2 I-N(v))
$$

are $-\beta\pm\sqrt{\lambda_s(v)}$ and $-\beta\pm\sqrt{\lambda_f(v)}$. They are analytic near zero and one is $q(v)$. For two candidate models form the product over the 16 pairs of roots of the first root minus the second. This is a polynomial in $v$. Indeed it is symmetric in the roots of each monic quartic separately and their elementary symmetric functions are polynomials in $v$. On the positive real axis all roots grow at most as $\sqrt v$, so the polynomial has degree at most eight.

If $q_1,\ldots,q_8$ agree, one factor vanishes to order at least nine at zero, with every other factor bounded there. Thus the polynomial is identically zero. For large positive $v$, each root has form

```math
 -\beta\ \pm\sqrt v\,d_j+O(v^{-1/2}),
```

where $d_j>0$ are the square roots of eigenvalues of $C^{-1}MC^{-1}$. This follows by expanding $N(v)/v$ around its positive limiting matrix, whose eigenvalues are distinct because $g\ne0$. If the two values of $\beta$ differed, each of the 16 differences would either grow or tend to a nonzero constant. The polynomial could not vanish identically. Thus $\beta$ agrees, and (2) recovers the rest.

The eight-coefficient map also has injective differential. For a variation with all eight derivatives zero, multiply the four evaluations of the **coefficient variation** $\delta F_\theta(u,v)$ at the four original roots. This is again a polynomial of degree at most eight, since each evaluation grows at most as $v^2$. The term at $q$ is $-(\partial_u F_\theta)(q,v)\delta q(v)=O(v^9)$, so the polynomial vanishes. For $v>0$ the roots are simple, and $\delta F_\theta$ there equals minus the root variation times the nonzero root derivative of the polynomial. If $\delta\beta\ne0$ all four root variations are nonzero for sufficiently large $v$, by differentiating the displayed expansion. This contradicts the vanishing product. Hence $\delta\beta=0$, and differentiating the explicit recovery formulas finishes the argument. On compact subsets the coefficient map therefore has a Lipschitz inverse on its image, by local full rank and a positive separation bound for distant parameter pairs. This is a bound in coefficient space. Estimating high-order coefficients from a noisy onset is a different problem.

## 5 · A finite test of a specified law without locating a sharp onset

For repeatable device offsets that cancel between the two path sums, keep the records in a common time convention. Then (4) has an additional delay $\tau_\theta=\Delta\beta$ on the right. Denote the delayed kernel by $D_{\tau_\theta}R_\theta$. Assume a common early recording interval $[0,T]$ for the products, with no slow contamination, and that $x$ after sign choice is nonnegative there with $x([0,T])>0$ and at least a fraction $\eta>0$ of its mass by $`t_*`$. Assume

```math
 t_*+\max_{\theta}\tau_\theta<T_0<T
```

over a fixed compact candidate class containing the true model. These extra brackets are requirements on timing and layout.

For a **specified** candidate $\theta'$ in that same compact class use six weights $w_j(t)=\chi(t)e^{-jPt}$, $j=1,\ldots,6$, with a smooth cutoff equal to one through $T_0$ and zero after $T$. Compare the six measured integrals of $y$ with the six integrals of $`D_{\tau_{\theta'}}R_{\theta'}*x`$ against the same weights. The latter are just fixed linear integrals of $x$ by interchanging integrations. For four paths these functionals of the products are bilinear functionals of the original records. For large enough fixed $P$, **proportionality of the two six-vectors implies $\theta=\theta'$**. This finite candidate test uses no derivatives of a measured arrival. Varying the candidate varies the weights on $x$, so a universal blind six-number inversion is not claimed.

To see this, set $p=jP$, $X_p=\int_{[0,T]}e^{-pt}x(dt)>0$ and denote the predicted integral by $J_p(\theta)$. Then for large $p$

$$
 \log(J_p(\theta)/X_p)=-p\tau_\theta-\Delta p q_\theta(p^{-2})+e_p(\theta)
$$

where the error and its Lipschitz constant in $\theta$ are exponentially small uniformly over $x$. Indeed factor out $e^{-p\tau_\theta}$ and integrate the kernel against $e^{-p(t+s)}x(dt)R_\theta(ds)$ with multiplier $\chi(t+s+\tau_\theta)$. Replacing $\chi$ by one changes this only for $`t+s\ge T_0-\max\tau_\theta>t_*`$. The kernel has a fixed atom and a tail with uniform exponential bounds also for its parameter derivatives. The derivative of the cutoff has the same support restriction. Division by $`X_p\ge\eta e^{-pt_*}\int_{[0,T]}x`$ leaves exponentially small errors. The remaining factor tends uniformly to one, so the logarithm is defined. Derivative bounds on compact neighbourhoods and the uniform error bound on separated pairs give the Lipschitz assertion.

Take differences of these logarithms for two candidate models. Proportionality says that the difference is constant in $j$. Through order $P^{-7}$ the six columns in the resulting linear system are

$$
 1,\quad j,\quad j^{-1},\quad j^{-3},\quad j^{-5},\quad j^{-7}.
$$

They are independent. A nonzero sum of six distinct real powers has at most five positive zeros by dividing by the lowest power, differentiating and applying Rolle's theorem inductively. The coefficient magnitudes apart from the constant are $\Delta$ times the absolute differences in $\beta,q_1,\ldots,q_4$, scaled respectively by $P,P^{-1},P^{-3},P^{-5},P^{-7}$. Their maximum is at least $`c_*P^{-7}\|\theta-\theta'\|`$ by the recovery formulas on the compact range. The omitted terms have norm at most $`C_*P^{-9}\|\theta-\theta'\|`$ by uniform analyticity and smooth parameter dependence. For large $P$ the invertible system therefore forces equality. This proof is a finite-window statement. No infinite-duration Laplace measurement was assumed.

## 6 · Where the inference stops

A separate arbitrary temporal response for every link destroys the comparison. For any two distinct media, choose each link filter in the first world to be the other world's causal impulse response on that link and reverse the choices in the second world. The resulting records agree by commutativity of convolution. The filters can be cut off after the test and convolved with the same smooth pulse. They then have finite duration and need not be positive. Such a construction does not preserve repeatable device factors.

There is also no absolute unit supplied by the signals. Under $t'=ut$, $x'=vx$ with positive unit factors the speeds transform by $v/u$ and the mass coefficients and coupling by $1/u^2$. Unknown gains can absorb the accompanying changes of amplitude. Without independent standards the speed ratio and mass ratios have invariant meaning while quoted dimensional values depend on those units. Unrelated clock rates are a different problem from offsets. Distances and the characterization of the apparatus as identical across a segment or factorizable across links still matter.

These are calculations within a prescribed classical model. They remove some calibration assumptions while retaining spatial placement, repeatable operations, a shared clock rate, an excitation and a recording mechanism. They give no derivation of the laboratory from the field equations.
