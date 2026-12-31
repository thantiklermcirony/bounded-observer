# Can two separate detectors each keep a perfect record of the return?

**R475 · [Guide](README.md) · [Transfer convention](../Draft-R474/Resonance.md)**

One reflected wave can leave a phase difference on a stationary qubit. Can the same wave leave two separately readable, exact copies of a binary answer? For a lossless, serial, single-channel reflector there is an obstruction. Its strength depends on how much the left detector can change a reflection phase. We give the exact tradeoff for this class and a sequence approaching two perfect records.

## 1. What is being counted

At a fixed frequency there is one incoming mode and one outgoing reflected mode. All the wave returns to the left, with no additional output, absorption or occupation left in the device. The label $j=0,1$ of a source on the right is fixed. Two distinct stationary qubits control two disjoint blocks to its left. Their settings $a,b=0,1$ label the left and right blocks, respectively. The settings are conserved in the scattering description. Each joint setting multiplies the outgoing wave by a unit complex number $r_j(a,b)$. In a reversible crossing model this description can also apply to the initial labels of cells restored on return, provided the full outgoing state has this diagonal form.

The qubits begin in a product state independent of $j$. Either reader may make **any** measurement on its own qubit, with equal prior probabilities for the source values. Write $P_L,P_R$ for the optimal individual probabilities of guessing correctly and $D_i=2P_i-1$. Thus $D_i$ is the trace distance between the two output states of qubit $i$. Indeed, for the Hermitian difference of the states the best decision projects onto its positive eigenspace. Each qubit is scored separately. A joint measurement on both could do better.

Only the left detector has to satisfy a transfer constraint. For one fixed map $F$, common to both source values and both right settings, require

$$
 z_{jb}=r_j(0,b),\qquad r_j(1,b)=F(z_{jb}),\qquad
 F(z)=\frac{A z+B}{\overline B z+\overline A},\qquad |A|^2-|B|^2=1 .
$$

This holds for a finite lossless left block with transfer matrix $`\left(\begin{smallmatrix}\alpha&\bar\beta\\ \beta&\bar\alpha\end{smallmatrix}\right)`$ in the travelling basis. Given the reflection $z$ immediately to its right, its input reflection is $(\alpha z-\beta)/(\bar\alpha-\bar\beta z)$. This follows by transferring the input column $(1,r)^t$ and imposing the component ratio $z$ at the output. Compose the map for setting one with the inverse of the map for setting zero. The composition has the stated form. The entire right-hand structure is absorbed into $z_{jb}$. Internal multiple reflections are included.

Define

$$
 \rho=|B|/|A|,\qquad K=(|A|+|B|)^2=\frac{1+\rho}{1-\rho}.
$$

On the circle the angular derivative of $F$ is $1/|\bar B z+\bar A|^2$ by differentiation. Its maximum is $K$ and its minimum is $1/K$. The parameter is a property of the **relative** action of the two left settings.

## 2. The bound

For every such arrangement,

$$
 \boxed{1-\sqrt{1-D_L^2}\ \le\ \rho^2\left(1+\sqrt{1-D_R^2}\right).}
$$

Consequently

$$
 \boxed{\min(P_L,P_R)\le\frac{K^2}{1+K^2}.}
$$

In particular, at finite $K$ the two records cannot both be perfect. With $D=\min(D_L,D_R)$ the first bound implies $\sqrt{1-D^2}\ge(1-\rho^2)/(1+\rho^2)$, giving the second. Nearly perfect simultaneous readout at error at most $\epsilon$ requires $K\ge\sqrt{(1-\epsilon)/\epsilon}$. That requirement alone does not ensure that the two records are good.

### Proof allowing unequal initial populations

Let $p_0,p_1$ and $q_0,q_1$ be the initial populations of the left and right settings, and put $l=2\sqrt{p_0p_1}$, $s=2\sqrt{q_0q_1}$. For a fixed source label write $z_b=z_{jb}$ and $f_b=F(z_b)$. Define

$$
 m_{Lj}=\sum_b q_b f_b\bar z_b,\qquad
 m_{Rj}=p_0 z_1\bar z_0+p_1 f_1\bar f_0,\qquad
 Z_j=\sum_b q_b z_b,\qquad H_j=\sum_b q_b f_b .
$$

The two $m$ values multiply the respective initial density-matrix entries in row one, column zero. Populations stay fixed. For pure input qubits,

$$
 D_L=l |m_{L0}-m_{L1}|/2,\qquad D_R=s |m_{R0}-m_{R1}|/2 .
$$

For mixed product inputs these become upper bounds by positivity of the input density matrices. In either case the parallelogram identity and $|m_{ij}|\le1$ give

$$
 \left|\frac{m_{i0}+m_{i1}}2\right|^2+
 \left|\frac{m_{i0}-m_{i1}}2\right|^2\le1 .
$$

Multiply the equation for $F(z_b)$ by its denominator and by $\bar z_b$. Average over $b$ to obtain

$$
 A-\bar A m_{Lj}=\bar B H_j-B\bar Z_j .
$$

Cauchy–Schwarz gives $l^2(|Z_j|+|H_j|)^2\le4(p_0|Z_j|^2+p_1|H_j|^2)$. Expanding the squares on the right now yields

```math
 l^2 |A-\bar A m_{Lj}|^2
 \le 4|B|^2\left[1-\frac{s^2}{2}+\frac{s^2}{2}\mathrm{Re}\,m_{Rj}\right].
```

Put $g(x)=1-\sqrt{1-x^2}$ for $0\le x\le1$. Average this inequality over the two labels. On the left write $c=(m_{L0}+m_{L1})/2$, $d=(m_{L0}-m_{L1})/2$. After removing the factor $l^2|A|^2$, the average is

$$
 |1-(\bar A/A)c|^2+|d|^2
 \ge (1-\sqrt{1-|d|^2})^2+|d|^2=2g(|d|).
$$

The right-hand average is at most $4|B|^2[1-s^2 g(|m_{R0}-m_{R1}|/2)/2]$. For $0\le t,x\le1$, $t^2g(x)\ge g(tx)$, as seen from $g(x)=x^2/(1+\sqrt{1-x^2})$. Applying this on both sides gives $2|A|^2g(D_L)\le 2|B|^2[2-g(D_R)]$, proving the result. Zero initial populations are included without dividing by them.

## 3. Why there is no positive error floor independent of the apparatus

Take $F(z)=(z+\rho)/(1+\rho z)$ with $0\le\rho<1$. The left block applies $F$ in setting one, the right block applies $F^{-1}$ in setting one, and their zero settings act as identity. Put the two source reflections at $z_\sigma=\sigma i$, $\sigma=\pm1$. Then with $\tau=\arctan\rho$,

$$
 r_\sigma(a,b)=F^{a-b}(z_\sigma)
 =z_\sigma e^{-2i\sigma a\tau} e^{2i\sigma b\tau}.
$$

Only powers $-1,0,1$ are used. Both detectors begin in $(|0\rangle+|1\rangle)/\sqrt2$. The phase factorizes, so the output qubits are a product for either source label. The two possible states of each have overlap magnitude $\cos(2\tau)$ and trace distance $\sin(2\tau)=2\rho/(1+\rho^2)$. Oppositely oriented Pauli $Y$ readings attain the same optimal probability $K^2/(1+K^2)$ on each. This proves sharpness of the simultaneous bound for every $K\ge1$. The conditional probability of both being correct for these measurements is the square of the individual probability.

As $\rho$ approaches one the error tends to zero while $K$ diverges. The formal endpoint $\rho=1$ would collapse the circle map and invalidate its invertible transfer representation. Thus exact impossibility and arbitrary approximation coexist.

### The asymmetric boundary

The first inequality in section 2 is sharp as well. Still using the real map $F$, choose angles $\pi/4\le\phi\le\pi/2$ and $\tau=\arcsin(\rho\sin\phi)\le\pi/4$. For one source let the right settings present phases

$$
 z_{00}=e^{-i(\phi+\tau)},\qquad z_{01}=e^{-i(\pi-\phi+\tau)} .
$$

For the other source use their complex conjugates. Both displayed angles in parentheses lie strictly between zero and $\pi$. These pairs can be implemented by a common right map. Its zero setting is the identity, and its one setting multiplies the tangent of the half angle by the positive number $\tan((\pi-\phi+\tau)/2)/\tan((\phi+\tau)/2)$. This is a circle map of the required fractional linear form and sends both source values to the desired partners.

Substitution gives $F(z_{0b})=e^{2i\tau}z_{0b}$ and $F(z_{1b})=e^{-2i\tau}z_{1b}$. For balanced pure inputs the phases again factorize. Now $D_L=\sin(2\tau)$ and $D_R=\sin(2\phi)$. The left side of the first bound equals $2\sin^2\tau$, and the right equals $2\rho^2\sin^2\phi$. They agree. Decreasing either input coherence while preserving its populations decreases the corresponding distance continuously without changing the other. This construction concerns the abstract transfer class. The next example realizes the symmetric optimum at particular values of $K$.

## 4. An explicit realization in the twenty-component walk

This example uses the [R474 transfer reduction](../Draft-R474/Resonance.md) with $T_1=T_2=I$, sector $+1$, free leads, $E=\sqrt2$ and $k=\pi/2$. It allows a fixed mirror material, two source phases and qubits controlling blocks of sites. It does not assume that all those functions can be supplied by one three-state cell. In particular, the block control and the source and mirror phases are extra inputs.

The transfers of a free site and a positive site of cosine $2/3$ are respectively

```math
 A_0=\begin{pmatrix}1&\sqrt2\\-\sqrt2&-1\end{pmatrix},\qquad
 P=\frac14\begin{pmatrix}3&3\sqrt2+\sqrt5\\ \sqrt5-3\sqrt2&1\end{pmatrix}.
```

They obey $A_0^2=P^3=-I$. The zero setting of either detector uses $A_0^2P^3=I$. For setting one use

$$
 C=P^2 A_0 P A_0\quad\text{on the left},\qquad
 C^{-1}=A_0 P^2 A_0 P\quad\text{on the right}.
$$

These are transfer products. The **rightmost factor is encountered first**. Both blocks occupy five sites in either setting. Use a stationary logical bit at each block to select the corresponding phase pattern. Even lengths of free lead between blocks multiply the transfer by an irrelevant scalar sign at this frequency.

Let $b_0=(-1+i)/\sqrt2$ and $`Q=\left(\begin{smallmatrix}1&1\\ b_0&\bar b_0\end{smallmatrix}\right)`$. By multiplication, the first column of $Q^{-1}CQ$ is $(\alpha,\beta)^t$ with

$$
 \alpha=\frac{21}{8},\qquad
 -\beta=\frac{6-7\sqrt{5/2}-i(14+3\sqrt{5/2})}{8},
 \qquad |\beta|=\frac{\sqrt{377}}8.
$$

With $\xi=-\beta/|\beta|$ the left map in coordinate $z/\xi$ is precisely the real $F$ of section 3 with $\rho=\sqrt{377}/21$. To obtain the two required terminal reflections $z_\sigma=\sigma i\xi$, a single source site and a uniform semi-infinite mirror suffice.

For a phase with sine $d$ and cosine $c$ the site transfer at this energy is

```math
 M(d,c)=\frac1{2-c}
 \begin{pmatrix}1&\sqrt2+d\\d-\sqrt2&3-4c\end{pmatrix}.
```

Choose the mirror's decaying transfer line $(1,W)^t$ with $W=3/2$. Put $h=13\sqrt2-12$ and $v=\sqrt{601-h^2}$. The mirror has

$$
 d_m=(-5h-24v)/601,\qquad c_m=(-24h+5v)/601 .
$$

These obey $d_m^2+c_m^2=1$ and $-5d_m-24c_m=h$, the invariant-line equation. Its eigenvalue $(1+(\sqrt2+d_m)W)/(2-c_m)$ lies between $0.78$ and $0.80$. The other eigenvalue is its reciprocal. Only the stable line is admissible at infinity.

The real input slope needed at the source is

$$
 t_\sigma=\frac{b_0+z_\sigma\bar b_0}{1+z_\sigma}
 =\frac{-1+\mathrm{Im}(z_\sigma)/(1+\mathrm{Re}(z_\sigma))}{\sqrt2}.
$$

Take $a_t=1-Wt$, $b_t=-4t$, $g_t=\sqrt2+W-(3-W\sqrt2)t$. A source site sending $(1,t)^t$ to the mirror line requires $a_t d+b_t c=g_t$. Both slopes work. Substituting the radicals gives $`-0.81<t_+<-0.80`$ and $`4.6<t_-<4.7`$, for which $a_t^2+b_t^2>g_t^2$. An explicit unit pair is

```math
 (d,c)=\frac{g_t(a_t,b_t)+\sqrt{a_t^2+b_t^2-g_t^2}\,(b_t,-a_t)}
 {a_t^2+b_t^2}.
```

For example the pairs are approximately $(0.82856,0.55990)$ and $(-0.93253,0.36108)$. Use a conserved binary source label to set this phase. The calculation reads a basis value. A superposition can become entangled with the detectors.

At the design energy this construction has $K=((21+\sqrt{377})/8)^2$. Each detector reaches a success probability of about **99.8467%** after return. Repeating each controlled block $n$ times with the same logical bit replaces $F$ and its inverse by their $`n`$th powers. The same terminal phases work since the real maps have common fixed points $+1,-1$ in the rotated coordinate. The maximum derivative becomes $K^n$ and the individual error becomes $1/(1+K^{2n})$. Two repetitions give an individual success probability of about **99.999764%** in the stationary limit.

## 5. Packets, costs and limits

For a spectral mixture of fully reflected modes, tracing out the outgoing carrier averages the detector states if the frequency sectors are orthogonal. Trace distance is convex. If $`\rho\le\rho_*<1`$ throughout the occupied band, the same first bound holds with $`\rho_*`$ by convexity and monotonicity of $g$ on $[0,1]$. Even without a common ceiling, two exactly perfect averaged records would require both distances to equal one almost everywhere, impossible for finite transfer matrices there.

At any **fixed** repetition count the example has a smooth scattering response near the design energy. The mirror has a strict gap there. The finite device transfers are invertible, and the lead vectors remain distinct. A narrow smooth incident packet therefore approaches the displayed detector probabilities by continuity. To see the role of the mirror in the [packet argument](../Draft-R474/Resonance.md), its decaying multiplier stays bounded below one in modulus on a sufficiently narrow compact band. At each fixed mirror site the energy integral vanishes at late times by integration by parts. The geometric bound on the spatial tail then gives vanishing total occupation in the mirror. In the two free travelling directions the usual separation of incident and reflected packets applies. The local lift to all twenty components is common in the exterior lead and preserves these reflection ratios.

Truncate a common early packet in the free lead and take the mirror and return path longer than the finite reach over the observation interval. This realizes the limiting probabilities to arbitrary accuracy on a sufficiently large finite ring during a chosen finite window. It gives no quantitative bound on the required width, packet duration or waiting time as $n$ grows. A later return may alter the records again. Each five-site control carries just one logical bit. Preparing local patterns in coherent superposition and comparing such a logical phase are physical resources.

The impossibility proof is restricted to the stated serial phase architecture. Extra propagating channels, time-dependent controls, interleaved blocks, correlated initial detectors, a retained carrier record or a detector that mixes its own settings require a separate analysis. Neither the bound nor its saturation is an experimental claim.
