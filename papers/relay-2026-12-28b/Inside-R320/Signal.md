# A short pulse can expose a missing dynamical variable

**Daniel John Murray · The Bounded Observer · R320 · Mathematical result for review**

[Guide](README.md) · [Static](Contrast.md) · [Calculation](pulse.py) · [Results](pulse.txt)

The sharp family in R319 hides the first channel's static weak-source discrepancy until order $k^{2d}$ in the layer wave number. **A short return experiment in that same channel detects an order-$`k^2`$ failure of closed one-field evolution.** No photon limit, eigenvector selection or extrapolation to zero duration is needed. There is a qualification. A single random displacement of the entire clock pattern, held fixed through a trial, mimics the coupled fields in linear mean readings through order $2d-1$. A separate odd signal tests that alternative.

## 1. One physical sector and two finite experiments

Work in the free lattice of R319 with $L$ periodic layers, $k=2\pi/L$, $N_j=1+\sqrt2 P\cos(kj)$, $0<|P|\le1/(2\sqrt2)$. Use an even transverse length along axis 2. Alternate the field sign along that axis and keep it constant along axis 3. The transverse pattern is normalized to unit norm. Only $p=p_3$, $r=b_1$ and $s=b_2$ are needed, each a layer vector with $d$ real channels. With $D_x v_j=v_{j+1}-v_j$ the curl in this sector and the exact generator are

```math
 C p=(-2p,-D_xp),\qquad
 F=\begin{pmatrix}0&-C^\top\\ C&0\end{pmatrix}
      \mathrm{diag}(E_3,B_1,B_2).
```

Here the three matrices in the last factor are block diagonal over layers. The physical subspace consists of arbitrary $p,r$ and $s=D_x r/2$. Indeed $C$ has full column rank and $(r,s)$ must be a curl. The nonzero transverse momentum avoids any forbidden constant flux. This is the full evolution on an invariant sector of the finite lattice.

Let $u$ be the channel of the constant polynomial in R319 and $\Pi$ the orthogonal projection onto that channel in all three components. Write $Q=I-\Pi$. Use the ordinary Euclidean norm of the three arrays, including $s$. Take $z$ to have $p_j=u/\sqrt L$ and zero magnetic field. Compare the true signal with the **calibrated scalar** array $F_0=\Pi F\Pi$ on the visible sector. This single field has the same lattice curl and uses $u^\top W_j u$ for each of the three weight matrices. It agrees with every visible instantaneous derivative. In particular it already includes the local averaging of the clock. Comparing with a point sample instead would mix this averaging with the channel effect.

Start with zero field. Add a prescribed forcing $z/b$ to the equations over $[-b,0]$, then switch it off. Average the visible field over $[a,a+b]$ in a fresh trial for each delay $a$. Use

```math
 b=0.002,\qquad t=0.04,\qquad
 Y_a=\Pi e^{aF} J\Pi,\qquad
 J=\left(\frac1b\int_0^b e^{vF}\,dv\right)^2 .
```

Thus $Y_a z$ is the actual rectangular pulse and readout. Equivalently the evolution time is $\tau=a+v+w$ for two independent uniform integration variables on $[0,b]$. These variables describe averaging within one experiment. Let $Y_a^0$ use $F_0$ in the same formula. The lattice units set the flat Maxwell coefficient and the spacing to one.

**Finite signal theorem.** For the R319 sharp family, $d\ge2$ and $kd\le1$, put

$$
 A^2=P^2 k^2 d/8,\qquad T_2=(2t+b)^2+b^2/6.
$$

1. With the single input and return port $z$,

$$
 A^2 T_2 < z^\top(Y^0_{2t}-Y_{2t})z <3 A^2 T_2 .
$$

2. With all spatial profiles of the **same channel** available, measure $Y_0,Y_t,Y_{2t}$. Put $R_a=Y_a Y_0^{-1}$ on the visible physical sector. Then

$$
 2 A^2 t^2 < z^\top(R_t^2-R_{2t})z < 6 A^2 t^2 .
$$

The second test uses $2L$ independent profile inputs per delay. The electric inputs are prescribed currents. Magnetic inputs require independent forcing of the vector potential whose curl is the desired magnetic increment. Both can be implemented in the linear model by Hamiltonian terms linear in conjugate variables. Access to these two controls is an extra assumption of the second test. Reading $p,r$ suffices since $s$ is fixed. The first test needs only the pulse in $p$ and the matching electric readout, together with the scalar prediction.

For **any** closed linear autonomous evolution of just these $2L$ coordinates with fixed invertible input and output calibrations and the same windows, the second difference is identically zero if $Y_0$ is invertible. Indeed $Y_a=U e^{aG} V$ for fixed square matrices, hence $R_a=U e^{aG}U^{-1}$. Fixed preparation and readout windows and a common additional delay can be absorbed in $U,V$. This comparison assumes the same time spacing on every run. It excludes hidden state, other spatial modes coupled into this sector, feedback, varying time calibration and unobserved drive dynamics by hypothesis. Failure establishes that this closed description is inadequate. It does not identify the missing variables.

## 2. The first excursion out of the observed channel

For a weight type $c$ write $q_c(j)=(I-uu^\top)W_c(j)u$ and let

$$
 K=\frac1L\sum_j q_{B_1}(j)^\top q_{E_3}(j).
$$

One application of $F$ leaves the electric sector. Returning through invisible magnetic amplitudes gives the exact identity

$$
 z^\top FQF z=-4K .
$$

In fact $Cz$ has first component $-2z$ and second component zero in electric notation, so the $B_2$ term drops out. The observable contains no first-order discrepancy against the calibrated scalar.

For clarity, the sharp family uses offsets $x_n=(n-d)/2$, $0\le n\le2d$, and weights $p_n=2^{1-2d}\binom{2d}n$ on each parity separately. The integer offset nodes serve $E_3,B_1$ and the half-integer nodes serve $B_2$. The matrix effects are $p_n v(n)v(n)^\top$, with $v$ the orthonormal polynomials of degrees $0,\ldots,d-1$ in the common binomial measure, also orthonormal on each parity. The first polynomial is 1. The signed alternating finite difference annihilates powers below $2d$, so both measures give the same moments through $2d-1$. In particular $x$ has mean zero and variance $\eta=d/8$ for $d\ge2$. The second polynomial is $-x/\sqrt\eta$ in the R319 convention.

Here $q_{B_1}=q_{E_3}$. Put $G(k)=\sum_n p_n v(n)v(n)^\top e^{ikx_n}$ on the integer grid. Averaging the two harmonics gives

```math
 K=P^2\|(I-uu^\top)G(k)u\|^2,\qquad
 (23/24)^2 A^2\le K\le A^2 .
```

For the lower bound keep just the second polynomial. Since $|kx_n|\le1/2$, the absolute imaginary part of its coefficient is at least $(23/24) k\sqrt\eta$ by $\sin y/y\ge1-y^2/6$. For the upper bound subtract the constant phase 1. Projecting the node function onto the polynomials cannot increase its norm, and $|e^{ikx}-1|\le k|x|$. The same argument bounds every $`\|q_c(j)\|`$ by $\sqrt2 A$ on either grid, including the phase from a half-step centre.

An exact check from the R319 missing-component formula is

```math
 \frac{K}{P^2}=1-\left(\cos^{2d}(k/4)+\sin^{2d}(k/4)\right)^2
 -{\bf1}_{d\ {\rm even}}\,\frac{2\binom{2d}d}{4^d}\sin^{2d}(k/2).
```

The squared parenthesis is the retained constant polynomial's weight on the integer grid, by the binomial sum. The last term is missing from the entire polynomial space when the integer nodes have even index. The difference is the weight carried by the other retained polynomials. This is why the return and the static comparison can have different powers of $k$.

## 3. Bounds at the stated durations

The curl norm is at most $2\sqrt2$ and each local multiplier lies between the smallest and largest lapse. Therefore $`\|F\|\le M=4.25`$. Let $B$ be the larger of $`\|QF\Pi\|,\|\Pi FQ\|`$. The channel-independent curl and the preceding local estimate give $B\le4A$. To include the generalization below we use the slightly weaker bounds

$$
 B^2\le17.016 A^2,\qquad .918 A^2\le K\le1.064 A^2,\qquad B\le M .
$$

For $n\ge1$ the off-diagonal blocks of $F^n$ are bounded by $n B M^{n-1}$ by expanding $[F^n,\Pi]$. The difference $\Pi F^n\Pi-F_0^n$ is bounded by $\binom n2 B^2 M^{n-2}$ for $n\ge2$. To see this, expand the last difference recursively with one more factor of $F$ on the left. Each off-diagonal term uses $\Pi FQ$ and the bound for $QF^{n-1}\Pi$. Only even powers contribute to an electric-to-electric reading. The single return at time $\tau$ differs from its scalar value by $-2K\tau^2$ with absolute remainder at most

$$
 \frac12 B^2\tau^2(\cosh(M\tau)-1).
$$

At $a=2t$ we have $\tau\le .084$ and $\mathbb E\tau^2=T_2$. The remainder is at most $.549 A^2 T_2$ after averaging, proving the first bounds.

For the second test write $U=e^{tF}$ and denote blocks by subscripts $p,q$ for $\Pi,Q$. With instantaneous pulses the defect $R_{2t}-R_t^2$ is $U_{pq}U_{qp}$. Its return is $-4Kt^2$ with remainder at most

$$
 B^2 t^2(\cosh(2Mt)-1).
$$

Indeed multiply the two off-diagonal power series bounded termwise by $Bt e^{Mt}$, retain the even total powers and remove the leading one.

For the actual windows, $`\|J-I\|\le bM e^{2bM}<.009`$ and $`\|J_{qp}\|\le b B e^{2bM}`$ by the same expansion and the mean duration $b$. Thus $Y_0$ is invertible and $S=J_{qp}J_{pp}^{-1}$ has norm at most $\gamma B$, with $\gamma=b e^{2bM}/(1-bM e^{2bM})<.00206$. Since $R_t=U_{pp}+U_{pq}S$, the exact defect is

$$
 R_{2t}-R_t^2=U_{pq}\big(U_{qp}+U_{qq}S-SU_{pp}-S U_{pq} S\big).
$$

Subtract the identity from each diagonal block in the two terms linear in $S$. Using $`\|U-I\|\le e^{Mt}-1`$ bounds the additional error divided by $B^2t^2$ by

$$
 2\gamma e^{Mt}(e^{Mt}-1)/t+\gamma^2 M^2 e^{2Mt}<.023 .
$$

The total error is less than $1.39 A^2 t^2$, proving the second bounds. Quantitatively, if each measured $Y$ has operator-norm error at most $\epsilon\le.01$, the scalar defect reading changes by at most $11\epsilon$. Indeed $`\|R_a\|<1.45`$ for these delays, the perturbed inverse of $Y_0$ has norm below $1.02$, and subtracting the products gives $`\|\Delta R_a\|<2.51\epsilon`$ for positive $\epsilon$. The physical norm here includes the reconstructed $s$. Detectability still costs precision as $k$ decreases.

## 4. Why the effect survives other sampling rules

Allow any R319 positive matrix effects of radius $R$ with one common first moment $D$ for all types. For a fixed unit detector $u$, let $`\eta=\|(I-uu^\top)Du\|^2`$ and let $\beta_c=u^\top(\sum_x x^2 Q_{c,x}-D^2)u$. The ordinary scalar distribution $u^\top Q_{c,x}u$ has mean $u^\top D u$ and variance $\eta+\beta_c$. Draw one integer and one half-integer offset independently. Their mean square separation is at least $1/4$. Pairing the four tangential types gives

$$
 4\eta+\sum_{c\ {\rm tangential}}\beta_c\ge1/2 .
$$

Thus suppressing every quadratic static loss forces genuine first-order motion out of the detector direction. For example if all $\beta_c=0$ on these types, then $\eta\ge1/8$. Even $\eta\ge3/16$ follows in that case. For a mean reduced by translation and reflection to $m\in[0,1/2]$, the minimum integer variance is $m(1-m)$ and the minimum half-integer variance is $1/4-m^2$, by averaging the product of the distances with signs to the two bracketing nodes. The larger minimum is at least $3/16$.

For any $\eta>0$ the finite theorem holds with $A^2=P^2 k^2\eta$ whenever $k R^2/(2\sqrt\eta)\le1/32$. Indeed the off-channel Fourier symbol on $u$ differs from $ik(I-uu^\top)Du$ by at most $k^2R^2/2$. This follows by compressing the scalar Taylor remainders with the isometry whose components are $\sqrt{Q_{c,x}}$. The integer centres of $E_3$ and $B_1$ coincide. Averaging their two harmonics gives $|K/A^2-1|\le2/32+1/32^2$. The off-diagonal generator norm is at most $4(1+1/32)A$. These are the relaxed bounds used above. The first experiment and the composition test therefore expose a lower-order signal even outside the sharp construction.

## 5. A rival that passes the mean readings

Return to the sharp family. Draw a **single** offset $X=x_n$ from the odd-index distribution at the start of a trial. Give every cell of one scalar array the exact interpolated rate $1+\sqrt2 P\cos(k(z_c+X))$ at its displaced centre $z_c+X$. Hold that same displacement throughout the trial. This rival uses a random position of the clock pattern relative to the array. It requires more freedom than the calibrated scalar model, which averages locally before evolution.

**Mean-response bound.** For any visible input and output in this sector, the coupled propagator projected onto $u$ differs from the average scalar propagator in operator norm by at most

$$
 2\exp\left(2\sqrt2(1+\sqrt2|P|e)T\right)(kR)^{2d},
 \qquad R=d/2,\quad kR\le1,
$$

for all times up to $T$. The bound also applies to the rectangular measurements if $T$ includes both windows.

**Proof.** In each multiplier expand only the offset phase $e^{ikx}$, keeping the centre phases fixed. Write $M_{c,n}=\sum_x x^n Q_{c,x}$. On either grid multiplying a polynomial by $x$ up to degree $d-1$ stays inside the polynomial space. Consequently $M_{c,n} D^j u=D^{j+n}u$ for $`j+n<d`$. The odd-index grid has exactly $d$ points, so its $D$ is multiplication by $x$ on the whole node space. Its spectral distribution on $u$ is the law of $X$.

For any product of moment matrices of total degree $m<2d$ between copies of $u$, work inwards from both ends. Choose one middle factor with the degree sums strictly to its left and strictly to its right both below $d$. Such a factor exists by cutting where the cumulative degree first reaches $d$, or at the end if it never does. The two outer products reduce to powers $D^j u,D^\ell u$. The central matrix element is then the grid moment of $x^m$, the same on both parities. Thus every channel contraction equals $\mathbb E X^m$ through degree $2d-1$. Spatial curl factors act identically on all channels. The entire projected evolution agrees to those orders with taking one common offset through all multipliers and averaging only after evolution.

For the remainder, use a formal variable in place of $kR$ in the offset phases. The sum of operator norms of the generator's coefficients at unit radius is at most $2\sqrt2(1+\sqrt2|P|e)$ by the factorial series and positive compression. This bound holds for each scalar rival as well. Exponentiation and the triangle inequality give the displayed tail bound. There is no expansion in the absolute layer coordinate.

The random rival can therefore give nearly the same nonzero composition defect if one averages the maps **before** forming the defect. Each individual scalar offset has zero defect. A deterministic fixed misregistration of the source on every trial and a common shift in delay do not explain the same finding under the autonomous comparison.

## 6. A separate check for the random displacement

Use the first pulse again. At delay $2t$ also read the first channel of $r=b_1$ against $\sqrt{2/L}\sin(kj)$. For the centred sharp array the reading vanishes identically. Layer reflection sends $p_j,r_j$ to $p_{-j},r_{-j}$ and $s_j$ to $-s_{-j-1}$, together with the polynomial sign $(-1)^m$ in degree $m$. This preserves the equations and the launch, and reverses the sine reading.

For the scalar rival let $g(X)$ denote the sine reading conditional on its fixed displacement. Reflection gives $g(-X)=-g(X)$. Its first time term is $2P\sin(kX)(2t+b)$. The two generators for opposite shifts differ by at most $8|P\sin(kX)|$. Subtract the two exponential series and divide by two, keeping the odd time powers that take electric to magnetic. At duration $\tau$ the remainder is bounded by $4|P\sin(kX)|\tau(\cosh(M\tau)-1)$. Therefore

```math
 |g(X)|\ge1.7|P\sin(kX)|(2t+b),\qquad
 \mathrm{Var}_X g(X)>2.5 A^2(2t+b)^2
```

for $kd\le1$, by the same sine bound and $\mathbb E X^2=d/8$. In a deterministic classical wave experiment this is a trial-to-trial variance test. Detector noise, fluctuations of the drive and quantum measurement noise would need separate calibration. A zero of a linear mean does not imply zero quantum variance. The test does not exclude arbitrary hidden classical dynamics.

## 7. Replay

The [calculation](pulse.py) evolves all three arrays directly. It uses the degree-18 exponential and integrated series, whose individual truncation errors for the displayed durations are bounded by $e^{.36}(.36)^{19}/19!$ before roundoff. The [output](pulse.txt) shows the R319 coefficient per affected type, both positive signal differences and their ratios after division by $A^2 T_2$ and $A^2 t^2$. The shift gap is the largest absolute entry difference in the three measured maps in $p,r$ coordinates. The final two columns give the ratio of the random rival's composition reading to the coupled one and its odd variance divided by $A^2(2t+b)^2$.

At $d=4$, $L=32$, $P=0.25$, the measured pulse difference from the calibrated scalar is about $1.58\times10^{-5}$. The first-channel mean maps differ from the random-displacement rival by less than $2\times10^{-11}$ per entry. These are signals in a specified finite propagation model. The alternating transverse launch deliberately uses the lattice scale. This test does not measure a continuum speed or establish a new particle.
