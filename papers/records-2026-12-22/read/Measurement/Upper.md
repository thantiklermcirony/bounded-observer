[All studies](../../ORDER.md) · [Original source](../../collection/Measurement/Upper.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How expensive can the lowest charged state be?

[Guide](README.md) · [Transfer operator and lower bound](../Charge/Selection.md)

**The finite spin lattice gives a ceiling as well as a floor.** The two bounds agree to leading order when the charge per site becomes large at fixed coupling. At the much smaller charges used for the scattering comparison the ceiling is loose. It bounds the lowest energy available at that charge. It supplies no upper bound on a particular excited state.

## 1. A bound for a ferromagnetic lattice

Use the [transfer operator](../Charge/Selection.md#2-a-finite-lower-bound-using-the-field-itself) on $M$ copies of $S^3$, with temporal coupling $F>0$, time step $a$, vacuum eigenvalue $v$ and largest charge-$`Q`$ eigenvalue $s_Q$. Here the spatial weights must be products of $`\exp(J\,s_i\cdot s_j)`$ with $J\ge0$. This includes the isotropic nearest-neighbour model. Write $I_q$ for the modified Bessel function and put

```math
 R_q(x)=I_q(x)/I_0(x),\qquad b_q(F)=\int_0^1 R_q(Fu)\,du .
```

For **any** nonnegative integers $q_j$ summing to $Q$,
$$
 \boxed{\quad a\Delta E_{\min}(Q)=\log(v/s_Q)\le-\sum_{j=1}^M\log b_{q_j}(F) .\quad}
$$
In particular $b_0=1$ and $b_1=\log I_0(F)/F$ by $I_0'=I_1$. For $Q\le M$ put one unit on each of $Q$ sites.

### Proof by keeping only vertical paths

Parameterize each spin by two complex coordinates $`(\sqrt u\,e^{i\theta},\sqrt{1-u}\,e^{i\varphi})`$. Uniform spherical measure gives independent uniform $u\in[0,1]$ and angles on the circle. Use a slab of $N$ time steps with open ends and weight given by the product of the transfer kernels. Its normalization is $\langle 1,T^N1\rangle$. Every individual spin still has uniform marginal by common $O(4)$ invariance. Take the unit-norm function $f=\exp(i\sum_j q_j\theta_j)$ on a time slice. Its undefined values at zero radius have measure zero. The end-to-end correlation is
$$
 C_N=\frac{\langle f,T^N f\rangle}{\langle 1,T^N1\rangle}
 \le \frac{s_Q^N}{v^N|\langle 1,f_0\rangle|^2}
$$
for the normalized positive vacuum $f_0$. This uses positivity of the transfer operator and the charge of $f$.

**Angles.** Given all radii, the two angle systems are independent plane rotators with nonnegative edge couplings $J_{ij}\sqrt{u_i u_j}$ and $J_{ij}\sqrt{(1-u_i)(1-u_j)}$. For either system each integer cosine $\cos(k\cdot\theta)$ has nonnegative expectation by Fourier expansion. Two such cosines have nonnegative covariance. To see this [Ginibre inequality](https://doi.org/10.1007/BF01646537), duplicate the system and write the two angle lists as $\alpha+\beta$ and $\alpha-\beta$. Uniform measure is preserved by this surjective torus map. The covariance is half the expectation of the product of the two replica differences. Each difference is $-2\sin(k\cdot\alpha)\sin(k\cdot\beta)$. Expand each duplicated edge weight $\exp(2J_e\cos(\alpha_i-\alpha_j)\cos(\beta_i-\beta_j))$ in powers. Each term of the resulting integral is a nonnegative coefficient times a real square.

Thus the conditional end cosine increases with every first-angle coupling. Its sine averages to zero. Deleting spatial edges in this conditional expectation leaves independent temporal paths. Their increments have density proportional to $\exp(x\cos\theta)$, so
$$
 C_N\ge \mathbb E_u\prod_{j=1}^M\prod_{n=0}^{N-1}
 R_{q_j}(F\sqrt{u_{j,n}u_{j,n+1}}).
$$
The radial law is still the original one.

**Radii.** Its density is proportional to the product of the two conditional angle partition functions. Each log partition function has nonnegative mixed second derivatives in distinct radii. Indeed the chain rule gives a sum of edge cosine means times mixed coupling derivatives, plus a sum of edge cosine covariances times products of first coupling derivatives. Mixed derivatives of either square-root coupling are nonnegative. Within each angle system the first derivatives have the same sign. This proves log supermodularity in the interior, extending by continuity to the boundary. Consequently increasing radial functions are positively associated by the [Fortuin–Kasteleyn–Ginibre inequality](https://doi.org/10.1007/BF01651330), applied on finite product grids and passed to the limit for bounded continuous functions.

**One edge.** For $q>0$ the function $R_q$ increases and its logarithm is concave in $\log x$. To check, put $H_j=xI_j'/I_j$, $D=H_q-H_0$ and $S=H_q+H_0$. The [Bessel series](https://dlmf.nist.gov/10.25) gives $H_j(0+)=j$ and $dH_j/d\log x>0$ as the variance of the powers under the normalized series weights. The modified Bessel equation gives
$$
 \frac{d\log R_q}{d\log x}=D,\qquad \frac{dD}{d\log x}=q^2-SD .
$$
The target $q^2/S$ decreases from $q$. The difference $D-q^2/S$ starts at zero at $\log x=-\infty$ and solves a linear equation with damping $S\ge q$ and positive forcing $-d(q^2/S)/d\log x$. Hence $D>0$ and $D$ decreases. Thus
$$
 R_q(F\sqrt{uv})\ge\sqrt{R_q(Fu)R_q(Fv)} .
$$
After multiplying, each interior site has one full factor and each end has a square root. Positive association and the uniform one-site marginals give

```math
 C_N\ge\prod_j\left[b_{q_j}^{\,N-1}
 \left(\int_0^1\sqrt{R_{q_j}(Fu)}\,du\right)^2\right].
```

Taking $`N`$th roots proves the bound. Only the projection time tends to infinity. Charge and spatial volume stay fixed.

## 2. A different bound for arbitrary invariant spatial weights

If $W$ is merely bounded, positive and invariant under common $O(4)$ rotations, then
$$
 a\Delta E_{\min}(Q)\le\log[I_1(F)/I_{Q+1}(F)] .
$$
Use $f_0(s)(s_{1,1}+i s_{1,2})^Q$ as the trial vector. Its squared norm is $1/(Q+1)$. The monomial is harmonic of degree $Q$. By spherical averaging, the product of its conjugate and value at the two ends averages under common rotations to $P_Q(s_1\cdot t_1)/(Q+1)$, where $P_n(\cos\theta)=\sin((n+1)\theta)/[(n+1)\sin\theta]$. See [Dai and Xu, addition formula and Theorem 2.9](https://arxiv.org/pdf/1304.2585#page=9). The vacuum and both spatial weights are invariant.

In degree $n$ the single-site kernel $e^{Fx}P_Q(x)$ therefore has eigenvalue

```math
 \frac2\pi\int_0^\pi e^{F\cos\theta}P_Q(\cos\theta)P_n(\cos\theta)\sin^2\theta\,d\theta
 =\frac{B_{ij}}{ij},\qquad B_{ij}=I_{|i-j|}(F)-I_{i+j}(F),\quad i=Q+1,\ j=n+1 .
```

The matrix $B$ is $\exp(FA/2)$ for nearest-neighbour adjacency $A$ on the positive integers. This follows by odd reflection at zero from the full-line Fourier multiplier $e^{F\cos\theta}$. Every ordered two-row, two-column minor is nonnegative. Indeed the induced action $u\wedge v\mapsto Bu\wedge Bv$ is the exponential of $F/2$ times the generator $u\wedge v\mapsto Au\wedge v+u\wedge Av$. In the ordered basis $e_i\wedge e_j$, $`i<j`$, a one-step move cannot jump over its neighbour. A collision gives zero. All generator entries are nonnegative and its exponential has the minors as entries.

Thus $B_{ij}B_{11}\ge B_{i1}B_{1j}$. Compared to the kernel without $P_Q$, each eigenvalue is at least a fraction $B_{i1}/(iB_{11})=I_i(F)/I_1(F)$ by the [Bessel recurrence](https://dlmf.nist.gov/10.29). Tensoring with the other positive kernels and multiplying on both sides by $W$ preserves this operator inequality. The trial quotient proves the claim. The bound is attained for one site with constant weight.

## 3. Scaling and numerical comparison

Put $q=Q/M$ and distribute the charges as evenly as possible. The first term of the Bessel series gives $`b_j\ge(F/2)^j/[(j+1)!\,I_0(F)]`$. Stirling's estimate and the [twist lower bound](../Charge/Selection.md) therefore squeeze the minimum at fixed $F$ as $q\to\infty$,
$$
 \frac{a\Delta E_{\min}(Q)}{M}
 =q\log(2q/F)-q+O_F(\log(1+q)).
$$
This is a large occupation result at fixed regulator. It gives no uniform continuum error.

Use the same central calibration $F=2.60$, $\xi=47.07$, $M=377$ as in [the finite comparison](../Charge/Selection.md#4-a-finite-comparison-using-a-published-calibration). The entries are numerical evaluations of the analytic bounds on $\Delta E_{\min}/(mQ)$ with $ma=1/\xi$. They are rounded, without interval certification.

| Charge | Twist floor | Vertical-path ceiling |
| ---: | ---: | ---: |
| 1 | 0.024010 | 33.804483 |
| 16 | 0.384158 | 33.804483 |
| 64 | 1.536121 | 33.804483 |
| 128 | 3.068987 | 33.804483 |
| 377 | 8.944985 | 33.804483 |
| 754 | 17.337712 | 40.990026 |
| 3016 | 52.530495 | 68.331359 |

At one charge the second bound improves the ceiling to $30.749362$. At charge 128 the candidate values $7.4185$ and $1.4439$ lie respectively above and below the floor. The ceiling cannot certify that either candidate state exists or that a Bethe state minimizes the energy. The estimates use no measured high-charge spectrum.

Reproduce with Python 3 and SciPy. The final line checks the integral identity and the one-charge alternative.

```python
from math import asinh, log, sqrt
from scipy.integrate import quad
from scipy.special import iv
F, xi, M = 2.60, 47.07, 377
def b(q):
    if q == 0:
        return 1.0
    return quad(lambda u: iv(q,F*u)/iv(0,F*u), 0, 1,
                epsabs=1e-16, epsrel=1e-12)[0]
for Q in [1,16,64,128,377,754,3016]:
    z = Q/(M*F)
    low = xi*(asinh(z)-z/(1+sqrt(1+z*z)))
    j,r = divmod(Q,M)
    up = -xi*((M-r)*log(b(j))+r*log(b(j+1)))/Q
    print(Q, round(low,6), round(up,6))
print(b(1), log(iv(0,F))/F, xi*log(iv(1,F)/iv(2,F)))
```
