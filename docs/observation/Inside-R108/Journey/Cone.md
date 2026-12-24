[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Journey/Cone.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What a finite path can hide

[Journey](README.md) · [Exact front on a guide](../Coupled.md) · [Energy](Energy.md)

The carrier gives a quantitative near miss on causal propagation. Its speed is controlled by the local hopping strengths. In this model it cannot also have a strictly sharp front.

## 1. Suppression before a null transit

On the physical cells let $X$ denote distance from home in bonds. Combine the two lanes into one vector at a given distance. The strictly outward shift $D$ between adjacent distances has norm at most $M$ because different input fibres land in orthogonal fibres and the largest end factor is $\sqrt2$. All field-dependent decoration is unitary. Write the generator as diagonal terms plus $D+D^\dagger$. On any actual classical metric path, conjugation by $e^{\mu X}$ multiplies these shifts by $e^\mu$ and $e^{-\mu}$. The largest possible growth rate of the weighted norm is bounded by $2M\sinh\mu$, from the Hermitian part of the conjugated Schrödinger generator. The unbounded free field is diagonal in distance and can first be removed by its interaction picture.

From a unit vector at home at $t_i$ it follows that

```math
\|\mathbf1_{X\ge d}\psi(t)\|\le \exp[-\mu d+2M\sinh(\mu)(t-t_i)].
```

For comoving spacing $A/(1000M)$ and $R\le3$, light would reach distance $d$ within $3d/(1000M)$ in the dimensionless time. Before that first arrival, take $\mu=6$, $\sinh(6)<202$. The norm is at most $e^{-4.78d}$ and the probability at most $e^{-9.56d}$. This concerns the carrier location. It does not bound all channels of information, especially feedback through the homogeneous variable.

## 2. Why the tail cannot vanish identically

For $`0<d<m_*`$ the first nonzero interaction-picture term in the amplitude in either specified lane at distance $d$ has order $d$ in elapsed time $\Delta$. There is a unique path of this length. The ordered integral divided by $\Delta^d$ converges strongly on the initial vector to the ordered product of the initial hopping blocks times $(-i)^d/d!$. This follows by rescaling the time simplex, with strong continuity and a uniform norm bound. Every factor is a positive weight times a unitary. Higher terms are $O(\Delta^{d+1})$ by the bounded hopping Dyson series. The leading coefficient has positive norm. Thus for each fixed such distance, however far, the probability is nonzero for sufficiently small positive times.

For **any** fixed finite-dimensional time-independent Hamiltonian, an even simpler obstruction holds for a comparison of two preparations. The difference of two probabilities is a finite trigonometric polynomial. If zero on an open interval it must vanish forever. A finite approximation to a causal field can have arbitrarily small early leakage and still miss this exact property. The first argument above covers a particular example with unbounded field degrees of freedom and an evolving scale, outside this elementary finite-matrix argument.

## 3. Limits and interpretation

Holding $d/M$ positive as $M$ increases makes the early-tail bound exponentially small. With $A=M^4$, $a=A/(1000M)$, and $N$ tending to infinity more slowly than $\sqrt M$, the timing norm is $O(N/\sqrt M)$ and the field term $O(N M^3/A)$. One may increase the rest allowance with $NM$ to cover the derivative bound and choose powers of two $N$ for the circuit. Its polynomial in $\log N$ gate count fits the growing route. This is a family of larger, longer experiments. It does not establish a local continuum theory at fixed laboratory size.

For background on immediate spreading and bounds on propagation see [Hegerfeldt](https://arxiv.org/abs/quant-ph/9806036) and [Nachtergaele et al.](https://arxiv.org/abs/0712.3820). The estimates here follow from the given generator directly. The exact guide test concerns a response to a chosen message, a different observable from the position of an individual carrier.
