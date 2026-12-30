# Can a detector write a record through neighboring interactions?

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Written proof for review**

[Main](Main.md) · [Chain check](chain.py) · [Results](chain.txt) · [Second reader](Relay.md)

Prepare a row of two-state sites with a single excitation at the first site. The port controls whether the excitation can leave that site. A later observer needs to check only whether the first site is still occupied. Once released, the excitation can keep moving down the row even if the port changes back.

The construction keeps the two error bounds in [Main](Main.md), including the disturbance from any finite number of ideal late readings. It uses a supplied path of interactions. The strength of the interaction at the first bond grows with detector size. All statements about the detector's spectral width, gap and ground state refer to its **fixed one-excitation sector**.

## 1 · Why change the implementation?

The multiple-flag embedding in Main uses two strings, all blank and all lit. A term acting on fewer than all of the flag qubits has zero matrix element between those strings because some untouched qubit has orthogonal states on the two sides. A sum of such terms that preserves the exact encoded space cannot take a blank record to a lit one through that space. This leaves open implementations using intermediate states or a different encoding.

Here one boundary site stores the readable flag. Many readers may inspect it in succession. Making additional permanent copies has its own cost. The [second reader](Relay.md) treats a further interaction.

## 2 · From a spectral measure to a row of sites

Use $M\ge2$, $m=2M-1$, and a positive gap parameter $a$. The energies $\omega_j=a+\pi j$ for $`0\le j<m`$ have the triangular weights $p_j$ of Main. Let $J$ be a real symmetric tridiagonal matrix with that spectrum and weights at its first basis vector $u=e_0$.

For existence, use real functions on the $m$ energy values, with inner product weighted by $p_j$. Orthonormalize the polynomials $1,x,\ldots,x^{m-1}$ with positive leading coefficients. They are independent since the energies are distinct and every weight is positive. Multiplication by $x$ in this basis gives $J$. It is symmetric, and applying it to a degree-$`k`$ polynomial raises degree by at most one. This gives the tridiagonal form. The first basis function is the constant one, so for any function $g$ on the spectrum
$$
 \langle u|g(J)|u\rangle=\sum_j p_j g(\omega_j).
$$
Orthogonal-polynomial representations of spectral data by chains have a substantial history. [Chin, Rivas, Huelga and Plenio](https://arxiv.org/abs/1006.4507) give a related transformation for system-reservoir Hamiltonians. Here the spectral measure is finite and we also control which boundary terms act.

Define
$$
 P=|u\rangle\langle u|,\qquad Q=I-P,\qquad
 C_-=J,\qquad C_+=QJQ .
$$
The plus generator is obtained by setting the first row and column to zero. The rest of the path evolves under the same terms in both sectors. This changes the plus dynamics used in Main. In particular the period of evolution after the port returns to plus now matters.

On the one-excitation space, $aI\le J\le(a+2\pi(M-1))I$, so
$$
 aQ\le QJQ\le(a+2\pi(M-1))Q .
$$
Thus the detector with its port has the unique zero-energy vector $|+,u\rangle$, gap at least $a$ and width $a+2\pi(M-1)$ in this sector. The initial site is occupied in $u$. The event called lit is $Q$, meaning that site zero is empty.

## 3 · What the interaction costs

Write $d_i=J_{ii}$ and $b_i=J_{i,i+1}$. For site $i$ put $s_i=|0\rangle_i\langle1|$, $n_i=s_i^\dagger s_i$ and $h_i=s_i^\dagger s_{i+1}+s_{i+1}^\dagger s_i$. With $\Pi_-=|-\rangle\langle-|$ on the port, take
$$
 C_{\rm spins}
 =
 \Pi_-\otimes(d_0 n_0+b_0 h_0)
 + I_{\rm port}\otimes
 \left(\sum_{i=1}^{m-1}d_i n_i+\sum_{i=1}^{m-2}b_i h_i\right).
$$
Each term conserves the number $\sum_i n_i$. In the basis of a single excitation at site $i$, the operators $n_i$ and $h_i$ act as a diagonal projector and a hop across bond $i,i+1$. The displayed Hamiltonian therefore restricts exactly to $C_\pm$ above. Flips of the port, the closed interaction on port and private system, and a projective inspection of $n_0$ preserve this sector. No gap or uniqueness of a ground state is asserted for other excitation sectors or for the complete spin space.

Along the ordered row consisting of the port, site zero, site one and the remaining sites, the largest term uses **three consecutive sites**. It is the port-controlled hop across the first bond. Grouping the port and site zero into one four-dimensional site gives only single-site and neighboring pair terms. This grouping changes the elementary site dimension. It does not implement the controlled hop using only pair terms on the original two-state sites.

The full spin and port space has dimension $2^{m+1}$, and the occupied sector including the port has dimension $2m$. Neither count includes the private source, transcript bits or a second reader. The direct boundary read uses one spin. From the first and second moments at $u$,
$$
 d_0=a+\pi(M-1),\qquad
 |b_0|^2=\langle u|J^2|u\rangle-d_0^2
 =\pi^2(M^2-1)/6 .
$$
All site energies are at most $a+2\pi(M-1)$ in magnitude. Every bond strength is at most $\pi(M-1)$ by subtracting the spectral midpoint before bounding an off-diagonal entry. In particular for $a=M$ the maximum term strength grows linearly with $M$. Achieving a shorter response in the same duration uses stronger couplings. The path and the coefficients are inputs to this model. No spatial metric or physical law of interaction is inferred from the construction.

## 4 · The same bounds for late readings

Use the [fresh and closed models](Main.md) with duration one and $`0<T\le1`$. Let $L$ be the joint probability of an event by $T$ and any blank reading. Let $F$ be the probability of any lit reading on the closed device. For every nonempty finite list of inspection times in $[T,1]$,
$$
 \boxed{L\le\frac{2\lambda(1+3\pi)}M,\qquad
 F\le\frac{2(4+2\pi^2)K^2(1+K)}a .}
$$
One may cap each bound at one.

**Fresh source.** Fix a Poisson history with first event $t_1\le T$, write $t_2=\infty$ if there is no second event, and put $x=\min(t_2,T)-t_1$. From $t_1+x$ onward use $s=t-t_1$, the **elapsed time since the first flip**, including all subsequent plus intervals. Center both generators by the same scalar $\mu=a+\pi(M-1)$. In this gauge they are
$$
 D=J-\mu I,\qquad QDQ-\mu P
$$
in the minus and plus sectors respectively. Put
$$
 \theta(s)=e^{-iDs}u,\quad v(s)=Q\theta(s),\quad
 f(s)=\langle u|\theta(s)\rangle
 =\left(\frac{\sin(M\pi s/2)}{M\sin(\pi s/2)}\right)^2 .
$$
The first minus interval is uninterrupted up to elapsed time $x$. There the pointer equals $\theta(x)$ up to a scalar phase, so the initial comparison error is $|f(x)|$. Since $Pv=0$, the two differential residuals are

```math
 \begin{aligned}
 (i\partial_s-D)v &= QDP\theta-PDQ\theta,\\
 (i\partial_s-QDQ+\mu P)v &= QDP\theta.
 \end{aligned}
```

Here $PDP=0$ by centering at the mean, hence $`\|PDQ\theta\|=|f'|`$. Both residuals have norm at most $\pi(M-1)|f|+|f'|$. For $Mx\ge1$ and $x\le s\le1$, the sine ratio estimate in Main bounds this by $3\pi/(Ms^2)$.

Every inspection can be represented by a unitary copying the site outcome into a new bit. The comparison vector always writes lit. A flip changes only the common sign, and a copy preserves the distance between vectors. Between such operations the norm error grows by at most the integral of the residual. Since $s$ now advances at unit speed in both sectors, the total error is at most

```math
 |f(x)|+\int_x^1\frac{3\pi}{Ms^2}\,ds\le\frac{1+3\pi}{Mx}.
```

The comparison has no projection onto any transcript containing a blank. Squaring the bound, capping it at one and integrating against the subdensity $\lambda e^{-\lambda x}$ on $[0,T]$ gives the claimed $L$. The trivial cap covers $Mx<1$. The proof includes the effect of earlier reads on later ones.

**Closed source.** The [false alarm bound](Closed.md) requires the plus generator to annihilate $u$. Its forced minus equation depends on the same spectral distribution at $u$ as before. Both properties hold exactly. Its dispersion constant $2/\pi^2$ therefore gives the displayed $F$. For a single read the sector gap and conservation argument also give $F\le4K^2/a^2$. These results still allow a finite schedule selected from previous outcomes alone, by following the branch of all successes up to the first failure.

## 5 · The leading miss at one reading

The expansion into scalar plus evolutions in [First](First.md) needs a replacement for this chain. Write $J_{\rm miss}$ for the joint probability of at least one flip and a blank at the first read at $T$. The one- and two-event contributions are unchanged because $C_+u=0$. We show that for this triangular spectrum
$$
 J_{\rm miss}=
 \frac{2\lambda e^{-\lambda T}(1+\lambda T)}{3M}
 +O_{\lambda,T}(M^{-3/2}).
$$

Condition on the ordered times of $n\ge3$ events through $T$. There are $j=\lceil n/2\rceil\ge2$ minus intervals. Call their first and last lengths $y_1,y_j$. Eliminate the initial plus length in the simplex of interval lengths. The density is $e^{-\lambda T}\lambda^n$ with respect to the remaining $n$ lengths. The initial plus interval fixes $u$ regardless of its duration.

* For $y_1\ge M^{-1/2}$ the comparison in Section 4 bounds the blank probability by $(1+3\pi)^2/(M y_1)^2$. Integration in $y_1$ costs at most $(1+3\pi)^2 M^{-3/2}$, with the other lengths contributing volume at most $T^{n-1}/(n-1)!$.
* For $`y_1<M^{-1/2}`$ fix the lengths other than $y_j$. The incoming unit vector $w$ at the last minus interval is independent of $y_j$, since the changing initial plus duration has no effect. Any terminal plus evolution preserves the ready amplitude. Extend the integral in $y_j$ to a full period of length two to get
$$
 \int_0^2|\langle u|e^{-iJy}w\rangle|^2dy
 =2\sum_k p_k|\langle k|w\rangle|^2\le2/M ,
$$
where $|k\rangle$ are energy eigenvectors. This follows by orthogonality of the frequencies. Integrating the short first length contributes at most $M^{-1/2}$ and the remaining volume is at most $T^{n-2}/(n-2)!$.

Summing both bounds over $n\ge3$ with the density above gives $O_{\lambda,T}(M^{-3/2})$. The first two counts give the displayed leading term as in Section 6 of First. This proof concerns the actual chain with the boundary switch.

## 6 · Can a chain also reach the best first-reading constant?

Yes, if the spectrum may be tailored to $T$. This extension concerns a **single reading**. Its modified weights and shorter period have no claim to the simultaneous false-alarm and later-reading bounds of Section 4.

Use the level cap $m$ and width cap $B$ of First, and let both grow. Set

```math
 r=\min\{m,\lfloor BT/\pi\rfloor+1\},\qquad
 b=\min\left\{\frac{B}{r-1},\frac{2\pi}{T(1+r^{-1/3})}\right\},
 \qquad \mathcal T=2\pi/b .
```

Then $T(1+r^{-1/3})\le\mathcal T\le2T$. On $r$ levels $a+jb$, use the convolution of two uniform weight lists of lengths $\ell=\lfloor r^{9/10}\rfloor$ and $k=r+1-\ell$. Both grow and $k\sim r$. This choice spreads the weights almost uniformly while reducing the return at long delays. Build $J$ by Section 2 with these weights. The centered return is $f=g_k g_\ell$, where
$$
 g_q(s)=\frac{\sin(q\pi s/\mathcal T)}{q\sin(\pi s/\mathcal T)}.
$$
Every weight is at most $1/k$. Orthogonality and reflection in a period give $\int_0^{\mathcal T/2}|f|^2\le\mathcal T/(2k)$. For $\mathcal T/2\le s\le T$, use $|g_\ell|\le1$ and $|g_k|\le\mathcal T/[2k(\mathcal T-s)]$. The remaining integral is at most $\mathcal T^2/[4k^2(\mathcal T-T)]=O_T(r^{-5/3})$. Therefore one and two events together contribute at most
$$
 (1+o(1))\lambda e^{-\lambda T}(1+\lambda T)\frac{\mathcal T}{2r}.
$$

To bound $n\ge3$ split as in Section 5, now at $y_1=T r^{-1/3}$. The short side costs $O_T(r^{-4/3})$ before the remaining simplex volume, since the last interval integral is bounded by $\mathcal T/k$. On the long side let $z=\min(s,\mathcal T-s)$ for $y_1\le s\le T$. Then $z\ge T r^{-1/3}$. The sine ratio and its derivative give $|g_q|\le\mathcal T/(2qz)$ and $|g_q'|=O_T(1/z)$ for $q=k,\ell$, since $qz$ grows uniformly. Consequently
$$
 |f|=O_T(1/(k\ell z^2)),\qquad
 |f'|=O_T(1/(\ell z^2)).
$$
The centered bandwidth gives $`\|D\|=O_T(k)`$. Section 4 thus bounds the residual by $O_T(1/(\ell z^2))$ throughout both signs. Integrating up to $T$ costs $O_T(r^{1/3}/\ell)$, since the reciprocal-square integral at each end is at most $r^{1/3}/T$. The initial discrepancy $|f(y_1)|$ is smaller in order. Squaring gives $O_T(r^{-17/15})=o(1/r)$ uniformly in the number of flips. Summing the volumes and Poisson weights leaves the entire higher-count contribution $o(1/r)$.

Finally $`\mathcal T/(2r)\sim\max\{\pi/B,T/(2m)\}`$ as in First. The universal lower bound there applies to these chains as well, so the local construction reaches the same joint leading constant under the stated resource convention. The width cap here is on the minus band and the level cap is on the pointer sector. The proof makes no assertion that the coefficients can be chosen without knowing the inspection time.

## 7 · Numerical scope

The [chain check](chain.py) verifies three full spin embeddings including the boundary read and port flip. It also tests 48 specified histories and schedules, integrates the two sign densities for Poisson flips and evaluates the all-blank branch for a sample closed coupling. The [results](chain.txt) use the triangular weights. At $T=0.7$, unit rate and $M=a=24$, the joint miss is about $0.02357$ for one inspection and $0.02531$ for nine. The latter experiment includes the disturbance from the first eight reads.

The numerical examples are synthetic. The first-reading construction in Section 6 is a separate written asymptotic argument. Neither calculation establishes physical feasibility of the required coupling strengths, a source impervious to the detector, or the assumed graph of neighbors.
