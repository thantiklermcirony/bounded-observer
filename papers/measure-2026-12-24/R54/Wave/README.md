# A pulse ends. A distant instrument opens. One bit gets through.

**R54 · A certified three-dimensional scalar-field calculation**  
[Guide](../README.md) · [Distributed reader](../Device.md) · [Certificate](check.py) · [Bounds](results.txt) · [Direct replay](replay.py)

Consider two balls that occupy different regions of an expanding universe. The first encodes the input sign in a wave. Its perturbing energy and pressure go back to zero. Only then does the second ball couple to the wave. There is no direct overlap in space or time, no shared control variable that depends on the sign, and no measurement of the wave outside the receiving apparatus.

**The ideal receiver can recover a fair bit with probability above 0.99952 in this model.** The large separation between sender and receiver strengths is deliberate. The sender is in an energy label eigenstate. It can afford to leave almost complete information about that label in the field. The receiver must keep its own two labels coherent. A separate proof accounts for the extra [gates on the apparatus](../Device.md).

## 1. What is assumed

We take the reduced quadratic scalar action of R53 as given. This section restates the whole model needed to reproduce the result. It is the linear scalar sector of one Einstein–fluid background with external constitutive labels. The calculations do not include the remaining modes of gravity, changes of particle content, or errors from higher orders in perturbation theory.

Use units $H_0^{-1}$ for proper time $\tau$ and comoving distance, $c=\hbar=1$, $b=1$ at launch. Take a flat cubic torus of side $L=1/5$ in those units. This is smaller than the earlier side-4 example. The material clock and speed functions are
$$
 v=b^3,\quad h=\dot b/b=1+2/v,\quad
 K=6/v,\quad c_s^2=K/(3h),\quad a=c_s/b,\quad
 z=(v-1+2\log v)/3,\qquad \dot z=vh^2 .
$$
An overdot uses $\tau$. Spatial brackets denote the mean on the initial torus. For the mean-free scalar $\chi$ and the full material density perturbation $R$, set $F=R/(2hK)$. Include the linear matter energy. In each time interval with fixed commuting control projectors the action is

```math
 \mathcal A\int d\tau\,v\left\langle
 \dot\chi^2-a^2|\nabla(\chi+F)|^2+K^2 F^2-R\right\rangle .
```

Here $\mathcal A=6K_g H_0 V_i$, $K_g=1/(16\pi G_{\rm N})$, $V_i=(L/H_0)^3$. For this geometry a choice of $\mathcal A$ fixes $H_0$ relative to $K_g$. The number used for the control bounds is a design assumption. The normalization of the free scalar agrees with the coefficient $(\rho+p)/(2c_s^2 h^2)=1$ for $\rho=h^2,\ p=-1+4/v^2$ in the chosen units. See [De Felice, Gérard and Suyama](https://arxiv.org/pdf/0908.3439) for the perfect-fluid scalar action. Here the prescribed source variables and the quantized registers are model choices.

Put the sender $B$ at zero and the receiver $A$ at $(L/4,0,0)$. Their common radius is $r=1/50$. At each location use the translated, mean-one profile

```math
 S(\mathbf x)=\frac{L^3}{4\pi r^3 M}\left(1-\frac{|\mathbf x|^2}{r^2}\right)_+^6,\qquad
 M=\int_0^1 u^2(1-u^2)^6du=\frac{1024}{45045}.
```

The gap is $0.01$. With $u=2s-1$, $f(s)=u(1-u^2)^3$ on $`0<s<1`$ and zero elsewhere, use

```math
 R=\frac{h^2}{2\sqrt{\mathcal A}}\left[
 t B_* f(z-1)S_B + \sigma A_* f(z-2)S_A
 \right],\quad t,\sigma\in\{-1,1\},\quad
 A_*=1/6000,\quad B_*=46/3 .
```

$t$ is the input. The receiver starts in an equal superposition of $\sigma$. The dashboard calls the two strengths a and b. They are unrelated to the lowercase coordinate speed and scale factor in this note.

## 2. Relative quantum evolution

Use a real, mean-orthonormal spatial harmonic basis. Exclude the constrained constant oscillator while retaining the full contact $K^2F^2$. For wave number $k>0$ set

```math
 C=va=b^2\sqrt{2/(b^3+2)},\quad C_0=C|_{z=1},\qquad
 (v\dot g)^{\cdot}=-k^2va^2g,\qquad
 g|_{z=1}=1,\quad (v\dot g)|_{z=1}=-ik C_0 .
```

Choose the free Gaussian reference state that is the instantaneous vacuum at $z=1$. When preparation starts earlier this is a specification of initial data by free backward propagation. The actual preparation pulses act on that state and are separately bounded. There is no reinitialization at $z=1$. Only relative source unitaries and smeared fields are used. The free coordinate is $(g c+\bar g c^\dagger)/\sqrt{4\mathcal A C_0 k}$ in the interaction picture.

The linear force is $2\mathcal A v a^2\Delta F$. Its time-ordered exponential is a Weyl displacement times a scalar phase, since its commutator at any two times is a scalar on each label branch. Write

```math
 I_j(k)=\int_{j<z<j+1} v a^2\frac{v+2}{24} f(z-j)g\,d\tau,\qquad j=1,2.
```

For one real mode with profile coefficient $s$, the per-positive-sign displacement for strength $q$ is $`-i q k^{3/2}s\,\bar I_j/\sqrt{C_0}`$. Denote the full receiver and sender vectors by $\alpha,\beta$. All first-order phase integrals vanish since $\int f=0$ and $dz=vh^2d\tau$. The source contact and self-phase are even in each sign and there is no simultaneous mixed contact.

The outgoing field is $D(\sigma\alpha)D(t\beta)|0\rangle$ up to a common phase. With $`D(u)D(w)=e^{i\,\mathrm{Im}\sum u_n\bar w_n}D(u+w)`$ the receiver off-diagonal element is

```math
 \tfrac12\langle t\beta|D(2\alpha)|t\beta\rangle
 = \tfrac12 V e^{itd},\qquad
 V=e^{-2\|\alpha\|^2},\quad d=4\,\mathrm{Im}\sum_n\alpha_n\bar\beta_n .
```

This channel is genuinely sequential. In the absence of the emitted field displacement the cross phase is zero.

In the following sums count **all signed integer vectors** $`n\in\mathbb Z^3\setminus\{0\}`$, $k=2\pi|n|/L$. This convention accounts for the two real modes associated with each pair of opposite wave vectors. Write $S_k$ for the Fourier coefficient at the origin. The angular integration gives

```math
 S_k=\frac1M\int_0^1 u^2(1-u^2)^6\frac{\sin(kru)}{kru}\,du
 =\Gamma(17/2)\left(\frac2{kr}\right)^{15/2}J_{15/2}(kr).
```

The second form follows by integrating the power series in the first. Define

```math
 \begin{aligned}
 G_A&=2\sum_n k^3 S_k^2|I_2|^2/C_0,\qquad
 G_B=2\sum_n k^3 S_k^2|I_1|^2/C_0,\\
 D&=4\sum_n k^3 S_k^2\cos(\pi n_1/2)\,\mathrm{Im}(\bar I_2 I_1)/C_0.
 \end{aligned}
```

Thus $`-\log V=A_*^2G_A`$ and $`d=A_* B_*D`$. The corresponding sender cost $`B_*^2G_B`$ describes a hypothetical coherent sender. It does not measure power or thermodynamic entropy.

[Interval arithmetic](results.txt) proves

```math
 34299<G_A<34301,\quad 9392<G_B<9394,\quad -615<D<-614.
```

Use the tighter intervals in the calculation for the final probability. Positive $Y$ reports the positive sign with conditional probability $(1-V\sin d)/2>0.99952$ for $t=+1$, with the same correctness for $t=-1$. The local signs can instead be read by [parity](../Cone/README.md) and relabeled for the negative $d$. This is a deliberately tuned communication example. See [the cost of a reliable read](../Price/README.md).

## 3. Why the calculation is an enclosure

The [certificate](check.py) uses [python-flint real and complex balls](https://python-flint.readthedocs.io/en/latest/general.html) with 144 bits of working precision. The proof depends on the following bounds as well as interval arithmetic. A [second calculation](replay.py) changes variables, integrator and spatial transform.

**Time integration.** Change independent variable to $b$ and set $p=v\dot g/k$. Primes in this paragraph denote $b$ derivatives.

```math
 b(b^3+2)g'=kp,\quad (b^3+2)^2p'=-2kb^3g,\quad
 I'_j=\frac{b^3}{12(b^3+2)} f(z-j)g .
```

Use the regular extension of this system at $k=0$. In $(g,p/C)$ the matrix is $k$ times a rotation generator of size $s(b)=\sqrt2 b/(b^3+2)^{3/2}$ plus damping $-C'/C$ on the second component. $C$ increases. Every real phase projection of the initial vector $(1,-i)$ has norm one. It follows that $|g|\le1$, while the *complex pair* has norm at most $\sqrt 2$. The absolute weight in $I_j$ integrates to less than $1/500$ since it is $v^{4/3}|f|/[12(v+2)^2]$ in $z$, maximal in its coefficient at $v=4$, and $\int_0^1|f|ds=1/8$.

Divide each window into 32 pieces, $b=l+r_b t$ for $0\le t\le1$. Use polynomial degree 40 in $t$ for the state. The recurrence *generates* a convenient approximation only. To certify it, substitute both polynomials into the two differential equations written with cleared denominators, using $r_b$ on the right. Bound each residual by the sum of the absolute values of all its coefficients. Both denominators exceed one and $C>1$. By contraction, the total over the 64 pieces bounds the uniform state error in the scaled norm. Successive pieces share the same endpoint. Choosing midpoint coefficients inside the recurrence is harmless because the actual polynomial is tested, including its full higher-order residual.

For the integral weight use the degree-40 power series about each left endpoint. On the complex disk $|t|\le8$ continue that piece's polynomial pulse, **without** its real zero extension. Here $r_b<0.009$, $`1.32<l<1.85`$, $`\mathrm{Re}\,b>1.248`$, $|b|<1.922$ and $\mathrm{Re}(b^3+2)>3.9$. Along a straight segment from $l$, $|z'|\le1.922^2+2/1.248$, hence $|2(z-j)-1|<1.764$.
The weight including $r_b$ thus has modulus below one there. The Cauchy coefficient bound gives tail below $8^{-41}/(1-1/8)<10^{-30}$ on the real piece. Multiply this by the coefficient norm of the $g$ approximation, integrate the polynomial product exactly in ball arithmetic and add the propagated state error divided by 500.

**Interpolation in wave number.** The time solver runs at $k=0,10,\ldots,1460$. Extend to negative nodes by conjugating $g$ and negating the conjugate of $p$. The rotation form implies

```math
 \left\|\partial_k^m(g,p/C)\right\|\le\sqrt 2\left(\int_{b_1}^b s(u)\,du\right)^m,
```

where $z(b_1)=1$. Differentiate the equation $m$ times. The forcing is $m$ times the rotation matrix acting on the previous derivative, and all positive-order initial derivatives are zero. Contraction and induction give the bound. A left sum for decreasing $s$ gives total distance below $0.1$ through $z=3$.

Interpolate each component on the 40 consecutive grid points surrounding the argument with 20 nodes on either side. In units of the grid spacing, the product of distances is at most $(20!)^2$. The component error is at most
$$
 \frac{2}{500}\frac{(10\cdot0.1)^{40}}{\binom{40}{20}}.
$$
A floating-point floor only proposes the interval and the strict bracketing is checked in balls.

**All remaining modes.** Group the 267,760 nonzero vectors through $|n|\le40$ by squared radius. Compute the weighted and ordinary integer multiplicities exactly. Let $K_c=400\pi$. Parseval gives

```math
 M_{\rm rem}=\langle|\Delta S|^2\rangle-\sum_{0<k\le K_c}k^4 S_k^2
             =\sum_{k>K_c}k^4 S_k^2 .
```

The first quantity uses the exact radial polynomial, with $\Delta u^{2j}=2j(2j+1)u^{2j-2}/r^2$ at $u=|\mathbf x|/r$. The absolute omitted contribution to $D$ is at most $4 M_{\rm rem}/(K_c 500^2)$, and to either nonnegative cost at most half that. In particular the signed coefficient tail is below 0.20 before multiplying by $`A_* B_*`$. No assumption about oscillatory cancellation in the tail enters.

The calculation certifies the numbers for this action. Narrower pulses, a different reference state, additional sources of stress or an altered propagator require another calculation. The [point limit](../Point/README.md) is especially sensitive to the high-frequency law.

## 4. Finer calibration and a second receiver

The [extended calculation](fine.txt) with the `--fine` option uses $|n|\le120$ (7,236,576 nonzero vectors), 398 time-solver nodes through $k=3970$ and local state and weight degree 52. The piece count and 40-node interpolation rule are unchanged. The same degree-40 weight tail bound still suffices. For the original pair the omitted contribution to $D$ is below $3.77\times10^{-6}$ and the code checks $614.567529<|D|<614.567539$. It checks the sign of the error in the [many-reader calibration](../Replicas/README.md) inside ball arithmetic before rounding its display. An [independent bound using the shorter sum](Tail.md) also excludes exact equality with 614.5675.

The same solver checks a [receiver built from spatial differences](../Balance.md). The original receiver's numbers above refer to the unmodified profile. The two high-resolution results share the time computation and use different spatial sums.
