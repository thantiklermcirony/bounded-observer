# Selecting a law by agreement between two signals

**Daniel John Murray · The Bounded Observer · R241 · Analytical derivation with a formal core**

[Guide](README.md) · [Gravity](Crossing.md) · [Quantum test](Quantum.md) · [Lean](Record.lean) · [Checks](cones.py)

What did we actually need the two messages to do? R240 required a pair to cross without a delay in the metric light coordinates. Suppose the interior observer instead needs signals in different polarizations to agree on when the same wavefront has arrived. That is a different requirement. We can solve this inverse problem without maximizing a capacity.

## 1 · A conditional uniqueness theorem

Use signature $+---$ and two material gradients and two signal gradients. In calibrated signal units put

```math
 M_{ij}=-\nabla X_i\cdot\nabla X_j,\quad b=\sqrt{\det M},\quad
 C_{st}=\nabla\psi_s\cdot\nabla\psi_t,\qquad
 \mathcal L=-a\,{\rm tr}(M)/2-bV(C),\qquad a>0 .
```

The material gradients span a spacelike plane. They have their own field equations. The signal response is a positive $C^2$ function of the full symmetric matrix. Write $P=DV$ using the trace pairing. Assume $P$ negative definite, $V(0)=T>0$ and $P(0)=-I/2$. This last choice fixes the local units by the vacuum quadratic term.

Consider aligned preparations with time and axial signal derivatives linearly independent, transverse to the two material gradients. Then $C$ has one positive and one negative eigenvalue. Test an open sector closed under scaling back to zero, containing rays whose positive eigenvectors cover an open arc. At every nonzero point require the following.

1. The two signal polarizations share both distinct axial characteristic speeds. At each speed both polarizations can propagate independently. The time kinetic matrix is positive definite.
2. On metric-null covectors the joint material and signal principal form is nonnegative.
3. For an open set of oblique metric-null directions, each probe retains at least one matter polarization exactly on the light cone. No gravitational or auxiliary clock polarizations count.

These requirements force

$$
 \boxed{V(C)=\sqrt{\det(TI-C)}} .
$$

The positive branch connects to the vacuum. The proof allows preferred axes in the initial function. It assumes a particular action and a rich set of preparations. In particular it excludes independent dependence on the mixed rod–signal contractions. [Smooth](Smooth.md) concerns the different rank condition of R240.

The determinant action is familiar. Shared speeds on homogeneous multi-field backgrounds were studied by [Langlois, Renaux-Petel, Steer and Tanaka](https://arxiv.org/abs/0806.0336). The question here runs backwards from the wave tests, including independent time and space gradients and a dynamical transverse sector. No originality or physical identification of the resulting action is presumed.

## 2 · Why common speeds constrain an entire Hessian

Choose orthonormal material axes at a point with gradient lengths $L_i$. Perturb the gradients by $L_i U_i k$ and $v_s k$ along a wave covector $k$. Write

$$
 l=k^2,\quad p_i=-\nabla X_i\cdot k/L_i,\quad
 \Gamma_s=\nabla\psi_s\cdot k,\quad
 H=\Gamma v^{\mathsf T}+v\Gamma^{\mathsf T},\quad
 u=p\cdot U .
$$

Direct differentiation gives $\delta b=bu$, $\delta^2 b=-b(l+|p|^2)|U|^2$, $\delta C=H$ and $\delta^2 C=2l vv^{\mathsf T}$. Thus the joint symbol is

```math
 l\sum_i(aL_i^2+bV)U_i^2+
 b\{V|p|^2|U|^2-2u\,{\rm tr}(PH)
 -2l v^{\mathsf T}Pv-D^2V[H,H]\}.
```

For an axial wave $p=0$ the signals decouple. Each entry of their two by two symbol is a binary quadratic in frequency and axial wave number. Each vanishes at the two common roots. Hence the matrix polynomial is a scalar quadratic times a single fixed matrix. The projection from the two axial covector components to $\Gamma$ is invertible. So, for some symmetric matrix $B$ and some binary quadratics $q,l$ in $\Gamma$,

$$
 D^2V[H,H]+2l(\Gamma)P[v,v]=q(\Gamma)B[v,v].
$$

There is a subtlety here. Interchanging $\Gamma$ and $v$ leaves the Hessian term invariant. This gives $q\wedge B=2l\wedge P$ as an identity in the three-dimensional space of binary quadratics. **It does not by itself imply $B$ is proportional to $P$.** We next dispose of the extra freedom.

## 3 · The missing step uses the rods

Whiten $-P$ by an invertible change of signal components at fixed $C$. In these coordinates $P=-I$. Diagonalize $l=\Gamma^{\mathsf T} C^{-1}\Gamma=m x^2+n y^2$ with $m>0>n$ using the transformed $C$. Write $\Gamma=(x,y)$ and $v=(h,j)$. Since $l,P$ are independent the exterior-product identity forces both $q$ and $B$ to lie in their two-plane. They are diagonal. By interchange symmetry,

$$
 -D^2V[H,H]=A x^2 h^2+B_0(x^2 j^2+y^2 h^2)+D y^2 j^2 .
$$

Set the full covector null with $p\ne0$. The axial projection is timelike, so $m x^2+n y^2>0$. Minimize over $U$. This subtracts $({\rm tr}(PH))^2/V$ from the signal form. Its remainder has matrix

```math
 R=\begin{pmatrix}
 (A-c)x^2+B_0y^2 & -cxy\\
 -cxy&B_0x^2+(D-c)y^2
 \end{pmatrix},\qquad c=4/V .
```

The oblique light mode forces $\det R=0$ on an open set and hence identically. Three distinct squared ratios $y^2/x^2$ already suffice since it is quadratic after dividing by $x^4$. Its three coefficients give

$$
 (A-c)B_0=(D-c)B_0=0,\qquad (A-c)(D-c)+B_0^2=c^2 .
$$

One branch has $B_0=0$. It cannot connect to the calibrated vacuum. Send $C$ to zero along different rays. Since $P(0)=-I/2$, positive whitening can be taken continuous and the limiting diagonal axes are the two eigenvectors of the ray. For every fixed $\Gamma$ the limiting signal quadratic has no off-diagonal component in any of those bases. A symmetric matrix diagonal in two bases differing by an angle other than a multiple of a right angle must be scalar. Interchange then makes the limiting form $`B_*|\Gamma|^2|v|^2`$. Nonnegativity with $y=0,j=0$ gives $`B_*\ge4/T`$. Thus $B_0$ starts positive. Along each ray it is continuous and can take only $0,c,-c$. It stays equal to $c$.

Thus $A=D=B_0=4/V$. Undo the basis change. Using $\det H=-(\Gamma_1 v_2-\Gamma_2 v_1)^2$,

$$
 D^2 V[H,H]=-\frac4V P[\Gamma,\Gamma] P[v,v]
 =-\frac{({\rm tr}(PH))^2-4\det(P)\det(H)}{V}.
$$

The matrices $H$ here include every indefinite symmetric matrix of size two. In the eigenbasis of $\mathrm{diag}(r,-s)$ take $\Gamma=(\sqrt r,\sqrt s)$ and $v=(\sqrt r,-\sqrt s)/2$. Polynomial continuation gives the last equality for every symmetric increment. Polarization and the two by two trace identity give

```math
 V\,DP[H]={\rm tr}(PH)P-2PHP .
```

## 4 · Formal endpoint

Along $C=tH$ this identity gives $(\det P)'=0$ by taking the trace after multiplying by $P^{-1}$. Hence $\det P=1/4$. The second directional derivative of $V^2$ is $8\det(P)\det H=2\det H$. At zero its value and slope are $T^2$ and $`-T\,{\rm tr}H`$. Integrating,

```math
 V(tH)^2=T^2-tT\,{\rm tr}H+t^2\det H=\det(TI-tH).
```

The theorem **determinant_response** in [Record.lean](Record.lean) proves this step from the component differential equations and the vacuum data. It includes constancy of the determinant of $P$. The wave and coordinate arguments preceding this step are analytical.

## 5 · Does the selected law work?

Write $W=TI-C$, $G=W^{-1}$ and $B=bV$. Direct differentiation gives $P=-VG/2$. On the connected domain $W>0$ the complete symbol is

$$
 l\left(\sum_i(aL_i^2+B)U_i^2+B v^{\mathsf T}Gv\right)
 +B\left(|p|^2|U|^2+2u\Gamma^{\mathsf T}Gv+
 (\Gamma^{\mathsf T}G\Gamma)(v^{\mathsf T}Gv)\right).
$$

The last bracket is nonnegative by Cauchy–Schwarz. For nonzero $p,\Gamma$ it vanishes exactly for $v=\lambda\Gamma$, $U=-\lambda p(\Gamma^{\mathsf T}G\Gamma)/|p|^2$. This leaves one oblique matter light mode. R240 had two.

At a point use a longitudinal boost to diagonalize the positive Gram matrix of the two independent time and axial derivatives in spacetime indices. Call their squared norms $E,Z$ after balancing, with their internal dot product zero. Thus $`0<E<T`$ and $Z>0$. Both axial polarizations propagate at

$$
 r=c_{\rm sig}^2=(T-E)/(T+Z) .
$$

For unit spatial wave number and zero frequency let $x=k_z^2$. The rod block is negative with diagonal entries $-(aL_i^2+Bx)$. Eliminating it shows strict spatial negativity if

$$
 \frac{Zx}{T+Z}\left(1+B\sum_i\frac{p_i^2}{aL_i^2+Bx}\right)<1.
$$

For $x>0$ the bracket is at most $1/x$ since $|p|^2=1-x$. At $x=0$ the expression is zero. Timelike positivity follows from the first term of the symbol. For the polynomial $A\omega^2+2D\omega-C_0$, $A,C_0>0$ give a symmetric generalized eigenproblem with blocks $(-2D,C_0;C_0,0)$ against $\mathrm{diag}(A,C_0)$. All frequencies are real and lie within the metric cone. These strict energy estimates persist near any such preparation under small tilts. This is a local principal test only.

## 6 · How to separate the laws

For local orthogonal, matched null gradients with $E=Z=eT$ the determinant law and the active branch of the R240 trace law both give $r=(1-e)/(1+e)$. An observer measuring only the slower signal would miss the difference. Measure both modes. The second squared speed is $r$ for the determinant and $1$ for the trace law. Alternatively infer $(V/T)^2$ from the two shear odds relative to the zero reference as in [Calibration](Calibration.md). The two predictions are $4r/(1+r)^2$ and $1$. A matched **local** gradient trial differs from sending finite pulses which then deform and delay one another.

To see the importance of the last light mode, take $V=T-D+\sqrt{\det(DI-C)}$ for $`0<D<T`$. The signals retain a common axial cone on the smaller domain $`E<D`$. The null Hessian is the same as for the inner square root, but eliminating the rods subtracts a smaller term because $V$ is larger. Even the former zero direction now has positive cost at generic oblique incidence. This competitor passes near the vacuum if the oblique equality is omitted. Conversely the R240 trace law retains oblique light modes and fails the common-speed test. Reliable finite records alone do not require either equality.
