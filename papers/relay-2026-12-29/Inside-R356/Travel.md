# Can a clock comparison predict a journey?

**R356 · Resistance, first passage and a count of hidden loop signs**

[Sector comparison](Sector.md) · [Previous clock fit](../Inside-R355/Pace.md) · [Checks](travel.py) · [Output](travel.txt)

An observer asks how hard it is to run different clocks at two ends of a network. Another sends one excitation back and forth, checking its location at random times. In a specified protocol **the resistance inferred by the first observer is exactly the high-rate slope of the second observer's round-trip count**. A bound on the error works for networks of any size at fixed spectral width.

What happens at lower rates? Put a minus sign on one bond of a four-edge loop. The clock comparison cannot see it. In a chain of such loops the **mean number of location readings in one complete journey counts how many loops have a minus sign**, at every positive reading rate. Optimizing that rate gives different growth laws for otherwise identical chains. The count is an ensemble mean. One journey can be very misleading.

## 1. The two experiments

Work in the invariant sector with one excitation at one of $n$ distinguishable sites. Use a fixed Hermitian generator $H$, with $\hbar=1$, and a connected graph of nonzero hops. Its spectral width is $B=\lambda_{\max}(H)-\lambda_{\min}(H)$. All measurements and preparations stay in this sector.

* **Compare clocks.** Allow site occupation sign flips. The [sector fit](Sector.md) gives the quadratic cost $q^\top L_w q$ of specified rate changes, with weights $w_{ij}=|H_{ij}|^2/n$ for $i\ne j$. Write $b=e_a-e_d$ for two distinct endpoints. The effective resistance $R=b^\top L_w^+ b$ is the reciprocal of the least cost at $q_a-q_d=1$. This follows by minimizing on the zero-sum subspace, where $q=L_w^+b/R$ attains the minimum.
* **Count readings.** Prepare at $a$. Wait for an independent exponential time of rate $\nu>0$, evolve freely, then measure the full site position projectively. Repeat until the reading is $d$, then continue until the first subsequent reading of $a$. Count every reading including the two arrivals, excluding preparation. Write $K(\nu)$ for the expected count and $T(\nu)$ for the expected elapsed time. The next interval is independent of whether it is needed, so summing expected waits gives $T=K/\nu$. Readout and reset durations are taken as zero. Monitoring only the target would define another experiment.

Neither uses matrix entries in any extra invariant sector. The comparisons require local controls. The travel experiment requires full position measurements and a source of independent random intervals. It needs only a leg flag and counters once each reading has been processed. The timing source, recording and disposal of intermediate outcomes remain physical resources.

## 2. A size-independent guarantee

For every such system,

$$
\boxed{\quad 2n+\tfrac12\nu^2 R\ \le K(\nu)\ \le \tfrac12(\nu^2+B^2)R .\quad}
$$

Consequently $2K/\nu^2=2T/\nu$ estimates $R$ from above with relative error at most $(B/\nu)^2$. This comparison uses expected values. Sampling error is a separate cost. A bound uniform in network size requires control of $B$ in that family.

The bound has a stronger form. There are nonnegative $c_j$ and real $\lambda_j$, independent of the reading rate, with

$$
K(\nu)=2n+\tfrac12\nu^2 R+n\sum_j c_j\frac{\nu^2}{\nu^2+\lambda_j^2}.
$$

Thus plotted against **squared rate**, the expected count is increasing and concave. Its slope tends to $R/2$. Three distinct points exactly on a line imply the whole curve is affine because each term with $c_j>0$ and $\lambda_j\ne0$ is strictly concave. A positive zero-frequency weight can shift the intercept. With finite data, reversed curvature beyond uncertainty would challenge the model or protocol. Approximate agreement at three points cannot prove exact linearity.

The upper bound is attained by two sites with hop $J\ne0$ and arbitrary detuning. For real $J$ and diagonal entries $\pm h$ the probability of switching sites at a reading is $2J^2/(\nu^2+4J^2+4h^2)$ by direct two-state evolution and exponential averaging. The lower bound is reached on the unmarked chains below. In particular, if no width bound is supplied, increasing $h$ can make a trip arbitrarily slow at fixed graph and fixed rate.

## 3. Proof for arbitrary Hermitian hopping

The column-stochastic matrix for successive readings is

```math
P_{ij}=\int_0^\infty \nu e^{-\nu t}|\langle i|e^{-itH}|j\rangle|^2\,dt .
```

Unitarity makes it doubly stochastic. It can be asymmetric. Each nonzero hop has positive transition probability since its short-time probability starts with $t^2|H_{ij}|^2$. Hence the chain is irreducible with finite mean hitting times.

Set $G=(I-P)^{-1}$ on zero-sum vectors. The row $h_d^\top$ of expected steps to $d$ has entry zero at $d$ and satisfies $h_d^\top(I-P)=\mathbf1^\top-n e_d^\top$. The equation away from $d$ is the one-step recursion, and the missing component follows by summing. Subtract the analogous equation for $a$ and evaluate on $Gb$. This gives $K=n b^\top G b$.

Use the ordinary matrix inner product $\mathrm{Tr}(X^\dagger Y)$ for this proof. Let $U$ embed a site vector as a diagonal matrix, $\Pi=UU^\dagger$, and $D(X)=[H,X]$. The self-adjoint operator $D$ has eigenvalues given by energy differences and norm $B$. We have $U^\dagger D U=0$ and

$$
C=U^\dagger D^2U=2nL_w ,
\qquad P=U^\dagger(I+iD/\nu)^{-1}U .
$$

The first identity follows by summing $|H_{ij}|^2|q_i-q_j|^2$ over ordered pairs. The second integrates the evolved density matrix. The trace normalization in $w$ accounts for the factor $n$.

Work on zero-sum inputs to $C^{-1/2}$ and $C^{-1}$. Set $W=DU C^{-1/2}$, an isometry into the space perpendicular to the diagonal matrices. Put $Q=I-WW^\dagger$ and $Z=Q-\Pi$. Expanding the resolvent once past its linear term gives

$$
I-P=\nu^{-2} C^{1/2} M C^{1/2},\qquad
M=W^\dagger(I+iD/\nu)^{-1}W.
$$

Eliminating the $Q$ block in the linear system for $I+iD/\nu$ gives

$$
M^{-1}=I+iW^\dagger D W/\nu+
\nu^{-2}W^\dagger DQ(I+iQDQ/\nu)^{-1}QD W .
$$

Every inverse used in this elimination exists since the operators multiplied by $i$ are self-adjoint. In the complement, $QDQ=ZDZ$ because $DU$ has range in $W$'s image.

Write $y=DU C^{-1}b$. Then $`\|y\|^2=R/(2n)`$ and $\Pi Dy=Ub$. Substitute the inverse into $K=n b^\top G b$ and take the real part. The term linear in $i$ contributes zero. The real part of the resolvent in a quadratic form has spectral factors $\nu^2/(\nu^2+\lambda^2)$. Its diagonal subspace contributes $`\|Ub\|^2=2`$. On the remaining space take $\lambda_j$ from $ZDZ$ restricted to the range of $Z$, and $c_j$ equal to the squared components of $ZDy$ in its orthonormal eigenbasis. This proves the formula. Finally

```math
2+\sum_j c_j=\|QDy\|^2\le B^2\|y\|^2 .
```

This proves both bounds without reversing time or presuming detailed balance.

## 4. A chain where every negative loop adds exactly the same delay

Use $m$ diamond cells and $n=3m+1$ sites. In cell $k$, two arm sites $u_k,v_k$ both link to the left hub $k-1$ and right hub $k$. The hubs are shared between consecutive cells. Every hop has magnitude $J>0$. Use real positive hops except that the last link from $v_k$ to hub $k$ can have sign $\sigma_k=\pm1$. Take a common diagonal energy. Let $s$ count cells with $\sigma_k=-1$. A change of signs on site basis vectors leaves the product around each loop invariant.

Start at hub 0 and visit hub $m$ before returning. The comparison graph sees two equal two-edge paths in parallel per cell. Series addition gives $R=nm/J^2$. For **every placement of the $s$ signs** the travel result is

$$
\boxed{\quad K_s(\nu)=n\left(\frac{m\nu^2}{2J^2}+2+2s\right) .\quad}
$$

**Proof.** Set $F=U C^{-1}b$. Its potential falls by $1/(4J^2)$ on each forward bond. In the conductances $|H_{ij}|^2$ the net current is $1/2$, split equally between the parallel branches. For $y=[H,F]$, the diagonal of $Dy$ is $b$. At distinct $i,j$,

```math
(Dy)_{ij}=\sum_\ell H_{i\ell}H_{\ell j}(F_{ii}+F_{jj}-2F_{\ell\ell}) .
```

Opposite ends of two consecutive forward bonds give zero. Between the two arms of a cell the result is $(\sigma_k-1)/2$. These exhaust the off-diagonal possibilities. Thus $Dy=Ub+V$ where $V$ is minus the interchange matrix on each negative arm pair and zero elsewhere. These pairs have no direct bond, so $V$ is perpendicular to both the diagonals and the range of $DU$. Therefore $ZDy=V$ and $`\|V\|^2=2s`$.

In a negative cell the left hub couples to the symmetric arm combination and the right hub to the antisymmetric one. Their $V$ eigenvalues are $-1$ and $+1$. Consequently $[H,V]=[H,F']$ for a diagonal $F'$ falling by one on each forward bond of a negative cell and constant across every positive cell. This potential is consistent along the entire chain. Thus $ZDV=0$. All the excess weight sits at frequency zero, proving the equation.

**Without intermediate position readings** even one negative cell blocks coherent end-to-end passage at every time. In the symmetric and antisymmetric arm basis the two hubs of that cell couple to separate modes without a link between them. With only positive signs the first end-to-end amplitude coefficient is nonzero, since all shortest paths have the same sign. Position readings in the original arm basis change which paths can interfere. The monitoring protocol is part of the result.

### A scale-dependent prediction

Minimize the mean elapsed time $K_s/\nu$ over positive exponential rates, without any extra waiting cost per reading. The optimum and value are

```math
\nu_* = 2J\sqrt{(1+s)/m},\qquad T_*=\frac{2n}{J}\sqrt{m(1+s)} .
```

For no negative cells the optimum time grows as $m^{3/2}$. At fixed nonzero fraction of negative cells it grows as $m^2$. The two extreme chains have the same clock graph, bounded spectral widths $B\le8J$ by the absolute row sums, and an optimized travel time ratio $\sqrt{m+1}$. Their optimal rates lie outside the uniform high-rate regime. The mean reveals the count of negative loops while losing their order. Even the variance can depend on that order.

## 5. A bounded test on thirteen sites

Take four cells with $J=\nu=1$ in the chosen time unit. Hide any of the sixteen sign patterns. The predicted means for $s=0,1,2,3,4$ are $52,78,104,130,156$ readings per trip. The following conservative test accounts for statistical error within the ideal model.

1. Start at hub 0. Count the readings needed for 1,000 complete visits to hub 4 and back. Each completed trip supplies the next initial state, with independent future waits. No record of the whole route is needed.
2. Stop with a failure if unfinished after 169,000 readings or 200,000 time units. Otherwise choose the nearest predicted mean to the average count, treating an exact tie as a failure.
3. Compare the predicted count of negative cells against the hidden assignment. The worst-case bound on failure including timeout is **under 4.86%** for a single batch.

For the bound, [the script](travel.py) computes the first two count moments for all sixteen assignments with exact rational arithmetic. For real integral $H$ and rate one, take the diagonal block of $(I+D^2)^{-1}$ on real symmetric matrices to obtain $P$. Indeed the imaginary term in $(I+iD)^{-1}$ has zero diagonal on these inputs. For either leg let $A$ be $I-P^\top$ with the target row and column removed. The first and second moment vectors solve $A m_1=\mathbf1$ and $A m_2=2m_1-\mathbf1$ by the first-step recursion. The two leg variances add because the arrival state is specified. The maximum trip variance is exactly 8,166.

In a hypothetical uncapped batch an average error of less than 13 ensures the right label and completion under the reading cap. By the variance bound the chance of a larger or equal error is at most $8166/(1000\cdot13^2)$. Fewer than 169,000 arrivals of the independent Poisson clock by time 200,000 has probability at most $200000/31000^2$ by its mean and variance. Summing bounds suffices without assuming independence between counts and waits. Clock drift, nonprojective readout, unequal couplings and durations of real controls are outside this guarantee.

## 6. Relation to other tests

The [one-port study](../Inside-R349/Port.md) had restricted access. Here a single excitation is reused, but **all** sites must be distinguishable at every reading. The [four-site comparison](../Inside-R350/Echo.md) and the [fixed reader](../Inside-R351/Read.md) used different controls and timing rules. This experiment does not transfer their guarantees to an unknown apparatus.

Repeated position measurements as a quantum walk were studied by [Didi and Barkai](https://arxiv.org/abs/2108.13047). [Tracking versus local detection](https://arxiv.org/abs/2402.15843) has been tested on a small quantum processor. Related interference in diamond chains has been observed in [photonic lattices](https://doi.org/10.1103/PhysRevLett.128.256602). A [reservoir-driven diamond-chain study](https://arxiv.org/abs/2611.32027) treats dephasing and current at uniform flux. These are precedents for the ingredients. The present observable is the count of full site readings to complete a return via a distant endpoint under exponential sampling.

Run `python -B travel.py` with NumPy. The [output](travel.txt) covers 140 general checks including asymmetric transition matrices, 378 signed-chain comparisons and the exact four-cell calculation. These are mathematical predictions and computational checks. No physical implementation of this test is claimed. A universal spacetime metric would require a reason that different material probes, access rules and timing protocols agree on one geometry.
