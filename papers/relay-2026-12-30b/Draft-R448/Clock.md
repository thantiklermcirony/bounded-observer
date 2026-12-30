# A finite clock for each event

**Daniel John Murray · Bounded Observer R448 · Construction for review**

[Main theorem](Main.md) · [Location cutoff](Mask.md) · [Translation](Translation.md) · [Finite illustration](Circuit.md)

Fix $j\ge1$, an integer $h>j$, and $0<\tau<1$. Take $j$ independent uniform phase-flip locations on $[0,1)$. At tick $i$ apply the prescribed laboratory control $V_i$ and then all flips in the interval from $(i-1)/N$ to $i/N$. An event exactly on a right boundary is assigned to the earlier interval. The continuous law has no ties. Put $`\delta_i=\|V_i-I\|`$ with $\sum_i\delta_i\le A$.

**Claim.** One repeated unitary with an independent pure private register of dimension $M^j$ suffices for event error at most $\tau$ uniformly in the laboratory, inputs, controls and terminal time, where $M=O_{h,j,\tau}((1+A)^{1+1/h})$ independently of $N$. We will use $h+1$ derivatives. All hidden constants below can depend on $h,j$ and a fixed smooth profile.

## 1 · A discrete reference

Use the odd grid of size $M$ in each coordinate on $[-2,2)$ as in [Translation](Translation.md). Consider first the classical law uniform on its $K$ points in $[0,1)$, independently in each coordinate. Use $M\ge8$, so $K\ge M/8$. The empirical distribution function of these $K$ locations differs from the uniform one by at most $16/M$. Indeed the count up to any $t$ differs from $Mt/4$ by at most one, as does the total from $M/4$. The grid has no point at zero.

A coupling by common quantile then gives probability at most $16/M$ that two versions of one event lie on opposite sides of any fixed time. To evaluate the error, write $P_t(x)$ for the product of the $Z$ flips with locations at or before $t$. With $t_i=(i-1)/N$ and terminal visit $n$, the sharp evolution at locations $x$ is
$$
 P_{n/N}(x)\prod_{i=n}^{1}\left(P_{t_i}(x)^\dagger V_i P_{t_i}(x)\right).
$$
The product acts earliest first. A change of parity at a control changes the conjugated operator by at most $2\delta_i$, since the identity part cancels. At the terminal time the cost in vector norm is at most two. Telescoping and a union bound give event error at most $32j(1+A)/M$ after averaging the coupling. Pure inputs suffice by purification, since trace distance between the outputs is bounded by vector distance. This comparison uses no smoothness.

## 2 · Replace the jumps by a stationary gate

On the torus choose a smooth periodic real phase $\phi_w(y)$, equal to $\pi$ for $-1\le y\le-w$ and zero for $w\le y\le1$. Join across $[-w,w]$ by scaling a fixed smooth step with flat ends, and return smoothly outside $[-1,1]$ on the rest of the circle. Here $w=1/H$ with integer $H\ge4$. Derivatives of order $l$ are bounded by $C_l w^{-l}$. Define the multiplication operator
$$
 D(y)=\mathrm{diag}\left(1,\exp(i\sum_{a=1}^j\phi_w(y_a))\right)
$$
on the port, extended by identity on the rest of the laboratory. Denote its grid version by $D_M$.

Launch a uniform **pure superposition** over the $K^j$ grid points of the unit cube. The private space includes the entire $M^j$ grid. After every control apply the same device gate
$$
 W=D_M T^M_{1/N}D_M^\dagger .
$$
Here $T^M$ is the finite Fourier translation along all coordinates. Its generator has norm $\pi j(M-1)/4$, unchanged by conjugation. The continuum operator $T_t$ acts by $F(y)\mapsto F(y+t\mathbf1)$, so an initial label $x$ moves to $x-t\mathbf1$. The smooth phase changes when the clock passes the event. Only the gate on the grid is implemented.

In the continuum, after translating the private coordinates back at the terminal time, the pointwise action is
$$
 D(x-n/N)\prod_{i=n}^{1}\left(D(x-t_i)^\dagger V_i D(x-t_i)\right)D(x)^\dagger . \tag{1}
$$
Here scalar subtraction applies to every coordinate. This identity follows by commuting translations through multiplication, or by following the moving label through consecutive steps. The private translation back only changes the comparison basis. It cannot change a visible outcome. The discrete analogue of (1) needs an error estimate, since sampled multiplication and a fractional translation need not obey the same identity.

## 3 · Set aside a controlled fraction of launch amplitude

Take $0<\eta<1$. Use the [mask lemma](Mask.md) with the control times $t_i$ and weights $\delta_i$. For $M\ge4H$ it gives $G(x)=\prod_a g(x_a)$ supported inside the unit cube. Every point of the support has total control weight at most $\eta$ within $w$ of each coordinate. Every order-$`l`$ coordinate derivative of $G$ is bounded by $C_l w^{-l}$. The squared norm removed from the launch, in the sense of the squared norm of the vector difference, is at most
$$
 \beta=28j(1+A/\eta)w.
$$
Comparing two unitary experiments on the masked input rather than the actual launch therefore costs at most $2\sqrt\beta$ in the vector difference. **The mask is used only in the proof.** No control information is given to the device.

Compare the sharp formula of Section 1 with (1) pointwise on the original grid and masked input. The initial multiplier $D(x)$ is identity there by the endpoint exclusion in the mask construction. The total error in conjugated controls is at most $2j\eta$ by telescoping. The terminal multiplier differs only if a coordinate lies within $w$ of $n/N$. There are at most $Mw/2+1$ such grid points per coordinate, a fraction at most $6w$ since $K\ge M/8$ and $M\ge4/w$. This costs at most $2\sqrt{6jw}$ in vector norm. All bounds are uniform in terminal time.

## 4 · Why arbitrarily many small translations are allowed

Use normalized grid norms, hence the masked input is the sample of
$$
 F_0(x)=(M/K)^{j/2}G(x)\psi
$$
for a unit laboratory vector $\psi$. This normalization factor is bounded independently of the grid. The crucial estimate is that the inputs to **every** continuum translation in the masked evolution have coordinate derivatives of order $l\le h+1$ bounded in norm by $C_{l,j}w^{-l}$, independently of $N$, $A$ and the laboratory dimension.

To prove this, follow the continuum state in its initial coordinate $x$. It has the form (1) for each prefix, also just before a translation with the appropriate left multiplier stripped off. Each control factor
$$
 C_i(x)=D(x-t_i)^\dagger V_i D(x-t_i)
$$
has norm one. A positive-order derivative in coordinate $a$ acts on $D^\dagger(V_i-I)D$ and is bounded on the mask support by

```math
 C_l w^{-l}\delta_i\mathbf1_{\{|x_a-t_i|\le w\}} .
```

Only the transition at zero is encountered since $x_a-t_i\in[-1,1]$. A derivative of total order $l$ can hit at most $l$ distinct controls. For each fixed pattern of derivative orders on $d$ distinct controls, the sum of products of their local weights is bounded by $\eta^d$, by expanding the $`d`$th power of the local sum. The number of derivative patterns and their coefficients depend only on $l$. Undifferentiated factors have norm one. The mask and the two outside phase factors have the required derivative bounds on their own. The product rule proves the estimate, including at the boundary of the support by smoothness. Translation to the current coordinate preserves it.

Sample this continuum calculation after each operation. Multiplication by the phase and each control is exact under sampling. For a translation by $t$ the [Fourier estimate](Translation.md) at order $h+1$ gives error at most
$$
 C_{h,j}(Mw)^{-(h+1)}M|t|.
$$
Every later grid operation is unitary, so the errors add in norm. Include the final private shift back by $-n/N$. The sum of absolute translation lengths is at most two, giving total error at most $2C_{h,j}M(Mw)^{-(h+1)}$. No factor growing with the number of visits remains.

## 5 · Choose the grid

The total event error on the unmodified pure launch is bounded by
$$
 \frac{32j(1+A)}{M}
 +2\sqrt{28j(1+A/\eta)w}
 +2j\eta+2\sqrt{6jw}
 +2C_{h,j}M(Mw)^{-(h+1)}.
$$
Here the grid reference with a sharp multiplier uses the same pure superposition as the device, controlled by the original labels. The final private trace supplies its classical average. The vector comparisons above are triangle inequalities between these two pure evolutions after the harmless private translation. No masked state is normalized or postselected.

First choose $\eta$ small enough that $2j\eta<\tau/5$. Next let $H=\lceil C_1(1+A)\rceil$ with $C_1$ sufficiently large so each square-root term is below $\tau/5$. Finally choose the least odd $M\ge C_2 H^{1+1/h}$ with $C_2\ge4$ sufficiently large. Then $(1+A)/M\le1/(C_1 C_2)$ and
$$
 M(Mw)^{-(h+1)}=H^{h+1}/M^h\le C_2^{-h}.
$$
Thus the two remaining terms can also be made smaller than $\tau/5$. This gives the claimed dimension. The constants can grow with derivative order. The proof takes $h$ fixed before allowing the control budget to grow.
