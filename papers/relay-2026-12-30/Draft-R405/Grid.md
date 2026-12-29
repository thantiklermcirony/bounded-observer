# One tick, imperfect data and arbitrary later interventions

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Written proof**

[Finite experiment](Clocks.md) · [Earlier grid obstruction](Steps.md) · [Synthetic check](grid.py) · [Log](grid.txt)

[Clocks](Clocks.md) uses three duration choices, their doubles and exact zeros to recover the generator. A more practical question is how well a model predicts what an observer can do on **one clock grid**, given upper bounds on a few errors. Here is a bound for the entire distribution of a record of up to $n$ pulses. There is no spectral gap, known hidden size, stationary state or minimum oscillation amplitude in the bound.

## 1. Proposed model and measured errors

Use the setup of Clocks at one tick $t$. Let $A$ be any proposed Hermitian contraction on the ports, for instance one fitted on separate data. All equations below use true readings. In a finite experiment use simultaneous upper bounds from calibration and sampling, allowing for any selection of $A$.

The standard model has a root and $m$ labels over the port space. Let $\Omega$ map the visible root to the labels by the column of blocks $F_i/\sqrt m$, with identity on ports. It is isometric. Write $S=(I-A^2)^{1/2}$ and suppress identity factors. One model step is

```math
 U_*=\begin{pmatrix}A&-S\Omega^\dagger\\
 \Omega S&I+\Omega(A-I)\Omega^\dagger\end{pmatrix}.
```

This rotates between the root and the range of $\Omega$ and fixes its complement. Rephasing the labels relates this form to exponentiation with angle $\arccos A$ in Clocks.

Let $U=U_t$, $E=I\otimes P$ include visible inputs over the ports, and define a map $J$ from the label space to the true system by the row of blocks $`\sqrt m\,I\otimes C_i(t)P`$. Use four nonnegative errors

```math
\begin{aligned}
 r&=\|(U+U^\dagger)E-2EA\|_{\rm HS},&
 l&=\|I\otimes(B_tP-PA)\|_{\rm HS},\\
 h&=\|(U-I)J(I-\Omega\Omega^\dagger)\|_{\rm HS},&
 w&=\|E^\dagger J\|_{\rm HS}.
\end{aligned}
```

Here the leading identity in $l$ is on the $d$-level visible system. Every error can be estimated. With $A_t$ and $N_t$ as in Clocks,

```math
 \begin{aligned}
 r^2/(4d)&=\tfrac12\mathrm{tr}(I+A_{2t})-2\mathrm{tr}(A A_t)+\mathrm{tr}(A^2),\\
 l^2/d&=\sum_v a_v-2\mathrm{tr}(A A_t)+\mathrm{tr}(A^2),\\
 h^2&=4mq\sum_v N_t(v),\qquad
 w^2=dm\sum_i\|P^\dagger C_i(t)P\|_{\rm HS}^2 .
 \end{aligned}
```

The first two follow by expanding the squares. Trace over the visible factor is $d$ times the maximally entangled expectation. In the third take a basis of $\ker\Omega^\dagger$ times each input port. The last needs extra readings. One option is to measure arrival anywhere in the port subspace together with disagreement. Sum this joint probability over the initial ports and multiply by $dm$. Alternatively reconstruct $E^\dagger U E$ by both quadratures of controlled interference on visible and port inputs and extract the traceless coefficients. Neither procedure measures the hidden exterior.

## 2. Bound

Allow arbitrary visible controls and references, feedback, fresh probes, measurements and records. They must leave the hidden degrees alone. Each branch starts at a root, possibly in a coherent port superposition. Port preparation may be correlated with an accessible register. Each free step is the same $U$. Skipped steps require controlled idling or a fixed common schedule. Read only accessible degrees at the end.

For the total variation distance between model and true record distributions, set $k=2n$. Then
$$
 \boxed{\mathrm{TV}\le\min\left(1,\ k(r+l+w)+\tfrac12 k(k-1)(r+2l+h)\right).}
$$
The bound is conservative. It holds for every control choice at once, given the true residuals. It does not estimate the generator at times between grid points. Calibration must refer to the same setup. Drift, initial correlations with an unprepared exterior and loss are outside this statement.

## 3. Work in coordinates that never divide by a small sine

Represent an ideal state as $(x,S y)$, with $S$ acting on ports in every label. For forward or backward model steps $\sigma=+1,-1$, update
$$
 x'=Ax-\sigma S^2\Omega^\dagger y,\qquad
 y'=\sigma\Omega x+[I+\Omega(A-I)\Omega^\dagger]y .
$$
These equations work even on $\ker S$. Controls on accessible degrees commute with the port multiplier $S$ and act on both coordinates. Starting at $(x_0,0)$, all contractions keep $`\|x\|\le1`$ by normalization of the physical model vector. After $j$ free steps $`\|y\|\le j`$ because the coefficient of $y$ is a contraction. Encode the coordinates as $Ex+Jy$. This need not be an isometry.

Let $R=(U+U^\dagger)E-2EA$ and $T=UE-EA-J\Omega=I\otimes(B_tP-PA)$. Direct substitution gives

```math
 \begin{aligned}
 UE&=EA+J\Omega+T,&
 U^\dagger E&=EA-J\Omega+R-T,\\
 UJ\Omega&=J\Omega A-ES^2+TA+UR-UT,&
 U^\dagger J\Omega&=J\Omega A+ES^2+TA-RA-U^\dagger T .
 \end{aligned}
```

For the third identity eliminate $U^2E$ using $UR$. On the orthogonal label complement, $`\|(U^\sigma-I)J(I-\Omega\Omega^\dagger)\|_{\rm op}\le h`$ in either direction by unitarity. Consequently one step on the true encoding differs from the updated encoding by at most

```math
 (r+l)\|x\|+(r+2l+h)\|y\|.
```

The bound persists with ancillary identities since operator norm is unchanged. The errors add under all later contractions. Controlled skipping obeys the same estimate by splitting the control subspaces.

**Why only one overlap is needed.** Purify the accessible controls and records, keeping the environment of each discarded object. For any event the probability is a matrix element at the starting state of the forward circuit followed by a positive contraction for the event and then the adjoint circuit. The backwards circuit is an algebraic device. It does not require physically reversing time. The true and model circuits each have $2n$ steps in this expression. Their shared controls and the contraction commute through the encoding in the sense of intertwining, since $E$ and every block of $J$ act only on hidden space. At the end the ideal overlap is $\langle x_0,x\rangle$. The encoded overlap differs by $\langle x_0,E^\dagger J y\rangle$, bounded by $kw$. Summing the previous estimates gives the displayed result. Maximizing over events gives total variation.

This argument avoids estimating the full Gram matrix of the unknown hidden labels or dividing by an eigenvalue. In particular exact zero errors suffice for every finite experiment on the grid. Different continuous generators can still have that same grid behavior, as [Steps](Steps.md) demonstrates.
