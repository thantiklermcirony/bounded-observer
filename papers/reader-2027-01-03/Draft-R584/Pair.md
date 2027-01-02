# A local test for a two-body world

**Bounded Observer R584 · Dimension-independent obstruction on paper**  
[Exact compatibility](Network.md) · [Response bounds](Persistence.md) · [Finite fee](Clipping.md) · [Calculation](pair.py) · [Results](pair.txt)

Suppose each member of a finite collection of qubits is tested as a port. Even if there are arbitrarily many weak interactions per site, a two-body Hamiltonian cannot make the **mean** shortfall from the best tilted devices tend to zero. In this result the contact work tests suffice. No unrestricted global work test is needed.

There are two physical reasons. At a single contact the second and fourth moments of the coupling already rule out the longer ideal ladders. With two ladder levels, near equality picks out one physical neighbor. The best tilted device requires this neighbor to cost more to load. Testing the same pair from the other end reverses the requirement.

## 1. Statement

Use a finite menu of target specifications from [Pressure](Pressure.md) with prices strictly above onset. A specification fixes $r_i\in(0,1)$, $m_i\ge2$, $D_i\ge2$, $T_i>0$, the price $\lambda_i$ and either the exact cutoff or a fixed fee with the strict margin in [Clipping](Clipping.md), including its numerical example. For each specification write $\Gamma_i$ for the optimal return, $y_i,a_i$ for the optimal width times delay and tilt. Thus $`0<a_i<1/2`$.

Consider any finite number $n$ of qubits and one Hamiltonian $H$ in angular units containing terms on at most two qubits. There is no geometry, degree bound or unlisted interior. The stationary state is the product of the specified binary preparations, with occupation $q_i=r_i/(1+r_i)$. Each port meets its specification's assumptions, including the work hypothesis at that port. With $C_i$ the **angular** loaded-minus-empty mean increment, let

```math
 \epsilon_i=\Gamma_i-\lambda_i p_i+T_i C_i+H_{{\rm fee},i}\,s_{D_i}^{(i)} .
```

The last term is zero for the exact cutoff. The result is

$$
 \boxed{\inf_{n,H,\ {\rm assignments}}\ \frac1n\sum_i\epsilon_i>0 .}
$$

The menu is held fixed. The proof gives explicit intermediate tests and a positive gap in terms of a one-port accuracy threshold. It does not give an optimized numerical gap in service credits.

## 2. A two-body invariant at a single site

Use $G_i=|1\rangle\langle0|$ and $n_i=G_iG_i^\dagger$. Stationarity means $H$ commutes with $\sum_i(-\log r_i)n_i$. In the basis of products of identity, number, raising and lowering matrices each term has a definite label shift. Nonzero shifts vanish. Thus, apart from its diagonal, $H$ contains only exchanges $c_{ij}G_i^\dagger G_j$ between sites with equal odds, with $c_{ji}=\overline{c_{ij}}$. Define

$$
 J_i=H_{01}^{(i)}=\sum_{j\ne i}c_{ij}G_j,\quad
 R_i^2=\sum_{j\ne i}|c_{ij}|^2,\quad s=1-q_i .
$$

Here $J_i$ is a block of the generator, rather than a one-wait success amplitude. Use the product expectation on all other qubits, denoted by brackets. Then

$$
 M_2=\langle J_i^\dagger J_i\rangle=sR_i^2,\qquad
 M_4=\langle(J_i^\dagger J_i)^2\rangle=sR_i^4=M_2^2/s .
$$

Indeed, the repeated-index contributions to $M_4$ sum to $s\sum_j |c_{ij}|^4$. For each ordered pair of distinct indices the direct contraction contributes $s^2|c_{ij}c_{ik}|^2$ and the reversed order contributes $s q_i|c_{ij}c_{ik}|^2$. These exhaust the terms since each site must be raised and lowered equally many times. A different fourth-order expression tests how many neighbors participate,

```math
 \langle (J_i^2)^\dagger J_i^2\rangle
 =4s^2\sum_{j<k}|c_{ij}c_{ik}|^2 .
```

This distinction matters. The reversed contraction cannot be dropped from the first fourth moment.

## 3. What local near equality supplies

Suppress $i$ on the local quantities. Put $w=y_i/T_i$, $a=a_i$, $\beta=w\sqrt{a(1-a)}$, $`g_*=(m_i-1)w`$, $K=(1-r^{D_i-1})/(1-r^{D_i})$. Use the visible algebra at this port as in [Persistence, sections 3–5](Persistence.md) and [Clipping, section 4](Clipping.md). For each total label let $l_z,h_z$ be the energy endpoints in angular units, $w_z=h_z-l_z$, $W=\max w_z$ and $g_z=l_{z+1}-h_z$ at hidden label $z$. Put

$$
 O=H_{11}-l_{z+1},\qquad E=h_z-H_{00},\qquad 0\le O,E\le W I
$$

within the visible blocks. The separate silent generator is omitted. It cancels in the diagonal difference and commutes with $J$. All estimates below involving only visible operators can therefore be calculated after tracing out these multiplicities, including their probability weights. In particular the generator moments in section 2 are unchanged. Write $\sigma$ for this reduced hidden state, and $`\|B\|_{\sigma,1}=\|B\sigma\|_1`$. Scalar traces and norms in this section and the next are in these blocks.

The local estimates give $W\to w$ and a hidden partial isometry $V$ with $\sigma V=rV\sigma$, $X=V^\dagger V$, $Y=VV^\dagger$. As $\epsilon_i\to0$,

```math
 \begin{aligned}
 k&=\langle X\rangle=K+O(\epsilon_i),\\
 d_J&=\|J-\beta V\|_{\sigma,1},\quad
 d_g=\langle |g_z-g_*|\rangle,\quad d_w=\langle X|w_{z+1}-w|\rangle,\\
 d_O&=\|O-aw X\|_{\sigma,1},\qquad
 d_E=\|E-aw Y\|_{\sigma,1}.
 \end{aligned}
```

All five $d$ quantities are $O(\sqrt{\epsilon_i})$. These are compressions of the weighted generator estimate and its gap and width bounds, rescaled by $T_i$. For $D_i=2$ we also have $e_V=\langle(V^2)^\dagger V^2\rangle=O(\epsilon_i)$ by the auxiliary contraction estimate. None of this requires assuming the port is literally a physical pair.

Put $L=W/2$. Then $`\|J\|\le L`$ by subtracting the spectral midpoint in each total label before taking the off-diagonal block. Let $\nu=(L+\beta)d_J$. We have

```math
 \|J^\dagger J-\beta^2 X\|_{\sigma,1}\le\nu,\qquad
 \|JJ^\dagger-\beta^2 Y\|_{\sigma,1}\le r\nu .
```

For the first, expand with one error factor at a time and take adjoints when needed. The same-label products commute with $\sigma$. For the second, moving $\sigma$ through a raising factor brings a factor $r$. For example $`\|(J-\beta V)^\dagger\sigma\|_1=r d_J`$.

Consequently $|M_2-\beta^2 K|\le b_2=\nu+\beta^2|k-K|$ and $|M_4-\beta^4 K|\le b_4=(L^2+\beta^2)\nu+\beta^4|k-K|$. The two-body identity now gives

$$
 \beta^4 K(K/s-1)\le b_4+(M_2+\beta^2 K)b_2/s .
$$

For $D_i>2$, $K>s=1/(1+r)$. The left side is a fixed positive number and the right side tends to zero. **Even one such site** must fall short by a positive amount.

## 4. A dominant partner with a different loading cost

Suppose $D_i=2$. Define $`u=g_*+aw`$ and $`v=g_*+(1-a)w`$. Here $v-u=(1-2a)w>0$. First,

```math
 \begin{aligned}
 d_{\rm diag}&=d_g+d_O+d_E+aw\sqrt{1-(1+r)k+2r e_V},\\
 \langle |H_{11}-H_{00}-uI|\rangle&\le d_{\rm diag}.
 \end{aligned}
```

Indeed $H_{11}-H_{00}=g_z+O+E$, $\langle XY\rangle=r e_V$ by the shift, and the radicand is $\langle (X+Y-I)^2\rangle$. In particular $|C_i-u|\le d_{\rm diag}$.

Next $\langle (J^2)^\dagger J^2\rangle=r^{-1}\langle (J^\dagger J)(JJ^\dagger)\rangle$. Replacing each product in turn by its projection gives the upper bound $\beta^4 e_V+(L^2/r+\beta^2)\nu$. Take a neighbor $j$ with largest $|c_{ij}|$. For small loss $R_i^2\to\beta^2>0$, and

$$
 R_i^2-|c_{ij}|^2\le
 \frac{\beta^4 e_V+(L^2/r+\beta^2)\nu}{2s^2 R_i^2}.
$$

This follows from section 2 and $\sum_k|c_{ik}|^4\le|c_{ij}|^2R_i^2$. Thus $|c_{ij}|\to\beta$ and the other entries have vanishing squared sum. The proof applies to any link bounded below in magnitude on a sequence of such ports, since eventually it must be the dominant one.

**A local commutator.** Put $Q=H_{00}^{(i)}$, $L'=\max(W,w)$ and

$$
 d_{\rm comm}=L d_g+2L'd_J+\beta d_w+
 (\beta/r+L)d_E+aw(d_J+\beta\sqrt{r e_V}).
$$

Then

```math
 \|[Q,J]-vJ\|_{\sigma,1}\le d_{\rm comm}.
```

To see this, use the exact identity

```math
 [Q,J]-vJ=J(g_z-g_*)+J(w_{z+1}-w)-(E-aw I)J+JE .
```

The first term costs $L d_g$. Replace $J$ by $\beta V$ in the next two terms for a total error at most $2L'd_J$. The width costs $\beta d_w$ since $V$ has input support $X$. Since $YV=V$ the other cost is at most $\beta d_E/r$ using $V\sigma=r^{-1}\sigma V$. In the last term replace $E$ by $awY$ at cost $L d_E$ and use $`\|JY\|_{\sigma,1}\le d_J+\beta\sqrt{\langle XY\rangle}`$. This avoids multiplying a small error by the possibly very large silent energy.

**Return to the physical sites.** The last norm is also the full hidden weighted norm, even for testing against a physical operator outside the visible algebra. Indeed the true $Q$ commutes with the full hidden state and the true $J$ has weight shift $r$. Hence for $B=[Q,J]-vJ$, $B^\dagger B$ commutes with the full state and $`\|B\sigma_{\rm full}\|_1=\mathrm{tr}\,\sigma_{\rm full}|B|`$. Both $B$ and $|B|$ are visible since the silent term commutes with $J$. This expectation agrees with the reduced one. The same reasoning applies to the diagonal difference.

Let $C_j^{(0)}$ be the mean increment at neighbor $j$ with port $i$ fixed empty. Because the mixed discrete difference of the diagonal energy commutes in order, $C_j-C_j^{(0)}$ is $q_i$ times the difference between the means of $H_{11}^{(i)}-H_{00}^{(i)}$ conditioned on $n_j=1$ and $n_j=0$. The sites have identical occupations $q=q_i=q_j$. Since $q\le1-q$, the absolute value of that expression is at most $d_{\rm diag}$ by subtracting $u$ in both means.

Project the commutator onto the physical $G_j$ in the product expectation. Direct expansion gives

$$
 \langle G_j^\dagger([Q,J]-vJ)\rangle
 =s c_{ij}(C_j^{(0)}-v)
   +s(1-2q)\sum_{k\ne i,j}c_{ik}c_{kj}.
$$

Only the diagonal of $Q$ contributes for the input $G_j$. For input $G_k$ with $k\ne j$ only $G_k^\dagger G_j$ in $Q$ can contribute, through $[G_k^\dagger,G_k]=I-2n_k$. Cauchy–Schwarz gives the explicit test

$$
 \boxed{|C_j-v|\le d_{\rm diag}+
 \frac{d_{\rm comm}}{s|c_{ij}|}
 +\frac{(1-2q)R_j\sqrt{R_i^2-|c_{ij}|^2}}{|c_{ij}|}.}
$$

No division by the number of qubits occurs. In particular if $j$ also approaches its own optimum, $R_j$ stays bounded. The error tends to zero. The same link is dominant as viewed from $j$, so reversing the argument predicts $C_i-v_j\to0$ as well. But $C_i-u_i,C_j-u_j\to0$ and $(v_i-u_i)+(v_j-u_j)>0$. This is impossible for a fixed pair of tilted targets. Different clock rates are allowed because all these comparisons use one physical energy unit.

## 5. Why a few exceptional sites cannot serve everyone

Let $b_0$ be half the least positive $\beta$ on the finite menu. There is a common loss threshold $\eta>0$ such that every site with $\epsilon_i<\eta$ has $D_i=2$, has an edge of magnitude at least $b_0$, and cannot share any such edge with another site below threshold. Otherwise a sequence of violating sites or pairs with vanishing loss has a fixed target subsequence, contradicting sections 3–4.

Let $B$ count the remaining sites with $\epsilon_i\ge\eta$. Even a site with very poor performance has a bound on the total magnitude of its links,

```math
 \sum_i |c_{ji}|\le 2\|J_j\|\le W_j
 \le C_j/(m_j-1)\le(\lambda_{\max}+\epsilon_j)/T_{\min}.
```

The first inequality tests $J_j$ on a tensor product of equal-amplitude superpositions with phases chosen to align the terms. This is a mathematical norm test. The next two follow from the midpoint estimate and the passive gap bound in [Pressure](Pressure.md) applied at $j$. The final bound uses $p_j\le1$, nonnegative fees and $\Gamma_j\ge0$.

Every below-threshold site needs one strong link to this remaining set. Sum the bounds, use $B\le n\bar\epsilon/\eta$ for $\bar\epsilon=\sum_i\epsilon_i/n$ and rearrange to obtain

$$
 \boxed{\bar\epsilon\ge
 \frac{b_0 T_{\min}\eta}{\eta+\lambda_{\max}+b_0 T_{\min}}.}
$$

This argument needs no cap on either graph degree or individual poor performance. A common limit on the local target specifications is important. For instance the difference $v_i-u_i$ can collapse as the chosen tilt approaches balance.

[The checks](pair.txt) include complex exchanges, unequal biases across groups, arbitrary two-body diagonal terms, the fourth moments, the projected commutator and an isolated tilted pair. They test algebraic identities on synthetic inputs. They do not test the work premise on those random matrices. The uniform theorem uses the local spectral estimates of [Persistence](Persistence.md) and [Clipping](Clipping.md). It does not use the global-work or residue argument of [Network](Network.md). For other interaction orders see [Local](Local.md).
