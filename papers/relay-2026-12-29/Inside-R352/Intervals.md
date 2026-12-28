# From finite waits to coefficient intervals

**R352 · Calibration with a supplied bandwidth bound**  
[Guide](README.md) · [Replay](intervals.py) · [Recorded output](intervals.txt)

An observer can bound the second and fourth Taylor coefficients using positive waits of finite duration. The inputs are reproducible launches, labelled readouts, a calibrated clock and an upper bound on spectral width. The construction allows complex Hermitian generators, transitions directly between named ports and asymmetric switching. It makes no graph or block assumption.

## 1. Which records to collect

For each static setting $a$, let $U_a(t)=\exp(-itH_a)$ on the same finite space. Assume $\lambda_{\max}(H_a)-\lambda_{\min}(H_a)\le B_a$. An arbitrary common energy shift in one setting is harmless. Prepare any one of $m$ named orthogonal unit vectors. Read the final port or its absence. A switch concatenates the two evolutions coherently, without an intermediate readout or an additional operation. Use independent fresh launches for repeated shots.

**Static.** At port $i$ the probability $p_a(t)=|\langle i,U_a(t)i\rangle|^2$ is even. Use the loss $f=1-p_a$. Its coefficients of $t^2,t^4$ are $g_a,-b_a$, respectively. Use bandwidth $B=B_a$.

**Switch.** For $p_{s0}(t)=|\langle i,U_s(t)U_0(t)i\rangle|^2$ the target is $c=-[t^2]p_{s0}$. The variable $t$ is the duration of **each** leg. The adjoint gives $p_{s0}(-t)=p_{0s}(t)$. Average losses with both orders equally represented. This gives an even function with the required quadratic coefficient and $B=B_s+B_0$. An individual order may have a cubic term. Section 3 gives an alternative if only one order is possible.

**Pooled transitions.** Write $P_{ji}(t)=|\langle j,U_0(t)i\rangle|^2$. Set

$$
q_i(t)=\sum_{j\ne i}P_{ji}(t),\qquad
q(t)=\frac1m\sum_i q_i(t),\qquad Z=4m[t^4]q(t).
$$

The sums use only named ports. Record one indicator per shot for reaching any other named port. Since $P_{ji}(-t)=P_{ij}(t)$, equal pooling over launches makes $q$ even. Use $B=B_0$. Its quadratic coefficient may be nonzero. The fourth-order formula below cancels it exactly. If individual $4[t^4]q_i$ are wanted, use the even curve $(q_i+\sum_{j\ne i}P_{ij})/2$ with incoming counts from the other launches. The total $Z$ counts both directions of every pair. It need not be positive in unrestricted dynamics.

## 2. A finite interpolation rule with a remainder

Every even curve $f$ above starts at zero and satisfies $|f^{(k)}(t)|\le B^k/2$ for $k\ge1$. For a projector event, subtract $I/2$ from the projector before taking derivatives. Its operator norm is then $1/2$. Differentiating unitary conjugation takes a commutator of norm at most $B_a$ times the previous norm, by centring the Hamiltonian at its spectral midpoint. For a switch the product rule sums the binomial expansion of $(B_s+B_0)^k$. Averaging preserves the estimate. The incoming sum at a single port is a reversed-time projector expectation.

Choose $r\ge2$, step $h>0$ and waits $jh$ for $j=1,\ldots,r$. Write $S=\sum_{j=1}^r j^{-2}$ and use

$$
u_j=\frac{2(-1)^{j-1}(r!)^2}{j^2(r-j)!(r+j)!},\qquad
v_j=(j^{-2}-S)u_j .
$$

Estimate the two coefficients by $\sum_j u_j f(jh)/h^2$ and $\sum_j v_j f(jh)/h^4$. These are the linear and quadratic coefficients of the interpolating polynomial for $F(x)=f(\sqrt x)$ through $0,h^2,4h^2,\ldots,r^2 h^2$, as follows by expanding the Lagrange basis at zero. With

$$
D_k=\frac{B^{2k}}{2(2k)!},\qquad L=(r!)^2 h^{2r},
$$

the deterministic absolute errors are at most

$$
E_2=L D_{r+1},\qquad E_4=L\left(\frac{S}{h^2}D_{r+1}+D_{r+2}\right).
$$

Apply the sign change for $b_a$ and multiply the fourth estimate and its error by $4m$ for $Z$.

**Proof.** For $k\ge1$,

```math
F^{(k)}(x)=\frac{1}{2\cdot4^{k-1}(k-1)!}
\int_0^1(1-z^2)^{k-1} f^{(2k)}(z\sqrt x)\,dz.
```

For $k=1$ integrate $f''$ using $f'(0)=0$. Differentiating and integrating the next odd derivative from zero gives the induction by interchanging the two integrations. The kernel mass is $k!/(2k)!$, as seen by testing $f(t)=t^{2k}$. Thus divided differences of order $k$, including repeated nodes, have magnitude at most $D_k$ by the mean-value formula. Write the interpolation error as $x\prod_{j=1}^r(x-j^2h^2)$ times the divided difference of order $r+1$ on the nodes and $x$. Its latter factor at zero is bounded by $D_{r+1}$ and its derivative there by $D_{r+2}$, using the divided-difference recursion with an additional zero. Taking the first two coefficients gives the stated bounds.

## 3. One order, shot noise and timing

If the reverse switch is unavailable, set $f=1-p_{s0}$. Unitarity gives $f(0)=f'(0)=0$. Interpolate $f(t)/t^2$ at $jh$ and extrapolate to zero. This gives

$$
\widehat c=\sum_{j=1}^r\frac{(-1)^{j-1}\binom rj}{j^2h^2}f(jh),
\qquad
|\widehat c-c|\le\frac{r!h^rB^{r+2}}{2(r+2)!}
$$

for exact probabilities. Indeed $`f(t)/t^2=\int_0^1(1-u)f''(ut)\,du`$ has $`r`$th derivative bounded by $B^{r+2}/(2(r+1)(r+2))$. The usual interpolation error at zero gives the claim. This rule can amplify noise considerably.

For each requested estimate express the record as $\sum_\ell a_\ell\widehat p_\ell$, with the sign, time powers and pooling factors included in $a_\ell$. Each group has $N_\ell$ independent binary shots, and groups within this estimate use disjoint launches. One group can have different success probabilities on different shots if its target is their average. For $K$ predeclared estimates and failure budget $\alpha$, add this sampling radius to the deterministic error.

$$
R_{\rm shot}=
\sqrt{\frac{\log(2K/\alpha)}{2}\sum_\ell\frac{a_\ell^2}{N_\ell}}.
$$

This is Hoeffding's bound on the weighted sum followed by a union bound. Outputs can share the same shots across estimates. For $Z$ with equal counts $N_j$ per port at node $j$, the sum under the logarithmic factor is $16m\sum_j v_j^2/(N_j h^8)$. Include every inspected design in the failure budget if selecting after seeing outcomes. A systematic error bound $\xi_\ell$ per probability adds $\sum_\ell |a_\ell|\xi_\ell$. For duration errors at most $\Delta_a$ per leg one may use $\sum_a B_a\Delta_a/2$ per record by the derivative bound in each duration.

## 4. A three-level numerical example

Take named ports 0 and 1 and leave the third coordinate unobserved. With $a=1/3$ and $d=2/3$ use

```math
H_0=\begin{pmatrix}0&ia&d\\-ia&0&d\\d&d&0\end{pmatrix},
\qquad
H_s=\begin{pmatrix}0&0&1\\0&0&0\\1&0&0\end{pmatrix}.
```

Both have eigenvalues $-1,0,1$, so $U=I-i\sin(t)H+(\cos(t)-1)H^2$. At launch 0 put $D=a^2+d^2$. The baseline return amplitude is $1-D(1-\cos t)$. The two switch amplitudes are

```math
\cos t\,[1-D(1-\cos t)]-d\sin^2t\ \pm\ ad\sin t(1-\cos t).
```

The pooled transition sum is $2q(t)=2a^2\sin^2 t+2d^4(1-\cos t)^2$. Thus the example includes both the switch asymmetry and a direct quadratic transition.

Use ten waits with $h=3/4$ for each static setting and $h=3/8$ per switch leg. The retained synthetic counts total **8,032,000 launches**. Each node uses two baseline launch ports, one setting launch port and one switch launch port split equally over orders. The replay uses six estimates and replaces $\log(12/0.03)$ by the upper bound 6 for at least 97% simultaneous coverage under the stated sampling model.

| Quantity at port 0, except pooled $Z$ | True value | Interval |
|---|---:|---:|
| Baseline $g_0$ | $5/9$ | [0.550084, 0.560861] |
| Baseline $b_0$ | $10/81$ | [0.116987, 0.130012] |
| Setting $g_s$ | 1 | [0.991846, 1.002624] |
| Setting $b_s$ | $1/3$ | [0.323965, 0.336989] |
| Switch $c$ | $26/9$ | [2.873774, 2.916880] |
| Pooled $Z$ | $8/81$ | [0.064960, 0.139641] |

Run **python -B intervals.py** with Python 3.10 or later. The weights, cancellation checks, bias bounds and outward interval rounding use integer and rational arithmetic. The retained table is synthetic. The optional **--regenerate** checks its simulation with NumPy 2.3.3 and seed 352812. Coverage is a property of the repeated sampling procedure. This single example illustrates its cost.

## 5. Why bandwidth is an input

Take two named ports and both generators equal to $\omega$ times the swap matrix. At every integer multiple of $h$, choosing $\omega=2\pi k/h$ makes the evolution identical to the zero generator, including switches. Yet $g=\omega^2$, $b=\omega^4/3$, $c=4\omega^2$ and $Z=-8\omega^4/3$. No finite grid of this form can bound these numbers without further restrictions.

Even for a fixed finite collection of incommensurate waits, arbitrarily large frequencies approximate the zero-generator readings arbitrarily closely. Put the coordinatewise fractional parts of integer multiples of the wait vector in a unit cube, in fixed time units. Two points in the same small box give an integer difference whose phases, multiplied by $2\pi$, approach zero modulo $2\pi$. As boxes shrink these differences are unbounded or some nonzero difference gives exact recurrence and can be repeated. Hence finite precision alone cannot supply a uniform bandwidth guarantee. Unmodelled switching kicks, correlated drift and biased state preparation or readout also require independent bounds.
