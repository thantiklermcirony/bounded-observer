# The price of one momentum step

**R159 · A finite contact model · Written proof and synthetic checks**

[Calculation](local.py) · [Transcript](local.txt) · [The local measurement alternative](README.md)

How can two bodies receive opposite steps of momentum without a controller that already knows where they are? Send one body once around a ring. Let it carry a two-state flag. Until it meets the other body, a phase accumulates. Afterwards it stops accumulating. Everyone finishes with the same flag, but the phase remembers the initial separation.

**A sharp limit in this model.** For an arbitrary unknown relative wave, a stationary nearest-neighbour device acting only through contact needs asymptotically at least one ring length in time times spectral half-width to achieve vanishing error. A finite internal clock attains that leading constant. A simpler exact gate costs $\pi/2$ times as much. Even for a single specified plane wave the same leading constant is necessary, including when local control varies in time. The key is to compare the two waves halfway through the operation. These statements refer to control of a quantum state. The last section identifies a separate work requirement.

## 1. The access assumptions

Let two distinguishable bodies have positions $x,y$ on $N\ge3$ cyclic sites. Work at zero total translation label. The relative coordinate is $r=x-y$ modulo $N$, with basis $|r\rangle=N^{-1/2}\sum_y |y+r,y\rangle$. Set $\omega=\exp(2\pi i/N)$. The desired operation is

$$
W|r\rangle=\omega^r|r\rangle.
$$

This raises the first body's translation label by one and lowers the second's by one. No conversion from a translation label to a continuum momentum is assumed. We supply a cyclic order and the same phase increment at every step. We never ask for the kinetic dispersion of the bodies.

The device may carry any finite internal register, initially independent of $r$. A step or Hamiltonian has block entries only at $r'=r,r\pm1$. Apart from blocks whose **starting or ending** coordinate is zero, the blocks depend only on displacement. Thus the apparatus can sense contact and otherwise has the same local rules everywhere. The second body can stay fixed during the operation. All constructions lift to the original pair by moving the first body alone, with the contact rule at $x=y$. They act identically on any extra internal mass label. We assume access to this control Hamiltonian in isolation during the step.

These hypotheses exclude a site-dependent phase ramp supplied by an external field, a distributed array preloaded with a shared coordinate, and extra relative motion of more than one site per step. With such resources the bound need not apply. The output register in the full gate must be independent of the input, so no record of the separation remains in it.

## 2. One reversible sweep

Give the first body a flag initially zero. Define the unitary $J$ by

```math
J|r,b\rangle=|r+1\rangle V_r|b\rangle,\qquad
V_0=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
V_{r\ne0}=\begin{pmatrix}\omega^{-1}&0\\0&1\end{pmatrix}.
```

Each input branch encounters the other body exactly once in $N$ steps. It has $(-r)\bmod N$ steps before that encounter. The phase accumulated is $\omega^r$, so

$$
J^N(|\psi\rangle|0\rangle)=W|\psi\rangle|1\rangle
$$

for every superposition. One way to realize the directed shift in discrete layers is to add an empty second rail. After the local flag operation, swap each right rail at site $x$ with the left rail at $x+1$, then swap the two rails within each cell. The occupied right rail advances and the empty rail returns to its original sector. Repeating this requires a count of the steps.

**Phase accuracy costs something.** If the actual pre-contact factor is $\omega^{-1}e^{-i\delta}$, a branch with $q$ steps before contact acquires the extra factor $e^{-iq\delta}$. Each $q$ from zero through $N-1$ occurs once. The uniform gate error is bounded by $(N-1)|\delta|$ by telescoping powers. For a plane wave the exact probability of the intended label is the squared modulus of the mean of these factors,

$$
\left(\frac{\sin(N\delta/2)}{N\sin(\delta/2)}\right)^2 ,
$$

with value one at removable singularities. Thus even a phase bias of $2\pi/N$ sends all the probability to a different label. One needs independent phase calibration. A clock that counts laps alone cannot establish it.

There is a short proof that the sweep is close to optimal in this discrete model. In a diagonal block of a product of $D$ steps, every contributing path starts and ends at $r$. It cannot touch zero if the cyclic distance to zero is greater than $\lfloor D/2\rfloor$. At all such sites the diagonal block is identical, by translation of the paths and equality of every free block. For odd $N$, if $`D<N-1`$ there are at least two such sites. An exact phase ramp has distinct diagonal values at those sites. This proves $D\ge N-1$ for odd $N$. The construction uses $N$ directed steps. We count each directed step as one step in this argument.

## 3. Exact transfer with no switching during the run

Use an internal age $j=0,\ldots,N$ and a fixed Hamiltonian with forward block from age $j$ to $j+1$

```math
H_{j+1,j}=\frac{g}{N}\sqrt{(j+1)(N-j)}\,J,\qquad g>0.
```

Add the adjoint blocks and set all remaining entries to zero. The time unit has $\hbar=1$. Conjugate by the block diagonal unitary with block $J^j$ at age $j$, using its adjoint on the left. Each $J$ disappears. The resulting real age chain is the restriction of $(g/N)\sum_{i=1}^N X_i$ on $N$ two-state systems to the permutation-symmetric space, with $X_i$ flipping one bit. Indeed between normalized equal sums of the weight-$`j`$ and weight-$`(j+1)`$ strings, counting the $N-j$ flips from each weight-$`j`$ string gives the displayed coefficient. The extreme eigenvectors have every bit in the same $X$ eigenstate. Hence the spectral half-width is $g$.

At $T=\pi N/(2g)$ each bit flips with phase $-i$. Undoing the conjugation gives $(-i)^N J^N$ and a known final age $N$. The construction uses $2(N+1)$ internal flag and age states, plus position. No observation of the meeting time is needed. The output is exact at the specified instant. Waiting indefinitely would reverse the transfer.

## 4. A speed bound on any stationary implementation

Let $\lambda$ be half the spectral width of the full relative-sector control Hamiltonian, including the controller. Subtract its spectral midpoint and divide by $\lambda$ to get $B$ of norm at most one. If $\lambda=0$ only a global phase is possible. Put $t=\lambda T$. For unit initial and final register states $\alpha,\beta$ define the full gate error as the operator norm of

$$
|\psi\rangle\longmapsto
e^{-itB}(|\psi\rangle|\alpha\rangle)-(W|\psi\rangle)|\beta\rangle.
$$

A global phase may be absorbed into $\beta$. Call this error $\epsilon$.

**Polynomial approximation.** At any positive $s$ a polynomial of degree at most $m$ approximates $e^{-itB}$ in operator norm to within

$$
E_m(t,s)=\frac{2\exp(t\sinh s-(m+1)s)}{1-e^{-s}} .
$$

Indeed expand $\exp(-it(w+w^{-1})/2)$ in a Laurent series. On $|w|=e^s$ its modulus is at most $\exp(t\sinh s)$, so the coefficient of $w^j$ for $j\ge0$ is bounded by $\exp(t\sinh s-js)$ by the circle integral. The coefficients at $j$ and $-j$ agree by symmetry. Each $w^j+w^{-j}$ is a degree-$`j`$ polynomial in $(w+w^{-1})/2$ by the two-term recurrence. Truncate on the unit circle and sum the geometric tail. This covers every scalar in $[-1,1]$ and hence every eigenvalue of $B$.

**Full gate.** Every diagonal block of the polynomial is the same on the contiguous arc of $M=N-1-2\lfloor m/2\rfloor$ sites too far for an out-and-back path through contact. When $M\ge2$, choose two of these sites separated by $l=\min(\lfloor N/2\rfloor,M-1)$. The same polynomial block acting on $\alpha$ must approximate two target vectors a distance $2\sin(\pi l/N)$ apart. Thus

$$
\epsilon\ \ge\ \sin(\pi l/N)-E_m(t,s).
$$

For a sequence with $t/N\le c<1$, choose $m=\lfloor c'N\rfloor$ where $`c<c'<1`$. Some fixed sufficiently small $s>0$ gives $`c\sinh s<c's`$, so the tail tends to zero exponentially. The sine term stays positive. Applying this to any such subsequence proves

$$
\epsilon_N\to0\quad\Longrightarrow\quad
\liminf_{N\to\infty}\lambda_N T_N/N\ge1 .
$$

**One specified plane wave.** An experiment starting solely at label $k$ may only need to reach label $k+1$. In this case use the output rows of the polynomial. On the arc of $M=N-1-2m\ge1$ sites too far for any path from contact, the rows give the original plane wave times a common register vector. Elsewhere allow the rows to be completely arbitrary. For any unit register vector the target plane wave at $k+1$ has projection onto this allowed output subspace of norm

$$
C=\sqrt{\frac{N-M}{N}
+\frac{1}{MN}\left(\frac{\sin(\pi M/N)}{\sin(\pi/N)}\right)^2}.
$$

The first part is the freely allowed complement. The second comes from the geometric sum of the relative phases on the arc, divided by the normalization of the full wave and of its restriction there. The polynomial output has norm at most $1+E_m$ and lies in the subspace. The true success probability, even ignoring the final register, is at most $(C+2E_m)^2$ by taking the supremum over target register vectors. The bound is useful when below one. If $`t/N\le c<c'<1/2`$, take the same polynomial construction as before. The arc fraction tends to $1-2c'>0$ and the limiting $C$ is strictly below one since $\sin(\pi a)<\pi a$ for $`0<a\le1`$. Thus success tending to one requires $\liminf \lambda_N T_N/N\ge1/2$. Looking only at the final plane wave leaves a factor of two. The next argument recovers it.

### A sharper result even when the controller can switch

**Propagate the actual input forward and a perfect output backwards. Compare them at the midpoint.** The two histories must meet there if the preparation is successful. This gives the full leading constant even if the target is one known wave and the controller can vary its local Hamiltonian in time.

Allow a piecewise continuous Hermitian $H(\tau)$ satisfying the same range and contact restrictions at every instant, acting on a fixed finite register for each $N$. Subtract its instantaneous spectral midpoint, absorbing a global phase. Let $`\lambda(\tau)=\|H(\tau)\|`$ and $`L=\int_0^T\lambda(\tau)\,d\tau`$. Split the run at half this integrated cost. A stationary Hamiltonian gives $L=\lambda T$. The hardware generating a time-dependent control need not be charged anything beyond this cost for the lower bound.

**Free comparison.** At each time extend the contact-free blocks to the whole ring, giving a translation-invariant $F(\tau)$. On a plane wave of phase $\theta$ its register matrix is $D+O(\theta)$, the sum of on-site and hopping contributions. This extension satisfies

```math
\|F(\tau)\|\le b_N\lambda(\tau),\qquad b_N=1/\cos(\pi/N).
```

Indeed compress $H$ to the normalized envelope $\sqrt{2/N}\sin(\pi j/N)e^{ij\theta}$ on the open path $1,\ldots,N-1$. Its overlap with the one-site shift, apart from the phase, is $c=\cos(\pi/N)$ by the sine addition formula and zero boundary values. Alternating signs reverse this overlap. Thus both $D+cO$ and $D-cO$ have norm at most $\lambda$, since neither compression sees contact. Combining them with weights $(1+1/c)/2$ and $(1-1/c)/2$ proves the bound. This is exactly the short-packet construction in the [main paper](README.md).

**Propagation from contact.** Let $f(r)=\max(0,\mathrm{dist}(r,0)-1)$ in cyclic steps. In a potentially nonzero block of $H$ the difference in $f$ is zero or $\pm1$. With $s>0$, write $G=e^{sf}He^{-sf}$ and $V=e^{i\pi f/2}$. Checking those three differences gives

$$
\frac{G-G^\dagger}{2}=\sinh(s)\frac{VHV^\dagger-V^\dagger HV}{2i}.
$$

The right side has norm at most $\sinh(s)\lambda$. Differentiate the squared norm of a vector evolving under $-iG$. It grows at rate at most $2\sinh(s)\lambda$ times itself. Thus the norm of the propagator conjugated by $e^{sf}$ is at most $\exp(\sinh(s)\int\lambda)$ on any subinterval. The same argument applies backwards.

The free evolution of a normalized plane wave preserves its label and has a unit register vector independent of site. The difference $H-F$ has both row and column support in the three sites $0,1,N-1$. Applied to the free wave, it has norm at most $(1+b_N)\lambda\sqrt{3/N}$. Its weighted norm is the same because $f=0$ there. By the time-dependent Duhamel identity, the difference between the true and free wave at the midpoint on the arc $f\ge m$, for integer $m\ge1$, is bounded by

```math
E=(1+b_N)\sqrt{3/N}\, e^{-sm}
\frac{\exp((L/2)\sinh s)-1}{\sinh s}.
```

To see this, integrate each source at time $\tau$ times the weighted propagation bound for the remaining half-run cost, then multiply by $e^{-sm}$ to return to the original norm on the arc. The integral uses $`\lambda\,d\tau`$ as the cost element.

**The two halves.** Start the first half with the specified input $|k,\alpha\rangle$. Start the other half with any target $|k+1,\beta\rangle$ and run it in reverse. The norm of their difference at the meeting point equals the final vector error by unitarity. On the arc of $M=N-1-2m\ge1$ sites, the two corresponding free waves have squared norm $M/N$ each. The modulus of their overlap there is at most $\sin(\pi M/N)/(N\sin(\pi/N))$ by summing a geometric progression. Therefore the final vector error is at least

$$
d=\max\left(0,\ \sqrt{\frac2N\left(M-\frac{\sin(\pi M/N)}{\sin(\pi/N)}\right)}-2E\right).
$$

Maximizing the absolute overlap with $|k+1,\beta\rangle$ over all unit register vectors gives $\sqrt P$, where $P$ is the probability of the desired label with all register outcomes retained. A global phase is free. The minimum squared vector error is $2-2\sqrt P$, so $P\le(1-d^2/2)^2$.

For $L/N\to c_0<1$, choose $`c_0<c_1<1`$, $m=\lfloor c_1N/2\rfloor$ and small fixed $s>0$ with $`c_0\sinh s<c_1 s`$. The error $E$ vanishes exponentially. Let $c_1$ decrease towards $c_0$ after taking the large-ring limit. The result is

$$
\limsup P_N\le\left(c_0+\frac{\sin(\pi c_0)}{\pi}\right)^2<1.
$$

In particular $\liminf L_N/N\ge1$ is necessary for success tending to one, even for **one** input label. The upper construction below supplies sufficiency at the leading constant. No postselection on a rare register outcome is allowed.

## 5. Attaining the full-gate speed limit with a finite readout window

We now remove the factor $\pi/2$ in section 3 at the price of a controllable error. Use an integer $L\ge3$ and ages from $-2L-2$ to $N+3L+2$. Let $J_j=J$ for $`0\le j<N`$ and $J_j=I$ otherwise. Take forward blocks $igJ_j/2$, add their adjoints and leave every diagonal block zero. Conjugating as before, now with blocks $J^{\min(N,\max(0,j))}$, gives the free age chain. Its norm is at most $g$ by the sum of its two shift terms. In units $\tau=gT$ the free equation is

$$
\dot\phi_j=(\phi_{j-1}-\phi_{j+1})/2 .
$$

Start the clock with the following envelope at $\tau=0$. Use its translated profiles as trial solutions,

```math
p_j(\tau)=\frac{8}{\sqrt{35L}}f\left(\frac{j+L+1-\tau}{L}\right),
\qquad f(a)=
\begin{cases}
\cos^4(\pi a/2)& |a|\le1,\\
0 & |a|>1 .
\end{cases}
```

For $0\le\tau\le N+3L+2$ the entire profile lies within the age range, with a zero margin at the ends. Its norm is one even at fractional shifts. Over $2L$ consecutive sites the squared cosine envelope $\cos^8(\pi a/2)$ has constant Fourier coefficient $35/128$ and harmonics up to order four, which sum to zero because $2L>4$. Endpoints of the support contribute zero.

The envelope is three times continuously differentiable and $\sup |f'''|\le3\pi^3/2$ by expanding $\cos^4$ into two cosines and a constant. The centered difference on a mesh of size $1/L$ differs from its first-order term by at most $\sup|f'''|/(6L^3)$ before normalization. The residual is supported on at most $2L+3$ sites. Unitary propagation of that residual, integrated over elapsed time, gives the vector error bound

```math
\|\phi(\tau)-p(\tau)\|\le
\tau\frac{8\sqrt{2L+3}}{\sqrt{35L}}\frac{\pi^3}{4L^3}.
```

Initially all occupied ages are below zero. For $N+2L+2\le\tau\le N+3L+2$ every nonzero trial amplitude has passed all $N$ active edges. Undoing the conjugation therefore applies $J^N$ to the whole trial state, with the displayed error valid uniformly over input waves. The output clock profile may move during this interval but is independent of the input. Any readout confined to the pair can ignore it.

For $L=\lceil\sqrt{N}\rceil$ and large $N$ the error tends to zero as $O(N^{-1/2})$ and $\lambda T\le N+3L+2$. Together with section 4 this proves that the optimal leading constant for the full gate is one. The number of internal age states grows linearly in the ring size. A controller with fixed internal dimension might pay a higher price.

## 6. Who pays for the change of energy?

A stationary control Hamiltonian conserves its own energy. The constructions above assume that this Hamiltonian governs the run. They do not show how to conserve the independently specified free energy of the bodies while kicking them. A separate obstruction is visible even before imposing spatial locality.

Suppose the net gate is required to conserve the sum of the free energy of the pair and the energy of a work register. Assume both endpoints have no interaction term. For initial energy eigenstates labelled by $a$, let $\Delta_a$ be the pair's energy change under the ideal kick. If the work register starts in one common state and ends exactly in another common state, every $\Delta_a$ must equal the same negative change in the register's energy. This follows just by taking expectations. On a complete cyclic shift of an energy table the increments sum to zero, so each must vanish. Even a single step in the three-level square-root example has a problem. At the first step each energy increments by $\sqrt{m_j^2+\rho}-m_j$ plus a common spectator change. The first term decreases strictly with positive $m_j$.

More generally let the conserved sum have spectral half-width $w$ and let each normalized output vector be within $\eta$ of its ideal product with the same register state. Subtracting the spectral midpoint and bounding the change of each expectation by $2w\eta$ gives

$$
4w\eta\ \ge\ \max_a\Delta_a-\min_a\Delta_a .
$$

For the two synthetic fits of R158 this implies the conservative lower bounds $w\eta\ge0.01405$ and $w\eta\ge0.03176$ in rest-gap units. A broad work reservoir or a changed operation can alter the comparison. Any branch-dependent record left in a work source must be included in a subsequent interference test.

**What remains.** Local contact dynamics can imprint a common translation step on all internal labels without using their energy law. The cost is time, controller states, and access to specified couplings. Achieving the same precision while including the physical work source, free motion, preparation and recycling is a further requirement. Discrete labels still allow continuum aliases. The [numerical replay](local.txt) checks finite examples. The speed limit and its asymptotic attainment are written mathematical results for the stated model.
