[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How accurately can one packet be changed and another left alone?

**R118 · A sharp law for the cost of selective repair**

[Main paper](../README.md) · [Shared error and label decision](Frontier.md) · [Two-signal solution](Two.md) · [Sharp coefficient](Sharp.md) · [More signals](Copies.md) · [Finite optimization](Finite.md) · [Lean](../../../../papers/records-2026-12-25/Inside-R118/Bridge.lean)

Prepare two possible packets with the same energy weights and different phases. They can be perfectly distinguishable as vectors. A device must change an internal label on the first packet and leave the second exactly as it was. It has one clock, initially independent of the input, which may be entirely consumed. The cost below is the width of the occupied clock spectrum. The time to interact and the spatial extent of the device are separate resources.

## 1. Setup and result

In a finite signal space choose energies $e_i$ in $[0,D]$, including zero, with probabilities $p_i>0$. Use the same normalized vector in each degenerate sector for both preparations. Write
$$
 |G\rangle=\sum_i\sqrt{p_i}|i\rangle,\quad
 |H\rangle=\sum_i\sqrt{p_i}\overline{\omega_i}|i\rangle,\quad
 |\omega_i|=1,\quad c_i=p_i\omega_i.
$$
They share the same initial degenerate label $\alpha$. Require $H\alpha$ back exactly. Seek maximum probability $F$ of passing the projection onto $G\beta$ when the input was $G\alpha$. Set $\lambda=|\langle\alpha|\beta\rangle|<1$ and choose phases to make the overlap nonnegative. For a new perfectly distinguishable label use $\lambda=0$. For the earlier balanced repair example use $\lambda=\cos(\pi/12)$.

Assume $\sum c_i=0$ and let $k\ge1$ be the first power with
$$
                    a=\frac1{k!}\sum_i c_i e_i^k\ne0.
$$
Such a power exists by finite Vandermonde invertibility. Equivalently $|\langle H|\exp(-itQ)|G\rangle|=|a||t|^k+o(|t|^k)$ for signal generator $Q$, in units $\hbar=1$. If $H$ is a free translate of $G$, $k$ is the order of the zero at the chosen delay. Without orthogonality an ordinary inner-product obstruction already remains even for unlimited reference energy. The result below concerns the harder orthogonal case.

Let $\epsilon(W)=1-\sup F$ over all finite clocks with occupied spectrum in an interval of length at most $W$. Their spacing, dimension and initial amplitudes can be designed for the specified pair before learning which arrives. Assume an isometric dilation preserving additive total energy, with unrestricted degeneracy and waste, a stationary pointer and free stationary auxiliary energy offsets. There is no uncounted coherent drive. A mixed clock may be purified with an inert system. An independent stationary auxiliary mixture can be conditioned on an energy eigenstate, since exact return of a pure remote target forces exact return on each positive-weight component.

**Finite floor and sharp large-width law**
$$
 \epsilon(W)\ \ge\
 \left[\frac{2^{2k-1}(1-\lambda) k! |a|}{(W+D)^k}\right]^2,\qquad
 \lim_{W\to\infty} W^{2k}\epsilon(W)=(1-\lambda)^2|a|^2 C_k .
$$
The number $C_k$ depends on the order alone. A [variational formula and proof](Sharp.md) supply it for every $k$, including $C_1=4\pi^2$. In particular one balanced two-level signal with unit gap and opposite signs has optimal error asymptotic to $(1-\lambda)^2\pi^2/W^2$. With two identical signals the power is four. The general limit permits as many distinct clock energies as needed. The spectral width is not their count, their variance or a heat cost.

The bound is conditional on the stated exact return of the second input. The upper constructions use joint energy-sector operations. They are benchmarks for the spatially restricted problem, whose optimum may be worse.

## 2. The energy identity behind the lower bound

Shift the clock origin to zero. Use $r$ for its initial energy distribution and write $P=\sum p_i\delta_{e_i}$, $Z=\sum c_i\delta_{e_i}$. Products of distributions below mean convolution. Denote the joint outputs on $H,G$ by $U,V$. Purity of the exact remote output gives $U=H\alpha\otimes v$ for some unit waste vector. Its waste energy distribution is exactly $r$, because $`P*r=P*r_v`$ and finite convolution permits cancellation by the least nonzero term.

Project the other output onto the desired signal times arbitrary waste,

```math
             V=G\beta\otimes\eta+R,\qquad
 \|\eta\|^2=F,\quad \|R\|^2=1-F=\epsilon .
```

At each waste energy $u$ put $`d_u=\|\eta_u\|^2`$ and $h_u=\langle v_u|\eta_u\rangle$. In particular $|h_u|\le\sqrt{r_ud_u}$ and $\sum |h_u|\le1$. The cross inner product of the inputs in total energy $n$ equals that of the outputs in the same sector. Thus

```math
       \langle U_n|R_n\rangle=[Z*(r-\lambda h)]_n,\qquad
       \|U_n\|^2=w_n=[P*r]_n.
```

The second relation with $V$ in place of $U$ holds as well. Two useful consequences, for any real test function $f$ on the output energy range, are

```math
 \left|\sum_{i,u} c_i (r_u-\lambda h_u) f(u+e_i)\right|
 \le \sqrt{\epsilon}\left(\sum_n w_n f(n)^2\right)^{1/2},\qquad
 \sum_n |[P*(d-r)]_n|\le 2\sqrt{\epsilon}.
 \tag{1}
```

The first follows from Cauchy–Schwarz applied to the residual. For the second, compare norms squared in each energy of $V$ and $G\beta\otimes\eta$. Sum the products of the norm differences and norm sums, using $`\|R\|=\sqrt{\epsilon}`$ and $1+\sqrt{F}\le2$.

For any monic polynomial $f$ of degree $k$, the sum $\sum_i c_i f(u+e_i)$ is identically $k!a$ since all lower moments vanish. [Lean](../../../../papers/records-2026-12-25/Inside-R118/Bridge.lean) verifies this translation step over the reals. Take real and imaginary parts for complex coefficients. Rescale the degree-$`k`$ Chebyshev polynomial $T_k$ from $[-1,1]$ to $[0,W+D]$ and make it monic. Its supremum norm there is $(W+D)^k/2^{2k-1}$, from $T_k(\cos t)=\cos(kt)$ and the leading coefficient $2^{k-1}$ from the two-term recurrence. Apply (1) and $|1-\lambda\sum h_u|\ge1-\lambda$ to prove the finite floor. No hypothetical recovery channel appears in this number.

## 3. A recovery one can construct

Take any clock populations $r$ and a coherent pure state with these weights. Keep the remote output exactly equal to its input including the clock. Let the candidate near target be $G\beta$ with the same clock. In each occupied total energy, divide both input vectors by $\sqrt{w_n}$. Their complex overlap is $z_n/w_n$ with $`z=Z*r`$. The overlap of the desired pair is $\lambda z_n/w_n$. Write $x_n=|z_n|/w_n$.

Fix the remote vector and choose the output near vector to have its required parallel component. Orient the orthogonal part along the orthogonal part of the desired near target. This pair has the original Gram matrix, so the map extends to a unitary in each total energy. The resulting joint overlap with the desired near target is real and equals
$$
 A=\sum_n w_n L(x_n),\qquad L(x)=\lambda x^2+\sqrt{(1-x^2)(1-\lambda^2 x^2)}.
$$
The measured signal fidelity is at least $A^2$ because projecting onto all waste is less restrictive. The following two identities explain the error scale,
$$
 0\le 1-L(x)\le (1-\lambda)x^2,\qquad
 1-L(x)=\frac{(1-\lambda)^2 x^2}{1-\lambda x^2+\sqrt{(1-x^2)(1-\lambda^2x^2)}} .
$$
They follow from comparison with $1-x^2$ and rationalization. [Lean checks](../../../../papers/records-2026-12-25/Inside-R118/Bridge-log.txt) include this algebra. The construction gives the sharp asymptotic coefficient with a suitably shaped clock. It need not be optimal at small finite width. The [independent finite problem](Finite.md) illustrates the difference.

## 4. Why the exponent matters

The overlap is a property of the signal pair. When phase contributions cancel through degree $k-1$, energy conservation becomes sensitive to the first moment they failed to cancel. Thus the useful signal resource is the order of that cancellation. The [many-copy calculation](Copies.md) asks the reverse question with fixed clock width. The [information bound](../Information/README.md) asks how much the environment can learn when both original signals must remain nearly intact.

Measurement accuracy under conservation laws is an established subject. [Ozawa](https://arxiv.org/abs/quant-ph/0112154) derives quantitative constraints from uncertainty, and [Navascués and Popescu](https://arxiv.org/abs/1211.2101) study measurements with energy-limited devices. The task here includes an exactly undamaged alternative and a joint phase-sensitive return test. No priority or experimental confirmation is claimed.
