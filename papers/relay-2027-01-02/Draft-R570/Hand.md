# Two polarized spins at the open midpoint

**Bounded Observer R570 · Conditional mathematical result for review**  
[Midpoint](../Draft-R569/Cut.md) · [Transfer](../Draft-R566/Fock.md) · [Approximation](../Draft-R566/Polynomial.md) · [Finite checks](hand.py) · [Output](hand.txt)

The two hands of the transfer already have unequal occupations. A reader who can rotate the hands separately for each of the two spin components gets two commuting collective angular momenta. In their original bases both point toward the lower hand, with a bounded number of steps below the top of their respective spin representations in probability. Their lengths fluctuate. The result requires no spin calibration on the baseline sequence. It does require access to those rotations.

## 1. Statement and scales

Use the midpoint state and assumptions of [Cut §§1–2](../Draft-R569/Cut.md), in particular $b=3/4$, $\beta=q^{96}$, $L=\lfloor(3/16)\log_{1/b}\beta\rfloor$ and the unmarked tables. Put $N=q^2$. The one-particle occupation at site A is $C_A$, the restriction of the occupied projector $Q$ to two hands, two spin components and $N$ paired colors. Trace out color at the one-particle level and write the resulting **mean occupation matrix** as

```math
 M=N^{-1}\mathrm{Tr}_{\rm color} C_A
   =\begin{pmatrix}a I_2&R\\R^\dagger&d I_2\end{pmatrix}.
```

The scalar form of the two diagonal blocks is exact for all tuples. On the high probability approximation event, as $q$ grows,

```math
 a\to p,\qquad d\to 1-p,\qquad
 |a+d-1|+\|R\|_{\rm op}\le q^{-6+o(1)},\qquad
 0<p\le\frac{209}{989}<\frac14 .
```

In particular the **unnormalized** cross-hand means are at most $q^{-4+o(1)}$. A convergence estimate of order $o(N)$ would have left an uncontrolled bias relative to the $q$ scale of fluctuations. The bound on the cross terms uses a finite open stack.

For each spin component use the following one-particle matrices on its hands, tensored with the color identity and extended by zero elsewhere,

$$
 A_x=\sigma_x/2,\qquad A_y=-\sigma_y/2,\qquad A_z=-\sigma_z/2 .
$$

Upper comes first. The collective generators $J_i=d\Gamma(A_i)$ obey the angular momentum brackets since second quantization preserves commutators. The two copies commute because the corresponding one-particle supports are orthogonal. For each copy,

$$
 \langle J_z\rangle=N(d-a)/2,\qquad
 |\langle J_x\rangle|+|\langle J_y\rangle|\le q^{-4+o(1)}.
$$

For the joint spectral labels $J^2=j(j+1)$ and $J_z=m$, conditional on the good tuple and for large enough $q$,

```math
 \Pr(m<N/4)\le e^{-N/4096},\qquad
 \Pr(j-m\ge K)\le e^{-N/4096}+2e\,e^{-K/16},
 \quad 1\le K\le N .
```

Both copies obey these estimates simultaneously by a union bound. No statistical independence is assumed. In particular $j/N$ and $m/N$ both tend in probability to $1/2-p$. Each $j$ is extensive, and the mean of $j-m$ stays bounded. The claims concern the original state before any use of the controls.

## 2. Where cancellation is exact

The antiunitary of [Cut §3](../Draft-R569/Cut.md) consists of complex conjugation, multiplication by $J=i\sigma_y$ on spin, and exchange of color indices. It preserves the occupied subspace and site A. Thus each spin block of $M$ is fixed by $\vartheta X=J\bar X J^\dagger$. A Hermitian fixed block is scalar. A general fixed block has the form

```math
 R=\begin{pmatrix}\alpha&\beta'\\-\overline{\beta'}&\bar\alpha\end{pmatrix}.
```

This permits nonzero cross means on arbitrary doors. If calibration is allowed and $R=rU\ne0$ with $r>0$ and $U\in SU(2)$, rotating the lower basis by $U^\dagger J$ makes the cross block $rJ$ with both diagonal elements zero. The same-spin means then vanish exactly. This operation leaves $a,d$ unchanged. It makes no claim about correlations between the two copies.

**Commuting relative doors.** In a single ordered color sector let $z_i$ be the five phase ratios, with $z_5=1$, and $s=\sum_i z_i$. The matrices entering the [transfer](../Draft-R566/Fock.md) have site blocks

```math
 B=\begin{pmatrix}h&-s\\-\bar s&h\end{pmatrix}\otimes I_2,\quad h=5+b,\qquad
 C=\begin{pmatrix}0&D\\-\vartheta D&0\end{pmatrix},\qquad
 D=\sum_i z_i G_i ,
```

where $G_i$ are the fixed quaternionic spin tables. The symbol $\vartheta$ conjugates the scalar coefficients too. By independent spin basis changes in $SU(2)$ on upper and lower hands, identical on the two sites, make $D$ diagonal. Indeed take a complex singular value decomposition and absorb the determinants into scalar phases. These basis changes preserve $B$ and commute with $\vartheta$. With diagonal entries $d_1,d_2$ the two spin blocks then have

```math
 C_1=\begin{pmatrix}0&d_1\\-\bar d_2&0\end{pmatrix},
 \qquad C_2=-C_1^\dagger .
```

Write $X$ for interchange of the two hands, without moving the sites. Inverting the triangular factors of the transfer gives $T_2=X T_1^{-1} X$. As the orthogonal complement of $T_1^{L/2}E_-$ has range $T_1^{-L/2}E_+$, their occupied projectors satisfy

$$
 Q_2=I-X Q_1 X .
$$

This also holds for the growing-band projectors $P_i=1_{(1,\infty)}(T_i)$ by the gap. Restrict to A. The trace over both spin and hand is two. The upper-to-lower block is $\mathrm{diag}(w,-\bar w)$, hence **negated** by $\vartheta$. This property survives returning to the original spin bases. The changes of basis were solely a proof step.

The opposite ordered color pair has conjugate phases and therefore sends every spin block to its $\vartheta$ image in the original bases. All cross blocks cancel in the pair sum, including self-pairs which vanish individually. Thus $R=0$ and $a+d=1$ exactly for any commuting tuple and any height. This uses neither even $q$ nor a selected list of phases.

## 3. Passing to the actual finite midpoint

Let superscript $0$ denote the commuting approximation from [Polynomial §1](../Draft-R566/Polynomial.md). Its door error is $\epsilon=q^{-21+o(1)}$. Use the common frame, with the fifth relative door identity. The partial trace at A is unchanged by a color basis change. We prove a stronger comparison to the **finite** commuting midpoint than the comparison to the infinite growing band.

For $n=\lfloor L/2\rfloor$ propagate upper and lower vectors by $T$ with $u_0=0$. In forward order the equations are

```math
 B u_{t+1}+C l_t-u_t=0,\qquad
 -C^\dagger u_{t+1}+B l_t-l_{t+1}=0,\qquad 0\le t<n .
```

Prescribe $l_n=v$. The unknowns $(u_1,\dots,u_n,l_0,\dots,l_{n-1})$ solve exactly the $n$-layer open system with source $v$ in the final lower slot. By [Window §2](../Draft-R566/Window.md) the commuting inverse is $O(b^{-n})$ in operator norm. The coefficient error is $O(\epsilon)$ uniformly in length. A Neumann series and the resolvent identity give the same inverse bound for the actual system and a difference of inverses of order $O(\epsilon b^{-2n})$.

Consequently the two propagated subspaces are graphs $(Gv,v)$ with graph maps this close. The distance of each unit graph vector to the opposite graph is at most $`\|G-G^0\|_{\rm op}`$, by retaining its lower component. This bounds the difference of orthogonal projectors up to a factor two. For odd $L$, also apply the respective $T^{1/2}$ to each graph. These factors and their inverses have uniform operator bounds. Their difference is $O(\epsilon)$ by the positive spectral interval, for example by solving the Sylvester equation for the difference of square roots. The subspace estimate survives with a fixed multiplier, by transporting the approximating vectors and renormalizing. Hence

```math
 \|Q-Q^0\|_{\rm op}
 \le C'\epsilon b^{-L}\le q^{-3+o(1)} .
```

Normalized color trace is contractive in operator norm. This estimate alone gives more than enough control for the spin tails. It avoids taking a long power of a perturbed transfer in a norm bound.

**The linear change vanishes.** In fact both $R$ and $a+d-1$ change only to second order. In the commuting basis connect the relative doors to the actual tuple along $V_i(t)=e^{itY_i}V_i^0$, $0\le t\le1$, using Hermitian logarithms of size $O(\epsilon)$. The derivative of $M$ at zero is real-linear in the $Y_i$. Simultaneous conjugation by any diagonal unitary leaves $M$ unchanged and fixes the base tuple. Averaging this derivative over diagonal conjugations replaces every $Y_i$ by its diagonal. The resulting path commutes throughout, so §2 makes the derivatives of $R$ and $a+d-1$ zero.

For the remainder, the open coefficient matrix has first and second derivative bounds $O(\epsilon)$ and $O(\epsilon^2)$. Differentiating its inverse gives corresponding bounds $O(\epsilon b^{-2n})$ and $O(\epsilon^2 b^{-3n})$ for $G$. These same derivative bounds hold for the column matrix $F=\binom{G}{I}$, including the extra left factor $T^{1/2}$ for odd length. Indeed $`\|G\|=O(b^{-n})`$, and the square-root derivatives are $O(\epsilon)$ and $O(\epsilon^2)$ by twice differentiating the square. The smallest singular value of $F$ stays bounded below. Write $F^+=(F^\dagger F)^{-1}F^\dagger$. Then

$$
 Q'=(I-Q)F'F^++\big((I-Q)F'F^+\big)^\dagger,\qquad
 (F^+)'=-F^+F'F^++(F^\dagger F)^{-1}(F')^\dagger(I-Q).
$$

It follows that $`\|Q''\|_{\rm op}=O(\epsilon^2 b^{-4n})`$. Taylor's formula and normalized color trace yield the $q^{-6+o(1)}$ bound of §1.

## 4. A definite polarization without quadrature

For the limiting occupations only, the comparison to the growing band in [Cut §2](../Draft-R569/Cut.md) suffices. Frobenius Cauchy–Schwarz gives $o(1)$ error in each entry of $M$ and weak convergence replaces the angular average by normalized Haar measure. Thus $p$ is the integral of half the spin trace of the upper A block of $P$. It is positive by continuity and the value $I_2/2$ at coincidence.

The band gap of [Fock §3](../Draft-R566/Fock.md) gives $P\le b T$ and $I-P\le b T^{-1}$. The upper hand of $T$ and lower hand of $T^{-1}$ both compress to $B^{-1}$. Their site A block is $hI_2/(h^2-|s|^2)$. This bounds the upper occupation and the lower vacancy by the same function, after the factor $b$. For independent uniform relative angles $x=|s|^2$ satisfies $0\le x\le25$ and $\mathbb E x=5$. The convex function $bh/(h^2-x)$ lies below its endpoint chord, so

$$
 p\le b\left(\frac{4}{5h}+\frac{h}{5(h^2-25)}\right)
   =\frac{209}{989}.
$$

This is a bound on the mean, not a uniform bound on occupation in every color mode. As a cross-check, [Orbit §2](../Draft-R569/Orbit.md) now reads $\gamma+\Delta_\infty=4p(1-p)$.

## 5. Concentration and distance from the top

Fix either spin copy. For every unit direction let $J_{\mathbf n}=d\Gamma(A_{\mathbf n})$ denote the spin component. The Slater determinant identity of Cut and $\log(1+x)\le x$ give for $|t|\le1$

```math
 \log\langle e^{tJ_{\mathbf n}}\rangle
 \le\mathrm{Tr}\,Q(e^{t A_{\mathbf n}}-I)
 \le t\langle J_{\mathbf n}\rangle+Nt^2 .
```

Indeed $`\mathrm{Tr}\,Q A_{\mathbf n}^2\le N/2`$ by rank $2N$ and norm $1/2$, and the scalar exponential remainder has coefficient at most $e/2$. For $0\le v\le N$, either centered tail beyond $v$ costs at most $e^{-v^2/(4N)}$. For large enough good tuples the longitudinal mean exceeds $(1/4+1/32)N$ by §4. This proves the first tail in §1.

Average the state over rotations about $z$. The $(j,m)$ probabilities are unchanged. Transverse means before averaging are uniformly $o(1)$, so $\langle\cosh(tJ_x)\rangle$ in the averaged state is at most $e^{1+Nt^2}$ for large enough good tuples. In each irreducible spin space the averaged state is diagonal in $m$ after discarding multiplicity. Coherences between distinct $j$ do not contribute to any function of $J_x$ because $J^2$ commutes with $J_x$.

On a $|j,m\rangle$ component with $m\ge N/4$ and $j-m\ge K$,

$$
 \langle J_x^2\rangle_{jm}
 =\tfrac12(j(j+1)-m^2)\ge NK/4 .
$$

The angular momentum identity follows by a quarter turn around $z$. The function $x\mapsto\cosh(t\sqrt x)$ is convex and increasing on $x\ge0$ by its power series. Jensen's inequality gives a contribution of at least $\tfrac12 e^{t\sqrt{NK}/2}$ per unit probability. Taking $t=\sqrt{K/N}/4$ gives the second bound in §1. Each paired color slot carries either spin $1/2$ (one hand occupied) or spin zero (both or neither), so $j\le N/2$ and the displayed range of $K$ covers every defect.

The result supplies angular momenta with low excitation in their own representations. It does not produce two pure, independent spins, a decoder for their multiplicity labels, or a source of free rotations.
