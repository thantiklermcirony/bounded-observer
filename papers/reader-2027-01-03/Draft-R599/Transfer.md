# From the launch constraint to the last sampled frequency

**R599 · Coefficient bounds for the R597 quadratic model**

[Spatial equations](../Draft-R597/Spatial.md) · [Special lines](transfer.py) · [Whole interval](cover.py) · [Independent check](front.py) · [Consequences](Infrared.md)

## 1. Results

On each of the six [R595 histories](../Draft-R595/Material.md) take the final integrated action row $u(l)$ on the 25 unconstrained initial coordinates of [adjoint.py](../Draft-R597/adjoint.py), indexed from zero. Let $\ell_l$ be the row after substitution of the physical canonical variables. Use $\Omega=320000000$ and put

```math
 A(l)=(u_5+u_6)/2-u_9,\quad K_l=u_{24}+(25/432)u_9,\quad
 C_l=\Omega\|\ell_l\|^2/4,\quad \Lambda_l=-\Omega K_l/2 .
```

Here $A$ multiplies the transverse expansion perturbation $\tau$. The inverse wave number enters through $\tau$. The shear position contributes $3A(l)$ plus regular terms multiplied by $l$ to one component of $l\ell_l$. For streams divide each squared component by its positive initial weight, omitting absent streams. This is the canonical norm.

The [special lines](transfer.txt) give $`-1.951\cdot10^{-5}<A(0)<-1.841\cdot10^{-5}`$ for all six histories. This uses the continuous extension of the unconstrained response. The homogeneous constraint is different. Multiplying through by $l$ before evaluating the launch equations gives the following uniform bounds from [3,036 closed subintervals](cover.txt).
$$
 .04\le l^2 C_l < 265000000\max(2,l)^2,\qquad
 |\Lambda_l|<102000000,\qquad 0< l\le500 .
$$
For the [four-site pattern](../Draft-R598/Many.md) put $`h_*=17.56406/3200000`$, $W=\sin(\pi l/1000)/(\pi l/1000)$, $\theta=2\pi l/1000$, $D=9-8\cos\theta$ and $G=13248\cos\theta+2449/2$. The difference and mean strings have Fourier transforms $e^{i\theta}D$ and $e^{i\theta}G$. The same intervals give

```math
 h_*^2 W^2D^2 C_l < .024\quad(2\le l\le500),\qquad
 h_*^2 W^2D^2|\Lambda_l|<.358\quad(0<l\le500).
```

There are at most four signed nonzero terms per block frequency among indices $-N/2,\dots,N/2$ with zero omitted. The two endpoints project to the same sampled mode. Keeping both accounts for both real quadratures before sampling. The factor $1/4$ in [Carrier](Carrier.md) gives $`\|H_j\|<.024`$ on the cut band and $`\|B_j\|<.358`$ on either band. The alternating phase and one cost obey

```math
 -99.934663\le q_j=h_*^2\sum_{l\in\{125,375\}}W^2 GD\,\Lambda_l\le-99.930709,\quad
 (2W^2 D^2 C_l)_{l=250}>1109000000.
```

The separate [complex forward check](front.txt) agrees at 24 nonzero points and checks the residue at $l=10^{-4}$ to absolute tolerance $10^{-11}$.

## 2. Enclosure method

**Time coefficients.** Apply the real evolution of R597 to sparse polynomials with 24 background fields, $l$, and 25 perturbations. Each surviving term is linear in the perturbations and of degree at most two in $l$. The 26th row integrates the action, starting at zero. Four extra background fields represent reciprocals. At each step of length $1/128$ or the final partial step use the [density crossing interval](../Draft-R595/fluid.txt). Enlarge the initial box by $10/128$ either side, then check the integral reach lies strictly inside for the full slab. First exit is impossible. Use Taylor coefficients through degree 12 at the start and the degree 13 normalized derivative on the slab as remainder. Products and reciprocals use series convolution with outward rounding in units of $10^{-32}$. This part uses integer arithmetic and exact fractions.

**Time and frequency polynomials.** Rescale selected coordinates by fixed powers of two. The special lines use two substeps per slab. The interval run uses 25 tiles $l=c+10x$ with $|x|\le1$, $c=10,30,\ldots,490$, and one or two substeps. The normalized time $s$ runs from 0 to 1. The step length is included in $B$ in the equation $P'=BP$ with $P(0)=I$. Collect coefficient uncertainty, the slab remainder and dropped time powers into a nonnegative entrywise bound $E$. Use the retained coefficients $B_{vj}$ of $x^v s^j$ to form an approximate polynomial $P$ by the derivative recurrence. Special points retain time degree 26. Tiles retain time degree 16 or 24 and frequency degree 8 with the first eight time coefficients of $B$.

**Check the actual polynomial.** Let $A_b=\sum_{vj}|B_{vj}|$, $S=\sum_{mk}|P_{mk}|$. Absolute values are entrywise and products are matrix products. With time degree $d$ and frequency degree $o$, bound the integrated absolute differential defect before positive rounding allowances by
$$
 (E+\epsilon A_b)S+
 \sum_j\left(\sum_v |B_{vj}|\right)
   \frac{\sum_{k\ge d-j}\sum_m|P_{mk}|}{d+1}
 +\sum_{v=1,2}\left(\sum_j|B_{vj}|\right)
  \sum_{k=0}^d\frac{\sum_{m>o-v}|P_{mk}|}{k+1}.
$$
The first tail counts time powers of the product starting at degree $d$. The second covers omitted frequency terms, including some already counted. The special lines have no frequency tail. The $\epsilon$ term bounds the recurrence arithmetic.

Multiply the defect bound on the left by $\exp(A_b+E)$ by variation of constants and absolute comparison. For the exponential, divide the majorant by 32 and check its maximum row sum is below $.375$. Evaluate 15 positive Taylor terms beyond identity, add $2^{-60}$ to every entry for the tail, then square five times. Indeed $e^{.375}(.375)^{16}/16!<2^{-60}$. Include the endpoint sum uncertainty. Join adjacent substeps in chronological order by a balanced tree. For centers $P,Q$ and uniform radii $p,q$, propagate $|P|q+p(|Q|+q)$ with absolute coefficient sums for polynomials. Charge every omitted product above degree 20 to the radius. Use fixed-point interval Horner evaluation on each subinterval, then apply the regularized launch map. Bound sinc at the low endpoint and $D$ at the high endpoint by monotonicity and the R595 trigonometric enclosures. Subdivide unit intervals near zero until the checks pass. No interpolation between sampled trajectories enters this argument.

## 3. Arithmetic scope

This is a computer-assisted estimate under ordinary IEEE binary64 round-to-nearest arithmetic, finite values and conventional dot products of length 26, including ordinary fused multiply-add. The argument excludes low-precision kernels and fast matrix algorithms based on cancellation across different entries. Unit roundoff is $2^{-53}$. Conversion radii use $2^{-50}$, affine shifts $2^{-47}$, dyadic time changes $2^{-45}$ and endpoint sums $2^{-45}$. The derivative recurrence allows $2^{-43}$ at points and $2^{-42}$ on tiles. One contributing term encounters at most 52 dot-product operations, at most 39 accumulated products, and a division. In units of the corresponding absolute sums the usual $ku/(1-ku)$ bound fits those allowances. Point and polynomial joins use $2^{-46}$ and $2^{-43}$, respectively, for a dot product and at most 21 accumulated polynomial blocks. Positive radii are enlarged by $1+2^{-36}$ with an additive $10^{-240}$ guard where needed. This allows more than 4,096 rounding steps between inflations, including the positive exponential recurrence and the sums over coefficients. See [transfer.py](transfer.py) and [cover.py](cover.py) for the operations.

A repeatable transcript tests the implementation. It cannot establish a floating-point specification for every BLAS backend. An independent directed-rounding replay would strengthen the arithmetic evidence. The continuous bounds and the model equations are outside the Lean checks.
