# How much geometry survives at one visible site?

**R573 · Conditional mathematical result**  
[Numerical and rational checks](hidden.py) · [Transcript](hidden.txt)

One instrument repeated once per period can recover the complete period Gram matrix from the curvature of its response at zero wave number. It needs calibrated amplitude units and a way to label the periods. It need not count the hidden sites. The qualification about zero matters. Even on a strict four-dimensional Delaunay grid, the same instrument can miss more than 98 percent of that quadratic prediction at a fixed nonzero wave number. We give an exact finite sampling rule when extra bounds are known.

Schur elimination of hidden sites is classical [Kron reduction](https://arxiv.org/abs/1102.2950). For the analysis of spectral curvature on periodic graphs see [Korotyaev and Saburova](https://arxiv.org/abs/1502.02989). The arguments below combine the two operations with the particular geometric weights of R572. No priority claim is made.

## 1. What the instrument reads

Use columns for the period generators $M$, let $G=M^\top M$ and $V=|\det M|$, and use fractional representatives $x_i$ with physical positions $Mx_i$. In a connected periodic network each of finitely many edge orbits $e$ goes from $i$ to $j$ with shift $z_e\in\mathbb Z^d$. Put $p_e=x_j+z_e-x_i$. Write $D$ for the ordinary incidence matrix, $P$ for the matrix with rows $p_e^\top$ and $W$ for the diagonal of positive conductances. The two inputs from the Voronoi calculation of R572 in fractional coordinates are

$$
D^\top W P=0,\qquad P^\top W P=T=V G^{-1}.
$$

The full lifted graph must be connected. Work with the phase response $L(k)$ whose energy is

$$
\sum_e w_e |e^{i k^\top z_e}v_j-v_i|^2 .
$$

Put $L=L(0)$. The observer sees any nonempty set $A$ of site types repeated with the same period labels. For $H=A^c$ its precision after hiding the rest is

$$
 S_A(k)=L_{AA}(k)-L_{AH}(k)L_{HH}(k)^{-1}L_{HA}(k).
$$

An empty hidden set means no elimination. A zero-energy field vanishing on $A$ vanishes on the whole lift, so the inverse exists for all real $k$. A nontrivial character admits no nonzero field of zero energy. In the R572 Gaussian convention the visible covariance on such a mode is $S_A(k)^{-1}/c_d$. Thus one visible site $o$ gives the scalar stiffness $`S_o(k)=1/[L(k)^{-1}]_{oo}`$. Any larger visible set can be reduced again to this scalar. A single untwisted cell alone gives $S_o(0)=0$ for every network. Phase labels come from changing boundary conditions or comparing copies across periods, for instance Fourier analysis on larger finite covers.

## 2. The limit and its first error

Set $a=|A|$, let $\mathbf1_A$ be its indicator on all $N$ sites, and choose a nonzero real direction $\xi$ in phase coordinates. Define

```math
\begin{aligned}
 b_e&=\xi^\top p_e,& \alpha&=\xi^\top T\xi,
 &\beta&=\tfrac1{12}\sum_e w_e b_e^4,\\
 m_i&=\tfrac12\sum_{e\ni i}w_e b_e^2,&
 r_A&=m-(\alpha/a)\mathbf1_A .
\end{aligned}
```

A loop counts twice. For the lowest eigenvalue $\lambda_A$ of $S_A$ in the ordinary visible norm,

$$
\boxed{
a\lambda_A(t\xi)=\alpha t^2-
 \left(\beta+r_A^\top L^+ r_A\right)t^4+O(t^6).
}
$$

The correction has strictly negative sign since $\alpha>0$. Hiding sites changes the error. In particular, averaging the quartic magnitudes over all possible single visible sites adds exactly $\alpha^2\mathrm{tr}(L^+)/N$ to the all-visible magnitude. Expand the square and use $L^+\mathbf1=0$.

**Proof.** Change variables $v_i=e^{it\xi^\top x_i}u_i$. The resulting operator $B(t)$ has phases $t b_e$ and its reduced matrix is unitarily equivalent to $S_A(t\xi)$. The visible eigenvalue equation, with the minimizing hidden extension, is

$$
 B(t)u=\lambda_A(t\xi) J_A u,
 \qquad J_A=\mathrm{diag}(\mathbf1_A).
$$

At zero the reduced kernel is the constants. The simple eigenvalue and normalized vector are analytic locally by the implicit function theorem. Conjugation at $-t$ makes the eigenvalue even. Normalize $\mathbf1^\top u=N$. Balance gives $B'(0)\mathbf1=0$. Direct expansion gives

$$
 B(t)\mathbf1=t^2m+O(t^3),\qquad
 \mathbf1^\top B(t)\mathbf1=\alpha t^2-\beta t^4+O(t^6).
$$

The linear equation gives $u'(0)=0$. Summing the quadratic equation gives the coefficient $\alpha/a$ for the eigenvalue, and solving on the constant complement gives $u=\mathbf1-t^2 L^+ r_A+O(t^3)$. Multiply the full equation by $\mathbf1^\top$ and equate fourth-order terms. The correction from the left is $-m^\top L^+ r_A$ and the normalization on the right contributes $(\alpha/a)\mathbf1_A^\top L^+r_A$ when moved to the left. This proves the formula.

For any two visible sites the complex eigenvector in the original phase convention also gives

```math
\left.\frac{d}{dt}\arg(v_i/v_j)\right|_{t=0}=\xi^\top(x_i-x_j).
```

This uses coherent phases and depends on which copies are labeled as representatives.

**Recovery.** Measure the coefficients $\alpha$ along the coordinate axes and their pairwise sums. Polarization gives $T$ with $d(d+1)/2$ directions. For $d>2$, $G=(\det T)^{1/(d-2)}T^{-1}$. The unknown scalar coupling of a measurement leaves an overall scale ambiguity. In dimension two even a calibrated $T$ loses the common length scale. Arbitrarily many hidden sites can share this same quadratic response, as section 5 shows.

## 3. What a finite cover guarantees

For one visible site there are symmetric nonnegative numbers $\gamma_z$ with exponentially decaying tails such that

$$
 S_o(k)=\sum_{z\in\mathbb Z^d}\gamma_z(1-\cos(k^\top z)),
 \qquad T=\tfrac12\sum_z\gamma_z zz^\top .
$$

To see this, start the conductance-weighted walk at the visible site in period zero. Stop at its first positive-time return to any copy of that type. Multiply the probability of ending in period $z$ by the starting weighted degree, counting both ends of a loop. These are $\gamma_z$. Reversing each first-return path preserves this weight. The quotient is finite and connected, so there is a uniform positive chance of return within a bounded number of steps. Iteration gives an exponential tail, and each shift is bounded. The minimizing extension of visible boundary values $e^{ik^\top z}$ is the expected boundary value at first hit, by conditioning on one step and uniqueness of the hidden solve. Taking the outgoing current at the start gives the first formula. Differentiation and section 2 give the second.

For integer $\xi$ put $l=\xi^\top z$. It follows that

```math
 S_o(t\xi)\le 2(1-\cos t)\alpha,
 \qquad
 \beta+r_{\{o\}}^\top L^+r_{\{o\}}=
 \tfrac1{24}\sum_z\gamma_z l^4\ge\alpha/12 .
```

Use $|\sin(lt/2)|\le |l\sin(t/2)|$ and $l^4\ge l^2$. Both bounds are attained for jumps projecting to $0,\pm1$.

On a $q$-point grid of phases $t=2\pi j/q$, the negative normalized discrete Fourier coefficients of $S_o(t\xi)$ at residues $r\ne0$ equal $g_r=\sum_{l\equiv r\bmod q}\gamma_z$, summing over all jumps with that projection. The data therefore guarantee

$$
 \alpha\ \ge\ \tfrac12\sum_{r=1}^{q-1}g_r\min(r,q-r)^2 .
$$

This bound increases weakly on nested grids $q\mid q'$ and converges to $\alpha$ as $q$ grows. The squared distance of $l$ to $q\mathbb Z$ increases under divisibility, equals $l^2$ for $q>2|l|$, and is dominated by $l^2$. For a fixed network even the error tail is exponentially small. Its rate depends on the hidden network.

**Bounded complexity gives exact finite recovery.** Suppose $N$ bounds the number of site types and $P_0$ bounds every $|\xi^\top z_e|$ in some consistent labeling. Take integer $\xi$ and integer bounds. By the block determinant identity

$$
 S_o(t\xi)=\frac{\det L(t\xi)}{\det L_{HH}(t\xi)} .
$$

Both determinants are even Laurent polynomials in $e^{it}$ by conjugation and Hermiticity, hence polynomials in $\cos t$ of degrees at most $NP_0$ and $(N-1)P_0$. The denominator is positive on the real phase grid. The known value zero at $t=0$ and $(2N-1)P_0$ other readings with distinct cosines different from one determine the rational function. Indeed, two candidates give a cross difference of degree at most $(2N-1)P_0$ with more roots than that degree. This argument assumes exact data and need not be numerically stable.

## 4. Exact aliasing of a marked basis

Without winding bounds, any finite collection of ordinary finite covers has a common phase denominator $q$. Take $M'=MB$ with $B=I+qj e_1e_2^\top$ for an arbitrary integer $j$. Use the same physical representatives. Each edge shift becomes $B^{-1}z_e\equiv z_e\bmod q$, so all these measured matrices and every Schur reduction agree exactly. The marked Gram becomes $B^\top G B$, whose second diagonal entry can be arbitrarily large. This is the same unmarked lattice. An independent specification of integer windings or of the primitive marking can remove this ambiguity.

## 5. A physical loss of resolution even with fixed axis conventions

Start from a strict one-site Delaunay lattice in dimension $d=3$ or $4$ with symbol $\ell(k)$ and given period $M$. Refine all axes by $m$, keep $M$ as period and retain just one of the $m^d$ sites. All fine conductances scale by $m^{2-d}$, since a dual facet has dimension $d-1$. The observable for $k\ne0$ modulo $2\pi$ is

$$
 S_m(k)=\frac{m^2}{\displaystyle\sum_{r\in(\mathbb Z/m)^d}
     1/\ell((k+2\pi r)/m)} .
$$

Indeed the inverse diagonal is the average inverse fine eigenvalue over those $m^d$ modes. Each normalized wave has equal squared amplitude $m^{-d}$ at the visible site.

The quadratic coefficient stays $\alpha$. At any fixed nontrivial phase,

$$
 m^{d-2} S_m(k)\ \longrightarrow\ 1/C,\qquad
 C=(2\pi)^{-d}\int_{[-\pi,\pi]^d}\frac{dp}{\ell(p)}.
$$

The symbol is positive except at zero and comparable there to $|p|^2$. For centered grid representatives and $k$ in the principal phase cube, the average contribution of $0<|r|\le\delta m$ is bounded by a constant times $m^{2-d}\sum_{0<|r|\le\delta m}|r|^{-2}=O(\delta^{d-2})$. Away from zero use ordinary Riemann sums. The $r=0$ term in this average vanishes at fixed $k$. Keeping that term instead for $k_m=m^{-(d-2)/2}\xi$ gives the transition

$$
 \frac{S_m(k_m)}{k_m^\top T k_m}\ \longrightarrow\
 \frac{1}{1+C\alpha}.
$$

Thus even waves tending to zero can have order-one relative error along a changing mesh. If instead the fine spacing stays fixed while the marked period grows to $mM$, the actual response is $m^{d-2}S_m(k)$. Periods $mM$ and $2mM$ then give arbitrarily close positive responses at any fixed finite collection of nonzero phases although their physical volumes differ by $2^d$. This concerns finite precision. It leaves the exact derivative at zero fully informative on each fixed mesh.

## 6. Reproducing the grid example

Use the projection of $s\mathbb Z^5$ onto the sum-zero hyperplane with $s=5^{1/4}$. The first four projected axes form a period basis. The Gram is $\sqrt5(I-\mathbf1\mathbf1^\top/5)$, giving $T=I+\mathbf1\mathbf1^\top$. The edge types are the 15 nonempty binary rows in four coordinates up to sign. Their conductances are $16/25$ for weights one and four and $3/25$ for weights two and three.

For verification, in units of $s$ the Voronoi inequalities on that hyperplane are $\sum_{i\in S}y_i\le |S|(5-|S|)/10$ for nonempty proper subsets of five indices. They suffice because each integer vector modulo constants is a sum of nested subset indicators with positive pairwise inner products after projection. Tight subsets must be nested by strict submodularity. Four active inequalities form a chain, giving exactly the permutations of $(2,1,0,-1,-2)/5$ as vertices. The cell is simple, so Delaunay is strict. A two-index facet is the orthogonal product of the segment and regular hexagon from separately permuting the first two and last three entries. Both side lengths are $\sqrt2/5$. Its three-volume is $3\sqrt6/125$. Divide by the edge length $\sqrt{6/5}$ and restore the factor $s^2$ to get $3/25$. The other weight follows from $T_{12}=1$ by symmetry.

With the first period doubled and one of two sites retained, the response in direction $e_2$ is $16(1-\cos t)/(3-\cos t)$. [The script](hidden.py) recovers it from three exact samples and zero. It also tests one, four and sixteen retained sites on a 16-site period, the visible relative phases, all ten directional readings, the finite-cover shear and the folding formula. At $k=e_1/2$ the fixed-period response divided by its quadratic prediction falls from $0.97934$ at $m=1$ to $0.01507$ at $m=32$. These are synthetic mathematical tests. They establish no physical choice of the scale coordinate or its coupling.
