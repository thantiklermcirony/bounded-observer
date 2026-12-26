# How small can the reference be?

**R220 · Analytical result for review · Fixed total number, ideal collective measurement**

[Guide](README.md) · [Finite formula](Reference.md) · [Critical scale](Curve.md)

## The theorem

Use the [return model](Return.md) as $T\downarrow0$, with $Nd^2\to\lambda\in(0,\infty)$. Put

```math
 \sigma=\sqrt{Np},\qquad m_*=(N\sigma^4)^{1/5},\qquad u=s^N,\qquad
 D_{\rm cap}=\sqrt{1-u^2}.
```

Let $V_N(M)$ maximize (3) over pure superpositions with reference mean at most $M$, $0\le M\le N$. The finite optimum exists by compactness. We claim

```math
 D_{\rm cap}-V_N(M)\asymp
 \max\left\{\left(\frac{\sigma}{\sigma+M}\right)^4,
                 \left(\frac{\sigma}{N}\right)^{4/5}\right\}. \tag{4}
```

Here $\asymp$ bounds a ratio above and below by positive constants uniform in $M$ for sufficiently short times. Chain and limiting confidence are fixed. The benchmark is the **finite** cap, which itself varies with $T$. No rate of convergence of $Nd^2$ to $\lambda$ is needed.

In particular, convergence to the limiting optimum requires and suffices that $M/\sigma\to\infty$. To get the best possible order of the finite gap, a reference mean of order $`m_*`$ is necessary and sufficient in the sense of budget. For the hopping port, $\sigma\asymp T^{-2n}$, $`m_*\asymp T^{-(12n+1)/5}`$ and the best gap has order $T^{(8n+4)/5}$. These bounds count particles. The control required to synthesize the amplitudes need not be cheap.

We use only $p\to0$, $\sigma\to\infty$, $N=o(\sigma^6)$, $Nd^2\to\lambda$, $r=p-d^2/2$ and $\delta^2/(pd^2)\to\eta\in(0,1]$ with real overlaps. They imply

```math
 \sigma\ll m_*\ll\sigma^2,\quad m_*/N=(\sigma/m_*)^4,\quad
 N\delta\asymp\sigma,\quad N|p_c-p|=O(1),\quad
 -N\log s\to\lambda/2 ,
```

where $\ll$ here denotes little-oh. The proof has three parts.

## 1 · What makes the cap unattainable?

Write $m=E_\pi J$ for the actual reference mean, using $k$ for measured block number. With $F(z)=\sqrt{1-z^2}$, $z_k=C_k/H_k$, omit blocks with zero $H_k$. Multiplying by the conjugate verifies

$$
 F(u)+F'(u)(z-u)-F(z)=
 \frac{(z-u)^2}{F(u)[1-uz+F(u)F(z)]}.
$$

The denominator is bounded above and away from zero for $0\le z\le1$ because $u$ tends to an interior value. Also $\sum C_k-u=u E(s^{-J}-1)\asymp m/N$ by the exponential on a bounded interval. Summing and using $F'(u)<0$ gives

$$
 D_{\rm cap}-D(\pi)\asymp \frac mN+
  \sum_k\frac{(C_k-uH_k)^2}{H_k}. \tag{5}
$$

The quadratic sum dominates $`\|C-uH\|_1^2`$ by Cauchy–Schwarz. It is also comparable to $\sum_k(\sqrt{C_k/u}-\sqrt{H_k})^2$, since $0\le C_k\le H_k$ and $u$ stays away from zero. The first cost in (5) is the fraction diverted from the signal. The second is a mismatch across the observed number sectors.

## 2 · Lower bound for every distribution

For $`m\ge m_*`$ the first cost already gives (4) since $M\ge m$. Suppose $`m\le m_*`$. Evaluate the characteristic functions at $t=c/(m+\sigma)$ with a sufficiently small fixed $c>0$. Set

$$
 h=e^{it}-1,\quad B=1+ph,\quad z=\delta h/B,\quad w=(p_c-p)h/B .
$$

The finite binomial formula gives, with $l=N-j$,

$$
 \frac{\widehat H(t)-\widehat C(t)/u}{B^N}
 =\sum_j\pi_j(e^{it}/B)^j
 \left[\frac{(1+z)^l+(1-z)^l}2-s^{-j}(1+w)^l\right].
$$

Here $|B|^2=1-2p(1-p)(1-\cos t)$, so $|B|^{-N}\le\exp(O(\sigma^2t^2))$ is uniformly bounded. We have $N|z|\asymp\sigma t\le c$ up to constant factors and $N|w|=O(t)$. In the symmetric average the odd powers cancel. The terms of degree four and up contribute $O((\sigma t)^4)$ by the exponential series. The last product differs from 1 by $O(j/N+t)$ uniformly, hence contributes error $O(m/N+t)$ after averaging.

The quadratic coefficient cannot cancel. Indeed $|(e^{it}/B)^j-1|\le Cjt$ by telescoping with the preceding bound on $|B|^{-N}$. Thus

$$
 \left|\sum_j\pi_j(e^{it}/B)^j\binom{N-j}2-\binom N2\right|
 \le C(N^2mt+Nm).
$$

For small enough $c$ and large $N$ the absolute coefficient is at least $N^2/4$. The resulting main term has magnitude at least a fixed multiple of $(\sigma t)^2$. Choose $c$ small enough to absorb the fourth-order error. Uniformly for $`m\le m_*`$,

```math
 \frac{t}{(\sigma t)^2}\le\frac{m_*+\sigma}{c\sigma^2}\to0,\qquad
 \frac{m/N}{(\sigma t)^2}
 \le\frac{m_*}{N}\frac{(m_*+\sigma)^2}{c^2\sigma^2}\to0 .
```

A characteristic-function difference is bounded by the corresponding absolute sum. Consequently $`\|C-uH\|_1\gtrsim(\sigma/(m+\sigma))^2`$. Squaring in (5) proves both lower bounds in (4), since $m\le M$ and $`m\le m_*`$.

## 3 · An attainable upper bound

Take $`m_0=\min(M,m_*)`$. For $m_0\le A\sigma$ the bound follows from $D_{\rm cap}\le1$ with a constant depending on fixed large $A$. Otherwise set $\tau=m_0/(2N)$. Construct the **weights** $\pi$ as a mixture of $\mathrm{Bin}(N,\theta)$ with $\theta=\tau x$, where $x$ has density

$$
 f(x)=c_f(x-1)^4(3-x)^4\mathbf1_{[1,3]}(x).
$$

Here $c_f$ normalizes the density. Symmetry gives mean reference count $m_0$. Use the pure amplitudes $\sqrt{\pi_j}$, with no classical label for $x$. We now exploit linearity of $H,C$ in the weights before taking the square root in (3).

Conditionally in this integral representation the two $P_b$ are binomial laws of size $N$ at probabilities $\theta+(1-\theta)p_b$. The measure $C/u$ is a binomial law of size $N$ with probability and total weight

$$
 q_c=\frac{\theta+(1-\theta)r}{\theta+(1-\theta)s},\qquad
 L=(1+\theta(1/s-1))^N=1+O(\tau).
$$

This follows by expanding the corresponding generating polynomials. Apply the same binomial kernel to the latent probability measures for $H$ and $C/u$. Squared Hellinger distance in the convention $\int(\sqrt{g_1}-\sqrt{g_2})^2$ cannot increase, also for finite measures of unequal mass. For each count Cauchy–Schwarz increases or preserves the integral of the square-root product under this kernel, and the masses are preserved after summing.

Use the common coordinate $x'=(q-p)/[\tau(1-p)]$ on probability space. The latent measure for $C/u$ pushes $Lf$ by a map equal to the identity up to $O(1/m_0)$ in value and first derivative on $[1,3]$. Indeed $q_c-[\theta+(1-\theta)p]$ and its derivative in $\theta$ are $O(1/N)$ by the formula above. Its squared Hellinger distance to $f$ is $O(m_0^{-2}+\tau^2)$. To see this, the inverse on the image shifts arguments by $O(1/m_0)$, its Jacobian differs from 1 by that order, and $\sqrt f$ extended by zero is Lipschitz. Outside the image any missing support lies within $O(1/m_0)$ of an endpoint.

The latent measure for $H$ averages the pushforwards of $f$ by

$$
 x\mapsto x\pm h_0(1-\tau x),\qquad
 h_0=\frac{\delta}{\tau(1-p)}=O(\sigma/m_0).
$$

Take $A$ large enough for $h_0$ to be small. At interior points $x'$ of distance $y\ge3h_0$ from the nearer endpoint the pushed densities are $f((x'-v)/(1-\tau v))/(1-\tau v)$ at $v=\pm h_0$. Their second derivatives in $v$ are $O(y^2)$ on this interval, by the endpoint zeros of $f,f',f''$ and bounded inverse-map derivatives. Averaging cancels the linear term, giving density error $O(h_0^2y^2)$. Since $f(x')\gtrsim y^4$, the squared difference of square roots is $O(h_0^4)$. The remaining endpoint strips, including any extension of support, have width $O(h_0)$ and density $O(h_0^4)$, hence contribute $O(h_0^5)$.

The triangle inequality for the square-root norm, contraction and (5) now give

$$
 D_{\rm cap}-D(\pi)
 \lesssim m_0/N+(\sigma/m_0)^4+\tau^2+m_0^{-2}.
$$

The last two terms are absorbed since $`m_0\le m_*\ll\sigma^2`$. Balancing the first two gives $`m_*`$ and proves the upper bound. Combined with the lower bound this proves (4).

### Interpretation

At fixed mean, one can deliberately spread the reference number so the two shifted count laws average nearly back to the common one. The first-order shifts cancel, the remaining change is quadratic and its distinguishability penalty is quadratic again. This explains the fourth power. The proof gives rates, with no assertion that this particular density has the optimal constant. [Curve](Curve.md) examines the regime where the reference is comparable to the fluctuation scale.
