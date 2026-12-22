[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Bit.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a local clock write a two-state memory?

[Guide](README.md) · [Propagation](Write.md) · [Outgoing estimate](Escape.md) · [Arithmetic](../../collection/Quantum-Write/bit.py)

**Yes, for an explicit regulated model in a joint limit.** Give any chosen sites, even all the sites, one ready two-state memory each. One local interaction turns the memories for the negative pulse and leaves them alone for the positive pulse. It runs from the local clock and the output, without a command announcing the arrival time or sign. The probability of a wrong memory anywhere tends to zero, uniformly for arbitrarily late inspection. Even the probability of any wrong answer in a prescribed finite sequence of ideal inspections tends to zero with a bound independent of the number of inspections.

This strengthens a separation of two distributions into a physical write within the model. The stable states, coupling, calibration and preparation below are inputs. The assertion uses $b=\pi/N\to0$ and $\eta=o(b^3)$, for instance $\eta=b^4$. This is a sufficient scaling. We give a less expensive version in §5.

## 1. One apparatus for both signs

Use [Write (1)](Write.md) with $C_i=10^6\chi_i$, output $W_i$ and $`\chi_*=\log(100000)`$. Let $`z_i=\chi_i-\chi_*`$, $d_i=W_i-0.53z_i$. Use two smooth nondecreasing steps with flat ends. The step $f(z)$ goes from zero at 1.1 to one at 1.9. The step $m(d)$ goes from zero at $-0.1$ to one at $0.1$. Let $Y_i$ be the Pauli $y$ matrix on the memory at site $i$, initially in the $+1$ eigenstate of Pauli $z$, written $|0\rangle$. Inside both factors of the clock kinetic energy replace
$$
 P_{C,i}\quad\longmapsto\quad P_{C,i}+\frac{\eta}{b} A_iY_i,
 \qquad A_i=\frac{\pi}{2\cdot10^6} f'(z_i)m(d_i). \tag{1}
$$
Here $P_{C,i}$ is the momentum density operator. Unselected sites stay unchanged. The symbols $A_i$ in this note denote scalar connection coefficients. The inverse target metric is unchanged. The kinetic operator stays positive and defines a closed form on the previous common domain tensored with the finite spin space. At fixed mesh the new coefficients and their first derivatives are bounded. We keep the square term and derivatives of the coefficients. There is no approximation that holds the clock motion fixed in the actual Hamiltonian.

The interaction is not a global change of basis. Its curvature includes $\partial_{W_i}A_i$, nonzero in the transition. The backreaction on the fields can therefore depend on the spin. In regions with constant $m$ the connection becomes a pure gradient. This distinction is what makes the error controllable. The field Hamiltonian still has the explicit area dependence of [Write](Write.md). Only the control of the memory is autonomous.

## 2. Premature flips

Put $T=101600$, $S=\log T$ and $\delta^2=C(\eta/b^2+b^2)$ from Write (7). On $0\le s\le S$ compare the actual solution with the solution $\Psi$ **without** (1) tensored with the ready memories. Since $A_i$ is supported in the free part of the on-site metric, the difference of Hamiltonians divided by $\eta$ is

```math
 \sum_{i\text{ selected}}\left(\tfrac12\{P_{C,i},A_i\}Y_i+
                       \tfrac{\eta}{2b}A_i^2\right).
```

The first terms send the ready spin state into mutually orthogonal one-flip states. The sampled classical clock never reaches $z=0.016$ by [Lift](../Local-Record/Lift.md) §§3–5. Hence on the support of $A_i$ the position deviation $|r_{C,i}|$ exceeds $10^6$. With $u_{C,i}=P_{C,i}-p^c_{C,i}$,

```math
 \|A_iP_{C,i}\Psi\|\le \sup|A_i|
 \left(\|u_{C,i}\Psi\|+10^{-6}|p^c_{C,i}|\|r_{C,i}\Psi\|\right).
```

The commutator costs at most $\eta\sup|\partial_{C_i}A_i|/b$. Sum the one-flip bounds in quadrature and the square terms in norm. Unitary variation of constants gives, uniformly up to $S$, a norm error
$$
 O\left(\delta/\sqrt b+\eta\sqrt N/b+\eta N/b\right)=o(1). \tag{2}
$$
The bounded first-order perturbation as a map from the form domain to the Hilbert space leaves the operator domain unchanged at fixed parameters. This justifies applying the equation to the comparison state. This estimate controls early inspection at any one chosen time. No apparatus measures and discards the early tails.

## 3. Keeping both fields in a moving interval

Let $\Psi_B=\Psi(S)$ and use the free expanding propagator $U_f=U_f(S+u,S)$ for $u\ge0$. Bars denote site averages. From Lift §§5–6 at $T$,

```math
\begin{gathered}
 0.0158<z_i^c<0.016,\quad |p^c_{C,i}-10^6|\le2440,\quad |D_b C^c|\le0.024,\\
 |W_i^c|<0.015,\quad |p^c_{W,i}|,\ |T D_bW^c|\le1.8,\\
 p^c_{W,i}>0.87376\quad(-),\qquad |p^c_{W,i}|<0.224536\quad(+).
\end{gathered}
```

For each of $F=C,W$ use the normal coordinates of [Escape §2](Escape.md). At $S$ project **only the nonconstant modes** onto
$$
 J_F=\tfrac12\sum_{j>0}\big[(p_{F,j}-p_{F,j}^c)^2+
                  T^2\omega_j^2(F_j-F_j^c)^2\big]\le E_F,\qquad
 E_C=5\cdot10^9,\quad E_W=1000.
$$
Write $\psi$ for the projected vector, $\psi_u=U_f\psi$. The discarded norm is $O(\delta)$ by Write (7). Both initial mean deviations $\Delta\bar F=\bar F-\bar F^c$ and $\Delta\bar p_F=\bar p_F-\bar p_F^c$ have norm on $\psi$ of order $\delta$, since these operators commute with the projections. No projection acts on the actual evolution.

Take $M=\lceil16\log(1/(b\eta))\rceil$. As in Escape §§2–3, $(M+4)2\eta T/b\to0$. On the enlarged oscillator shells reached by products of up to $M+4$ linear factors the initial nonconstant deviation energy norms are below $142000$ and $64$. The nonconstant classical energy norms are below $7000$ and $5$. These norms combine momentum and $T D_b F$ in quadrature. The free energy estimate and the inequality $`|F_i-\bar F|\le\sqrt\pi\|D_bF\|_b`$ therefore give

```math
 \|(C_i-\bar C)(u)\|_{\rm shell}<6 e^{-u/2},\qquad
 \|(W_i-\bar W)(u)\|_{\rm shell}<0.0025 e^{-u/2}.
```

The nonconstant momenta at each site are bounded there by a constant times $b^{-1/2} e^{u/2}$. These are bounds on the Heisenberg operators acting on inputs in the enlarged shells.

Use a product $\Gamma_u$ of smooth multipliers between zero and one. For each relative coordinate $F_i-\bar F$, use one factor equal to one in the inner band and vanishing outside the outer band, with the absolute radii below. For each of the two means, use one such factor $\gamma(v_F)$ with
$$
 v_F=\frac{\bar F-\bar F^c-u\bar p_F^c}{1+u}.
$$

| Variable | Inner radius | Outer radius |
|---|---:|---:|
| Relative clock $C_i-\bar C$ | 200 | 400 |
| Relative output $W_i-\bar W$ | 0.015 | 0.025 |
| $v_C$ | 200 | 400 |
| $v_W$ | 0.02 | 0.04 |

By applying $M$ powers before taking a relative tail norm, the cost of each relative tail is at most $4^{-M}e^{-Mu/2}$. If a nonconstant momentum acts first, include its multiplier above. Each mean tail has norm $O(\delta)$ by the exact free motion of the mean. Thus $`\|(1-\Gamma_u)\psi_u\|=O(\delta+N4^{-M})`$ uniformly.

To estimate the Schrödinger residual divided by $\eta$, commute the free Hamiltonian with the cutoff. The relative terms have integrated norm at most
$$
 O\left(4^{-M}(N+N b^{-1/2}+\eta N^2/b)\right).
$$
Indeed each gradient is supported in its relative tail and contracts with a relative momentum on its right. The Laplacian has at most order $N^2$ terms with at least one tail restriction, and the weights are fixed. Integration uses $e^{-(M-1)u/2}$. The Laplacian has no mean-relative cross term because their site gradients are orthogonal.

For a mean multiplier the explicit time derivative and the ordered first derivative combine **before** estimation. After removing the common phase factor, their action is exactly

```math
 \big(\partial_u\gamma(v_F)+\partial_{\bar F}\gamma(v_F)\bar p_F\big)\psi_u
 =\frac{\gamma'(v_F)}{(1+u)^2}\, U_f(\Delta\bar p_F-\Delta\bar F)\psi .
```

The identity uses $\bar F U_f=U_f(\bar F+u\bar p_F)$. The second derivative contributes at most $\eta\sup|\gamma''|/[2\pi(1+u)^2]$. The two contributions together integrate to $O(\delta+\eta)$. Without the cancellation the direct estimate on the first derivative would decay only as $1/(1+u)$. These calculations hold first on smooth vectors in the projected nonconstant shells. Approximation in the graph norms of the two uniform positions and momenta, and in norm in the other fields, gives the integrated estimate on $\psi$ as in Escape §4.

## 4. A rotation on the support of the comparison state

Throughout the support of $\Gamma_u$,

```math
 z_{\rm lo}=0.0158+0.99756u-0.0004(2+u)
 <z_i<
 0.016+1.00244u+0.0004(2+u)=z_{\rm hi}.
```

In particular $z_i>0.014$ for all $u\ge0$, so the original target is free there, including at bond midpoints. Also $f=0$ through $u=1$ and $f=1$ from $u=2$. Put $L_W=0.015+0.04(1+u)+0.025$. For $u\ge1$,

```math
 \begin{aligned}
 d_i&>0.87376u-L_W-0.53z_{\rm hi}>0.1 &&(-),\\
 d_i&<0.224536u+L_W-0.53z_{\rm lo}<-0.1 &&(+).
 \end{aligned}
```

The affine gaps increase with $u$. Thus whenever $f'$ can be active the discriminator $m$ is exactly one or zero throughout the comparison support, with a strict margin.

Define two time-independent multiplication unitaries

```math
 {\cal V}_-=\prod_{i\text{ selected}}\exp[-i\pi f(z_i)Y_i/2],
 \qquad {\cal V}_+=I .
```

In a neighbourhood of the support the actual Hamiltonian agrees with $\mathcal V_\pm H_f\mathcal V_\pm^\dagger$ on its corresponding comparison state. Indeed conjugating $P_C$ by $e^{-i\theta Y}$ adds $`(\eta/b)\partial_C\theta\,Y`$ and the bond terms commute. Only the proof uses two comparisons. The same Hamiltonian (1) handles both launches.

Use the vector $\mathcal V_\pm(\Gamma_u\psi_u\otimes|0\cdots0\rangle)$. At $u=0$ its norm distance from the actual solution is $o(1)$ by (2) and the discarded norm bounds. Its residual divided by $\eta$ is just the rotated cutoff residual of §3. The integral over the entire future is $o(1)$. Unitarity and integration of the equation bound the distance at every delay by the sum of those two errors. From $u=2$ the comparison spin factor is exactly $|1\cdots1\rangle$ for the negative pulse and $|0\cdots0\rangle$ for the positive pulse, since $-iY|0\rangle=|1\rangle$. The actual probability of any wrong spin in a terminal read is bounded by the **square** of the norm distance.

**Repeated inspections.** At any finite sequence of times $u_j\ge2$, insert projections onto the correct spin outcomes, possibly on subsets. Follow the unnormalized branch on which every answer was correct. Each projection fixes the comparison vector and contracts the distance to it. Between inspections only the residual over that interval need be added. Hence the final distance has the same bound independent of the number of inspections. The squared norm of this branch is the probability of all answers being correct. The comparison norm is uniformly $1-o(1)$, so that probability is $1-o(1)$, even for a number of inspections growing with refinement. This concerns ideal projective inspections. It does not account for the energy, duration, or physical storage of the inspection results.

## 5. A single local observer costs less in this proof

For the weaker scaling $\eta=o(b^2)$, consider the family of **one-memory experiments**, one possible site at a time. Let $e_i^\pm$ denote the time integral through $S$ of the norm of the perturbation divided by $\eta$ acting on the undisturbed solution with one ready spin at site $i$. Cauchy–Schwarz in time and the estimate preceding (2) give
$$
 b\sum_i\big[(e_i^-)^2+(e_i^+)^2\big]
 \le C_4\big(\delta^2+(\eta/b)^2\big)=:\epsilon^2\longrightarrow0 .
$$
The constants are independent of the selected site. Everything after $S$ in §§3–4 already works with this weaker scaling, with uniform norm error $o(1)$ in addition to $e_i^\pm$.

* A uniformly sampled site, chosen independently of the launch, works with probability tending to one, for **both** signs. At most a fraction $\epsilon^2/(\pi a^2)$ of the sites have either early bound larger than $a>0$.
* For any prescribed spatial point, even an endpoint, choose a shrinking interval around it with length $L_b$ much larger than $b+\epsilon^2$. Some single site inside has combined squared early bound at most $\epsilon^2/(L_b-2b)$. The site can be chosen before the sign is known and approaches the prescribed point. A random site in the interval also works in probability. This does not give a specific preassigned sequence of cells at that scaling.
* More generally, choose $k_b\le N$ sites uniformly without replacement. Sum the **time integrals of the squared instantaneous bounds** and use Cauchy–Schwarz in time as above. The expected squared norm error through $S$ is at most $C_5[k_b\delta^2+(k_b\eta/b)^2]$ by orthogonality of the one-flip terms. Hence one can even take $k_b\to\infty$ provided $k_b\delta^2\to0$. This gives agreement of the whole selected set, with high probability over the placement and the quantum result.

The positions of successful sites here are predicted from the preparations or randomized independently. Selecting a site using the actual message would invalidate the experiment.

## 6. What has been supplied

Both orientations are stable in the absence of coupling. There is no level splitting, uncontrolled environmental noise or misalignment in the memory. The experiment adds a small connection to a **reduced regulated** quantum Hamiltonian. It does not derive spins, a preferred basis or a four-dimensional stress tensor for these memories. A constant discriminator $m=1$ would turn both memories the same way. The sign sensitivity is a designed interaction, with reference values for $W$ and $\chi$. The theorem is about the compatibility and cost of an internal record under one law. It supplies no mechanism selecting the law, no irreversible collapse, and no argument that feeling occurs.
