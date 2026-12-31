# Why the constant case survives equality

We prove a uniform statement for **every** smooth step of cost at most $`c_*=3/(2\pi)`$. Use the [averaging lemma and notation](Averages.md). For $0<\rho\le1/16$ take $R=3/(2\rho)$. Then
$$
 |A_{\rho,R}u(x)|>\rho/5 .
$$
The full stereographic average, using $\mu$ without truncation, has norm greater than $0.19\rho$ at these scales. This resolves equality for a constant target since its own cost is zero.

## Short proof of the margin

Write $v(z)=u(x+\rho z)$, $`\bar v=\int v\,d\nu`$, $b=|\bar v|$. Suppose $b\le\rho/5$. Test with $h=(v-\bar v)/\sqrt{1-b^2}$. Put $w=1_{|z|\le R}h/\sqrt{m_R}$ on the sphere, $`d=\|\Pi_{\ge2}w\|_2`$ and $`M=\int h z^\mathsf T\,d\nu`$. The dual inequality has left side $1-b^2$. In the kernel pairing the logarithmic part is at most $(4\pi/m_R)(1/6-d^2/8)$. The quadratic part is exactly $`-2a\rho^2\|M\|_F^2`$ by the zero mean. The fourth-order error uses $|h|^2\le(1+b)/(1-b)$. Thus

```math
 \frac{3d^2}{4m_R}+2a c_*\rho^2\|M\|_F^2
 \le b^2+(m_R^{-1}-1)
 +\frac{c_*\rho^4}{20}\frac{1+b}{1-b}
 \left(\frac{32R}{\pi m_R}+30\right)<0.099\rho^2 .
```

Indeed $\mathbb E_\nu |z|^2\le\mathbb E_\mu |z|^2=3$, $\mathbb E_\nu |z|^4\le16R/(\pi m_R)$ by radial integration. Expanding $|z-z'|^4$ for two independent isotropic draws gives $2\mathbb E |z|^4+(10/3)(\mathbb E |z|^2)^2$. Also $1-m_R\le16/(3\pi R^3)$. Dividing the three terms by $\rho^2$ and bounding at the largest scale gives at most $0.040$, less than $0.032$ and less than $0.027$ respectively. In particular $d<0.023$.

Write the order-one projection $L=\sum_{j=0}^3 2A_j y_j$, where $A_j$ are real four-vectors. From $`\|w-L\|_2=d`$,

```math
 \|y_0L\|_2\le\tfrac12\sqrt{(1+b)/(m_R(1-b))}+d<0.530.
```

Here $`\|y_0\|_2=1/2`$. The spherical moments $\mathbb E y_j^4=1/8$ and $\mathbb E y_i^2 y_j^2=1/24$ for $i\ne j$ follow by rotating a pair by $\pi/4$ and squaring $\sum y_j^2=1$. Hence

```math
 \sum_{j=1}^3 |A_j|^2=\tfrac32(1-d^2)-3\|y_0 L\|_2^2>0.65 .
```

On the full sphere the three residuals $z_i-(4/3)y_i$ are orthogonal to each other and to all first harmonics, of squared norm $5/9$. Indeed $`\int z_i y_j\,d\mu=\delta_{ij}/3`$ for spatial indices by symmetry and $\sum z_i y_i=1+y_0$, and the scalar moment vanishes by parity. Apply Bessel to $w-L$ component by component. Then

```math
 \sqrt{m_R}\|M\|_F\ \ge\ (2\sqrt{0.65}-\sqrt5\,d)/3>0.52 .
```

The quadratic term alone now exceeds $0.120\rho^2$, a contradiction.

## Finite, conservative cutoff

Removing truncation leaves norm greater than $m_R\rho/5-(1-m_R)>0.19\rho$ by the tail estimate. The averages vary continuously down to the original step at zero by uniform continuity and tightness. At $\rho=1/16$ the norm is greater than $1/82$ by the sharper expression. So the degree is unchanged along normalization of the full averages.

The density $4/(\pi^2(1+|z|^2)^3)$ has Fourier transform $(1+|\xi|)e^{-|\xi|}$. This follows by differentiating the Poisson kernel in [the local construction](Bubble.md) at unit scale. Thus the full average weights each measured coefficient by $(1+\rho|n|)e^{-\rho|n|}$. Retain $`\|n\|_\infty\le116`$. By weighted Cauchy–Schwarz the uniform tail error squared is at most

```math
 c_*\sum_{j=117}^\infty\frac{26}j(1+j/16)^2 e^{-j/8}<0.00545^2 .
```

There are $24j^2+2$ labels in a shell. For example sum through $j=256$ and bound the rest using successive ratio $\le(258/257)^2e^{-1/8}$. A total weighted coefficient error below $0.005$ still leaves positive margin. Enforce conjugate pairing so the approximation is real. See [readout](Readout.md) for the last degree computation. The cube holds $233^3=12,649,337$ vectors before conjugate symmetry. This is an existence bound with no claim of practical sample efficiency.

[Scalar checks](margin.txt) · [Numerical cross-check of the kernel](green.txt)
