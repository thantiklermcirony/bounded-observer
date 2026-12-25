# A three-reading test for the sign of a kinetic term

**Daniel John Murray · The Bounded Observer · R191 · Homogeneous wave model**

[Guide](README.md) · [Check the bounds and propagation](field.py) · [R186 matter law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R186/Main.md)

Consider a reflected wave. Place a known extra load just inside the point where we read the return. Read the phase with the load off, on, then doubled. The first change can have the same sign for opposite kinetic laws. Under stated local conditions **the second difference has opposite signs**, regardless of what is hidden deeper inside.

This is a test of two families of *local second-order equations*. It uses no upper bound on the total energy of a clock. It needs control of a density interval, the port and the way the load enters. A second version uses only the order of three readings when the same pulse is moved. We also give an exact inverse result with more extensive controls, and a separate test of how many modes a single port can see. All data here are calculated.

## 1. What the physical model supplies

In the homogeneous branch of R186 take $`x=(n_*/n)^{1/3}`$ for conserved number density $n$. Fix a physical cell and a normalization $A>0$. Adopt the second-order quantization of the rescaled constraint

$$
 -P_x^2/(2A)+(A/2)[I+R(x)]=0,\qquad P_x=-i\partial_x .
$$

This gives $U''+A^2[I+R(x)]U=0$. A material perturbation $sW(x)/A^2$ in $R$ therefore contributes **linearly** as $sW$ in this equation. In the proper matter energy the perturbation has an additional factor proportional to $1/x$. A fixed shift paired with an equal opposite reference shift in the constraint has no such effect. The normalization, ordering, matter law and ability to vary one term alone are physical inputs.

For comparison allow the following larger class on a known interval $a\le x\le L$, with $a>0$, and $d$ complex channels,

$$
 (pU_s')'+(Q+sW)U_s=0 .
$$

Here $p$ is a real nowhere-zero scalar of class $C^1$, $Q$ is a continuous Hermitian matrix and $W$ is continuous Hermitian positive semidefinite. A prime denotes $x$ differentiation. In the example above $p=1$ and $Q=A^2[I+R]$. A negative $p$ reverses the sign of the local kinetic term in the **same** source convention. The letter $p$ here always denotes this coefficient.

At $a$ take one fixed reflecting wall. Its allowed pairs $(u,p u')$ form a complex subspace of dimension $d$ on which $u^\dagger p v'-(p u')^\dagger v=0$ between every pair. At $L$ use known exterior waves $\exp(\pm ik(x-L))$ with $k>0$ and match field and flux. The incoming sign agrees with the contracting branch of the example. For the $d$ incident unit columns together write

$$
 U_s(L)=I+S_s,\qquad (pU_s')(L)=ik(I-S_s).
$$

The exterior calibration and orientation stay fixed even if the interior coefficient changes sign between models. This comparison permits a jump at the interface. A wave with zero incoming amplitude has zero outgoing amplitude by conservation of current and therefore vanishes by uniqueness. The wall solution space has dimension $d$, so every incoming amplitude has a unique solution and $S_s$ is unitary.

Throughout, reading a phase requires a stable coherent reference. Full matrix readings require access to channel superpositions. One ideal implementation compares a returned state to a reference arm with known return and common phase convention. Reflection probabilities alone in a single channel are all one. No physical construction of this reference in a closed universe is presumed.

## 2. The overlap follows from flux *between two settings*

The derivative of $U_s^\dagger pU_t'-(pU_s')^\dagger U_t$ equals $-(t-s)U_s^\dagger WU_t$. Its left endpoint vanishes. The right endpoint gives

```math
 \frac{-2ik(I-S_s^\dagger S_t)}{t-s}
 =\int_a^L U_s^\dagger WU_t\,dx .
```

The diagonal value by continuity is $2ik S_s^\dagger\partial_s S_s$. This entire block kernel is positive semidefinite because its quadratic form is an integral of a squared norm. Either sign of $p$ works. Unitarity at each setting alone falls short. For example $S_s=e^{is}I$ conserves the flux at every setting yet its diagonal value here is $-2kI$.

At settings where $I+S_s$ is invertible, put

$$
 Y_s=U_s(I+S_s)^{-1},\qquad
 F(s)=-p(L)Y_s'(L)=-ik(I-S_s)(I+S_s)^{-1}.
$$

Thus $Y_s(L)=I$. The same identity proves $F(s)$ Hermitian and gives

```math
 K(s,t)=\frac{F(t)-F(s)}{t-s}=\int_a^L Y_s^\dagger W Y_t\,dx .
```

This is a form of the classical Weyl function identity. See [Brüning, Geyler and Pankrashkin](https://arxiv.org/abs/math-ph/0611088) for boundary triples and [Eckhardt and Kostenko](https://arxiv.org/abs/1409.0139) for related inverse problems on strings. We give the argument here to specify exactly which wave, variable, orientation and source enter it.

Take zero as a regular setting. Let $H v=-(pv')'-Qv$ with the same wall at $a$ and $v(L)=0$. Integration by parts gives symmetry. The homogeneous kernel is zero by regularity. Variation of constants followed by a finite invertible boundary solve gives a bounded integral inverse with piecewise continuous bounded kernel on the finite interval. This inverse is compact and self-adjoint. Put

$$
 C=W^{1/2}Y_0,\qquad B=W^{1/2}H^{-1}W^{1/2}.
$$

Here $C$ maps a channel column to a square integrable field. Since $Y_s-Y_0=sH^{-1}WY_s$,

$$
 F(s)=F(0)+s C^\dagger(I-sB)^{-1} C.
$$

In particular the weights $C^\dagger P C$ for spectral projections $P$ of $B$ are positive semidefinite. An atom at zero contributes a linear term. The identity leaves the sign of the spectral locations undetermined. A positive load gives positive weights even for an indefinite $H$. A different source calibration, a moving wall, an extra setting-dependent interface or a change in the kinetic coefficient during the scan adds terms to the cross identity. In general the same overlap formula then fails.

## 3. Three settings identify the local sign

Use $W=wI$ with $0\le w\le1$ supported in $[b,L]$, $h=L-b$, and $\int_b^L w=m>0$. Suppose in this strip

```math
 p_{\min}\le |p|\le p_{\max},\qquad p_{\min}>0,\qquad
 \|Q\|\le q_*,\qquad \|F(0)\|\le f_* .
```

The last bound uses the first reading. Define

```math
 g=\frac{h^2q_*}{2p_{\min}},\quad
 e=\frac{hf_*/p_{\min}+g}{1-g},\quad
 \beta=\frac{h^2}{2p_{\min}}\left(\frac{1+e}{1-e}\right)^2 .
```

Require $g<1$, $e<1$ and $0<2s\beta<1$. Take $w$ symmetric about the strip midpoint for the quantitative margin. With $\sigma=\mathrm{sign}(p)$,

$$
 \boxed{
 \sigma [F(2s)-2F(s)+F(0)]\succeq
 \frac{2s^2}{(1+s\beta)(1+2s\beta)}
 \frac{h m^2(1-e)^4}{4p_{\max}(1+e)^2} I .}
$$

The same inequality holds for the expectation in any fixed unit channel. It compares the curvature of the **calibrated** $F$ in the known applied load. A nonlinear change of either axis can change curvature.

**Proof.** Write $Y=Y_0$. Starting at $L$ with $Y(L)=I$ and $pY'(L)=-F(0)$, integrate twice. With supremum norms on the strip,

```math
 \|Y-I\|_\infty \le hf_*/p_{\min}+g\|Y\|_\infty\le e .
```

For the last bound first solve $`\|Y\|_\infty\le1+hf_*/p_{\min}+g\|Y\|_\infty`$. This keeps all singular values of $Y$ between $1-e$ and $1+e$ there.

For any field $f$ supported in the strip let $v=H^{-1}f$. Write $v=Yz$ in the strip. The mixed current at $b$ is zero since both fields satisfy the unperturbed equation below $b$ with the same wall. The current of $Y$ with itself vanishes, hence

```math
 pY^\dagger Y z'=-\int_b^x Y^\dagger f\,du,\qquad z(L)=0 .
```

Pairing with $z$ and integrating by parts yields

```math
 \sigma\langle f,H^{-1}f\rangle
 =\int_b^L |p|\|Yz'\|^2\,dx
 =\int_b^L\frac{1}{|p|}
 \left\|(Y^\dagger)^{-1}\int_b^x Y^\dagger f\,du\right\|^2 dx .
```

This is strictly positive for nonzero $f$. Cauchy-Schwarz bounds the integrated square of a primitive by $h^2/2$ times the integrated square of its integrand. Consequently $0\preceq \sigma B\preceq\beta I$. In particular all settings from zero through $2s$ are regular. A homogeneous Dirichlet solution there would give a null vector of $I-tB$ via multiplication by $W^{1/2}$ or already be a baseline Dirichlet solution.

For $f=WY c$ with $c$ a unit column, the primitive in the last display is a positive matrix applied to $c$. Its norm is at least $(1-e)^2\int_b^x w$. By symmetry the mean of $\int_b^x w$ is $m/2$. Its integrated square is at least $hm^2/4$. This gives the stated lower bound on $\sigma C^\dagger B C$ before the setting-dependent factor. Finally,

$$
 F(2s)-2F(s)+F(0)=
 2s^2 C^\dagger B (I-sB)^{-1}(I-2sB)^{-1} C .
$$

The factors commute and the reciprocal denominators are bounded below as quoted. This proves the claim. Without symmetry one can simply retain $\int_b^L(\int_b^x w)^2dx$ in the margin.

### A finite example with both signs

Take $a=1/8$, $b=1/4$, $L=5/4$, $k=A=1/2$, $s=1/128$ and $w=[4t(1-t)]^3$ for $t=x-b$ in $[0,1]$, zero elsewhere. Set $p_{\min}=1$, $p_{\max}=2$, $`q_*=1/4`$, $`f_*=0`$. Then $m=16/35$, $e=1/7$, $\beta=8/9$. The lower bound is $6561/5082917000>1.29\times10^{-6}$. Errors up to $3\times10^{-7}$ in each of the three scalar readings preserve the sign **if the model bounds hold**. For an uncertain baseline use an independent upper bound or enlarge $`f_*`$ by its measurement error and recompute the margin.

For illustration use constant $Q=1/4$ throughout. Choose the left wall in each case to be the line spanned by the baseline field and its flux at $a$. The two baseline fields are $\cos(k(x-L))$ for $p=1$ and $\cosh(k(x-L))$ for $p=-1$. Thus both have $F(0)=0$ and each wall stays fixed across settings.

| Interior coefficient | $F(s)$ | $F(2s)$ | Second difference |
|---|---:|---:|---:|
| $+1$ | 0.00333569154 | 0.00668042418 | $+9.0411\times10^{-6}$ |
| $-1$ | 0.00382155477 | 0.00763134026 | $-1.1769\times10^{-5}$ |

These estimates use piecewise constant propagation with 4096 layers. The bound above is analytic. In the positive-$`p`$ homogeneous example the dimensionless matter factor is $M=1+r w$ with $0\le r\le1/16$. From R186 the pressure has sign $M-xM'$ and the frozen-state squared speed is

$$
 \frac{4M-4xM'+x^2M''}{3(4M-xM')}.
$$

Using $|w'|\le4$, $|w''|\le24$ and $x\le5/4$ gives positive pressure and speed squared strictly between zero and one. These checks concern the material profile only.

**Limit of the test.** Deep structure enters through the baseline boundary reading, while local coefficient bounds certify a strip with no zeros of the normalized wave matrix. A very large *local* offset can destroy that certificate. Higher-order propagation, extra dynamical variables in the strip, an unknown phase fixture or a load-dependent contact fall outside the comparison. Nothing here excludes the general approximations of R190.


### A test using only the order of three readings

Keep $a,b,L,p_{\min},p_{\max}$ as in the example. Strengthen the material assumption on the strip to $I/5\preceq Q\preceq I/4$, but allow $`\|F(0)\|\le1/128`$. These bounds need independent support. Instead of doubling a pulse, **slide the same pulse**. Use

$$
 W_\lambda(x)=w_\lambda(x) I,\qquad
 w_\lambda=[4t(1-t)]^3,\quad t=4(x-b-\lambda)
$$

on $0\le t\le1$, zero elsewhere. Its mass is $m=4/35$. The strength $s$ is common, positive and at most $1/512$. Read off, left ($\lambda=0$), right ($\lambda=1/4$). Each reading can pass through the same unknown strictly monotone function of a fixed unit channel's expectation of $F$. The direction of monotonicity can also be unknown.

| Which reading is in the middle? | Conclusion in the model |
|---|---|
| Left | $p>0$ |
| Right | $p<0$ |
| Off | The assumptions fail |

For example, the same two walls and constant potentials as above give the following numerical readings at maximum allowed strength, before any distortion.

| $p$ | Off | Left | Right |
|---|---:|---:|---:|
| $+1$ | 0 | 0.00018311527 | 0.00020206317 |
| $-1$ | 0 | 0.00026881370 | 0.00024581261 |

**Proof.** In this paragraph $Y_\lambda,F_\lambda$ denote the *loaded* field and response at position $\lambda$, while $F(0)$ denotes the unloaded reading. The baseline bounds give $e=(1/128+1/8)/(1-1/8)$ and $\beta=((1+e)/(1-e))^2/2$. The resolvent formula gives

$$
 0\prec F_\lambda-F(0)\preceq \frac{s m(1+e)^2}{1-s\beta} I .
$$

Hence $`\|F_\lambda\|<1/100`$. Apply the integrated wave bound again with $`q_*=1/4+1/512`$ and $`f_*=1/100`$ to get $`\|Y_\lambda-I\|_\infty<1/5`$. Put $D=Q+sW_\lambda$. For any $x,u$ in the strip the Hermitian part of $Y_\lambda(x)^\dagger D(u)Y_\lambda(u)$ is bounded below by

$$
 \left[\frac15-\left(\frac25+\frac1{25}\right)\left(\frac14+\frac1{512}\right)\right]I
$$

by expanding around $I$. On the pulse support $L-x\ge1/2$. Integrate $pY_\lambda'$ back from $L$, multiply on the left by $Y_\lambda(x)^\dagger$ and take Hermitian parts. Half the last bound minus $6I/500$ is strictly above $I/32$. Thus $Y_\lambda^\dagger pY_\lambda'\succ I/32$ there. Since $|p|\le2$,

$$
 \sigma (Y_\lambda^\dagger Y_\lambda)'\succ I/32.
$$

The same mixed current identity for a changing profile, followed by integration by parts, gives

```math
 \partial_\lambda F_\lambda=-s\int w_\lambda'Y_\lambda^\dagger Y_\lambda\,dx
 =s\int w_\lambda (Y_\lambda^\dagger Y_\lambda)'\,dx .
```

Consequently $\sigma(F_{1/4}-F_{\lambda=0})\succ s m I/128$ where both terms are loaded. At $s=1/512$ this exceeds $I/573440$. This margin is on the physical $F$ scale. An arbitrary monotone device can compress it, so its displayed noise tolerance needs a separate check.

For the homogeneous example the pulses satisfy $|w_\lambda'|\le16$, $|w_\lambda''|\le384$ and $x\le3/4$ on their support. The same frozen pressure and speed checks hold for $M=1+4s w_\lambda$. The unknown dial is allowed only on the final scalar reading. Changing the applied pulse shape, strength or boundary contact between positions can spoil the test.

## 4. With two backgrounds, ideal local scans recover the equation

Keep the coordinate $x$, channel basis and kinetic form fixed. Assume two regular settings with potentials $Q_0=Q$ and $Q_1=Q+\omega I$ for known continuous $\omega>0$ throughout the interior. At each setting, obtain the full coherent matrix $F_j$ and its derivative for every additional smooth nonnegative scalar bump $q(x)I$ supported inside. This is an infinite family of exact responses.

**Claim.** These data determine $p$, $Q$ and the reflecting wall uniquely in the stated class. With $p$ already known, one background suffices.

Indeed, the responses $`\int qY_j^\dagger Y_j\,dx`$ determine the continuous matrices $G_j=Y_j^\dagger Y_j$ pointwise. For either background suppress $j$. Zero current and the scalar nature of $p$ give $Y^\dagger Y'=G'/2$. Wherever $Y$ is invertible,

$$
 Y'=Y G^{-1}G'/2 .
$$

Two possible solutions differ by a constant left unitary on each regular interval. They agree on the interval ending at $L$ because $Y(L)=I$.

Zeros cause no further ambiguity. At a singular point $x_0$ the derivative maps $\ker Y(x_0)$ injectively into the orthogonal complement of the range of $Y(x_0)$. Injectivity follows by uniqueness of the second-order initial value problem and orthogonality follows by zero current. The dimensions agree. In a column basis adapted to the kernel, divide the vanishing columns by $x-x_0$. The resulting limit is invertible, so the singular point is isolated. By continuity of both $Y$ and $Y'$, the constant left unitaries on either side agree on a spanning set, hence coincide. This reconstructs both normalized fields uniquely.

Now the mixed identity inside the interval reads

```math
 p(x)(Y_0^\dagger Y_1'-Y_0'^\dagger Y_1)(x)
 =-\int_a^x Y_0^\dagger \omega Y_1\,du .
```

The matrix multiplying $p$ cannot vanish on any open interval. Otherwise differentiation of the right side contradicts invertibility of both fields at a common regular point. Use any nonzero entry to recover $p$ on a dense set, then extend by continuity. Recover $Q=-(pY_0')'Y_0^{-1}$ at regular points and again extend. The columns of the stacked field and flux at $a$ span the wall.

**Why a single background can fail.** On a regular interior subinterval change $p$ to $p+r$ for any sufficiently small real $C^1$ bump $r$ and change $Q$ to

```math
 \widetilde Q=(1+r/p)Q-(r'-r p'/p)\,Y'Y^{-1}.
```

Make no change elsewhere. Zero current makes $Y'Y^{-1}$ Hermitian. The same $Y$ solves the new equation, with the same baseline $F$ and every first scalar response unchanged. Even the sign can be ambiguous in a special case. For a Neumann wall and $Q=0$, the baseline $Y=I$, $F=0$ and all first responses are identical for $p=1$ and $p=-1$.

For a simple exact check put $t=x-1$ on $[1,2]$, with a left Dirichlet wall, $Y_0=t$, $Y_1=(3t-t^3)/2$, $\omega=2(6-5t^2)/(3-t^2)$. The mixed factor is $-t^3$ and the integral is $2t^3-t^5$. The reconstruction gives $p=2-t^2$ and $Q=2$.

This is uniqueness with exact continuum data. It gives no stability bound for differentiating noisy recoveries. A free change of coordinates, a matrix kinetic coefficient, or an unknown first-derivative connection would need separate treatment. For example a smooth unitary rotation that is the identity near the endpoints leaves scalar probes unchanged while introducing such a connection.

## 5. A finite number of channels can see infinitely many modes

Suppose $W$ is positive definite on an open subinterval. For any distinct regular settings $s_1,\ldots,s_n$, the block Gram matrix $[K(s_i,s_j)]$ has rank $nd$. If its quadratic form vanishes then $\sum_i Y_{s_i}c_i=0$ throughout that subinterval. Applying the equation and cancelling $W$ there gives $\sum_i s_iY_{s_i}c_i=0$. Repeat and invert the Vandermonde system to obtain each $Y_{s_i}c_i=0$ there. Uniqueness then gives $c_i=0$. A finite spatial interval, finite channel count and conserved current are compatible with **unbounded exact response rank**.

Even the derivatives on the diagonal can be dispensed with. Choose disjoint grids of $n$ distinct settings $s_i$ and $t_j$ in a regular neighborhood of zero with $`|s_i|\|B\|,|t_j|\|B\|<1`$. Then the square mixed matrix $[K(s_i,t_j)]$ is invertible. In fact

$$
 K(s,t)=C^\dagger (I-sB)^{-1}(I-tB)^{-1} C .
$$

Put $P_s(z)=\prod_i(1-s_i z)$, and define $P_t$ similarly. The polynomials $P_s(z)/(1-s_i z)$ form a basis through degree $n-1$ by evaluation at the nonzero factors' roots and, if needed, the remaining highest coefficient. The same holds for the other grid. In the monomial bases the mixed matrix therefore differs by invertible changes of row and column bases from

```math
 \left[C^\dagger B^k(P_s(B)P_t(B))^{-1} B^\ell C\right]_{k,\ell=0}^{n-1}.
```

The middle weight is strictly positive. The columns of $[C,BC,\ldots,B^{n-1}C]$ are independent by the same-grid rank proved above, after multiplying those resolvent columns by $P_s(B)$. This proves invertibility. In practice a nonzero determinant alone supplies little protection against noise.

### Six large phase contrasts in a smooth matter profile

Here is a separate finite test with room for measurement error. Use a single channel with $p=1$, $Q=A^2$, $k=A=4096$, Dirichlet wall at $a=1$ and port at $L=3$. Use $W=1$ through $x=2$ and $W=1-10t^3+15t^4-6t^5$ with $t=x-2$ on $[2,3]$. Extend by zero beyond. For $j=0,\ldots,5$ set

$$
 s_j=2j\pi A/3,\qquad R_j=S_{s_j}/S_0 .
$$

Then $|R_j-(-1)^j|<0.011$. The six successive in-phase readings therefore have five sign changes. A coherent equal-arm comparison has one output probability $`(1+\mathrm{Re}\,R_j)/2`$.

No scalar rational return $P(s)/D(s)$ with complex polynomials of degrees at most two can fit those signs. Indeed $\mathrm{Re}(P\overline D)$ on the real axis is a real polynomial of degree at most four and would need five distinct zeros. This includes a fixed fractional-linear readout of a two-pole sum plus a constant. A separate linear term in that sum could raise the degree to three. Higher degree, an unknown nonlinear load calibration or an additional varying propagation phase are outside this exclusion.

**Error certificate.** Put $r=s_j/A^2$, $v=\sqrt{1+rW}$. Here $0\le W\le1$, $\int W=3/2$, $|W'|\le2$, $|W''|\le15$, $W'\le0$. The R186 frozen matter checks for $M=1+rW$ hold because $4-135r>0$ bounds the numerator below and $8-141r>0$ bounds denominator minus numerator below.

For a wave $\psi$ set $`du=v\,dx`$, $`Z=\sqrt v\,\psi`$. Direct differentiation gives

$$
 Z_{uu}+(A^2-V)Z=0,\qquad
 V=\frac{r W''}{4v^4}-\frac{5r^2(W')^2}{16v^6}.
$$

The two amplitudes $(\sqrt A Z\pm i Z_u/\sqrt A)/2$ undergo unitary free propagation with opposite phases. The perturbation in their first-order equation has norm $|V|/A$ since it acts as the sum of the amplitudes times $(i,-i)^T V/(2A)$. Its integrated norm is bounded by $\delta=(15r/4+5r^2/4)/A$ using the unit support length of the derivatives. Iterating the integral equation in the free frame bounds the transfer error by $e^\delta-1\le\delta/(1-\delta)$. At the left wall the amplitudes are opposite and at the right $v=1$, $v'=0$. The free transfer of a wall column with entries $-1,1$ has incident amplitude of modulus one. Apply the row annihilating the true return, $(1,-S_{s_j})$, to the transfer error on that wall column. Both row and column have norm $\sqrt2$, so the reflection error is at most $2\delta/(1-\delta)$.

The corresponding free relative phase is $`\exp(-2iA\int(v-1)\,dx)`$. The linearized phase angle is $-j\pi$ and its error is at most $3Ar^2/8$ by $|\sqrt{1+y}-1-y/2|\le y^2/8$ for $y\ge0$. The two errors sum to less than $0.010053$ using $\pi<22/7$. As a separate numerical check, 16384 constant layers through the taper give

| Setting index | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Real relative return | 1.0000000 | −0.9999999 | 0.9999989 | −0.9999944 | 0.9999823 | −0.9999567 |

## What these tests leave open

The cross identity connects the observable divided difference to the actual interior fields of the supplied equation. The sign test requires local control over the source, coefficients and boundary reading. The inverse result requires a much larger family of controls. The six-return example shows why a finite port count cannot be substituted for a bound on accessible modes. None of these arguments derives the second-order homogeneous constraint from observer boundedness or shows that nature implements either sign. A physical test still needs an independently justified source calibration, reference and accessible interval.

[Guide](README.md) · [Reproduce the arithmetic](field.py)
