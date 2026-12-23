# From a global quantum fluctuation to two local memories

**R52 · Finite symmetric spins**  
[Expanding branch](README.md) · [Rational certificates](local.py) · [Results](local.txt)

Even when the expansion generator entangles the tracks, an early read can find the first sign and a blank second pointer, followed by both completed returns, with **success greater than 99.991388%**. This uses ideal projective reads at two scale values and the same linear unitary between them. No independence of the tracks or of spins within a track is needed.

## Assumptions and numbers

In the history representation let $\psi$ be supported on the totally symmetric subspace of $J\ge10^8$ two-state spins. This is stronger than invariance of a density matrix under permutations. Let $`u=\cos\theta\,L+\sin\theta\,S`$, $`v=-\sin\theta\,L+\cos\theta\,S`$, with $0\le\theta\le\pi/2$. Put $X=K/J$ where $K$ counts the $v$ spins. Use the [collective bound](README.md) on the **unmeasured** history at each specified scale,

```math
\|(X-c)\psi\|\le\delta,\qquad c=0.0016,\qquad \delta=0.00028 .
```

In particular $\langle X\rangle\le c+\delta<0.044^2$. On one track $n$ counts the $S$ spins among 128. A site at distance $\ell$ first records its sign at $n=\ell$ and records the return at $n=128-\ell$. The early angle has $\sin\theta=1/2$. The late angle satisfies $\cos\theta\le0.02$.

| Event | Upper bound | Example above |
|---|---:|---:|
| Early, distance 10 blank, $n<10$ | 0.000018908 | 0.000018899 |
| Early, distance 60 visited, $n\ge60$ | 0.000024937 | 0.000024925 |
| Late, distance 10 return missing, $n<118$ | 0.000007994 | 0.000007988 |
| Late, distance 60 return missing, $n<68$ | 0.0000002742 | 0.0000002739 |
| Either early error on the two tracks | 0.00002494 | 0.000024925 |
| Either late error on the two tracks | 0.000007994 | 0.000007988 |

The examples below use different states for different rows. They show that the certified upper bounds are within a factor 1.001 of attainable probabilities under these moment and angle assumptions alone. The actual expanding solution can perform better.

## 1. A one-sided finite product-state bound

For a uniform pure one-spin state $\omega$ define

```math
d\mu(\omega)=(J+1)|\langle\omega^{\otimes J}|\psi\rangle|^2\,d\omega .
```

This is a probability measure. Indeed $`(r+1)\int |\omega^{\otimes r}\rangle\langle\omega^{\otimes r}|\,d\omega`$ is the symmetric projector for every $r$. Write $`\omega=\sqrt{1-t}\,u+e^{i\phi}\sqrt t\,v`$ with uniform $t$ on $[0,1]$ and uniform phase. Integrating the phase kills the off-diagonal entries in the symmetric number basis. The diagonal integrals are $\binom rk\int_0^1 t^k(1-t)^{r-k}dt=1/(r+1)$.

Let $A$ be any positive local effect on $m$ spins and $P=\langle\psi|A\otimes I|\psi\rangle$. Put $\xi(\omega)=(I\otimes\langle\omega^{\otimes(J-m)}|)\psi$. Insert the $J$-spin resolution on the left of the effect and apply Cauchy–Schwarz to $A^{1/2}\omega^{\otimes m}$ and $A^{1/2}\xi$. This gives

```math
P^2\le\left(\int\langle\omega^{\otimes m}|A|\omega^{\otimes m}\rangle\,d\mu\right)
(J+1)\int\langle\xi|A|\xi\rangle\,d\omega .
```

The last integral equals $P/(J-m+1)$ by the second resolution. Consequently

```math
P\le\frac{J+1}{J-m+1}
\int\langle\omega^{\otimes m}|A|\omega^{\otimes m}\rangle\,d\mu .
```

The finite correction multiplies the small event probability. For $m=256$ it is below $1.000002561$. The same inequality holds by mixing for density matrices supported in the symmetric sector.

Conditional on the number index $k$ after phase integration, $t$ has density $(J+1)\binom Jk t^k(1-t)^{J-k}$. Its mean is $(k+1)/(J+2)$, within $1/J$ of $k/J$, and its variance is at most $(k/J+1/J)/J$. Thus
$$
\int (t-c)^2 d\mu\le(\delta+1/J)^2+(c+\delta+1/J)/J
\le 7.84244002\cdot10^{-8}.
$$

## 2. Exact upper and lower checks

Write $`T_k(p)=\Pr\{\mathrm{Bin}(128,p)\ge k\}`$. For a counted outcome with upper-mode probability $g$, its one-spin probability at fixed $t$ is at most
$$
q_g(t)=\left(\sqrt{g(1-t)}+\sqrt{(1-g)t}\right)^2
$$
up to $t=1-g$, then use one as a monotone upper bound. For the late rows $g\le1/2500$ and this capped envelope increases with $g$. Count $L$ for a missing visit and $S$ for a positive arrival. The four single-track tails use $(k,g)=(119,3/4),(60,1/4),(11,1/2500),(61,1/2500)$.

The certificate bounds each coherent tail by $a+b(t-c)^2$ everywhere. It splits closed intervals until the tail at the right endpoint is below the minimum quadratic, or the quadratic already exceeds one. The grid has denominator $10^{12}$ and integer square roots round outward. Every interval between grid points is covered by monotonicity. The coefficients and all comparisons are rational. Integrate the quadratic using Section 1.

For both tracks apply the same argument to the union effect on 256 spins. In each coherent state the two tracks have the same $S$ probability $p$. The early union is at most $T_{119}(1-p)+T_{60}(p)$. This sum has its maximum on any interval at an endpoint. Its derivative is 128 times the difference between the masses at 59 and 9 in $\mathrm{Bin}(127,p)$, whose ratio increases with $p$. At right endpoint $t$ of a subdivision check both $p=1-q_{3/4}(t)$ and $p=q_{1/4}(t)$. For the late union both tails increase with the $L$ probability. In either case cap the union bound at one.

**How close can a state come?** For each event the script supplies two real spinors $\omega_0,\omega_1$ at rational $t_0,t_1$ with constructive phase for that outcome. For late examples take $\cos\theta=0.02$. Use

```math
\psi=\sqrt{1-r}\,\omega_0^{\otimes J}+i\sqrt r\,\omega_1^{\otimes J}.
```

The cross terms vanish for the norm and all real symmetric effects used here, even though the two powers need not be orthogonal. Choose $r$ so the weighted mean of $(t_i-c)^2+t_i(1-t_i)/10^8$ equals $\delta^2$. The moment condition then holds for every allowed $J$. Rounding the binomial inputs down proves each lower example. A single component event lower-bounds its union. These examples establish a limit on what the moment estimate can imply, without asserting that the Hamiltonian produces them.

## 3. What can be learned and kept

For an independent fair second sign, give an observer the entire local site, including other tracks and passing heads. In the private-track embedding, before a visit the second track is locally blank and its exterior head distinguishes unvisited from visited histories. Even with correlated tracks, tracing out its exterior in the unvisited block leaves the same local state for both signs, since the history coefficients are sign-independent. The visited pointer supports $`\{1,2\}`$ and $`\{4,3\}`$ are disjoint. With no extra local copy or side channel, local trace distance equals the arrival probability. Thus the early optimal guessing success is below $0.500012469$. This is a snapshot statement.

For the sequential claim take $P$ to be the early projector onto the correct first sign and blank second pointer, without resolving the individual history depths. Let $F$ test both completed returns and $U$ be the branch unitary to the late scale. Put $a=0.00002494$ and $b=0.000007994$. The two unqueried estimates give $`\|(1-P)\psi\|^2\le a`$ and $`\|(1-F)U\psi\|^2\le b`$. The probability of failure in the actual two-read experiment is bounded by

```math
\|(1-P)\psi\|^2+\|(1-F)UP\psi\|^2
\le a+(\sqrt a+\sqrt b)^2<0.00008612 .
```

No symmetry of the projected state is used. This requires a common propagator after the query and ideal projections. It leaves the physical readout coupling, its energy cost and any change to the generator by a measuring device open.
