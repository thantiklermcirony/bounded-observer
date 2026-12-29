# The same two curves, a different answer on one bit

**Daniel John Murray · R397 · Finite model and numerical test · 30 December 2026**

[Why these sources are difficult](../Draft-R396/Fringes.md) · [Replay](example.py) · [Recorded output](example.txt)

Two proposed devices agree on the uninterrupted return of either sign at **every** time. We give a finite clock two bits of memory and one fixed Hamiltonian. The clock passes three contacts while the source continues moving. At the end read just the first memory. The numerical result depends strongly on how the second memory started.

* **Store the middle answer.** For a tracial source the difference in final odd probabilities exceeds 0.4998 across the read window. The start is the ordinary blank state.
* **Apply a phase at the middle contact.** One launch has calculated worst-case decision error below **0.00009** across the same window, for any state on the two source qubits and all five generators below. In this mode the second memory carries no middle answer.

Only the initial state of one bit changes. The two memory preparations, the finite Hamiltonian and the error calculation are specified below. These are synthetic results. The matrix calculations use floating point without interval certification. There are no hardware observations.

## 1. The two kinds of motion

With $\hbar=1$ and Pauli axes, let $Q_a=Z_1$ and $Q_b=Z_2$. The source generator $H$ is one of

```math
 H_L=X_1+Z_1 X_2,\qquad
 H_{st}=X_1+sZ_1+X_2+tZ_2,\qquad s,t\in\{-1,1\}.
```

The labels in [the output](example.txt) are “link” and the two signs $st$. The sign-return correlation of either question at delay $u$ is $`\cos^2(\sqrt2\,u)`$ in all five cases. For the link, conjugation by the question reverses one of two anticommuting terms. Both the generator and the conjugated generator square to $2I$ and anticommute with each other. Expanding the exponentials gives the stated real part of the product. For the separate generators the other site cancels. The same argument applies on the remaining site. This computation gives a scalar symmetrised product, so it also holds for a nontracial initial state.

Set $\tau=\pi/(2\sqrt2)$. In the instantaneous comparison, copy the negative sign of $Q_a$ into a parity bit, wait $\tau$, copy the negative sign of $Q_b$ into a second bit, wait $\tau$, and copy $Q_a$ by the same reversible operation on the parity bit. Each copy flips its target conditioned on a negative sign. The parity bit starts in $|0\rangle$.

For clarity, write $Q_j(u)=e^{iuH}Q_je^{-iuH}$ with time origin at the first copy. The terminal operator $Q_a(2\tau)$ equals $Q_a$. For the link, $Q_b(\tau)=H_L Q_b H_L/2$ anticommutes with $Q_a$. For either orientation of the independent terms $Q_b(\tau)$ commutes with $Q_a$.

In the $X$ basis of the middle bit the controlled flip acts as the identity for $|+\rangle$ and as $Q_b$ on the source for $|-\rangle$. In the latter case the middle action therefore interchanges the two first-sign sectors for the link and preserves them for separate motions. The last copy gives odd parity with certainty for the link and even parity for the other four. In the former case the two copies cancel. A blank middle bit $|0\rangle=(|+\rangle+|-\rangle)/\sqrt2$ stores the middle answer in its $Z$ basis. Ignoring that bit averages the two probabilities. This explains the ideal limits of one versus zero, or one half versus zero, without measuring anything along the way.

## 2. Replacing instantaneous copies with a finite clock

The ring has circumference $L=8\tau$, an odd number $N$ of positions $x_j=jL/N$, and Fourier basis $\langle x_j|m\rangle=N^{-1/2}e^{2\pi imj/N}$ for $|m|\le(N-1)/2$. Give the clock generator $P$ eigenvalues $2\pi m/L$. In free motion a packet translates one length unit per unit time. No continuum limit is taken. The initial clock amplitudes are proportional to

$$
 \exp[-d(x_j,0)^2/(4\sigma_c^2)],\qquad \sigma_c=0.16\tau ,
$$

where $d(x,c)$ is the signed shortest displacement from $c$ to $x$ on the ring. Normalize in the finite position basis.

Use $\Pi_i=(I-Q_i)/2$ on the source and $F_j=(I-X_j)/2$ on memory $j$, with $j=1$ the parity bit. For diagonal position functions $g_a,g_b$, the **single generator throughout the experiment** is

```math
 \mathcal H=P+H+g_a(\hat x)\,\Pi_a F_1+g_b(\hat x)\,\Pi_b F_2,
```

with identity factors suppressed. There are no free memory fields. Put

$$
 g_a(x)=g(x,2\tau)+g(x,4\tau),\qquad g_b(x)=g(x,3\tau),
$$

```math
 g(x,c)=\frac{\pi}{\sigma}\phi(u)\,[1+\alpha(1-u^2)],\qquad
 u=d(x,c)/\sigma,\qquad \phi(u)=e^{-u^2/2}/\sqrt{2\pi}.
```

Use $N=405$, $\sigma=0.055\tau$ and $\alpha$ near $0.9248013261$ as specified below. The position profiles are static. The clock, source and two memory bits are initially independent. The same apparatus couples only to the stated questions in every case. Each contact involves a clock coordinate, a source question and a memory projector. The Fourier generator is dense in the position basis. A nearest-neighbour implementation and the cost of preparing these matrices are outside the model.

The clock costs 405 dimensions. The full system has $405\cdot4\cdot2\cdot2=6480$ dimensions. The clock norm is about 142.836. The largest interaction norm on the grid is about 39.41122. An upper bound on the norm of the full generator is 185.07523. Negative energies can be shifted together by a scalar. The initial clock phase, packet width, signed contact profiles, and relative strength of source and clock are supplied.

**Why the signed profile?** A smooth pulse lets the source continue moving during a copy. In a comparison with ideal translation, a single isolated profile on the line integrates to $\pi$. Thus with the source frozen it produces $e^{-i\pi\Pi_i F_j}$, precisely the controlled flip. In the sector $F_j=1$ the accumulated angle at displacement $u$ is

$$
 \gamma(u)=\pi[\Phi(u)+\alpha u\phi(u)]
$$

where $\Phi$ is the standard normal cumulative distribution. In the frame of the pulse, the source term commuting with the sign is unchanged. Its two off-diagonal blocks acquire factors $e^{\pm i\gamma}$. Relative to a sharp step from zero to $\pi$, the cosine discrepancy integrates to zero by oddness. The leading integrated sine discrepancy cancels if $`\int\sin\gamma(u)\,du=0`$. The replay chooses the root between 0.75 and 1 by integrating on $[-12,12]$. This prescription is independent of the choice of $H$. It motivates the small negative side lobes. The finite calculation below uses the actual sampled functions, including their tails, and requires no pulse approximation.

## 3. Propagating the finite Hamiltonian

The two memory $X$ signs are conserved. Index their sectors by $`m,b\in\{0,1\}`$, the eigenvalues of $F_1,F_2$. In each sector propagate the source and clock under

```math
 \mathcal H_{mb}=P+H+m\,g_a(\hat x)\Pi_a+b\,g_b(\hat x)\Pi_b .
```

The four branches remain coherent. Let $M_{mb}$ be the map from the four input source amplitudes to the full clock and source at $T=6\tau$, with the clock prepared as above. For a fixed second index the effect of reading parity $p$ in the original $Z$ basis is the four-by-four matrix

$$
 E_{pb}=D_{pb}^\dagger D_{pb},\qquad
 D_{pb}=\tfrac12[M_{0b}+(-1)^p M_{1b}].
$$

The tracial score is $`\mathrm{Tr}\, E_{pb}/4`$. By taking the largest eigenvalue of the wrong-answer effect in phase mode we test **all input states**, including coherent superpositions. A spectator entangled with the source and left untouched makes no difference because the reduced input state is arbitrary. The apparatus must still start independently.

With a blank second bit the amplitude for two output bits $p,z$ is $\sum_{m,b}(-1)^{pm+zb} M_{mb}/4$. The code checks that summing over $z$ agrees with the average over the two middle sectors. At $N=17$ it also propagates the entire $272$-dimensional matrix directly in the original memory basis. The two methods agree within $2\times10^{-10}$ for the link and $H_{++}$, all three middle preparations, and the phase-mode parity effect.

**Accuracy of propagation.** Let $R$ be the sum of the clock norm, $2\sqrt2$ and the peak interaction norm. In each active branch evaluate the Chebyshev series of $e^{-izx}$ at $x=\mathcal H_{mb}/R$ and $z=RT$. Its coefficients are $J_0(z)$ and $2(-i)^k J_k(z)$ for $k>0$, obtained from the Laurent series of $e^{z(w-1/w)/2}$ by restricting to the circle with $w=-i e^{i\varphi}$ and $x=\cos\varphi$. On the circle $|w|=e^{1/2}$ the coefficient bound is $|J_k(z)|\le e^{z\sinh(1/2)-k/2}$. Hence truncating at

$$
 K=\left\lceil 2[z\sinh(1/2)+44]\right\rceil
$$

leaves operator error at most $2e^{-44}/(e^{1/2}-1)<2.5\times10^{-19}$ in exact arithmetic. The 405-position run uses degree 1,374. Matrix action uses Fourier transforms for $P$ and pointwise action for the contacts. There is no stepwise switching or discretization of time. The tail bound does not cover floating-point roundoff or uncertainty in the supplied matrices.

## 4. One read anywhere in a continuous interval

Let $W=\tau$. The read can occur at any $T+s$, $|s|\le W/2$, approximately $[6.108964,7.219685]$. A few sampled delays would leave intervening times unchecked. Here is the bound used for the entire interval.

In one sector write $\chi=M_{mb}/2$ for the four columns represented in the calculation. The Frobenius norm is one. Let $v(x)$ be the operator norm of that sector's interaction at position $x$. With $\mathcal H_f=P+H$ define

```math
 h(s)=\sum_j v(x_j)^2
 \big\|(e^{-isP}\chi)(x_j)\big\|_{\rm F}^2.
```

Free source rotation preserves these norms. Comparing actual evolution from the central time with free evolution by variation of constants and Cauchy–Schwarz bounds the squared Frobenius difference by

```math
 B_{mb}^2=\frac W2 \int_{-W/2}^{W/2} h(s)\,ds .
```

This works on either side of $T$, including backward comparison. The bound on any individual unit source vector is $2B_{mb}$ since the map is $2\chi$. Free propagation does not affect the memory readout.

The nonnegative function $h$ has Fourier degree at most $N-1$ on the ring. For $r=\min(104,N-1)$ the nonnegative trigonometric polynomial

$$
 w(s)=\left[\frac{\cos(\pi s/L)}{\cos(\pi W/(2L))}\right]^{2r}
$$

is at least one on the read interval and has degree $r$. Replace the short integral by the upper bound $`\int_0^L w(s) h(s)\,ds`$. The degree is below $2N$, so the equispaced sum with $2N$ points and weights $L/(2N)$ evaluates this last integral exactly in exact arithmetic. Even samples are shifts by whole sites, odd samples use one additional half-site Fourier translation. This yields upper estimates $\widehat B_{mb}$ with positive summands.

For a fixed middle sector $b$ the two parity branches have equal weights and orthogonal memory labels. Put

$$
 \epsilon_b=\sqrt{(\widehat B_{0b}^2+\widehat B_{1b}^2)/2}.
$$

For tracial input, the change of any parity probability is at most $\epsilon_b$ by the vector-distance bound on trace distance. In recording mode use the mean of the two bounds. For arbitrary source input, the norm of the projected wrong-answer vector changes by at most $2\epsilon_b$. Thus in phase mode the entire-window worst error is bounded by

$$
 \boxed{\big(\sqrt{\lambda_{\max}(E_{\rm wrong,1})}+2\epsilon_1\big)^2.}
$$

Read odd as linked and even as separate. The bound uses the even effect on the link and the odd effect on all separate cases.

## 5. Results, controls and limitations

These are rounded results from [the replay](example.txt) with 405 positions. “Record” and “phase” give odd probabilities at the centre for tracial input. The last column rounds the computed upper estimates **up** for any input and any read in the window.

| Source | Record | Phase | Worst phase error in window |
|---|---:|---:|---:|
| Linked | 0.50000000 | 0.99992008 | 0.0000872 |
| $H_{++}$ | 0.00008680 | 0.00008680 | 0.0000873 |
| $H_{-+}$ | 0.00007305 | 0.00007305 | 0.0000735 |
| $H_{+-}$ | 0.00008680 | 0.00008680 | 0.0000873 |
| $H_{--}$ | 0.00007305 | 0.00007305 | 0.0000735 |

The conservative common report is error below $0.00009$ in this numerical model. A further time-independent perturbation of the specified full generator of norm at most $\delta$ increases the wrong-answer amplitude by at most $6.5\tau\delta$ by variation of constants. For example at $\delta=0.001$, the rounded bound on probability becomes $(\sqrt{0.00009}+6.5\tau\delta)^2<0.00028$. This sensitivity calculation holds the initial state and final measurement fixed.

In recording mode the link gives probabilities near one quarter for each of the four final bit strings on tracial input. On $H_{++}$ almost all mass is on $00,01$. The computed lower bound on the tracial recording contrast across the full interval is 0.49989. Only parity is required for the decision.

Three checks help interpret the figures.

* **Disable the middle action by preparing $|+\rangle$.** At the centre the linked odd probability falls to 0.00007992, close to the 0.00008680 for $H_{++}$. The uninterrupted comparison loses its useful contrast.
* **Give the clock too few positions.** At $N=33$, $\sigma=0.08\tau$, phase scores are about 0.113 and 0.103. The narrow profiles are poorly resolved. The log keeps this failure. With $N=495$ at the main width, both tracial phase scores change by less than $10^{-7}$ relative to $N=405$.
* **Remove the side lobes.** At $N=405$ and the same width the plain Gaussian gives a linked phase error about 0.000438 and a separate $H_{++}$ error about 0.000201 at the centre. The signed profile improves both while requiring larger peak coupling. This comparison fixes width and integrated angle, with no claim of equal peak cost.

The system produces useful information during a finite read window. The clock is periodic, the second memory in phase mode holds no independent record, and a future reset is outside the calculation. The conclusion is specific to the supplied source alternatives and calibrated ports. For the endpoint sectors satisfying [Pair](Pair.md), [Classes](Classes.md) gives the reduction to these cases.

Run `python -B example.py` with NumPy and SciPy. The script prints the parameters, direct checks, controls, record probabilities, and numerical bounds. Synthetic model calculations of this kind do not establish that a physical device follows these generators.
