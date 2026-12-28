# Four arrangements, one local switch and a lower bound on the time to know

**R330 · Daniel John Murray · Finite construction and written proof for review**

[Overview](README.md) · [Why use four?](Offset.md) · [Lean on the contrast](Pair.md) · [All states in a two-site example](Full.md) · [Memory](Marks.md) · [Calculations](four.txt)

Can a physical system find out whether a proposed subtraction makes every ground energy equal? It cannot read a common additive constant. It can test how the energy of a change at one end depends on the other end. A static switch at just one end suffices in the following model. Its answer takes exponentially longer to resolve as the separation grows.

## 1. A counterexample inside finite quantum mechanics

Use a chain graph of $n\ge2$ sites. Distance means number of links. No embedding, angles or spatial metric beyond this graph are required. Set $\hbar=1$ and choose the base hopping as energy unit. For binary controls $a,b$ let $L_{ab}$ have $n$ columns. Its first $n$ rows are diagonal with entries $\sqrt{1+a}$ at the first site, $\sqrt{1+b}$ at the last and 1 elsewhere. Append the $n-1$ rows of a signed nearest-neighbour difference matrix. Then

```math
 M_{ab}=L_{ab}^\dagger L_{ab}
       =I+\mathcal L+aP_1+bP_n,\qquad
 h_{ab}=\begin{pmatrix}0&L_{ab}^\dagger\\L_{ab}&0\end{pmatrix},
```

where $\mathcal L$ is the path Laplacian and $P_j$ the site projectors. The one-particle matrix $h$ has $n$ pairs of signed singular values and $n-1$ zero levels. In every chain impose **exactly $n$ spinless fermions**, with no interactions beyond this hopping. The many-body Hamiltonian $H_{ab}$ is the sum of the one-particle action in the antisymmetric sector. Its dimension is $\binom{3n-1}{n}$. Filling all the negative levels gives a unique ground ray with energy

```math
 E_{ab}=-\mathrm{tr}\sqrt{M_{ab}}
```

and gap at least 1 since $M_{ab}\succeq I$. The fixed number is essential to uniqueness here. The extra zero modes could be occupied in an unrestricted space.

Let $\Delta_n=E_{00}+E_{11}-E_{01}-E_{10}$. Every sum of scalar costs which can see at most one of the two controls contributes **zero** to $\Delta_n$. This includes a common rule inspecting neighbourhoods of radius $R$ whenever $`2R<n-1`$. It applies to the same rule on every arrangement. A scalar selected using the whole graph and its settings need not cancel.

## 2. The contrast is nonzero at every finite separation

For $w\ge0$ write $R=(M_{00}+w^2I)^{-1}$. Then

```math
 \Delta_n=-\frac{1}{\pi}\int_0^\infty
 \log\left(1-\frac{R_{1n}^2}{(1+R_{11})(1+R_{nn})}\right)\,dw>0.
```

For positive $p,q$, the integral of $\log((w^2+p)/(w^2+q))$ from zero to infinity equals $\pi(\sqrt p-\sqrt q)$ by differentiation and the equal case. Apply this to the eigenvalue sums, then use the rank-two determinant formula for the two endpoint changes. The resolvent is positive definite with strictly positive end-to-end entry by the tridiagonal cofactor. Thus the fraction lies strictly between zero and one. The integral converges, including at zero because of the gap. This is a finite-chain instance of the interaction-energy subtraction discussed in [prior work](Prior.md). The sign here comes from filling the negative branch.

Adding one diagonal unit changes $\mathrm{tr}\sqrt M$ by the integral of $`\tfrac12 (M^{-1/2})_{nn}`$ along that change. This follows by differentiating the trace spectral function, or the same determinant integral. The integrand is positive and strictly below $1/2$ away from zero control because $M\succeq I$ and the endpoint has positive weight above energy 1. Subtracting the two increments shows $0<\Delta_n<1/2$.

The [minimax error](Pair.md) in fitting the four energies by separate endpoint contributions is precisely $\Delta_n/4$. This is a limit on scalar additions. The hopping law itself is local and generates the interaction energy.

## 3. A quantitative scale without fitting the fourth reading

Put $x=1+w^2$, $\alpha=\mathrm{arcosh}(1+x/2)$, $\alpha_0=\mathrm{arcosh}(3/2)$ and $s_0=\sinh\alpha_0$. The tridiagonal determinant recurrence gives

```math
 \det(M_{00}+w^2I)=x\frac{\sinh(n\alpha)}{\sinh\alpha},\qquad
 R_{1n}=\frac{\sinh\alpha}{x\sinh(n\alpha)},\qquad
 R_{11}=R_{nn}=\frac{1-\sinh((n-1)\alpha)/\sinh(n\alpha)}{x}.
```

Indeed the leading minors up to $n-1$ start with $1,x+1$ and obey $d_k=(x+2)d_{k-1}-d_{k-2}$, giving $d_k=[\sinh((k+1)\alpha)-\sinh(k\alpha)]/\sinh\alpha$. Use $x+1$ in the last step and the two cofactors.

For $0\le w\le1/\sqrt n$, $x\le1.5$ and $\alpha-\alpha_0\le w^2/(2s_0)$. The fraction inside the logarithm is bounded below by $4s_0^2e^{-2n\alpha}/(x+1)^2\ge0.8e^{-2n\alpha}$. Integrating and using $-\log(1-q)\ge q$ gives the explicit floor

```math
 b_n=\frac{0.8}{\pi\sqrt n}e^{-2n\alpha_0-1/s_0}\le\Delta_n .
```

The scale of this bound is correct, including its power of $n$. More precisely,

```math
 \Delta_n\sim
 \frac{4s_0^2}{(2-e^{-\alpha_0})^2}
 \frac{\sqrt{s_0}}{2\sqrt{\pi n}} e^{-2n\alpha_0}.
```

To see it, write the fraction as $q_n(w)e^{-2n\alpha}$ using the formulas above. The functions $q_n$ are uniformly bounded on the positive axis since $\sinh\alpha/x$ is bounded and $1-e^{-2n\alpha}$ stays away from zero. Near zero they converge uniformly to a continuous function with value $4s_0^2/(2-e^{-\alpha_0})^2$ at zero. The relative error of replacing $-\log(1-q)$ by $q$ tends uniformly to zero. On a fixed interval about zero use $w=z/\sqrt n$ and $\alpha=\alpha_0+w^2/(2s_0)+O(w^4)$. A positive quadratic lower bound on $\alpha-\alpha_0$ there gives an integrable Gaussian majorant. Outside that interval the integral is exponentially smaller by factoring out $e^{-2(n-1)\alpha}$ and retaining the integrable $e^{-2\alpha}$. The remaining Gaussian integral gives the constant.

[The script](four.py) integrates the positive expression with two quadrature orders. Direct subtraction of four large energies quickly loses precision. The [table](four.txt) checks ordinary diagonalization only at short lengths and uses the scaled integral for long chains. Neither numerical method is the proof of strict positivity.

| Sites | Ground contrast | Read time for the single switch using $g=b_n/20$ |
|---:|---:|---:|
| 2 | 0.009103 | $2.00\times10^4$ |
| 4 | 0.0001327 | $1.33\times10^6$ |
| 8 | $4.19\times10^{-8}$ | $4.16\times10^9$ |
| 16 | $6.05\times10^{-15}$ | $2.86\times10^{16}$ |

Time is measured in inverse hopping units. These are model calculations without an assignment to a physical material.

## 4. Turn four arrangements into a single experiment

Use two independent copies with fixed particle numbers. The arms of a switch use Kronecker sums

```math
 A=H_{00}\boxplus H_{11},\qquad B=H_{01}\boxplus H_{10},\qquad
 K=\begin{pmatrix}A&gI\\gI&B\end{pmatrix}.
```

The left settings remain fixed, one on and one off. The switch exchanges the right settings. Its conditional term $B-A$ is a difference of two right-end hoppings, so the two right ends and the switch can be together. The energy gap between the arm grounds is exactly $\Delta_n$. Any common, identical, separate one-end scalar rule applied to both copies cancels from that difference. An uncontrolled relative bias on the switch or different laws for the copies can imitate a residual.

### Why the two grounds overlap

Write $s$ for the magnitude of their overlap. Here $s\ge0.95$ for every $n$. The proof matters since near-orthogonal inputs would suppress even resonant transfer.

Consider one chain, varying the last hopping $d$ from $1$ to $\sqrt2$ with other terms fixed. Its many-body Hamiltonian is affine in $d$. Put $F(d)=\mathrm{tr}\sqrt{M(d)}$ and $`p=(M^{-1/2})_{nn}`$. We have $F'=dp$. Let $X,Y$ be independent inverse singular values sampled with the spectral weights of the last site in $M$. Then

```math
 F''=p-d^2\mathbb E\frac{2X^2Y^2}{X+Y}
 \le p-d^2p^3\le\frac{2}{3\sqrt3}.
```

For the derivative use $M'=2dP_n$. In the eigenbasis, differentiating $M^{-1/2}$ multiplies each perturbation entry by the divided difference $-X^2Y^2/(X+Y)$, including the coincident limit. This follows by differentiating the square-root identity, solving the resulting entrywise sum equation, then differentiating the inverse. Cauchy–Schwarz gives the middle bound using $\mathbb E XY=p^2$ and $\mathbb E(X+Y)/2=p$. The last bound maximizes $p-p^3$ for $p\ge0$.

Use the ground of each endpoint Hamiltonian as a trial vector for the other. Each energy excess is at least $1-s_i^2$ by the gap, with $s_i$ the single-chain overlap. Their sum is $(\sqrt2-1)(F'(\sqrt2)-F'(1))$, since the expected hopping is the derivative of the simple ground energy $-F$. Thus $1-s_i^2\le(\sqrt2-1)^2/(3\sqrt3)$. Multiplying the two overlaps gives $s\ge1-(\sqrt2-1)^2/(3\sqrt3)>0.95$.

### Where the switch goes

Launch in the ground of arm A, with the switch on A, and choose $g=b_n/20$. Let $E_A$ be that arm's ground energy. For any time the norm of $(K-E_A I)\psi$ stays at its initial value $g$. Removing the coupling costs at most another $g$. Every energy of B is at distance at least $\Delta_n$ from $E_A$ because the excitation gap is at least 1 and $\Delta_n<1/2$. Hence the transfer probability is at most $4g^2/\Delta_n^2\le0.01$ **at every time**.

For comparison suppose the two ground energies really align and the excitations and overlaps remain as above. One can make such a positive control by adding the known scalar $\Delta_n$ to B. This bias is a separate intervention, not a consequence of any common edge price. With $P$ now projecting onto the two ground vectors in their respective arms, the same conserved norm gives $`\|(I-P)\psi\|\le2g`$. The exact projected trajectory differs from that under $PKP$ by at most $2tg^2$, by integrating the coupling to the complement. At $t=\pi/(2g)$ the ground transfer amplitude thus has magnitude at least $\sin(\pi s/2)-\pi g\ge0.91$, using $g<0.01$. The probability is at least 0.8281. [Lean checks](Pair.lean) cover the scalar steps. [Full dynamics](Full.md) includes the excited states, bias and disconnected controls.

## 5. Why the long wait cannot simply be removed

Compare the natural and aligned hypotheses with the same launch and any shared controls. The two total Hamiltonians differ by $\Delta_n$ times the projector onto one setting. After removing a common phase their difference has norm $\Delta_n/2$. Variation of constants bounds the final vector distance by $t\Delta_n/2$, also with idle auxiliary systems and common unitary controls. This bounds every effect's probability difference. A constant distinguishing advantage therefore costs at least order $1/\Delta_n$ in interrogation time for this single coupling to the unknown term. The explicit test takes that order. Parallel access to multiple independently supplied instances changes the resource accounting.

Nothing here establishes an instantaneous remote effect. Ground preparation can require communication throughout the chain. The Hamiltonian and preparation are assumed, as is the absence of a confounding switch bias. A common zero of energy is inaccessible. The four-arrangement comparison tests a **relative interaction energy**, without determining an absolute vacuum energy or a gravitational field equation.

[How to store the result without a timed pulse](Marks.md) · [What can cancel this whole family of residuals?](Select.md)
