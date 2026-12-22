[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Reduction.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A quantum correction after eliminating the rods

**A finite mesh test of the metric commutator · 21 December 2026**  
[Guide](README.md) · [Classical reduction](../Record-Law/Charge.md) · [Clock curvature](../Record-Law/Clock.md) · [Exact calculation](../../collection/Quantum-Slice/reducecheck.py) · [Results](../../collection/Quantum-Slice/reducecheck.txt)

**On a unit cubic mesh the normalized Weyl commutator of two diagonal neighbours can be $11\hbar^2/32$ at data where the entire classical bracket is zero.** This uses all six canonical metric pairs per site. Both local Hamiltonians have zero momentum derivative there. That makes the correction immune to adding any configuration potential to the generators, even one depending on distant sites. Rewriting a spatial product derivative before differencing removes this particular discrepancy. The conclusion concerns the choice of regulator.

## 1. Reduction and quantization

Use the gravitational representative in [Selection](../Record-Law/Selection.md) with $\beta=\gamma=1$. Write $v=\sqrt{\det h}$, take the dust clock $h_0=q_0\sqrt{1+2W_0}$ and three free rods $h_r=q_r^2/2+W_r$. In the rod chart $\phi^a=x^a$ let $D_i$ denote the gravitational spatial generator density alone. Write $H=-P_0$ and $T_i=\partial_i T$. The solved rod momenta are $P_i=-D_i+H T_i$. Substitution into the scalar constraint gives

$$
H\sqrt{1+h^{ij}T_iT_j}
= C_{\rm gr}+\frac v2\sum_i h^{ii}
  +\frac1{2v}\sum_i (D_i-H T_i)^2 .
$$

The last sum contracts the three rod labels with their internal Euclidean metric. On a constant clock slice the implicit derivative with respect to $H$ of left side minus right side is one. On this branch the generator for an advance $f$ is $\sum_u f_u H_u$ after discretization, with

```math
H_u=K_u+V_u,\qquad
K_u=\frac{\mathrm{tr}[(h\pi)^2]-\tfrac12(\mathrm{tr}\,h\pi)^2}{v}
     +\frac{\sum_i D_i^2}{2v},\qquad
V_u=v\left(-R+c_0+\tfrac12\sum_i h^{ii}\right).
```

Each expression is evaluated at site $u$. Work inside a finite patch with a sufficient boundary collar. Cell spacing and volume are one. At each site the six coordinates $q$ are the independent $h_{ij}$ for $i\le j$. Their conjugates $p$ are $\pi^{ii}$ on the diagonal and $2\pi^{ij}$ off the diagonal, so $`\sum p\,dq=\sum_{ij}\pi^{ij}\,dh_{ij}`$. Denote a derivative along the $`j`$th axis by

$$
\delta_j a(u)=\sum_{m=1}^L c_m\left[a(u+m e_j)-a(u-m e_j)\right],
\qquad 2\sum_{m=1}^L m c_m=1 .
$$

First use

$$
D_i^{\rm div}=\pi^{jk}\delta_i h_{jk}-2\delta_j(h_{ik}\pi^{jk}). \tag{1}
$$

This discretization follows by summation by parts from the generator $\sum_u\pi^{jk}(S^i\delta_i h_{jk}+2 h_{ik}\delta_j S^i)$ of a discretized Lie derivative. One may evaluate $R$ by differencing the Christoffel formula with the same derivatives. The result below holds for every smooth configuration potential, so the details of that choice drop out.

Quantize **after** this reduction in the independent canonical pairs. Take Weyl symbols in these coordinates, with $`\{q_a,p_b\}=\delta_{ab}`$. This is a finite dimensional phase space calculation, equivalently a formal differential operator calculation on smooth functions compactly supported inside the positive metric cone. It gives no self-adjoint extension or continuum dynamics.

## 2. What the cubic contraction measures

Write $K_x=\tfrac12 G_x^{ab}(q)p_a p_b$ with $a,b$ ranging over all sites and independent components. Let $\Lambda$ be the canonical Poisson bidifferential, with positive $q$-left, $p$-right term. The symbol of $[\widehat H_x,\widehat H_y]/(i\hbar)$ is exactly

```math
\{H_x,H_y\}_{\rm M}
=\{H_x,H_y\}-\frac{\hbar^2}{24}\Lambda^3(K_x,K_y),
```

$$
\Lambda^3(K_x,K_y)
=3p_d\left[(\partial_a G_x^{bc})(\partial_b\partial_c G_y^{ad})
             -(\partial_a G_y^{bc})(\partial_b\partial_c G_x^{ad})\right]. \tag{2}
$$

Here $\partial_a$ differentiates $q_a$. Expanding the two terms with one and two momentum derivatives gives (2). A pure potential cannot supply a momentum derivative. The other factor cannot supply three. Five or more momentum derivatives in total also vanish.

## 3. Data that exclude a potential correction

Choose positive offsets $r,s$ with $c_r c_s\ne0$. Place the two advances at $x=0$ and $y=r e_1+s e_2$. Set every $h=I$ and take just two nonzero momentum components,

$$
\pi^{11}(z)=\pi^{11}(-r e_1)=t,\qquad z=r e_1 .
$$

The two centre momenta are zero. Opposite contributions cancel in $D(x)$, and $D(y)=0$ because the displaced momentum at $z$ has no second column. These data solve the reference constraints by the substitution in section 1. For $t=\pm1$ and both stencils in the check, $c_0=-8$ gives $P_0>0$ throughout. The coefficient in (2) is independent of $c_0$.

At these data $G_xp=G_yp=0$. Consequently the full classical bracket is zero for **any** $V_x,V_y$. For the kinetic terms alone both full phase space differentials $dK_x,dK_y$ vanish, so even arbitrary smooth order-$`\hbar^2`$ changes of the kinetic symbols cannot alter their mutual bracket at that order here. With the potentials present we restrict the ordering claim to additions $\hbar^2 U_u(q)$ to $H_u$. The change divided by $\hbar^2$ is exactly

$$
(\partial_q U_x)\cdot G_yp-(\partial_q U_y)\cdot G_xp=0 .
$$

This includes real symmetric reorderings of two momenta with real coefficient functions in the fixed flat canonical measure. Commuting factors past each other leaves at most one momentum, and the order-$`\hbar`$ linear term in the Weyl symbol would be imaginary, hence absent for a symmetric operator. Only a real order-$`\hbar^2`$ potential remains. Momentum-dependent changes of the full law are a separate question.

## 4. Evaluating the correction

To compare regulators, also allow

$$
D_i^{\rm exp}=\pi^{jk}\delta_i h_{jk}
             -2 h_{ik}\delta_j\pi^{jk}-2\pi^{jk}\delta_j h_{ik},\qquad
D_i=\lambda D_i^{\rm div}+(1-\lambda)D_i^{\rm exp}.
$$

They agree on the stated flat data. Their derivatives with respect to the metric differ. The only sites common to the two kinetic stencils are $z$ and $w=s e_2$. Every contracted label $a,b,c$ in (2) must belong to that intersection. Thus the centre volumes, centre momenta and all exclusive neighbours are fixed while taking those derivatives. In particular the gravitational trace terms drop out exactly.

Here is a short matrix evaluation. On symmetric matrices define

```math
\rho_{ai}h=E_{ai}h+hE_{ia},\qquad (E_{ai})_{kl}=\delta_{ak}\delta_{il}.
```

On the two shared sites in order $(z,w)$ define block diagonal maps

$$
A_i=\mathrm{diag}(c_r\rho_{1i},c_s\rho_{2i}),\qquad
B_j=\mathrm{diag}(c_s\rho_{2j},c_r\rho_{1j}).
$$

Let $Q=(I,I)$ and let $P$ be the covector extracting $t$ times entry $11$ of the first block. For $\lambda=1$ the coefficients of the shared momenta in $D_i(x)$ and $D_j(y)$ are $-A_i Q$ and $+B_j Q$. The opposite signs come from the stencil orientation. Each square in $G$ removes its sign. At general $\lambda$ the values stay fixed and each shared configuration derivative acquires one factor $\lambda$. Although the free label $d$ in (2) could lie outside the intersection, the momentum at $-r e_1$ has a constant coefficient there as the shared metrics vary. Two derivatives of its product with a linear coefficient give zero.

For one pair of blocks abbreviate $A=A_i$, $B=B_j$. Differentiate $(AQ)^b(AQ)^c$ once and $(BQ)^a(BQ)^d$ twice in (2). Pairing the two choices in each product gives

```math
\frac{\Lambda^3}{6}=\lambda^3\sum_{i,j}
\left[
 \mathrm{tr}(AB)\,P(BA-AB)Q+
 P\big((BA)^2-(AB)^2\big)Q
\right].
```

The trace is over twelve independent components. It equals $6c_r c_s(\delta_{i1}\delta_{j2}+\delta_{i2}\delta_{j1})$. In units of $t c_r^2 c_s^2$, the trace contribution is $-12$ from $(i,j)=(2,1)$. The four-map contribution is $-4,-4,-2$ from $(2,1),(2,2),(2,3)$ respectively. All other terms are zero. Thus

```math
\boxed{\Lambda^3=-132\,t\,\lambda^3 c_r^2 c_s^2,\qquad
\{H_x,H_y\}_{\rm M}=\frac{11}{2}\hbar^2\,t\,\lambda^3 c_r^2 c_s^2.} \tag{3}
```

For (1) with nearest neighbours $c_1=1/2$ and $r=s=1$ the coefficient is $11t/32$. Fourth-order differences $c_1=2/3,\ c_2=-1/12$ give $88t/81$ for the same pair. The [script](../../collection/Quantum-Slice/reducecheck.py) independently contracts Taylor monomials of the two squared generators with exact fractions and verifies the matrix sums.

## 5. Meaning for the clock

In the convention of [Clock](../Record-Law/Clock.md), the symbol of clock curvature is $`\partial_f H_g-\partial_g H_f-\{H_f,H_g\}_{\rm M}`$. Differentiating the implicit solution in section 1 at constant $T$ gives $\partial_f H_u=-H_u\sum_i D_i(u)\delta_i f(u)/v_u$. For the two unit site advances these derivatives vanish because the sites are diagonal neighbours. The Weyl curvature at the nearest-neighbour example is therefore **$-11t\hbar^2/32$**. This sign assumes the order $(x,y)$.

Any correction depending on the clock only through $T_u$ and $\delta_i T_u$ still has zero cross derivatives for this pair. Even with wider clock dependence a multiplication term can add only a momentum-independent curl. It cannot cancel the opposite values at $t=1$ and $t=-1$. This argument leaves open corrections with both wider clock dependence and momentum-dependent clock derivatives.

Any discrete current of the form $\sum_{u,i}(f_u\delta_i g_u-g_u\delta_i f_u)B^i_u$ vanishes for this pair, whatever the coefficients. The nonzero term therefore also tests the assumption of first spatial order for these specific axial differences. Its momentum dependence rules out a common scalar phase.

**Scope.** With $\lambda=0$ the common momentum coefficients depend only on the respective centre metrics, so $\partial_a G_x^{bc}$ and its exchanged counterpart vanish on the shared labels for this diagonal pair. This check then gives zero. Other pairs and classical discretization errors still need separate tests. A mesh can already spoil classical closure on general data. The chosen data isolate a quantum contribution at a zero of the classical bracket. The two advances and the momentum pattern are selected at mesh scale, so (3) does not establish a continuum anomaly, or its absence.

## Replay

Run `python -B reducecheck.py` with Python 3.10 or later and assertions enabled. The script uses the standard library. The [saved output](../../collection/Quantum-Slice/reducecheck.txt) includes both momentum signs, two derivative stencils and three choices of $\lambda$.
