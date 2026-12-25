# Can three piston strokes select the matter energy?

**R171 · A bounded rest experiment** · [Guide](README.md) · [Exact controls](stress.py) · [Output](stress.txt)

Double the length of a cell three times without changing its transverse area. Record signed work in the same energy units. Compare twice the first reading plus twice the third with five times the second.

**Theorem.** In the local scalar and gauge model below, if these readings balance at every zero-total-momentum preparation in a bounded neighborhood, the energy belongs locally to the R170 mixed family. Thus every principal wave has the calibrated speed there. The test requires no reference values of the energy at rest, no fitted nonlinear coefficients and no stability assumption on arbitrarily large loads. It requires an exact equation for work on a continuum of states. No experiment establishing that equation is claimed.

## 1. Scope and the measured equation

Work in a calibrated orthonormal frame at fixed field labels, with a homogeneous bulk energy density $F$ that is $C^6$ on an open ball about zero. Use the R170 canonical scalar momenta per volume $q_A$, gradients $k_i^A$ and gauge vectors $V_i=(D_i,B_i)$, including any finite number of species. Let

```math
 J=\begin{pmatrix}0&I\\-I&0\end{pmatrix},\qquad
 j_i(x)=q_A k_i^A+\tfrac12\epsilon_{ijk}V_j^T J V_k=\tfrac12 x^T K_i x.
```

Sum repeated labels. Assume proper spatial rotation invariance, $DF(0)=0$, the fixed vacuum normalization $D^2F(0)=I$, and the full calibrated flux law $j(DF)=j(x)$ on that ball. The spatial metric, choice of canonical fields and flux law remain physical inputs. The clocks and gravitational constraints of the earlier argument are not reconstructed here.

For a piston along axis one let $P_1=K_1^2$, the projector on $q,k_1,V_2,V_3$. Define $T_1(t)=I-P_1+tP_1$. With length multiplied by $1/t$ hold fixed the integrated scalar momenta, scalar differences across each edge and electric and magnetic fluxes through each face. The volume increases by $1/t$. Exactly the entries in $P_1$ scale by $t$. Then $j_1$ scales by $t^2$ and $j_2,j_3$ by $t$. Hence a state with **all three components zero** remains at rest, including states with internal counterflows. The other axes follow by permutation.

Assume reversible bulk work with those controls. For $`0<b<1`$, set

$$
 U_m=b^{-m}F(T_i(b^m)x),\qquad W_m=U_{m+1}-U_m.
$$

These are energy and work done on the contents per initial volume. Use **one fixed** $b$ and the same equation for every rest input in the ball and each axis,

$$
 \boxed{W_2-(b+b^{-1})W_1+W_0=0.} \tag{1}
$$

For doubling, $b=1/2$. Under rotational symmetry a single piston orientation suffices if all rotated preparations are available. Reversibility by itself does not give (1). The cell ends with different dimensions and fields, so this experiment does not constitute a closed work cycle.

The interpretation demands source-free flux control, fixed material coefficients and negligible or subtracted heat, apparatus, wall and dynamical work. A frozen local model can be represented by periodic fluxes and affine scalar backgrounds. A literal finite cell with charges, varying potential, changing geometry or appreciable boundary layers needs a separate accounting. In particular a gradient need not remain compatible with fixed field labels throughout a macroscopic body.

## 2. From three work readings to a restriction on every Taylor coefficient

Equation (1) at the successively diluted inputs gives the same recurrence for all triples $W_m,W_{m+1},W_{m+2}$, since changing the initial volume multiplies the readings by a common factor. Thus $U_m$ is a linear combination of $b^{-m},1,b^m$.

At every purely passive load $y$, the active gradient is zero. To see this, write $K$ for $K_i$ restricted to the active space, $g$ for the active gradient and $P$ for its active Hessian at $y$. Flux differentiated there gives $PKg=0$. Wherever $g=0$, the second-order comparison gives $PKP=K$, hence invertibility. The zero set of $g$ is therefore both open and closed in the passive ball and contains zero. Comparing the recurrence with the expansion as $m\to\infty$ now gives, for rest $y+z$ with active $z$,

$$
 F(y+z)=F(y)+\tfrac12 z^T P(y)z. \tag{2}
$$

Indeed the constant term of $U_m$ vanishes and its other two coefficients are the value and half second variation. This supplies (2) for every real contraction, even though only one step ratio was tested.

The three contractions commute and preserve rest. Thus $F(T_1(t_1)T_2(t_2)T_3(t_3)x)$ is affine separately in each $t_i^2$ on $[0,1]^3$. With all $t_i=t$ the arguments are $(t^3q,tk,t^2V)$. On rest data the only allowed powers are $0,2,4,6$. The same restrictions hold separately for each homogeneous Taylor polynomial through degree six, by varying the overall amplitude of the rest input. The converse is immediate for a quadratic plus a passive constant on each active slice.

## 3. How the flux law fixes the surviving terms

Here is a derivation of the classification from **rest-only** work. Write $H_m$ for an ordinary homogeneous Taylor term of degree $m\ge3$. When lower terms beyond the vacuum quadratic have been removed, comparing degree $m$ in flux gives

$$
 D H_m(x)\cdot K_i x=0.
$$

Thus $H_m$ is invariant under $S_i(s)=\exp(sK_i)$. The scalar action is a hyperbolic exchange of $q,k_i$ and the transverse gauge action for axis one has generator $(V_2,V_3)\mapsto(JV_3,-JV_2)$. These are polynomial coefficient identities. We may use $s=\mathrm i\pi/2$ by analytic continuation of the identity, with $\mathrm i^2=-1$. It exchanges $q,k_i$ with factors $\mathrm i$ and acts by $\mathrm i K_i$ on the transverse vectors. Passive slots are fixed. No complex physical preparation is required.

Three useful consequences follow.

* Each sector of a given number of scalar slots is separately invariant. Odd numbers of scalar slots vanish. Compose $S_i(\mathrm i\pi)$ with a spatial half turn about $i$. This negates all scalar slots and preserves the gauge slots.
* An invariant homogeneous polynomial of positive degree vanishing at rest is zero. At a nonzero absolute maximum on the unit sphere its derivative is a nonzero multiple of $x$ by Euler's identity. Invariance forces $j_i(x)=0$ there. The same proof works on the pure scalar subspace.
* We can rotate a real gradient array so that its three rows are mutually orthogonal in the normalized species coordinates, by diagonalizing their Gram matrix.

### Cubic terms and the gauge obstruction

By rotations and the scalar parity above, a mixed cubic is

$$
 q_A k_i^B R_{AB}^T V_i+
 \tfrac12\epsilon_{ijk}k_j^A k_k^B L_{AB}^T V_i.
$$

Take $L$ skew in $A,B$. The boost equation on the $q^2 V$ terms makes $R$ skew, and on $q_A k_2^B V_3$ gives $L=JR$. To remove this cubic use the change of variables

```math
 \Omega_i=\tfrac12\epsilon_{ijk} L_{AB} k_j^A k_k^B,\qquad
 V'_i=V_i+\Omega_i,\qquad
 q'_A=q_A+k_i^B R_{AB}^T(V_i+\tfrac12\Omega_i).
```

It preserves $j$ by cancellation of the scalar and gauge terms and has a triangular inverse. Its passive output is purely passive, and its active output is linear in the active input, at fixed passive data. Thus it commutes with every contraction. The active matrix $T$ satisfies $T^TKT=K$, hence $TKT^T=K$, preserving flux under substitution of the inverse. The transformed energy satisfies the same work test in a possibly smaller ball and its only remaining cubic $C$ is purely gauge.

By rotation invariance $C$ is an alternating trilinear form on $V_1,V_2,V_3$. On pure gauge states at rest the quartic term $H_4$ is zero by the forbidden weight eight. The degree-four flux equation shows that

$$
 I_4=H_4-\tfrac14 DC\cdot DC
$$

is boost invariant. Indeed $D H_4\cdot K_i x=-DC\cdot K_i DC/2$ while $DC$ transforms by the inverse transpose. Use the bilinear dot product on complex arguments.

Take $V=(a,b,0)$ with $a^T Jb=a^T b=0$. This is at rest. The first imaginary exchange sends it to $(a,0,-\mathrm i Jb)$. The quartic still vanishes there because it vanishes at every real $(a,0,rJb)$ and is polynomial in $r$. Initially $DC$ has only a third spatial component. Its squared bilinear norm changes sign under the exchange. Invariance of $I_4$ forces that norm to be zero, so $C(a,b,\cdot)=0$. Among any three distinct standard basis vectors two are orthogonal and are not symplectic partners. Alternation now forces $C=0$.

### Quartic terms

Now $H_4$ itself is invariant. The pure gauge sector vanishes by the rest maximum argument. For pure scalars the $q k^3$ term alternates in the three gradient labels by rotation. The imaginary exchange of $q,k_i$ makes it alternating in all four field labels, since the product gains a minus sign. Remove it by adding to $`q'_A`$ the shift

$$
 \tfrac1{3!}\mathcal B_{ABCD}\epsilon_{ijk}k_i^B k_j^C k_k^D
$$

for that alternating tensor. Its contraction with any row of $k$ vanishes. The shift has the same preservation properties as the first change.

On pure scalar rest states higher powers of $q$ in degree four have forbidden weight. With $q=0$, the only allowed monomials have two entries from each of two gradient rows. Rotate the rows to orthogonality and test each pair separately. The imaginary exchange of one row into $q$ gives zero by the forbidden $q^2 k^2$ coefficient on orthogonal inputs. Polynomial continuation applies since the new momentum row can be scaled arbitrarily along a real line at rest. Thus this entire scalar sector vanishes.

For the two-scalar two-gauge sector, the $q^2 V^2$ coefficient vanishes by weight ten on states with $k=0$ and all gauge vectors parallel. This suffices for arbitrary $V$ by rotation invariance, since only their dot products enter and parallel vectors polarize the coefficients. Boosting the pure $q$ input along any direction, with gauge transformation invertible, shows the polynomial vanishes when the four scalar rows are proportional to a common species vector. The boost generates an open timelike set of row multipliers, enough for polynomial identity. Thus the scalar pair alternates in spacetime slots and in species slots.

For each species pair the coefficient of $q_A k_1^B$ is $V_2^T Z V_3$ with $Z$ skew by rotations. It vanishes when $V_2^T J V_3=0$. Indeed take only those two gauge rows and scalar rows $q,k_1$ on distinct species. The input stays at rest and the coefficient has forbidden weight eight. Hence $Z$ is a multiple of $J$, since each row functional for fixed $V_2$ is proportional to the corresponding symplectic functional, and linearity fixes the factor. But $q\wedge k_1$ is fixed under the first boost, whereas $V_2^T J V_3$ has boost derivative $|V_2|^2+|V_3|^2$. The multiple must vanish. Rotations remove the other temporal pairs. Boosting $q,k_2$ into $k_1,k_2$ then removes the spatial pairs as well.

### Degrees five, six and the remainder

At degree five the only possible rest weight is six from $k^4 V$. Rotate the gradient rows to orthogonality and test one gauge entry in row $i$. Each axis must contribute active degree two, so the gradient counts are two in row $i$ and one in each other row. An imaginary exchange along $i$ leaves that gauge entry fixed and moves the doubled row into $q$. The resulting $q^2 k^2 V$ coefficient is forbidden by weight on the corresponding orthogonal rest family. Thus the $k^4 V$ polynomial is zero for every $k,V$ by linearity in $V$. Invariance and the rest maximum argument eliminate degree five.

At degree six only $k^6$ can survive at rest, with two factors per row. Rotate to orthogonal rows and exchange one row into $q$ as before. Its new weight is forbidden. Again invariance removes the entire term.

The transformed energy now agrees at rest with the free quadratic plus its constant. Indeed along $(t^3q,tk,t^2V)$ their difference is a polynomial of degree at most six and is $o(t^6)$ at zero. This removes even smooth remainders invisible to a Taylor expansion. Equality extends off rest on a smaller ball. To see this, compare with $E=|x|^2/2$ and subtract the energy constant. If either signed difference were positive somewhere, subtract a sufficiently small positive multiple of $E$ and maximize on a closed ball. The maximizer is off rest. Its derivative condition gives $DF=(1\pm c)x$ for some $c>0$. Flux forces the multiplier to be $1$ or $-1$, both excluded since $DF=x+o(|x|)$ near zero. This is the local R170 rest comparison.

Undoing the shifts gives exactly

$$
 F=F(0)+\tfrac12\big(|q'|^2+|k|^2+|V'|^2\big).
$$

Conversely the active linearity of the shifts gives $U_m=A b^{-m}+B b^m$ and hence (1). Each active Hessian is $T^TT$ with $T^TKT=K$. The canonical wave matrix $KT^TT$ squares to identity. The field-dependent couplings and the additive constant remain free. The theorem is local. Its written proof uses six derivatives. It has no Lean or experimental certification.

## 4. Finite readings, walls and a smooth counterexample

An additive apparatus energy $\alpha/t+\beta+\gamma t$ cancels from (1) exactly. This covers a fixed cap term and a side wall energy proportional to length. An unknown field-dependent wall law need not have this form. Reversing a stroke cannot distinguish two reversible contributions with opposite signs.

Here is a nonlinear scalar Hamiltonian with exact flux and identical vacuum data. Start from a velocity Lagrangian

$$
 L=f(s),\quad s=(v^2-|k|^2)/2,\qquad
 f(s)=s+10^{-6}\max(0,1-(12s+3)^2)^9.
$$

Set $q=f'(s)v$ and $F=qv-f(s)$. For $|k|\le2$ the map to $q$ is strictly increasing. Within the bump $v^2\le4$, and the first and second derivatives of its unscaled profile have magnitudes bounded by $216$ and $44064$. Hence $dq/dv\ge1-10^{-6}(216+4\cdot44064)>0$. The function has the required smoothness. Flux follows from $F_q=v$ and $F_k=f'(s)k$.

At $q=0$ start with a unit gradient parallel to the piston. **Every** successive doubling misses the bump since $s=-1/2,-1/8,-1/32,\ldots$. Starting instead at $|k|=3/4$ gives a positive residual in (1), about $2.56\times10^{-7}$. A reversible wall cost equal to the lost bulk energy cancels it exactly. A finite collection of sampled rest loads can likewise miss a bump placed between the samples. Independent control of the walls and coverage of the initial preparations are crucial.

**A finite error budget.** Put $d_m=W_{m+2}-(b+b^{-1})W_{m+1}+W_m$, $a=1+b+b^{-1}$. Subtract the passive term $F(y)b^{-m}$ and quadratic term $b^m z^T P(y) z/2$ from $U_m$ and call the remainder $r_m$. Define $h_m=\sum_{i,j\ge0,\ i+j\le m} b^{i-j}$, zero for negative indices. For any $N\ge1$,

$$
 r_0=-\sum_{m=0}^{N-1}h_m d_m
 +h_Nr_N+(h_{N-2}-a h_{N-1})r_{N+1}+h_{N-1}r_{N+2}.
$$

This follows by iterating $r_m=a r_{m+1}-a r_{m+2}+r_{m+3}-d_m$. The generating function of the weights is $1/[(1-z)(1-bz)(1-z/b)]$. Given a bound $M$ on the third derivative along $t\mapsto F(y+tz)$, use $|r_m|\le M b^{2m}/6$ in the final three terms. A bound $\eta_m$ on each residual reading error adds $\sum h_m\eta_m$ to the uncertainty. Finer dilution shrinks the Taylor remainder but can magnify systematic errors. This bounds the slice residual in (2) on the tested ray. It does not establish the global hypotheses from finitely many readings.

[The replay](stress.py) uses rational arithmetic for simultaneous scalar and gauge counterflows, both nonzero shifts, a four-form, wall terms, the missed bump and the finite error formula. The bounded neighborhood concerns field amplitudes. Each triple needs only a finite length change, but the theorem needs arbitrarily small initial loads and complete access to the rest family.
