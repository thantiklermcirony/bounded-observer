# The falling observers can supply the matter

**Daniel John Murray · The Bounded Observer · R231 · Analytical draft for review**

[Overview](README.md) · [Checks](fall.py) · [Results](fall.txt)

A cloud of freely falling pressureless matter can itself produce a geometry on which the average required by a competing curvature law grows without bound. The clock labels can be the conserved mass of the very dust that gravitates. One does not have to prescribe a second disturbance unrelated to any source.

There is an exact limit to this argument. It uses **solutions of Einstein gravity as reference histories**. It tests which rival metric actions can keep requiring bounded sources on those histories. It does not establish that nature must realize those histories. The preparations converge but differ on the initial slice. The much stronger demand of identical complete initial data in two runs would conflict here with uniqueness of the reference dynamics.

## 1 · Main result

Use signature $+---$, $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\cdots`$, and $8\pi G_{\rm Newton}=c=1$. Consider the inverse metric variation $E_{ab}$ of the local action with density $\sqrt{|g|}F(R,P,G,Q)$, normalized so $F=R$ gives the Einstein tensor. Use the usual scalar curvature $R$, oriented Pontryagin scalar $P=\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef}/2$, Euler scalar $G=R_{abcd}R^{abcd}-4Q+R^2$ and Ricci square $Q=R_{ab}R^{ab}$. Assume $F$ smooth on $\mathbb R^4$.

Consider every local regular expanding parabolic Lemaître–Tolman–Bondi (LTB) dust tube and the small spatial changes of its integration function specified below. Require that both the rest energy $E_{00}$ and the transverse stress $E_{22}$, in the orthonormal dust frame, have **two-sided bounded integrals** against each fixed smooth nonnegative compactly supported gate in proper time and mass labels. The bound may depend on the experiment and sequence. Equivalently one may use rest energy and the mean of the energy projections on two opposite instantaneous transverse boosts of one fixed speed $`0<v<1`$. Their mean is $(E_{00}+v^2 E_{22})/(1-v^2)$. These are local tensor projections sampled by the same dust labels. They do not assert that boosted test particles follow the dust trajectories.

**The result is equivalent to the following restriction** on the entire sampled surface

```math
 \mathcal S=\{R=-r,\ P=0,\ Q=r^2,\ G\ge-4r^2/3,\ r>0\}.
```

There are constants $a,b,c$ such that on $\mathcal S$

$$
 F=aR+bG+c,\qquad F_R=a,\qquad F_G=b,\qquad F_Q=0 .
$$

The derivative $F_P$ is unconstrained. The bulk response on every such dust history is then exactly $`a\,G^{\rm Einstein}_{ab}-c g_{ab}/2`$. A demand to reproduce the actual reference dust stress in fixed units further gives $a=1,c=0$. Boundedness alone does not determine those constants. Section 5 gives a version using only lower bounds with separately tagged portions of the same dust.

The restrictions leave infinitely many alternatives. For instance $(Q-R^2)^2$ and $P$ times an arbitrary smooth function make no bulk contribution on these histories. However among all polynomials through total degree three in $R,Q,G$, only $1,R,G$ survive as independent terms. To see this subtract the allowed affine function. The remainder vanishes at $Q=R^2$ for an open set of $(R,G)$, hence has factor $Q-R^2$ by polynomial division. The vanishing $Q$ derivative gives a second factor. The product already has total degree four.

## 2 · Exact reference geometries

Use a positive shell label $q$ away from the origin and an interval of dust proper time $t$. A dot and a prime denote derivatives at fixed $q$ and fixed $t$ respectively. Put

```math
 \begin{aligned}
 M(q)&=2q^3/9,\qquad u=t-B(q)>0,\qquad Y=q u^{2/3},\\
 A&=Y'=u^{2/3}p,\qquad p=1-2q B'/(3u)>0,\\
 ds^2&=dt^2-A^2dq^2-Y^2d\Omega^2,\qquad U=\partial_t,\\
 r&=2M'/(Y^2 A)=4/(3u^2 p),\qquad Z=M/Y^3=2/(9u^2).
 \end{aligned}
```

Here $B$ is the bang-time integration function. The calculation needs only the smooth portion of the solution on the chosen slab. For the standard equations, parabolic solution and Weyl scalar see [Sussman, sections 2 and 3 and appendices A, B, F](https://arxiv.org/pdf/1005.0717). The expanding solution satisfies $\dot Y^2=2M/Y$. The source is $T_{ab}=rU_aU_b$ with positive density. Each comoving slice has flat spatial metric in the areal coordinate $Y$. The volume per solid angle is $`Y^2 A\,dq`$ and its product with $r$ is $`2M'\,dq`$, independent of time and of $B$.

For a direct check, in the orthonormal time, radial and two angular directions the independent diagonal sectional curvature components with all indices lowered are

$$
 R_{0101}=2Z-r/2,\quad R_{0202}=R_{0303}=-Z,\quad
 R_{1212}=R_{1313}=Z-r/2,\quad R_{2323}=-2Z .
$$

The first two follow from $\ddot A/A$ and $\ddot Y/Y$, the spatial terms from $-\dot A\dot Y/(AY)$ and $-(\dot Y/Y)^2$. Mixed components vanish by $A=Y'$. Thus $`\mathrm{Ric}_{ab}=rU_aU_b-rg_{ab}/2`$ and

$$
 R=-r,\quad Q=r^2,\quad P=0,\qquad G=48Z^2-16Zr.
$$

Any $r,Z>0$ is attained locally. Choose $u$ to set $Z$ and $B'$ to set $p=6Z/r$. Shrink the slab to maintain positive lower bounds for $u,p$. This construction allows both signs of $B'$ and does not claim absence of shell crossings outside the slab. The minimum of $G$ for fixed $r$ occurs at $Z=r/6$.

Take a smooth radial cutoff $\chi$, identically one on a smaller patch. For $n$ growing, use

$$
 \epsilon=n^{-1/2},\qquad B_n=B+\frac{\epsilon}{n}\chi(q)\sin(nq).
$$

There is a common fixed tube without shell crossing for all sufficiently large $n$. Density and all the displayed curvature components converge uniformly. The perturbation moves the labelled shells and changes their expansion and density slightly from the outset. All subsequent motion solves the Einstein dust equations.

**Metric convergence requires care.** The comoving radial coefficient contains a derivative of $B_n$, so its coordinate second derivatives can be very large. To compare metrics in a regular common chart use $x$ defined by $Y_n(t,q)=Y(t,x)$, where unsubscripted functions refer to the smooth background. The perturbed metric becomes

```math
 dt^2-A(t,x)^2(dx-w\,dt)^2-Y(t,x)^2 d\Omega^2,\qquad
 w=(\dot Y_n(t,q)-\dot Y(t,x))/A(t,x).
```

Distance in labels $q-x$ and $w$ are $O(\epsilon/n)$. Through any fixed finite number of time derivatives at fixed $x$, their orders with zero, one and two spatial derivatives are respectively $O(\epsilon/n),O(\epsilon),O(n\epsilon)$. To verify, write $q=x+(\epsilon/n)d$ in the defining identity and divide the difference by $\epsilon/n$. The resulting equation for $d$ depends smoothly on $t,x,\epsilon,1/n$ and a periodic variable $\theta=nx$ through $\sin(\theta+\epsilon d)$. Its derivative in $d$ tends uniformly to $A>0$. Implicit differentiation on a compact subpatch gives the bounds, with each $x$ derivative costing at most one factor $n$.

Put $L=1-A^2w^2$ and choose $T=t+S(t,x)$ with

$$
 S_x=A^2w/L
$$

and zero integral constant at one edge. Then $S$ and $S_t$ tend to zero through two derivatives, including $S_{txx}=O(\epsilon)$. Also $L\to1$ in $C^2$ since $w w_{xx}=O(\epsilon^2)$. In the new coordinates,

$$
 ds_n^2=\frac{L}{(1+S_t)^2}dT^2-\frac{A^2}{L}dx^2-Y^2d\Omega^2 .
$$

The inverse time change converges through two derivatives to identity. The metrics therefore converge in $C^2$ in this common chart, on a slightly smaller tube. The charts depend on the solution, while the material integrals below are invariantly tied to the original shell labels and proper times.

## 3 · Two combinations isolated by radial variation

Restrict all partials of $F$ to $(-r,0,48Z^2-16Zr,r^2)$ and define

$$
 H_0(r,Z)=-F_R+8Z F_G,\qquad H_2(r,Z)=F_R-rF_Q+4Z F_G .
$$

The leading radial derivatives in the field equation are

$$
 E_{ii}=D^2 H_i+O(1+n\epsilon),\quad
 D=A_n^{-1}\partial_q,\qquad i=0,2 .
$$

Here $H_i$ is evaluated on the perturbed solution. The second derivative acts on the entire combination. In particular the terms quadratic in density gradients must be kept.

**Derivation.** In the orthonormal frame, the only connection coefficients apart from angular frame terms involve $\dot A/A,\dot Y/Y,1/Y$. They stay bounded and one radial derivative costs $O(1+n\epsilon)$. The frame is parallel along its own radial direction up to these bounded connections. Time derivatives of the curvature components of any fixed order stay bounded, mixed time and single radial derivatives cost $O(1+n\epsilon)$. Consequently terms involving fewer than two differentiations of algebraic curvature functions along direction 1 give at most that error. In contrast, two true radial derivatives give a contribution of order $n^2\epsilon$ before averaging.

To compute their coefficients vary the **inverse** metric in an orthonormal normal frame at an event. A unit change in its $ii$ component's second radial derivative changes $R_{i1i1}$ by $+1/2$ for $i=0,2$ because the corresponding covariant metric variation has opposite sign. Holding the lower derivatives fixed and differentiating the curvature contractions gives

| Varied component | $R$ | $Q$ | $G$ | $P$ |
| --- | ---: | ---: | ---: | ---: |
| 00 | −1 | 0 | $8Z$ | 0 |
| 22 | 1 | $-r$ | $4Z$ | 0 |

Equivalently insert a compact test variation of the inverse metric of the form $\varphi e_i\otimes e_i$ into the action. The coefficient of $D^2\varphi$ is precisely $H_i$. This follows from the second derivative part of the curvature variation, with the metric-compatible connection used to integrate by parts. Derivatives on frame vectors contribute only bounded connection terms and their first derivatives. The formal adjoint of $D$ in $`dt\,A Y^2dq\,d\Omega`$ is $-D-2/Y$, so integrating twice gives the stated formula. In this description the coefficient derivatives of all other second derivatives of the test field have at most one radial derivative. Moving derivatives through the frame produces only first order terms. [The exact checks](fall.py) recompute the table by symmetric differences of the quadratic curvature contractions.

For a fixed nonnegative gate $W(t,q)$ use the conserved mass measure per solid angle. Define $J_i$ to be the integral of $E_{ii}$ with weight $`W\,2M'dq\,dt`$. Integrate by parts once in the radial direction,

```math
 J_i=-\int W(D r_n)(D H_i)\,A_nY_n^2\,dq\,dt+O(1+n\epsilon).
```

Here $D$ differentiating the gate or the volume's spherical factor costs only the stated error. Also $D Z_n=O(1)$, while

```math
 D r_n=-n\epsilon\,\frac{\chi K}{A}\sin(nq)+O(1+n\epsilon^2),\qquad
 K=\frac{\partial r}{\partial B'}=\frac{2qr}{3up}>0
```

in terms of background values. Smoothness and averaging $\sin^2(nq)$ therefore give the exact limit

```math
 \lim_{n\to\infty}\frac{J_i}{n^2\epsilon^2}
 =-\tfrac12\int W\,\chi^2 K^2\,\frac{Y^2}{A}\,\partial_r H_i\,dq\,dt .
```

The $r$ derivative on the right keeps $Z$ fixed. Since $n^2\epsilon^2=n$, any nonzero $\partial_r H_i$ violates a two-sided bound on a sufficiently localized, fixed gate. One can divide by the positive total gated mass without changing this inference.

## 4 · Why both derivatives force the affine restriction

The limit forces $H_0$ and $H_2$ each to depend only on $Z$ for all positive $r,Z$. Set

$$
 L(r,Z)=F(-r,0,48Z^2-16Zr,r^2).
$$

By the chain rule $L_r=-H_0-2H_2$, hence $`L=r\,a_1(Z)+d_1(Z)`$. The decisive fact is that **two distinct dust environments can have the same action arguments**. For every $Z,V>0$, set $r=3(Z+V)$. The two values $Z,V$ then give the same Euler scalar. Therefore

$$
 3(Z+V)(a_1(Z)-a_1(V))+d_1(Z)-d_1(V)=0 .
$$

Its mixed derivative in $Z,V$ gives $a_1'(Z)=a_1'(V)$. Thus $a_1=A_0+A_1 Z$ and $d_1=C_0-3A_1 Z^2$. Since $rZ-3Z^2=-G/16$, this is precisely $L=aR+bG+c$.

The sampled interior at fixed $R$ contains an interval of $G$, with $Q$ fixed, so $F_G=b$ there and by continuity on its edge. Now $F_R=8Zb-H_0(Z)$ depends only on $Z$. The same two environments force $F_R$ to be constant, say $`a_*`$. Differentiating $L$ in $r$ then gives $`2r F_Q=a_*-a`$. Let $r\downarrow0$ along $Z=r/6$. Smoothness at the zero invariant tuple forces $`a_*=a`$, hence $F_Q=0$ on the whole surface.

For the converse, the bulk variation uses only the value and the partial derivatives of $F$ along each spacetime, including their spacetime derivatives. The constant Euler coefficient contributes a boundary term. The coefficient $F_P$ may vary, but the parity-odd contribution vanishes for any spherically symmetric scalar weight on a spherical metric. Indeed it contains one volume alternating tensor. A reflection of the angular sphere reverses its sign while leaving every rotationally invariant symmetric rank-two tensor unchanged, including its time-radial block. The remaining response is therefore exactly the Einstein and constant terms claimed above.

## 5 · What a one-sided bound can detect

For the untagged average, changing the sign of the density perturbation leaves its leading square unchanged. A lower bound on the rest-energy test alone excludes $\partial_r H_0>0$. For $F=f(R)$ the derivative is $f''(-r)$, so this argument excludes strictly positive curvature of $f$ at sampled values. It does not exclude a concave correction by that lower bound.

A stronger operational assumption removes the sign asymmetry. Permit a conserved, separately countable fraction of the dust. No additional velocity or force is required. Split the same positive dust into two comoving species with identical dynamics and initial mass fractions

$$
 \eta_n=\tfrac12+\lambda\epsilon\chi(q)\cos(nq),\qquad 1-\eta_n .
$$

For any fixed real $\lambda$ both fractions are positive for large $n$. Each species is separately conserved, since its fraction is independent of proper time. The geometry and total stress are unchanged. Only the choice of counted particles differs between preparations. This additional variation of the initial tagging is explicit.

Multiplying the integral by the local fraction inside the gate replaces $K^2$ in the limit by $K(K/2+\lambda r)$ because the derivative now falls on $\eta_n r_n$. Both signs are available on any small patch. A lower bound for **every** such tagged mean energy forces $\partial_r H_0=0$. A lower bound also for the tagged mean of the two opposite boosted energy projections forces $\partial_r H_2=0$. Section 4 then applies unchanged. Requiring both projections is substantive. A detector reporting only its own rest energy does not by itself supply the transverse projection.

## 6 · A proper-time example with positive reference density

Take the homogeneous background $B=0$, perturb with $\chi=1$ on $1\le q\le2$, and use $1\le t\le2$, $n=2\pi k$ with integer $k\ge4$. Here

$$
 u\ge1-n^{-3/2},\qquad
 p\ge1-\frac{4n^{-1/2}}{3(1-n^{-3/2})}>0.7 .
$$

No shell crosses on this tube. For $F=R^2$ the full, untruncated rest response is

$$
 E_{00}=-\tfrac32 r^2+2\theta^2r+2\Delta r,\qquad
 \theta=2/u+\frac{2q B'}{3u^2 p},\qquad
 \Delta r=\frac{1}{Y^2 A}\partial_q\left(\frac{Y^2}{A}\partial_q r\right).
$$

This uses $\dot r=-\theta r$ and $R=-r$. Use $W=\sin^2(\pi(t-1))\sin^2(\pi(q-1))$ on the chosen rectangle. The smooth rectangle gate vanishes on the boundary. Its zero extension is $C^1$, which suffices for the single integration by parts. The theorem above uses smooth compactly supported gates and gives the same sign conclusions. Divide each integral by its own positive gated mass and by $n$.

| Cycles $k$ | Equal sampling | $\lambda=1$ | $\lambda=-1$ |
| ---: | ---: | ---: | ---: |
| 4 | −0.155820 | −0.765105 | 0.453325 |
| 16 | −0.199691 | −0.776798 | 0.377417 |
| 64 | −0.209896 | −0.778004 | 0.358213 |
| 256 | −0.212416 | −0.778225 | 0.353392 |
| Predicted limit | −0.213254 | −0.778292 | 0.351784 |

The nonzero limits mean the material averages themselves diverge linearly with angular frequency. Equal sampling uses the constant fraction $1/2$ and gives the full population's normalized result. The [calculation](fall.py) integrates the exact expression after moving one derivative in the spatial term by parts. It compares midpoint grids with 12 and 16 samples per cycle and 16 and 24 time samples. The last line is a quadrature estimate of the analytical limit formula, with $K=2qr/(3t)$ and $A=t^{2/3}$ on the background. The signs follow directly from $K/(2r)=q/(3t)\le2/3$. [Saved output](fall.txt) also checks rank 17 of the two-channel polynomial differences at 49 rational frames using exact elimination.

## 7 · Where the argument stops

This example removes the need for unbounded **reference** stress, external forces on the dust, or unphysical source geometry in the reference model. It still assumes ideal dust without a smallest wavelength, a classical metric description, local freedom in initial data and an inferred source tensor for each candidate. The weights count dust mass. Pressureless dust models moving labels. It supplies neither a complete memory nor a method for directly reading high derivatives of curvature. A real finite detector, an early matter cutoff or a law allowing a different geometry at the same raw records requires more work. In particular, the universal gravitational action has not been derived by choosing Einstein dust as the reference.

