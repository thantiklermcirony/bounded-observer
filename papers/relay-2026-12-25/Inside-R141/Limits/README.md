# When can two readers omit the schedule?

[Two timing laws](check.py) · [Numbers](check.txt) · [Apparatus](../Carrier/README.md) · [Delay theorem](../Delay/README.md)

The probability that two people have marks to compare and the probability that those marks give the right sign can be very different. Here the readers have no access to the path index. They can each check their own file for blank or nonblank. They do not need a common clock reading to decode. The distribution of inspection times still matters.

## 1. A wide handoff window with bounded hopping

Use the shaped profile $w_j=J\sqrt{(j+1)(n-j)}/n$ and zero diagonal on the even path. Its Hamiltonian is the restriction of $J\sum_i X_i/n$ to permutation-symmetric states of $n$ two-level systems. At weight $j$ the normalized uniform vector has $(n-j)$ possible forward flips per configuration and there are $j+1$ predecessors per next configuration. Normalizing gives the stated coefficient. Exponentiate the independent flips, starting at weight zero. Thus

$$
\Pr_t(j)=\binom nj p^j(1-p)^{n-j},\qquad p=\sin^2(Jt/n).
$$

This is the [perfect-transfer chain](https://arxiv.org/abs/quant-ph/0309131). R139 used a separate clock to apply gates. Here a local excitation and its conversion partners move along the arms, and the path is their reachable configuration graph. Storage modes have the role of [idling a computation](https://arxiv.org/abs/1712.07395). These are designed ingredients. We assume the required matrix elements.

At $Jt/n=\pi/2$ the wave lies at $n$, entirely in recovered pump energy with both marks present. The launch distribution returns at $Jt/n=\pi$. Throughout $\pi/3\le Jt/n\le 2\pi/3$ the mass before $h=4d+5$ is at most the binomial lower tail through $h-1$ at $p=3/4$, by coupling the Bernoulli trials to common uniforms. For $d=2,n=32$ this is below **0.000008**. This answers a single inspection with finite timing tolerance. The clock width is $\pi n/(3J)$, and the duration to peak is $\pi n/(2J)$. Spending more modes is also spending time. The norm of the even hopping operator is $J$.

For twins, two inspections in this window succeed together with probability at least **$1-5\epsilon$** when the tail bound is $\epsilon$. In a conserved label branch let $\psi$ be the state at the first inspection, $P,Q$ the nonblank projections and $U$ the intervening evolution. The first miss has mass at most $\epsilon$. The second miss after a successful first inspection has **unconditional** mass

```math
\|(I-Q)UP\psi\|^2\le(\|(I-Q)U\psi\|+\|(I-P)\psi\|)^2\le4\epsilon.
```

Add these disjoint failure probabilities. The two labels never mix in this design and give identical probabilities for blank files, so resolving the sign at the first look gives the same bound. At $n=32$ the guarantee exceeds 99.996%. The proof includes the disturbance caused by inspecting the file.

## 2. Almost always readable at unscheduled times

Take **flat** links $w_j=J/2$, $J>0$, and zero common diagonal. Suppose the first time is uniform on $[0,T]$ and the delay independently uniform on $[0,U]$. Neither is used in decoding. First take $T,U$ large at each fixed size. Then let $n$ grow at fixed arm length $d$.

Put $M=n+2$. Use site numbers $a=j+1$ on the even path. Its eigenvectors and energies for $`1\le k<M`$ are

$$
\phi_k(a)=\sqrt{2/M}\sin(\pi ka/M),\qquad E_k=J\cos(\pi k/M).
$$

The one-port odd path uses $a=j$ and $K=M-1$ in place of $M$. Write $K=M$ for the even or identical twin path. Long averages from a site $a$ delete products at different energies. The resulting probability at site $b$ is

```math
T^{(K)}_{ab}=\sum_k|\phi_k(a)|^2|\phi_k(b)|^2
=\frac{1+(\mathbf1_{a=b}+\mathbf1_{a+b=K})/2}{K}.
```

Expand the squared sines into cosines and sum the finite geometric series. Only frequencies divisible by $K$ survive a full period. The first nonblank probability is thus $p=1-(\ell+1/2)/M$.

### The effect of actually looking

In the even sector the initial state averaged over the first time is the matrix $2(I-H^2/J^2)/M$, since its eigenvalues are $\phi_k(1)^2$. Keep only the rows and columns with $j\ge\ell$. This gives the unnormalized second input $\rho$ of trace $p$ in either sector before weighting by one half. Put $c=\ell$ on the even or identical path and $c=\ell-1$ on the shorter path. Then $\rho$ on $a=c+1,\ldots,K-1$ has diagonal $1/M$, an extra $1/(2M)$ at the last site and second off-diagonals $-1/(2M)$. Everything else vanishes.

Each real sine eigenvector $v$ of this sector satisfies $v_a v_{a+2}=v_{a+1}^2-v_1^2$. Summing the bands cancels all the interior squares and gives

$$
v^\top\rho v=p v_1^2+(v_{c+1}^2-v_1^2)/M .
$$

Thus after the second average the mass at $b$ is exactly

```math
p T^{(K)}_{1b}+(T^{(K)}_{c+1,b}-T^{(K)}_{1b})/M.
```

The first measurement moves mass $1/(2MK)$ from each endpoint to the cut and its reflection. Usually the right blank region contains one endpoint and one of these two destinations. The change is invisible to that test. On the shortest possible path $n=h$ the even blank region includes **both** destinations. That is the only exceptional size because $h=\ell+r-1$.

### Exact probability of two readable signs

Sum over the first $r$ sites in the even sector and the first $r-1$ in the shorter sector. The joint nonblank masses within each sector before weighting are

$$
C_e=p(1-(r+1/2)/M)-\mathbf1_{n=h}/(2M^2),\qquad
C_o=p(1-(r-1/2)/(M-1)).
$$

Twins give $C_e$. One port gives $(C_e+C_o)/2$. In particular, at all sizes above the minimum, the two availability events for twins are independent in this average despite the change in the state. Both designs approach unit availability as storage increases. With $d=2,n=512$ the calculated rates are **97.1942%** for one port and **97.0996%** for twins. Among those conclusive pairs, the [energy calculation](../Delay/README.md) gives exactly **50%** and **100%** correct respectively in this limit. The split column in the [table](check.txt) is numerical, since the shift changes the eigenvectors.

## 3. A conservative price for finite times

Regardless of the post-measurement state, the infinite-delay conditional probability of a blank right file is at most $2r/M$ in these two designs. No even eigenvector has more weight than that on the first $r$ sites. On the shorter odd path $2(r-1)/(M-1)\le 2r/M$. The event of a blank is invariant under exchange, so the two sectors contribute with their respective weights.

For a unit state with energy coefficients $c_i$, a projector $P$ of rank $m$, simple energies separated by at least $\Delta$ and a uniform interval of length $L$, the absolute error relative to the infinite average is bounded by

$$
\frac{2}{L\Delta}\sum_{i\ne j}|c_i c_j P_{ij}|
\le \frac{2\sqrt m}{L\Delta}.
$$

Use Cauchy–Schwarz and the fact that the squared entries of the projector sum to $m$. For both flat paths take $\Delta=6J/M^2$. The smallest spacing on the even path is $2J\sin(3\pi/(2M))\sin(\pi/(2M))$, and $\sin y\ge 2y/\pi$ on the first quadrant. The shorter path uses $M-1$. Combining these bounds gives

$$
\Pr(\text{both present})\ge 1-\frac{\ell+1/2+2r}{M}-\frac{2\sqrt\ell}{T\Delta}-\frac{2\sqrt r}{U\Delta}.
$$

If the two spectra are disjoint with minimum cross separation $g>0$, then

$$
|\mathbb E(G-B)|\le \frac{2\sqrt{n+1-r}}{Ug}.
$$

Apply the same argument to the cross matrix of the right nonblank projection in the two bases. Its squared entries sum to $n+1-r$ since these sites are present in both sectors. Each input norm is at most one. Divide by twice the conclusive probability to bound departure of conditional accuracy from one half. A very small $g$ can make this a poor laboratory bound. There is no assertion that an unknown delay of ordinary length suffices.
