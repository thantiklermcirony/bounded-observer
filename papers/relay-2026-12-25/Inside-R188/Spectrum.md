# Reading a clock phase from reflected power

**Daniel John Murray · The Bounded Observer · R188 · A consistency test for one constraint**

[Guide](README.md) · [Alternative carrier](Carrier.md) · [Continuum obstruction](Rigidity.md) · [Integer certificate](spectrum.py) · [Transcript](spectrum.txt)

Can two kinds of measurement lead to the same prediction for a three-register clock? One measures how a wave comes back. The other compares the phases of energy components that pass through. Here is an equality, a finite sampling theorem and a way for the comparison to fail.

**Result.** In the flat, second-order middle-window equation with the stated ordering and no additional channels, 20 model powers in each of four sectors determine the target connected phase to an interval of width less than 0.00184 radians at nominal calibration. This uses powers at low wave numbers between 0.75 and 29.25. The target phase uses the scale 4,612,608. All data here were computed from the model. Physical access to the reflected channel and this range of calibrations remains an assumption.

## 1. The two predictions

Take the [R187 comparison](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R187/Three.md) and its [two-direction equation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R187/Budget.md). Isolate the middle density window, set the factor-ordering term to zero, and extend its free regions as matched leads. The normalized density coordinate $t=(x-1)/2$ is a relational coordinate. No physical length or external clock need be assigned to it. Use

$$
 b(t)=[4t(1-t)]^3\quad(0\le t\le1),\qquad b=0\quad\text{outside}.
$$

For each sector $`m=a+u+v\in\{3,1,-1,-3\}`$ set $z=m/108$, $n_z=\sqrt{1+zb}$ and $K=2N\lambda=4612608$. Write $B_j=\int_0^1 b^j dt$. The two descriptions are

- **Reduced generator.** Its excess phase is $\phi_m=-K\Delta_z$, where $`\Delta_z=\int_0^1(n_z-1)\,dt`$. Selecting just the expanding root supplies this expression. It has no backward channel.
- **Second-order constraint.** For each wave number $k>0$ take $U''+k^2(1+zb)U=0$. In the scattering convention there is a unit incident wave $e^{ikt}$ on the left, a reflected amplitude $r$ there, a transmitted amplitude $T$ on the right and no incoming wave from the right. Define $p_z(k)=|r|^2=1-|T|^2$ by conserved current. The forward sign in R187 uses the conjugate wave. The powers agree.

The second-order equation is **affine** in the source. The square root enters through the propagating branch. We do not postulate the reduced generator to compute $p$. In the second-order model $k$ is fixed for a given apparatus. The comparison requires a calibrated family with the same shape and loading as the scale varies. It does not follow that an observer can tune the gravitational parameter in one universe. A projection that discards reflected outcomes would change the test.

## 2. What the whole reflected spectrum determines

With $D(z)=z B_1/2-\Delta_z$ one has

```math
 \boxed{\displaystyle
 D(z)=\frac{1}{\pi}\int_0^\infty
      \frac{-\log(1-p_z(k))}{k^2}\,dk
 =\frac12\int_0^1(n_z-1)^2\,dt .}
```

This is a specialization of the established lossless transmission identity in [Andrew Norris, equations 28–30](https://arxiv.org/pdf/1806.02884#page=4). Use a unit interval, ambient wave speed and mass density one, constant density and relative compressibility $1+zb$. The missing transmitted power is reflection. We give a direct check below for the smooth profile.

The connected combination $Cf=f_3-3f_1+3f_{-1}-f_{-3}$ kills a constant, a linear term and a quadratic term. Hence

```math
 \boxed{\displaystyle \Theta=C\phi=K\,C D(m/108).}
```

The four individual $KD$ values are positive. Their signed combination is close to $-\pi$. The unwanted single-label phase, roughly ten thousand radians per unit of $m$, never has to be unwrapped for this calculation. This formula predicts the ideal reduced phase. At finite $K$ the transmitted phase of the second-order equation has an extra scattering correction. The large-$`K`$ estimates of R187 bound it at nominal calibration.

**Why this identity holds.** Put $s(t)=\int_0^t n_z(v)dv$, $L=s(1)$ and $w=\partial_s\log n_z/2$. Use traveling amplitudes proportional to $\sqrt{n_z}U\pm U'/(ik\sqrt{n_z})$. Their evolution has diagonal entries $\pm ik$ and off-diagonal entries $w$. Removing the diagonal evolution leaves the mixing terms $w e^{\mp 2iks}$. For the transfer from left to right write $a$ for the lower diagonal entry after free rotation and $\beta$ for the lower left. Conservation gives

$$
 |a|^2=1+|\beta|^2,\qquad T=e^{ik\Delta_z}/a,\qquad |r|^2=|\beta|^2/|a|^2.
$$

In the upper half of the complex $k$ plane the even terms for $a-1$ contain exponentials of $2ik$ times sums of disjoint nonnegative intervals of total length at most $L$. They have bounded modulus. Thus $a\to1$ uniformly there at infinity. To see uniformity, integrate each simplex first along the variable giving that total length, approximate the resulting integrable density by steps on $[0,L]$ and use the endpoint formula for their integrals. The series is dominated by $\cosh\int|w|$. A zero of $a$ in the open upper half-plane would give a decaying solution at both ends. Integrating the equation would force $k^2=\int|U'|^2/\int n_z^2|U|^2$ to be positive real, an impossibility. The real axis has $|a|\ge1$ and $a(0)=1$ since $\int w=0$.

Thus $\log|a|$ is bounded harmonic with its ordinary Poisson integral. To compute its slope use $(U,U'/(ik))$ in the original coordinate. The first-order transfer is the identity plus $ik$ times the matrix with off-diagonal entries $1,1+zB_1$, up to $O(k^2)$. In the free wave basis its lower diagonal is $1-ik(1+zB_1/2)+O(k^2)$. Removing the diagonal propagation multiplies this entry by $e^{ikL}$, giving $a=1-ikD(z)+O(k^2)$. Divide the Poisson integral at $iy$ by $y$ and take $y\downarrow0$. Evenness and $2\log|a|=-\log(1-p)$ give the claimed factor. The second equality follows by squaring $n_z-1$.

### An inverse result

For an unknown load profile $0\le b\le1$ of known duration one, suppose the transmission identity holds on an interval of loadings around zero. The spectra as a function of loading fix **the distribution of the values of the load**, even without its ordering. For $j\ge2$ the Taylor coefficient of $D$ is $-\binom{1/2}{j}B_j$. These determine every polynomial moment of the measure $u^2 d\mu(u)$ where $\mu$ is the distribution of $b(t)$. Polynomial density on the unit interval determines that finite measure. Divide by $u^2$ away from zero, then recover the atom at zero from the duration. This also fixes $B_1$, every reduced phase on $|z|<1$ and every gap there. Extracting many derivatives from noisy data can be unstable.

This reconstruction alone does not determine when each load occurs. Reversing a real profile preserves both transmission and reflected power between identical leads. The transfer has determinant one, so transmission agrees from both sides, and conservation fixes the power. An independently engineered phase outside this scalar class need not satisfy the identity.

## 3. Finite samples with no phase reference

Define $Z=p/(1-p)=|\beta|^2$ and $P(Z)=Z-Z^2/2$. Take $h=3/2$, $k_j=h(j+1/2)$ and

$$
 D_J=\frac h\pi\sum_{j=0}^{J-1}\frac{P(Z(k_j))}{k_j^2}.
$$

The following proof controls truncation using profile bounds. It does not evaluate the target phase to fill in any missing power.

**Why this grid works.** The odd terms of $\beta$ have exponential $e^{2ik(s_1-s_2+\cdots+s_{2j+1})}$ with $`0<s_1<\cdots<s_{2j+1}<L`$. The alternating sum lies in $[0,L]$. Thus $\beta$ is the Fourier transform of a finite measure supported on $[0,2L]$. Its value at zero vanishes. Dividing by $k$ gives a Fourier integral with the same support by writing $(e^{ikv}-1)/k=i\int_0^v e^{ikx}dx$. Products add supports, complex conjugation reverses them. Consequently $P(Z(k))/k^2$ has support in $[-4L,4L]$ on the Fourier side. It is continuous, even and $O(k^{-2})$ at infinity. Periodize it on the real line with period $h$. The periodization converges uniformly on a period. Its nonconstant Fourier coefficients vanish because $4L<2\pi/h$, using $L\le1+1/36$. Evaluate at $h/2$ and halve both sides. The infinite midpoint sum equals the integral of the polynomial approximation **exactly**.

**Why finitely many terms suffice.** Write $r_0=|z|$, $W=r_0/[2(1-r_0)]$, $M=W/(1-W^2/6)$ and $E=M-W$. Since $\int|b'|=2$ we have $`\|w\|_1\le W`$. The odd series bounds $|\beta|\le\sinh W\le M$. All but the first term together have modulus at most $E$. For the first term integrate by parts twice, using $w=w'=0$ at the ends. This gives $|\beta|\le A/k^2+E$ with

$$
 4A=\frac{r_0(624/5)}{4(1-r_0)^2}
 +\frac{5r_0^2\cdot48}{4(1-r_0)^3}
 +\frac{9r_0^3\cdot32}{8(1-r_0)^4}.
$$

Indeed $w=zb'/(4 n_z^3)$ and differentiating twice in $s$ gives $\int |w''|ds\le4A$. Here primes on $b$ refer to $t$. Use $\int |b'''|=624/5$ from the extrema of $b''=-24+144(2t-1)^2-120(2t-1)^4$, $\int|b'b''|\le48$ and $\int|b'|^3\le32$.

For $x=Jh$ the missing midpoint sum is bounded by integrating the convex majorant $(A/k^2+E)^2/k^2$ from $x$ onwards. The logarithm satisfies $0\le\log(1+Z)-P(Z)\le Z^3/3$ and $\log(1+Z)\ge Z/(1+Z)$. Finally $D\le z^2 B_2/[2(2-r_0)^2]$ by rationalizing $n_z-1$. Thus

$$
 0\le D-D_J\le
 \frac1\pi\left(\frac{A^2}{5x^5}+\frac{2AE}{3x^3}+\frac{E^2}x\right)
 +\frac{(1+M^2)M^4}{3}\frac{z^2 B_2}{2(2-r_0)^2}.
$$

The basic inequality is valid for this smooth bump. More generally the same method can use upper bounds on support, variation, second derivative norm and $B_2$ in place of their values here. It needs no label-dependent retuning of the shape.

## 4. Certified powers and the price of precision

[The program](spectrum.py) solves the second-order equation by two real columns in coordinates $(U,U'/k)$. For a real transfer matrix with rows $(a,b),(c,d)$ in these coordinates, convert $(1,i)$ back to free waves at the exit. This gives $Z=((a-d)^2+(b+c)^2)/4$. The endpoint phase convention changes only the phase of that amplitude.

Each column is a continuous piecewise polynomial with 32 steps and degree 45 per step. Coefficients use integer floor division with scale $2^{125}$. For $u=32t-i$ the two coefficients in the differential system are $k/32$ and $-(k/32)(1+zb((i+u)/32))$. The low-degree residual at order $r$ per component is bounded by $(r+1)/2^{125}$ from rounding. The code sums all remaining polynomial coefficients in absolute value. Each local integrated residual is bounded by this sum on $[0,1]$ plus the low-degree bound. After removing the free real rotation, propagation amplifies residuals by at most $\exp(k|z|)<5$ on the whole scan. All column errors are below $10^{-23}$. Hence each power-ratio error is below $10^{-22}$ by the quadratic formula and $|\beta|\le M$. The integrated branch values include a $10^{-13}$ radian allowance after multiplying by $K$. Use $h\sum_{j\ge0}k_j^{-2}=\pi^2/(2h)$. The code encloses $\pi$ by the alternating arctangent series and Machin's identity.

| Nominal powers supplied | Certified interval for the reduced phase in radians |
|---:|---:|
| 32 | [−3.207121481, −3.028984885] |
| 64 | [−3.120935815, −3.115351907] |
| 80 | [−3.119061693, −3.117225850] |
| 128 | [−3.118233755, −3.118053417] |
| Independent direct integral | [−3.118143616, −3.118143615] |

For the final row the binomial series uses exact moments $B_j=4^{3j}((3j)!)^2/(6j+1)!$ through degree 18 and a geometric remainder. This row is a comparison after the power calculation. No direct phase value is used in the sample reconstruction.

**Readout error.** If every power reading has absolute error at most $e$, clip its estimate to $[0,1/4001]$ since $Z\le M^2<1/4000$. The derivative of $p/(1-p)$ is at most $(4001/4000)^2$ on that interval. The polynomial has slope at most one there in absolute value as a function of $Z$. Widen each end of the signed phase interval by at most

```math
 \frac{8K\pi}{2h}(4001/4000)^2 e < 38661819\, e.
```

At $e=10^{-9}$ the 80-reading guarantee has width below 0.08 radians. At $e=10^{-7}$ this bound alone allows a whole turn. The error must include calibration and model mismatch when these can be expressed as power errors. The 80 numbers are ideal intensities. Measuring an intensity to this precision can require very many trials. No finite sample size for a physical experiment is inferred.

### One simpler way to lose

At $m=-3$ and $k=9/4$ the certified reflected power lies between 0.00011602 and 0.00011604. Were the backward outcome observable with ideal detection and negligible background on independent launches, zero returns in 40,000 such trials would have probability below 1% under this particular scattering law. A genuinely one-direction dynamics with no other loss predicts none. This tests the completion in a different regime from the R187 nominal comparison. Applying the count test to an ordinary wave analogue would test the analogue. Identifying a cosmological backward branch with a detector outcome is additional physics.

**Failure conditions.** The sample equality assumes real nondispersive loading, the same coefficient function across the scan, equal exterior impedances, the stated two-direction ordering and no hidden ports. A loss channel, an additional potential, or a change in the profile can invalidate the reconstruction. A broadband match would still leave the interpretation of the underlying equation open. [Varying the source at fixed frequency](Contrast.md) supplies a complementary constraint.

## 5. From the reduced phase to the actual transmitted wave

There is an independent bound on the finite-$`K`$ correction. Transform $Y=\sqrt n U$ with $n=n_z$. In $s$ it obeys $Y_{ss}+(K^2-Q)Y=0$ with

$$
 Q=w_s+w^2=\frac{zb''}{4n^4}-\frac{5z^2(b')^2}{16 n^6}.
$$

Since $n=1$ and $w=0$ at each end the free bases agree. Use $\int|b''|\le16$ from the variation of $b'$ and $\int(b')^2\le8$. With $`ds=n\,dt`$,

$$
 \int |Q|ds\le\frac{4r_0}{(1-r_0)^2}
       +\frac{5r_0^2}{2(1-r_0)^3}<1/8 .
$$

Remove the free rotation of $(Y,Y_s/K)$. The remaining generator norm is $|Q|/K$. Thus the transfer in the free wave basis, which is a unitary change up to common normalization, differs from identity by at most $\delta=\exp(1/(8K))-1\le 1/(8K-1)<2.8\times10^{-8}$. Both $|a-1|$ and $|\beta|$ are bounded by $\delta$. Hence $|r|\le\delta$, $|\bar T-e^{-iK\Delta_z}|\le\delta$ and $|\arg a|<3\times10^{-8}$ on the near-identity branch. Widen each end of the 80-power interval by $2.4\times10^{-7}$. The actual conjugate transmitted phase combination lies within **[−3.119061933, −3.117225610] radians** modulo a turn.

With an ideal common two-state port label and no other sector-dependent environment, retain both directions and trace over the port. Each pair overlap then differs from its reduced target by at most $2\delta+\delta^2$ from the two transmission factors and a reflected product. The error of the four-overlap product is at most $e=8\delta+4\delta^2$ by telescoping. Its argument differs by at most $e/(1-e)<2.4\times10^{-7}$. The same widened interval works in this case. These last bounds refer to the isolated middle window.
