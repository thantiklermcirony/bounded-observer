[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/Mass.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Recover the clock loss inside the receiver

**Bounded Observer · Six massive scalar fields · Classical analysis**  
[Guide](README.md) · [Original charge test](../Autonomous-Reader/Price.md) · [Moving-label estimates](../Autonomous-Reader/Bound.md) · [Rational checks](../../collection/Clock-Tail/mass.py) · [Output](../../collection/Clock-Tail/mass.txt)

The massless clock carries evidence of how much work it did. By the time the two probes are read, the clock's disturbance has left the receiving ball. The [earlier test](../Autonomous-Reader/Price.md) integrates a momentum over a ball of radius 4.25. **Six new fields suffice to recover the same decision inside radius 0.25.** Their masses leave different responses inside the light cone. A weighted sum cancels five unwanted moments of the source, including the effect of when and where it acted.

The new fields also push back on the switch. The estimates below include that reaction. This is a result for two specified classical instruments in flat spacetime. The third reading remains a small difference of measured quantities and requires high precision.

## 1. Use the same source for every field

Use the positive square designs of [Bound](../Autonomous-Reader/Bound.md) and [Price](../Autonomous-Reader/Price.md) in $3+1$ dimensions, with unit slopes, gain $216\pi$, and probe mass $m=1/2$ or $2/3$. Each mass has its own specified smooth inverse switch $g$. Use the same two target windows and normalized smooth nonnegative output weight $h$ of radius $1/4$ used in the design. All quantities are in units with sampling radius, light speed and $\hbar$ set to one. The initial labels are $T=0,\dot T=1,R=y,\dot R=0$. The incoming signal $\psi=x$ has zero velocity on a radius-ten plateau, with
$$
0.0009\le |x|\le0.001,\qquad \lambda=x^2 .
$$
A smooth remote cutoff or the uniform periodic construction on a side-48 cube gives the same local evolution through time four by finite propagation. For a cube use periodic rod displacements and spatially periodize the switch. The two probes $\chi$ and all six added fields $B_j$ start with zero positions and velocities.

Use canonical kinetic terms. Replace the time argument of the switch by $s=T+\epsilon\cdot B$ and set
$$
V=\frac{m^2}{2}|\chi-\beta\tilde g\psi|^2
+\frac12\sum_{j=1}^6 z_j B_j^2,\qquad
\beta=m^{-2},\quad \tilde g=g(s,R),\quad z_j=\mu_j^2=\frac{j(j+1)}{42}.
$$
With $D=\partial_t^2-\Delta$, write $p=\chi-\beta\tilde g\psi$ and $`F=\psi\,g_s(s,R)\cdot p`$. Then

```math
 DT=F,\qquad (D+z_j)B_j=\epsilon_j F,\qquad
 DR=\psi\,D_Rg(s,R)^\top p ,
```

$$
D\psi=\tilde g\cdot p,\qquad (D+m^2)\chi=\tilde g\psi.
$$
The fields $B_j$ receive no external drive. The equality of the sources up to $\epsilon_j$ is exact, including their influence on $F$. They can all be measured in the **same run**.

Define
$$
c_j=\prod_{k\ne j}\frac{z_k}{z_k-z_j},\qquad
(c_1,\ldots,c_6)=(9/4,-25/12,7/6,-9/22,1/12,-1/132),
$$
$$
H_c=\sum_j |c_j|/z_j=66.9,\qquad
\epsilon_j=\sqrt{\frac{|c_j|}{8H_c z_j}},\qquad
W_j=\frac{8\pi c_j}{\epsilon_j z_j}.
$$
Thus $\sum\epsilon_j^2=1/8$. Observe

```math
M_i(t)=-216\pi\int h(y)\chi_i(t,y)\,d^3y,\qquad
D_B(t)=\sum_j W_j\int h(y)B_j(t,y)\,d^3y .
```

The material clock used to specify the final event is $T$. The switch uses $s$. They differ by the massive response. At the central events of interest $T=t$ and $R=y$ exactly, as shown below.

**Decision at time three.** Both probe gains satisfy $|M_i(3)/x-1|\le0.00011$. Use the sign of

```math
\boxed{D_B(3)-0.00465\,M_1(3)^2 .}
```

A positive result identifies $m=1/2$, a negative result $m=2/3$. Even allowing total first-probe error $|M_1/x-1|\le0.0003$, the expression exceeds $2.72\times10^{-11}$ in the light case and lies below $-1.75\times10^{-11}$ in the heavy case. These margins precede further errors in the six-field reading.

## 2. How to remove the dependence on the source history

First suppose all switching occurs on

```math
\mathcal K=\{|y|\le1.01\}\times([0,0.51]\cup[0.99,1.51]),\qquad
 |F|\le5.2\lambda .
```

This gives $`\int |F|\,dt\,d^3y<24\lambda`$. Let $\Delta Q$ be the change in the integrated clock momentum relative to its initial value in a ball containing the entire disturbance through time three. Integrating $DT=F$ gives $\Delta Q=\int F$. The ball of radius 4.25 suffices. Define the positive loss $P=-\Delta Q$. This reference integral is used in the proof alone.

For $2.9\le t\le3$ every source is strictly timelike to every output point. Indeed $2.9-1.51>1.01+0.25$. The massless retarded surface term is absent there, so $T=t$ and $R=y$ near all these points. For delay $\tau$ and separation $r$, put $d=\tau^2-r^2$. The interior massive kernel from [the receiver calculation](../Physical-Reader/Receiver.md) is
$$
 -\frac{z}{8\pi}K(zd),\qquad
 K(v)=\frac{2J_1(\sqrt v)}{\sqrt v}
 =\sum_{l\ge0}\frac{(-v/4)^l}{l!(l+1)!}.
$$
Each $B_j$ therefore contributes a weighted integral of the same $F$ with kernel $-c_j K(z_jd)$ after multiplying by $W_j$. Interpolation at $z=0$ gives $\sum c_j z_j^l=\mathbf1_{l=0}$ for $0\le l\le5$.

For any $n\ge0$ and $v\ge0$,
$$
|K^{(n)}(v)|\le\frac1{4^n(n+1)!}.
$$
Indeed, after factoring out $(-1)^n/[4^n(n+1)!]$, the differentiated series is an average of $`\cos(\sqrt v\,u)`$ on $[-1,1]$ with density proportional to $(1-u^2)^{n+1/2}$. The even moments follow by integrating by parts, with ratio $(2l-1)/(2l+2n+2)$ from order $2l-2$ to $2l$. This verifies the representation term by term.

Apply the polynomial interpolation remainder to $z\mapsto K(zd)$ at zero. Uniformly for $0\le d\le9$,

```math
\left|1-\sum c_j K(z_jd)\right|
\le\frac{(9/4)^6\prod_j z_j}{6!\,7!}.
```

The bound survives the normalized spatial average. It follows that
$$
\boxed{|D_B(t)-P|<6\times10^{-7}\lambda\qquad(2.9\le t\le3).}
$$
The source can have either sign and need not be close to any precomputed history. The kernel error multiplies the integral of its absolute value.

### How much error does the weighted sum amplify?

The Euclidean weight norm is $8\pi\sqrt8 H_c<4756$. At the given masses and coefficients this is the minimum norm for a fixed coupling budget $\sum\epsilon_j^2=1/8$. Cauchy–Schwarz applied to $\sum |W_j|\epsilon_j$ gives the bound, and the selected couplings attain it. This controls additive errors in the vector of **six smeared field values**. For instance a vector error of norm at most $3.5\times10^{-15}$ contributes less than $1.67\times10^{-11}$.

For comparison take one mass with $`0<z\le1`$, the same coupling budget and weight $8\pi/(\epsilon z)$ from the leading tail. Require the same pointwise tolerance $6\times10^{-7}/24$ over $0\le d\le9$. At $d=9$ the alternating series starting with the first correction gives
$$
1-K(9z)\ge 9z/8-81z^2/192\ge 45z/64 .
$$
Thus $z\le3.556\times10^{-8}$ and the readout weight must exceed $1.99\times10^9$. The improvement concerns this uniform kernel test and leading normalization. A reader using prior knowledge of the source could use a different test. The six-field construction requires more matter and calibrated relative couplings.

## 3. Control the reaction during switching

Here are the changes to the [moving-label proof, sections 2–4](../Autonomous-Reader/Bound.md). This section uses its switch derivative estimates and bootstrap constants. Write $A=T-t$, $H=R-y$ and $`A_*=s-t=A+\epsilon\cdot B`$. Assume until a first exit that $`|A_*|,|H|\le0.01`$ and $`|\nabla A_*|,\|D_y H\|\le0.05`$. The switching support then lies in $\mathcal K$. Through time 1.51 its retarded massless norm is at most $b=0.776$, reduced to $b=0.131$ through time 0.51.

With $`A_*`$ in place of $A$, the earlier first-exit estimates for $\psi,\chi$ and their spatial derivatives are unchanged. In particular $|\psi|\le1.09|x|$, $\max_i|\chi_i|\le0.141|x|$ on the source region. The clock and rod source magnitudes divided by $\lambda$ are at most $S_t=5.2,S_y=2.6$, and the corresponding spatial derivative norms at most $`S'_t=398,S'_y=441`$. No independent estimate for each of the six source shapes is needed.

The absolute massive kernel at delay $\tau$ has spatial mass at most $\sinh(\mu_j\tau)/\mu_j$ by iteration in the mass. Up to time 1.51 this is at most $1.43\tau$. Thus

```math
 |A_*|\le b S_t\lambda\,a,\quad
 |\nabla A_*|\le b S'_t\lambda\,a,\qquad
 a=1+1.43/8 .
```

The rod displacement and derivative obey the original bounds $`bS_y\lambda,bS'_y\lambda`$. They improve the bootstrap hypotheses strictly. Spatial differentiation acts on the sources, exactly as for the massless equation.

**Keeping the switch closed.** At any positive time the massless spherical contribution from $\mathcal K$ costs at most $1.041$ times a source supremum. In fact the delay times the fraction of the spherical wave surface in the source ball is at most 1.01, and the total source duration is 1.03. The massive interior adds at most $1.03(1.01)^3/6<0.177$ by $|K|\le1$. Thus

```math
 |B_j|\le1.22\epsilon_j S_t\lambda,\qquad
 |\nabla B_j|\le1.22\epsilon_j S'_t\lambda .
```

The clock and rods have the corresponding massless estimates. Continuing the early sources freely keeps $`|A_*|<0.01`$ thereafter. Hence $s>1.5$ after time 1.51 and no new source appears. This argument holds in infinite space, and through time four in the periodic cube since the disturbed regions remain disjoint.

For the velocity on $0\le t\le4$, the massless contribution in units $\epsilon_j\lambda$ is bounded by $`1.03 S_t+1.041 S'_t`$. Differentiating the interior in time adds a boundary term bounded by $1.03(1.01)^2 S_t/2$ from the same angular cap and a volume term bounded by $0.177 S_t$ from $2\tau|K'|\le1$. In particular,
$$
 |\dot B_j|\le425\epsilon_j\lambda,\qquad
 |\dot T-1|\le420\lambda,\qquad |\dot R|\le462\lambda .
$$
The combined Euclidean velocity perturbation of $(T,R,B)$ is below $0.001$. The spacetime derivative of $(s,R)-(t,y)$ has operator norm below $0.002$, by summing squares of the two spatial and two temporal bounds. The original labels $(T,R)$ also obey this estimate. This controls the material slices used above. Local existence and continuation follow as in the moving-label proof since the additional massive equations have smooth sources and the same derivative estimates.

**Gain.** In the integrated bias estimate of [Bound, section 4](../Autonomous-Reader/Bound.md), the interpolation between actual and nominal switch arguments now uses $`(A_*,H)`$. Its Jacobian bound $1.34$ remains valid. The inverse weights and their derivative estimates concern the unchanged switches. The central material events for $T,R$ still coincide with the laboratory ones. Thus
$$
 |M_i(3)/x-1|
 \le 1.42(1.34)(0.131+0.776)
 \left[8S_t a+5.2S_y\right]\lambda<110\lambda.
$$

## 4. Bound the actual loss and separate the designs

Use the free outgoing energy $E$ of the probes and the scattered signal, divided by $x^2$, as in [Price, sections 2–4](../Autonomous-Reader/Price.md). The distant gradient shell stays separate. In the periodic uniform example there is no shell. Conservation gives
$$
 P/x^2=E+D_1
$$
where $D_1$ counts the free perturbation energy of $T,R$ **and all six $B_j$**, including their mass terms, divided by $x^2$. The temporal cross term of the clock is its charge change. The rod cross term integrates to zero. No external drive supplies the difference.

Let $E_0$ be the frozen-label energy of the probes and scattered signal per squared input. The earlier certificate gives $\sqrt{2E_0}>0.097$ for $m=1/2$ and $\sqrt{2E_0}<0.0951$ for $m=2/3$. It applies because the frozen argument is the same. The actual switch variation satisfies

```math
d_g=\|\tilde g-g(t,y)\|_\infty
 \le0.776(6.3S_t a+3.15S_y)\lambda .
```

The norm includes a sum over switch species. The [earlier difference estimate](../Autonomous-Reader/Price.md) uses only this variation, the unchanged source support and the bounds on $\psi,\chi$. It bounds the joint Euclidean source difference in units of $|x|$ by $2.2d_g$. The duration times the square root of the spatial volume is below 2.15. Applying the free energy estimate also to the seven forces proportional to $F$ and the three rod forces gives
$$
 |\sqrt{2E}-\sqrt{2E_0}|\le2.15(2.2)d_g<172\lambda,\qquad
 0\le D_1\le\frac{2.15^2}{2}
 \left[(1+1/8) S_t^2+S_y^2\right]\lambda<86\lambda .
$$
Consequently

```math
\begin{aligned}
m=1/2&:\quad P/x^2>(0.097-172\times10^{-6})^2/2>0.004687,\\
m=2/3&:\quad P/x^2<(0.0951+172\times10^{-6})^2/2+86\times10^{-6}<0.004625 .
\end{aligned}
```

Combine with the six-field error to obtain, at time three,
$$
 m=1/2\ \Longrightarrow\ D_B/M_1^2>0.004685,\qquad
 m=2/3\ \Longrightarrow\ D_B/M_1^2<0.004627 .
$$
Even with a first-probe reading $\widehat M$ obeying $|\widehat M/x-1|\le0.0003$, the light-case positive margin after subtracting $0.00465\widehat M^2$ is at least
$$
 (0.004687-0.0000006-0.00465(1.0003)^2)(0.0009)^2 .
$$
The heavy-case negative margin in magnitude is at least
$$
 (0.00465(0.9997)^2-0.004625-0.0000006)(0.0009)^2 .
$$
These two estimates apply to $D_B(t)$ throughout $[2.9,3]$ provided the first probe used meets that tolerance. The wider interval is a property of the six-field estimate alone.

## 5. What a spatial cutoff changes

Take the uniform periodic preparation of [the earlier spatial proof](../Quantum-Trace/Cutoff.md) on the cube of side 48. Let $U=(\psi,\chi,T,R-y,B)$, $q=(\psi,\chi)$, and project the full forces orthogonally on the integer Fourier cube of radius $N$. Keep the six free terms $z_jB_j$ on the left in the wave equation and their positive energies in the error norm. Use exact spatial integrals. Evaluation on a discrete grid needs an additional error estimate.

The estimates in sections 2–4 of that proof extend as follows. For the continuum solution up to time four,

```math
\|q\|_\infty<0.00281,\qquad
(\|\Delta U\|_2^2+\|\nabla\dot U\|_2^2)^{1/2}\le K_0=0.022 .
```

Indeed the Euclidean norm of the signal and probe bounds in units of $|x|$ is at most
$$
\sqrt{(1+4(1.03)(0.106))^2+2(1.03(10.8)(0.153))^2}<2.81
$$
using $\sinh(4m)/m<10.8$. In the differentiated free energy estimate, the squared bound on the spatial derivative of the combined forcing divided by $x^2$ is at most
$$
 5.9^2+2(4.61)^2+\lambda\left[(9/8)398^2+3(441)^2\right]<100 .
$$
The extra factor $9/8$ counts the six new sources. Multiplication by the same duration and volume factor gives the stated $K_0$.

The linear substitution of $(T,R,B)$ into the switch arguments has operator norm $\sqrt{9/8}$. In the tube $|q|\le0.01$ the force derivative bound for the remaining terms is therefore
$$
0.53+17\sqrt{9/8}(0.01)+2400(9/8)(0.01)^2<1 .
$$
With $P_N$ the spectral projector, the earlier wave energy argument bounds the combined $H^1$ position and $L^2$ velocity error relative to $P_N U$ by $1200K_0/N^2$ to time three and $3300K_0/N^2$ to time four. The added positive free masses commute with $P_N$ and introduce no error forcing. The omitted position tail in $L^2$ is at most $60K_0/N^2$. The same Fourier shell estimate bounds the sup error in $q$ by $K_0/\sqrt N+0.12(3300K_0)/N^{3/2}$. Thus for $N\ge3\times10^7$ the tube closes and $|q_N|<0.003$ through time four.

Using $`\|h\|_2<14`$ for the specified bump and the weight norm already proved gives through time three
$$
 |M_{i,N}-M_i|<264000/N^2,\qquad
 |D_{B,N}-D_B|<1846000/N^2 .
$$
These are estimates for fixed-coordinate averages compared to the continuum material readings on the interval where the events coincide. There is no exact cone cancellation at finite cutoff.

The [standard-library replay](../../collection/Clock-Tail/mass.py) verifies the interpolation identities, bounds on the label response and the charge margins with rational arithmetic using the prior estimates as inputs. [Its output](../../collection/Clock-Tail/mass.txt) includes the actual weights. This comparison makes the required spatial support smaller. It does not provide a single-site implementation of the final spatial averages, a free source of blank fields or control of quantum fluctuations.
