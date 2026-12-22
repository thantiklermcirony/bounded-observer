[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Cells.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can one running clock constrain gravity?

[Starting assumptions and bracket](../Clock-Sky/Local.md) · [Numerical checks](../../collection/Joint-Geometry/cells.py) · [Results](../../collection/Joint-Geometry/cells.txt)

The earlier derivation lets every smooth local choice of clock rate preserve the constraints. How much work does that freedom do?

**For gravity and the four references alone, one rate profile per local initial state suffices to fix the gravitational term.** The profile may be determined by the state. It must keep the scalar constraint satisfied to first order, and the clock must run at the point under test. This must work on *every* admissible local preparation, including ones where the bracket flux vanishes at a point but could have a nonzero divergence there.

A second test applies with the additional probes as well. It uses three weighted averages in each arbitrarily small cell. These are different physical assumptions and have different conclusions.

## 1. The obstruction at a point

Use the canonical variables, smoothness, scalar constraint $C$, momentum constraint and regular clock branch of the [local calculation, sections 2–4](../Clock-Sky/Local.md). Write $`dV=\sqrt h\,d^3x`$. For the lapse $N$ and any compact test function $M$ the bracket on the joint constraint surface is

```math
\{C[N],C[M]\}=\int (N\,dM-M\,dN)(L)\,dV
=-\int M\left(2\,dN(L)+N\,\nabla_i L^i\right)dV.
```

This is the local equation for preservation of the scalar constraint. A spatial shift contributes zero there. A state-dependent lapse can be frozen at the chosen state because terms varying the smearing multiply the vanishing constraint. The equation is local so a running lapse only needs to be defined near the marked point. For comparison, the divergence form $\nabla_i(N^2L^i)=0$ also appears in a different gravitational model in [Devecioğlu and Park, equations 28–30](https://link.springer.com/article/10.1140/epjc/s10052-020-8139-8).

Where $L\ne0$, the equation can always be solved locally along its integral curves by integrating $L(\log N)=-\nabla_i L^i/2$ from positive transverse data. At a zero the freedom to change the spatial derivative of the lapse disappears. Thus

$$\boxed{L(x)=0,\quad N(x)\ne0\quad\Longrightarrow\quad \nabla_iL^i(x)=0.}$$

Our first test uses only this implication. In the preparations below the clock field is spatially constant and its normal rate is $`N(h_0)_q`$. The regular energy branch makes this rate nonzero exactly when $N\ne0$.

## 2. One lapse for each preparation

Take $F=F(P,R)$ with **no additional probe**. The three rod energies are identical and need only satisfy the original regular small-load assumptions. In particular they need not be even in momentum. Define

```math
g(q,Y)=(h_r)_q(h_r)_Y,\qquad g(0,0)=0,\qquad g_q(0,0)=\beta>0.
```

Fix $h,P,R$ at a point where the clock can fill the remaining energy at zero rod load. In normal coordinates let $z^A$ run over the six independent components of $P$ and the scalar $R$. Write $v_i^A=\partial_i z^A$ there. With $T=F_R$ and $B^{ij}$ the trace-subtracted momentum derivative $B_g^{ij}$ of the earlier calculation, define two linear maps on these first derivatives by

$$
(Gv)^j=H_A^{ij}v_i^A,\qquad H_A^{ij}=T\partial_A B^{ij}-B^{ij}\partial_A T,
\qquad
(Dv)^j=E_A^{ij}v_i^A=2\nabla_iP^{ij},\quad E_A^{ij}=2\partial_A P^{ij}.
$$

Here $\partial_A$ differentiates point values at fixed metric. Both coefficient matrices are symmetric in $i,j$ for each $A$. The map $D$ is onto.

Give the rods linear profiles with gradients $\epsilon e_a$ at the point for any orthonormal frame $e_1,e_2,e_3$. Put $Y=\epsilon^2/2$. The momentum constraint and bracket flux become

$$Dv=\epsilon\sum_a q_a e_a,\qquad
L=Gv+\epsilon\sum_a g(q_a,Y)e_a.$$

On the patch the independent gradients determine the three rod momenta from the divergence of $P$. The fourth momentum follows by solving the scalar constraint with spatially constant clock field. This realizes every choice below with sufficiently small point loads, after shrinking the patch. None of these neighbourhoods has to have a common radius.

### Bending the data at a zero

Suppose $L=0$ and all three $q_a=q$ at the marked point. Change the second derivatives of $z^A$ while holding their values and first derivatives fixed, and solve again for all four reference momenta. Each new state still has $L=0$ there. Even if it requires a different lapse, its divergence must still vanish.

The second derivatives of $P$ are free. For the curvature, use $h=e^{2u}\delta$ with $u=du=0$ at the point. Quadratic and cubic terms set $R,\partial R$. A quartic change of $u$ changes the quadratic part of $R$ by $-4\Delta(\delta u)$. The Laplacians of $(x^i)^4$ and $(x^i)^3x^j$ for $i\ne j$ span all quadratic polynomials. This changes no lower metric derivatives.

Only the differentiated $Gv$ and the differentiated rod momenta contribute to the *change* of the divergence. All connection terms and all derivatives of the rod gradients and $Y_a$ involved here are fixed. Differentiating the momentum constraint and using the common value of $g_q$ gives

$$0=\delta(\nabla_jL^j)=
\left(H_A^{ij}+g_q(q,Y) E_A^{ij}\right)\delta(\partial_j\partial_i z^A).$$

The variations cover every symmetric matrix independently for each $A$. Symmetry of the coefficients therefore gives the **map identity**

$$G+g_q(q,Y)D=0.$$

### Finding the zero without assuming a rod flux law

Let $W=G(\ker D)$, the possible gravitational fluxes at zero momentum divergence. Suppose $W\ne0$. Orient the frame so $\sum_a e_a$ points along a nonzero vector of $W$. Set $q_a=0$. There exists $v\in\ker D$ with

$$Gv=-\epsilon g(0,Y)\sum_a e_a.$$

This also works with $v=0$ if $g(0,Y)=0$. The total flux vanishes. The map identity then forces $G$ to vanish on $\ker D$, a contradiction.

It follows that $G=\Lambda D$ for some linear map $\Lambda$ on three-vectors. Since the matrices $E_A$ for the momentum components span the symmetric matrices, symmetry of the gravitational coefficients implies that $\Lambda S$ is symmetric for every symmetric $S$. Taking $S=I$ makes $\Lambda$ symmetric. Commuting with all diagonal matrices makes it diagonal, and commuting with symmetric off-diagonal matrices makes its entries equal. Thus $G=\lambda D$.

If $\lambda+\beta\ne0$, the implicit function theorem supplies a small solution $q(Y)\to0$ of

$$\lambda q+g(q,Y)=0$$

because the derivative in $q$ at zero is $\lambda+\beta$. Set all three rod momenta to this value and choose $v$ with $Dv=\epsilon q\sum_a e_a$. Again $L=0$. The map identity gives $\lambda+g_q(q,Y)=0$, which is impossible for sufficiently small $\epsilon$. Hence $G=-\beta D$.

### What follows

For every accessible point value we have recovered

```math
T\,dB^{ij}-B^{ij}\,dT=-2\beta\,dP^{ij}.
```

Taking the exterior derivative gives $dT\wedge dB^{ij}=0$. Wedging the original equation with $dT$ then gives $dT\wedge dP^{ij}=0$ for each momentum component. Two independent components force $dT=0$ and the identity now forbids $T=0$. Integrating as in [section 5](../Clock-Sky/Local.md) yields, on a connected regular region,

```math
\boxed{F=T R-\frac{\beta}{T}\left(\mathrm{tr}(P^2)-\frac12 p^2\right)+\ell p+c,\qquad p=\mathrm{tr}\,P.}
```

This establishes a necessary gravitational term. It leaves open the sign and magnitude of $T$ and the reference laws at finite loads. It neither establishes arbitrary lapse freedom for the whole system nor treats a probe with its own residual flux. Excluding the zero-flux preparations by an extra constraint, allowing the clock to stop there, or admitting only one observed history removes the argument. Requiring local constraint preservation for a single lapse still tests every spatial point.

## 3. A different route using three averages per cell

Now allow either of the earlier probes. On a patch where the three rod gradients are independent, assume that **inside every nonempty open cell** there is some nonzero smooth lapse $N$ compactly supported in that cell. Require just three vanishing brackets for this lapse, one for each $f_a=\phi_a-\mathrm{constant}$,

```math
\{C[N],C[N f_a]\}=\int N^2\,d\phi_a(L)\,dV=0.
```

The two smears share their spatial envelope. Terms differentiating the envelope cancel. The second smear can instead be $N(1+\kappa f_a)$ for any nonzero sufficiently small $\kappa$, with the result divided by $\kappa$. Both profiles can then advance in the same direction for $N\ge0$. Only one profile has to generate evolution if the others are used to monitor constraint moments.

If $L$ were nonzero somewhere, one component $d\phi_a(L)$ would have strict constant sign in a smaller open cell. Its integral against $N^2$ could not vanish there. Therefore $L=0$ on the patch. This recovers the full weak bracket for arbitrary smears there. A family of cells containing a smaller member in every open set suffices. The profile can adapt to the state. In particular a single locally supported lapse preserving the entire scalar constraint in each such cell passes these tests.

This argument uses arbitrarily fine spatial access. Three moments in each cell are a finite list of test types, while the number of possible cells and preparations remains unbounded. A material clock with adjustable internal speed has not thereby acquired control of the canonical lapse.

One sampling rule illustrates the distinction. Fix a preparation. Enumerate all balls with rational centres and positive rational radii whose closures lie in a rod chart. At each trial independently choose index $m\ge1$ with probability $2^{-m}$ and test a nonzero pulse inside that ball. If $L\ne0$, some ball $m$ lies entirely in a region where one component has strict sign. The chance of missing that ball in $n$ trials is $(1-2^{-m})^n$. With probability one an infinite run visits every ball, since the list is countable. This gives no uniform finite detection time without information about the size and location of a violation. Repeating a preparation and resolving arbitrarily small signals are additional idealizations.

### Finite resolution

Write $`b=(d\phi_a(L))_{a=1}^3`$ and $`\bar b=\int N^2 b\,dV/\int N^2\,dV`$. Suppose $|b(y)-b(x)|\le Kr$ on the support, where $r$ bounds its distance from $x$ and $K$ is a known Lipschitz bound. Let $\sigma>0$ be the smallest singular value of $`v\mapsto(d\phi_a(v))_a`$ in the metric at $x$. If $|\bar b|\le\delta$ including measurement error, then

$$\boxed{|L(x)|\le(\delta+Kr)/\sigma.}$$

This follows by averaging the difference and using $|b(x)|\ge\sigma |L(x)|$. Dividing by the squared lapse integral matters. A vanishingly small pulse can give tiny raw moments for any flux. Weak rods with $\sigma=\epsilon$ amplify uncertainty.

## 4. Two ways the test could fail

The [replay](../../collection/Joint-Geometry/cells.py) uses flat space, a spatially constant clock with $h_0=q_0^2/2+Y_0$, and the competing gravitational term $F=-R/2+Q-4$ with $Q=\mathrm{tr}(P^2)-p^2/2$. Here $G=-D/2$, while both examples have $\beta=1$. The positive clock momentum fills the remaining energy.

* **A stopped clock.** Take $h_r=q^2/2+Y+0.7qY$. The code finds the small root $g(q,Y)=q/2$ at four rod strengths. Set $P^{aa}=\epsilon q x^a/2$ without summation and add $(x^1)^2/2$ to $P^{11}$ in the second preparation. Re-solving the momenta leaves both fluxes zero at the origin. The change in divergence is $2(g_q-1/2)$, approaching 1 as the rods weaken. It is nonzero, so both preparations cannot admit a running lapse there.
* **Missed spatial variation.** Use canonical rods $\phi_a=x^a$, $h_r=q^2/2+Y$ and only $P^{11}=(1-\cos 4x^1)/8$ nonzero. Then $q_1=2\partial_1P^{11}$ and $L^1=\tfrac12\sin 4x^1$. Even envelopes centred at $x^1=m\pi/4$ give zero moments by reflection. The code checks 17 cells and compares the direct bracket with the integrated flux. Moving to a peak gives a normalized moment of 0.471883 at half-width 0.25 and 0.499551 at half-width 0.03125. A fixed grid can miss a real violation.

Run the [standard-library script](../../collection/Joint-Geometry/cells.py) with Python 3 and compare the [saved results](../../collection/Joint-Geometry/cells.txt). These are constructed local data and numerical checks of the examples. The universal claims rest on the written arguments.
