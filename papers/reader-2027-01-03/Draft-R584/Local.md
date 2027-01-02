# Bounded interaction order prevents simultaneous near optimality

**Bounded Observer R584 · Quantitative obstruction on paper**  
[Exact compatibility](Network.md) · [Single-port estimates](Persistence.md) · [Checks](local.py) · [Results](local.txt)

This note addresses a possible escape from the [exact incompatibility](Network.md). The number of sites can grow, typical states can replace the rare vacuum, and each site can interact with arbitrarily many other sites. Could the error at every site then tend to zero?

**No, if there is a fixed limit on how many sites participate in any one Hamiltonian term**, under the uniform two-level assumptions below. There is no bound on the total number of terms, their individual strengths, the number of neighbors or the dimension of the interior. No spatial geometry or global work control is used.

## Statement

Take $n$ qubits and no other system, with faithful product reference of common occupation $q=r/(1+r)$ for fixed $`0<r<1`$. There is one stationary time-independent generator $H$ in units with $T=1$ and $\hbar=1$. Each site separately satisfies the [service eligibility conditions](Pressure.md), with the same cutoff $D=2$ and the same $m\ge2$. In particular the work tests on copies use only the specified site as port. Fix a price $\lambda>\lambda_0$ above onset. Let $y,a$ denote its optimal width and tilt, so $y>0$ and $`0<a<1/2`$. Write

$$
 u=y(m-1+a),\quad \beta=y\sqrt{a(1-a)},\quad \omega=y(1-2a)>0,\qquad
 \epsilon=\max_i[\Gamma(\lambda)-(\lambda p_i-C_i)].
$$

Assume $H$ is a sum of terms acting on at most $k$ sites each, with $k$ fixed independently of $n$. Then there exists $\epsilon_0(r,m,\lambda,k)>0$ with

$$
 \boxed{\epsilon\ge\epsilon_0\quad\text{for every }n.}
$$

More precisely, sufficiently small $\epsilon$ would imply $\omega\le C_{r,m,\lambda,k}\epsilon^{1/8}$. The argument supplies an order estimate, with no claim of an optimal exponent or useful numerical constants. The conclusion forces at least one site below optimum. A bound on the fraction of such sites would require more work.

## 1. Local identities with controlled errors

Fix a port $i$. In this section $\sigma$ denotes the product on its other $n-1$ sites. Put

$$
 D_i=H_{11}^{(i)}-H_{00}^{(i)},\qquad B_i=H_{01}^{(i)}/\beta .
$$

Here $B_i$ is a generator block, **not** a transition amplitude after a wait. Define $`\|Z\|_p^p=\mathrm{tr}\,\sigma |Z|^p`$ for $p=1,2$. We use $`\|\cdot\|_\infty`$ for operator norm. The unadorned $O$ constants below may depend on the fixed parameters only. Stationarity implies conservation of total count. Thus $B_i$ raises hidden count by one and $\sigma B_i=r B_i\sigma$.

For clarity the consequences needed from [Persistence, sections 3–5](Persistence.md) are

```math
 \begin{aligned}
 \|B_i\|_\infty&=O(1),\qquad
 \|D_i-uI\|_1=O(\sqrt\epsilon),\\
 \|B_i^\dagger B_i+B_i B_i^\dagger-I\|_1&=O(\sqrt\epsilon),\qquad
 \|B_i^2\|_2=O(\epsilon^{1/4}),\\
 \|H_{00}^{(i)}B_i-B_iH_{11}^{(i)}-\omega B_i\|_1&=O(\sqrt\epsilon).
 \end{aligned}
```

Here is the reduction. Use the visible blocks of [Pool](../Draft-R583/Pool.md) for this port. The silent generator cancels in $D_i$ and in the last expression because the port off-diagonal block acts only on the visible factor. Norms of visible operators computed with the full state equal those computed with its restriction. All the following estimates may therefore be averaged on those blocks. For every fixed charge label the energy width is bounded by $y+O(\sqrt\epsilon)$ by Persistence. Its off-diagonal block is a compression after subtracting the common minimum. This gives the first norm bound, without requiring a global energy cap.

Let $V$ denote the hidden partial isometry of Persistence, $X=V^\dagger V$ and $Y=VV^\dagger$. That proof gives

```math
 \|B_i-V\|_1=O(\sqrt\epsilon),\quad
 \|V^2\|_2^2=O(\epsilon),\quad
 \mathrm{tr}\,\sigma X=1-q+O(\epsilon).
```

The weight shift gives $`\mathrm{tr}\,\sigma Y=r\,\mathrm{tr}\,\sigma X`$ and $`\mathrm{tr}\,\sigma XY=r\|V^2\|_2^2`$. Expanding the square therefore gives $`\|X+Y-I\|_2=O(\sqrt\epsilon)`$. The diagonal estimates of Persistence give $D_i=(m-1)yI+ya(X+Y)$ up to $O(\sqrt\epsilon)$ in weighted first norm. Here the intervening gap differs from $(m-1)y$ by the indicated weighted error.

In products, a bounded multiplier on the left costs its operator norm. On the right a multiplier $W$ of shift $\sigma W=sW\sigma$ costs at most $`s^{-1/p}\|W\|_\infty`$ in the indicated $p$-norm on homogeneous shifts. Indeed the first norm there equals the ordinary trace norm of $Z\sigma$ and the second equals the Hilbert–Schmidt norm of $Z\sqrt\sigma$. Also $`\|Z^\dagger\|_p^p=s\|Z\|_p^p`$ on such a shift, by its singular pairs. Since $`\|B_i-V\|_2^2\le\|B_i-V\|_\infty\|B_i-V\|_1`$, substituting $B_i$ for $V$ proves the anticommutator and square estimates above.

Finally, on each common full label $t$ of a transition, subtract its minimum $l_t$ from both sides of $H_{00}^{(i)}B_i-B_iH_{11}^{(i)}$. Both remaining factors are bounded by the width $w_t$. Replace $B_i$ by $V$. Persistence approximates the two shifted diagonals there by $w_t-yaY$ and $yaX$ respectively, in weighted first norm. Since $YV=VX=V$ and the active weighted width error is $O(\sqrt\epsilon)$, the result is $(y-2ya)V$ up to the same order. This proves the last identity. This argument avoids multiplying an uncontrolled silent energy by a small error.

## 2. An elementary fourth-moment comparison

Use the product-orthonormal local basis

$$
 I,\quad Z=(n_j-qI)/\sqrt{q(1-q)},\quad
 R/\sqrt{1-q},\quad R^\dagger/\sqrt q,\qquad R=|1\rangle\langle0| .
$$

Here $n_j$ is occupation. A tensor polynomial of degree at most $k$ has no string with more than $k$ nonidentity entries. For any Hermitian polynomial $A$ of that degree under the product state,

```math
 \|A\|_2\le (15/q)^k\|A\|_1.
```

To prove this, bound each local basis operator in norm by $q^{-1/2}$. In the expansion of $`\mathrm{tr}\,\sigma A^4`$, a product with a site occurring exactly once has zero expectation. For support $F$ gather all its absolute coefficients into $b_F=q^{-|F|/2}\sum_{\text{support }F}|a_{\rm string}|$. The absolute fourth-moment sum after omitting singleton sites is bounded by $\mathbb E P^4$ for the classical multilinear polynomial $P=\sum_F b_F\prod_{j\in F}\xi_j$, with independent $\xi_j=2,-1/2$ of probabilities $1/5,4/5$. Indeed their first four moments are $0,1,3/2,13/4$, so each surviving product has expectation at least one after taking the coefficient majorant.

For real numbers $U,V$, expansion gives $\mathbb E(U+\xi V)^4\le(U^2+5V^2)^2$. Apply this one coordinate at a time, using the triangle inequality in ordinary $L^2$ on the remaining variables. Induction gives $(\mathbb E P^4)^{1/2}\le\sum_F5^{|F|} b_F^2$. At most $3^{|F|}$ strings have each support, so Cauchy–Schwarz bounds this last sum by $`(15/q)^k\|A\|_2^2`$. Interpolating the scalar spectral moments, $`\|A\|_2^3\le\|A\|_1(\mathrm{tr}\,\sigma A^4)^{1/2}`$, proves the claim.

The same coefficient proof on a uniform torus, for a complex Fourier polynomial $F$ with each frequency in $`\{-1,0,1\}`$ and support size at most $k$, gives

```math
 \|F\|_{L^2}\le10^k\|F\|_{L^1}.
```

Use $|F|^4$ in the expansion. There are at most two choices per nonzero coordinate and each basis character has modulus one.

## 3. Find a port with negligible longitudinal dependence

The moment comparison gives $`\|D_i-uI\|_2=O(\sqrt\epsilon)`$ for **every** port. Expand $H$ in the basis of section 2. At port $i$ let $P_i$ be the expansion of $B_i$ with every term containing a $Z$ removed. Then

```math
 \sum_i\|B_i-P_i\|_2^2
 \le \frac{k(1-q)}{\beta^2}\sum_j\|D_j-uI\|_2^2.
```

Indeed each discarded global string contains a lowering entry at the tested port and at least one $Z$ elsewhere. Its squared coefficient is charged at most $k$ times with factor $1/(\beta^2 q)$ on the left, and at least once with factor $1/[q(1-q)]$ on the right. None of these terms is a singleton removed by the subtraction of $uI$. Orthogonality rules out cancellation.

Hence some $i$ satisfies $`\|B_i-P_i\|_2=O(\sqrt\epsilon)`$. Fix that port, suppress its index and write its retained polynomial in **unnormalized** raising and lowering factors as

$$
 P=\sum_{U,L}c_{UL}\prod_{j\in U} R_j\prod_{j\in L}R_j^\dagger,\qquad
 U\cap L=\varnothing,\quad |U|=|L|+1 .
$$

Its squared norm is the sum of $w_{UL}=|c_{UL}|^2(1-q)^{|U|}q^{|L|}$.

## 4. Each lowering coordinate carries little weight, and the total is small

For any hidden site $j$ take the difference of the conditional expectations of $P^\dagger P+PP^\dagger$ at $n_j=1$ and $n_j=0$. Conditional states here are the diagonal product law on the remaining sites with $j$ fixed. Its absolute value is $O(\sqrt\epsilon)$, uniformly in $j$. For $B$ in place of $P$ this follows from the first-norm anticommutator estimate and the conditional density being at most $1/q$ times the original state. Replacing $B$ by $P$ in either quadratic term costs $O(\sqrt\epsilon)$ by Cauchy–Schwarz in the conditional state and the second-norm estimate of section 3. Both adjoints have the same control by the weight shift.

There is an exact positive formula for this difference. Cross terms vanish on the diagonal since a nonzero single string moves a given binary input to a uniquely specified output, and the pair of strings of bits determines all its raising and lowering locations. A term raising at $j$ contributes equally on the two sides, since $r/q=1/(1-q)$. One lowering at $j$ contributes $w_{UL}/q-rw_{UL}/(1-q)$. Therefore

$$
 \left(\frac1q-\frac{r}{1-q}\right)J_j=O(\sqrt\epsilon),\qquad
 J_j=\sum_{U,L:\ j\in L}w_{UL}.
$$

The coefficient is strictly positive since $q<1/2$. Thus $\max_j J_j=O(\sqrt\epsilon)$. Summing this bound over the number of sites would lose uniformity.

Instead use the product vector

```math
 \psi(\theta)=\bigotimes_j(\sqrt{1-q}\,|0\rangle+
 e^{i\theta_j}\sqrt q\,|1\rangle),\qquad
 F(\theta)=\langle\psi(\theta)|B|\psi(\theta)\rangle .
```

The expectation of $Z$ vanishes at every phase. Thus $F$ is exactly the polynomial from $P$ with $R_j$ replaced by $\sqrt{q(1-q)}e^{-i\theta_j}$ and $R_j^\dagger$ by its conjugate. Crucially $`\sup |F|\le\|B\|_\infty=O(1)`$ even though we have only a weighted second-norm approximation to $B$ by $P$. Orthogonality of the characters gives

```math
 \|\partial_j F\|_{L^2}^2
 =\sum_{U,L:\ j\in U\cup L}|c_{UL}|^2 [q(1-q)]^{|U|+|L|}
 \ge q^k J_j .
```

At every point and for every sign vector $`s\in\{-1,1\}^{n-1}`$ the restriction $F(\theta+ts)$ has frequencies between $-k$ and $k$. Each coefficient is bounded by $\sup |F|$, so $|\sum s_j\partial_jF|\le k(k+1)\sup |F|$. Choose signs first for the real parts of the derivatives, then for the imaginary parts. The sum of their moduli is at most $2k(k+1)\sup |F|$. Integrate and apply the torus moment inequality separately to each derivative. This proves the dimension-free bound

```math
 \sum_j\sqrt{J_j}\le q^{-k/2}\sum_j\|\partial_j F\|_{L^2}
 \le 2 q^{-k/2}10^k k(k+1)\|B\|_\infty .
```

Every string of $P$ with more than one factor has a lowering factor. Hence its total squared weight, summed over all such strings, is at most $`\sum J_j\le\sqrt{\max J_j}\,\sum\sqrt{J_j}=O(\epsilon^{1/4})`$.

## 5. Concentration on one partner and the contradiction

Let $L_1=\sum_j c_jR_j$ be the singleton part of $P$. It satisfies

```math
 \|B-L_1\|_2=O(\epsilon^{1/8}),\qquad
 \|L_1\|_\infty\le\sum_j|c_j|=O(1).
```

The second assertion follows from the derivative sum as each $`\|\partial_j F\|_{L^2}`$ is at least $\sqrt{q(1-q)}|c_j|$. The square estimate from section 1 and the multiplication bounds now give

```math
 4(1-q)^2\sum_{j<l}|c_j c_l|^2=\|L_1^2\|_2^2=O(\epsilon^{1/4}).
```

Also $\sum |c_j|^2=1+O(\epsilon^{1/4})$ by orthogonality, since $`\|B\|_2^2=1-q+O(\sqrt\epsilon)`$ by the anticommutator and weight shift. For $v_j=|c_j|^2$, the cross sum $(\sum v_j)^2-\sum v_j^2$ is at least $(\sum v_j)(\sum v_j-\max v_j)$. Thus, for sufficiently small $\epsilon$, a partner $j$ and a phase $\theta$ exist with

```math
 E=e^{i\theta} R_j,\qquad \|B-E\|_2=O(\epsilon^{1/8}).
```

If there are no hidden sites the required singleton norm is already impossible.

Return to the fixed port $i$. The map $\mathcal D(Z)=H_{00}^{(i)}Z-ZH_{11}^{(i)}$ is self-adjoint for the inner product $`\langle U,V\rangle_\sigma=\mathrm{tr}\,\sigma U^\dagger V`$, since both Hamiltonian blocks commute with $\sigma$. The detuning identity in section 1 implies

$$
 \langle B,\mathcal D(E)\rangle_\sigma
 =\langle\mathcal D(B),E\rangle_\sigma
 =\omega\langle B,E\rangle_\sigma+O(\sqrt\epsilon).
$$

For the last step bound the error paired with $E$ by its first norm times $`\|E\|_\infty`$ using ordinary trace duality.

We can evaluate the same quantity without any large energy norm. Define $K_j$ as the compression of $H_{01}^{(j)}$ to $n_i=0$ on the other sites, and $D_{j|0}$ likewise from $D_j$. Block multiplication gives

$$
 \mathcal D(E)=[H_{00}^{(i)},E]-E D_i
 = E(D_{j|0}-uI)-E(D_i-uI)
    +e^{i\theta}(I-2n_j)K_j .
$$

Here operators on the remaining sites are extended by identity as needed. The first two terms are $O(\sqrt\epsilon)$ in second norm. Compression to $n_i=0$ costs at most $1/\sqrt{1-q}$ in this norm by the product state. The final term is uniformly bounded in operator norm by section 1 at site $j$, and is orthogonal to $E$ because it is diagonal at $j$. Replacing $B$ by $E$ in the left pairing therefore costs only $O(\epsilon^{1/8})$. As $\langle B,E\rangle_\sigma=1-q+O(\epsilon^{1/8})$, the two evaluations imply

$$
 \omega(1-q)=O(\epsilon^{1/8}).
$$

This contradicts fixed positive tilt imbalance as $\epsilon\to0$ and proves the theorem.

## Scope

The key extra premise is the bound on the number of participating sites in **one term**. The proof never restricts how many different terms can use the same site. Its constants grow rapidly with $k$. It leaves open whether increasing the interaction order with $n$ can evade a uniform gap under separate port work tests. It also does not treat variable resting biases, longer cutoffs, a vanishing bias, or the balanced infinite-price limit.

The [calculation](local.py) checks the coefficient bookkeeping, fourth moments, conditional signs, torus projection, detuning identity and limiting tilted pair on finite examples. The numerical controls are tests of steps in the proof. The uniform claim rests on the argument above.
