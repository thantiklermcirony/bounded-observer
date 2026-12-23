# Exchange triggered by the packets themselves

**R67 follow-up · 24 December 2026**  
[Scheduled version](README.md) · [Hamiltonian of a single site](../Inside-Recoil/Volume/README.md) · [Numerical bounds](autonomous-results.txt) · [Source](autonomous.py)

Replace the central scheduled gates by a single time-independent, nearest-neighbor Hamiltonian throughout sensing. The clock packets themselves switch on the charge current. This removes an assumed intervention at the most sensitive part of the measurement. The result concerns a fixed graph with an imposed time parameter. Preparation, decoding and the choice of a final deadline remain external.

**Claim.** In the specified finite parameter trial the decision loss is below $1.69\times10^{-7}$ and the probability of actual transfer in any given pair exceeds $0.8079$. The transfer test is a marginal probability for a specified pair, without postselection. It does not assert that every pair transferred simultaneously. All bounds refer to the model.

## 1. An interaction with no scheduled midpoint

Keep the 8192 sites, rounded signs, pulse profiles, definitions of $u,y,h,D,G,L_j,M_j$, constant incoming charges and pair matching of [the scheduled protocol](README.md). Take a narrower packet on $[-4.54,-4.46]$ with the same sine-cubed shape, phase $e^{iky}$, $k=hP$, $P=2^{42}$. The measurement runs from time zero to 9. Write

```math
 g(u)=\begin{cases}\cos^4(2\pi u)&|u|<1/4,\\0&\text{otherwise},\end{cases}
 \qquad g_i=g(s_i/h).
```

For a pair let $v=|11\rangle$, $w=(|02\rangle+|20\rangle)/\sqrt2$ and $J=i(|w\rangle\langle v|-|v\rangle\langle w|)$. This Hermitian matrix has norm one, conserves the pair's charge and sends $v$ under rotation through angle $a$ to $\cos(a)v+\sin(a)w$. Define
$$
 V=\lambda\sum_{\rm matched\ pairs}g_i g_j J_{ij}+
             \tfrac18\sum_{\rm all\ edges}g_i g_j,\qquad
 \lambda=128\pi/35.
$$
All coefficients are set by local field readings. The second term transfers momentum between the clock variables in the sense that each feels a force depending on its neighbor. No conservation of the sum of the clock momenta is assumed.

Write $A_i=\sqrt{p_{y_i}^2+h^2q_i^2 G(s_i)}$, with $q_i$ now a charge operator. The actual Hamiltonian on a fixed logical alternative is the sum of shifted site operators and $V$. In the full graph the shifted site operator is controlled by its own working register. On the code subspace of identical memory labels,

```math
 H_j=M_j\left(\sum_i A_i\right)M_j^*+V
           =M_j\left(\sum_i A_i+V\right)M_j^* .
```

This is exact. Wherever a pair exchanges charge both clock coordinates lie in the interval of constant $L_j$. The two shifts are identical there, so only the conserved total charge of the pair enters. Off that support the pair coupling vanishes. The scalar links commute with all shifts. No clock has to be checked or reset at a scheduled moment. The transformed Hamiltonian is independent of the memory alternative. It retains the unknown matter law.

Each $A_i$ is positive, and the entire interaction is bounded on this finite graph. It defines a self-adjoint semibounded evolution on the free domain and conserves its energy during sensing. The initial state has finite energy. One may shift the energy zero by a scalar without affecting any prediction. This is a local Hamiltonian in the graph sense, with unbounded on-site generators. It is not an assertion of a strict causal cone for continuous graph time.

## 2. A crossing bound for dynamically exchanging charges

For the transformed evolution replace one generator $A_i$ at a time by $p_{y_i}$. To test a specified pair replace both generators of that pair. These comparison evolutions are mathematically unitary and need not be physically positive-energy models. The replaced coordinates translate at unit speed. Along their characteristics the remaining variables have their full dynamics, including exchange. Only the terms involving those coordinates need to be differentiated.

In detail, regard all other variables, including the charges, as a Hilbert space of values. Along the characteristics the remaining generator is a fixed self-adjoint operator plus a bounded operator-valued potential. In the interaction picture of that fixed operator its derivatives with respect to one translated position have norm bounds
$$
 m_r=(\lambda+6/8)(8\pi)^r,\qquad r=1,2,3.
$$
Only one pair term and at most six clock links are incident. On the support of the gate $u$ has unit slope in $y$, and the Fourier coefficients of $\cos^4$ have absolute sum one. The first three derivatives vanish at the support boundary. Elsewhere these derivatives are zero. The packet can intersect the gate for at most $t_0=0.5+0.08=0.58$ time units, since the gate width in $y$ is exactly $0.5$.

Differentiate the transported solution after removing $e^{iky}$ and the scalar translation phase. For derivative order $r$, the homogeneous evolution is unitary and the source is the sum of the products of the $`a`$th derivatives of the potential and $`(r-a)`$th derivatives of the solution with coefficients $\binom{r}{a}$ for $1\le a\le r$. This follows by bounded differentiation of the integral equation on the characteristic. Equivalently use position difference quotients in that equation. Translation fixes the support in the moving frame. Using its initial derivative bounds $(3\pi/0.08)^r$, integrate these three inequalities successively up to active time $t_0$. They give
$$
 d_1=3\pi/0.08+m_1t_0,\qquad d_2=d_1^2+m_2t_0,\qquad
 d_3=d_1^3+3d_1 m_2t_0+m_3t_0 .
$$
The same proof applies to either variable in the two-site replacement. A derivative with respect to one variable does not differentiate the neighbor's position.

The [previous one-site residual](README.md) applies with these derivative bounds,
$$
 \delta=\frac{3d_2+8h^2+(d_3+8h^2d_1)/k}{k}.
$$
In Duhamel's comparison the interaction is identical on both sides, including the exchange term. No commutation of the evolving charges with the free propagation is assumed. The replacement costs at most $9\delta$ in norm per replaced site. These estimates can first be applied on smooth initial product packets. The compared and actual free operators have first-order domains in each compared variable, and the bounded smooth multiplication potentials preserve the required local regularity.

The translated packet reaches $[4.46,4.54]$, beyond the pulse. Replacing one site at a time bounds its marginal miss probability by $(9\delta)^2$. The amplitude outside whole-array completion is at most $`9\sqrt n\,\delta`$. Total charge stays $n=8192$. On the completed sector the common angle shifts thus give exactly the trinary phase of the scheduled trial. The error is at most

```math
                  (9\sqrt n\,\delta+\eta)^2.
```

There is no additional midpoint error here. The numerical bound uses $\eta=1.32\times10^{-11}$.

## 3. Did charge really move?

A decoupled gate would be a poor test. In the comparison replacing both generators of one chosen pair, the only operator changing its charges is its $J$ term. All clock links are scalar in the pair charges, and all other pairs are disjoint. Along the two translated characteristics this rotation therefore integrates exactly, irrespective of the rest of the network. Inside the gate $u=y+\mathrm{constant}$ for both sites. Their separation $d$ has $|d|\le0.08$. The angle is

```math
          \theta(d)=\lambda\int_{\mathbb R}g(r)g(r+d)\,dr.
```

Here $\int g^2=35/256$, $\int(g')^2=5\pi^2/4$. By translation and the fundamental theorem of calculus the autocorrelation is at least $\int g^2-d^2\int(g')^2/2$ and at most $\int g^2$. The maximum angle is $\pi/2$. The comparison probability of a $02$ or $20$ outcome is consequently at least $`p_*=0.80799`$ with the stated parameters. The [script](autonomous.py) uses the full lower enclosure. The spatial average of conditional probabilities preserves that lower bound.

For the actual state, projection onto that pair's transferred charge sector changes in norm by at most $18\delta$ from the comparison. The final angular shifts commute with this projector. Thus $`(\sqrt{p_*}-18\delta)^2`$ is a lower bound when the parenthesis is positive. This argument applies to each pair independently of the logical setting. No extra charge measurement is performed during the decision trial.

**What this settles.** Fixed charge at every site and an externally scheduled exchange are unnecessary in this graph. Motion of charge is compatible with an intact phase record when the interaction commutes with the accumulated angular translations. Preparation and decoding remain ideal, a large clock momentum was spent, and coupling the same network to local gravitational constraints is still open. The operator analysis is written mathematics. The interval script checks the constants and a separate quadrature checks the pair overlap.
