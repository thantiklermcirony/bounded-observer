# The same generator works on every time grid

**Daniel John Murray · Bounded Observer R449 · Written upper bound for review**

[Main result](Main.md) · [Earlier clock construction](../Draft-R448/Clock.md) · [Translation lemma](../Draft-R448/Translation.md)

Fix the control budget $A$, the unit duration, phase intensity $\lambda>0$, and a probability tolerance $0<\epsilon<1$. We may choose **one** private state and **one** finite time-independent joint Hamiltonian before learning even the number of visits. All finite partitions then have uniform error at most $\epsilon$. The time increments tell us how long the generator acts, without changing it.

## 1 · Construction

Choose $k$ so that $T_k=\Pr(\mathrm{Poisson}(\lambda)>k)<\epsilon$. Use sectors $j=0,\ldots,k$ with the [R448 weights](../Draft-R448/Main.md), putting the omitted mass into sector zero. Conditional on $j$ events the locations are independent and uniform on the unit interval. For a partition with lengths $\Delta_i$ their count generating function after mixing over all $j$ is
$$
 \exp\left(\lambda\sum_i\Delta_i(z_i-1)\right).
$$
Taking parities gives exactly the fresh law used here. Truncation costs at most $T_k$.

Choose $0<\tau<\epsilon-T_k$, $\nu>0$ and an integer $h>k$ with $1/h\le\nu$. In sector $j\ge1$ use the R448 grid width and odd grid size $M_j=O((1+A)^{1+1/h})$ for error $\tau$. Use the same pure uniform launch on grid locations inside the unit cube. With the notation of that construction, let $`T^{M_j}_t=e^{-itG_j}`$ be the discrete Fourier translation and $D_j$ its port phase dressing. Put

```math
 H_j=D_j G_j D_j^\dagger,\qquad
 e^{-itH_j}=D_j T^{M_j}_tD_j^\dagger,\qquad
 \|H_j\|=\pi j(M_j-1)/4 .
```

The value space of $G_j$ here includes the port and no laboratory workspace. Use $H_0=0$ and take a block diagonal direct sum. No sector depends on the partition.

## 2 · Why the estimates are uniform

Let $`0=t_0<t_1<\ldots<t_N=1`$ be any partition. Controls are applied at $t_{i-1}$ and readouts occur at $t_i$. Four observations check every place in the clock proof that might depend on the grid.

1. The comparison of continuous and discrete uniform locations uses the distribution function at each control time and terminal time. Its bound $32j(1+A)/M_j$ uses only the norm sum and applies at arbitrary times.
2. The [mask lemma](../Draft-R448/Mask.md) accepts an arbitrary list of times with weights $\delta_i$. The auxiliary cutoff changes with the test, while the physical state and Hamiltonian stay unchanged.
3. The derivative estimate for the controlled continuum product uses the total weight near each event location. The product at a terminal time uses cumulative times $t_{i-1}$ and $t_n$ instead of equal subdivisions. No minimum separation is needed.
4. The order-$`(h+1)`$ [translation error](../Draft-R448/Translation.md) for one shift is bounded by $C M_j(M_j w)^{-(h+1)}|\Delta_i|$. Including translation back for comparison, the sum of absolute lengths is $2t_n\le2$. Thus every estimate in [the clock proof](../Draft-R448/Clock.md) holds for the same chosen $w,M_j$.

The private trace after each chosen terminal time gives the required mixture. The fixed generator therefore has $K=O((1+A)^{1+\nu})$ with dimension $O((1+A)^{k(1+\nu)})$. The constants depend on $\lambda,\epsilon,k,\nu$. To obtain dimension exponent at most $k+\nu$ for $k\ge1$, take $1/h\le\nu/k$ as well. When the tolerance lies strictly between consecutive tails, the [R448 lower bound](../Draft-R448/Main.md) follows already on uniform partitions with $N\ge1+A$. Thus requiring the same simulator across grids does not increase that leading dimension exponent.

All of this concerns an ideal control model. The scheduled operations are external to the device. Delivering them at arbitrary prescribed times with a bounded clock inside the same world remains an additional physical requirement.
