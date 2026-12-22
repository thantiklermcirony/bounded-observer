[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the recording mechanism survive a change of field coordinates?

[Classical recorder](../Local-Record/Lift.md) · [Earlier inverse problem](../Local-Record/Gravity.md) · [Calculation](../../collection/Quantum-Write/geometry.py) · [Results](../../collection/Quantum-Write/geometry.txt)

**Yes.** The writer and reader have intrinsic curvature, and their two regions cannot share a decoupled target factor. In the original pair of histories a scalar of the target geometry even has opposite signs during readout. What observers can infer depends sharply on their access. One symmetric history can hide two field directions. A different preparation in the same theory makes all four visible to gravity.

## 1. What a spacetime patch determines

Use the four-dimensional classical Einstein action of [Lift §1](../Local-Record/Lift.md), positive massless sigma fields only, with no cosmological constant or potential. Write $C=G/K$ for the normalized target. Trace reversal and the field equation give

```math
 B:=2\mathrm{Ric}(g)=\Phi^*C,\qquad \tau_g(\Phi)=0,
```

where $\tau_g$ is the metric trace of the second covariant derivative of the map. The overall normalization of the action drops out.

**Local inverse criterion.** On a smooth constant-rank patch of rank $r$, a spacetime admits some such realization precisely when $B$ is positive semidefinite as a bilinear form and $\mathcal L_V B=0$ for every local vector field in its kernel. The minimal target dimension is $r$. The minimal metric on the sampled patch is unique up to local isometry.

Indeed $\ker B=\ker d\Phi$ by positivity. Flows in the kernel fix the map and hence its pullback. Conversely the invariance makes the kernel involutive, since $\iota_{[V,W]}B=\mathcal L_V\iota_W B-\iota_W\mathcal L_V B=0$ for kernel fields. In Frobenius coordinates $(z,y)$ with $y$ along the leaves, $B=C_{ab}(z)dz^a dz^b$ for a positive metric on the local quotient. Set $\Phi=z$. Contracted Bianchi gives

```math
 0=\nabla^\mu(B_{\mu\nu}-g_{\mu\nu}\mathrm{tr}_g B/2)
  =C(\tau_g(\Phi),\partial_\nu\Phi).
```

The derivatives span the quotient tangent space, so the map equation holds. Every minimal realization is a local change of coordinates on that quotient. Rank zero allows a point target. Constant spectator fields give no upper bound on dimension. For nonminimal realizations Bianchi alone leaves normal components of the equation unchecked.

At rank four, $B$ itself is a Riemannian metric on the same patch as the spacetime metric. Its Levi-Civita curvature recovers the four-dimensional target curvature, with no field labels. This also shows the danger of fitting a free target to one history. **Every** smooth positive-definite Ricci patch fits. A test must constrain one preassigned law across preparations. For context see [Vasilić on geometric sigma models](https://arxiv.org/pdf/gr-qc/0104069#page=2) and the distinct active inverse problem of [Kurylev, Lassas, Oksanen and Uhlmann](https://arxiv.org/abs/1406.4776). Here access to the local spacetime metric and its derivatives is assumed.

The original glide histories depend only on $t,x$, so have rank at most two. Near launch where the pulse profile has nonzero derivative the clock and pulse gradients become independent. Such rank-two patches admit a two-field fit. Intrinsic curvature of their image need not equal ambient curvature because the image can bend.

## 2. What repeatable preparation adds

In the symmetric geometry take homogeneous data, use $s=\log(t/t_0)$ and give the fields initial velocity $v=d\Phi/ds$. The reduced equations become target geodesic motion with constant squared speed

$$
 C(v,v)=1+4\sigma_s,\qquad -\nabla t\cdot\nabla t=e^{-2\sigma}.
$$

An area calibration and repeatable preparations in a common chart therefore recover the metric. At each point measure four basis speeds squared and six pair sums squared, then polarize. An absolute error $\delta$ per measurement gives off-diagonal errors at most $3\delta/2$ and eigenvalue errors at most $3d\delta/2$ in dimension $d$ by the row sum. Curvature requires further derivative control. One homogeneous history alone is blind to the path at fixed speed. For instance at $W=0$ on the reader plateau, unit initial $\chi$ velocity gives the same metric for $q=\pm1$ even though $W_{ss}=100H(q)$ differs.

Suppose a rival uses one smooth state encoding $F$ preserving all these speeds **and** all calibrated geodesic evolutions, including their field readouts, on an open domain. Polarization makes $F$ isometric. Geodesic preservation gives $(\nabla dF)(v,v)=0$ for every $v$, hence $\nabla dF=0$ by symmetry. Commuting derivatives intertwines curvature. Even a higher-dimensional flat target fails this test whenever the measured curvature is nonzero. The common encoding and access to preparations do real work here.

## 3. The two interactions

Put $u=X/\sqrt K,\ v=q/\sqrt K,\ w=W/\sqrt K$, with $K=k=10^{12}$. Use $R_{ij}=[\nabla_i,\nabla_j]-\nabla_{[e_i,e_j]}$ and $\mathcal C_{ij,kl}=\langle R_{ij}e_l,e_k\rangle_C$ on ordered pairs $`i<j,k<l`$. The target scalar is $`\mathcal S=2\mathrm{tr}\,\mathcal C`$.

During writing, $`C=d\chi^2+du^2+(dv+l\,du)^2+dw^2`$, with $l=\sin^4(\pi\chi/2)/5$. Use the orthonormal frame $(\partial_\chi,\partial_u-l\partial_v,\partial_v,\partial_w)$. Its only independent bracket is $[e_0,e_1]=-c e_2$ for $c=l'$. The nonzero derivatives are $\nabla_0 e_1=-c e_2/2$, $\nabla_1 e_0=c e_2/2$, $\nabla_0 e_2=\nabla_2 e_0=c e_1/2$, $\nabla_1 e_2=\nabla_2 e_1=-c e_0/2$. Thus the only supported block, in planes $(01,02,12)$, is

```math
 \mathcal C_{\rm write}=
 \begin{pmatrix}-3c^2/4&-c'/2&0\\-c'/2&c^2/4&0\\0&0&c^2/4\end{pmatrix},
 \qquad \mathcal S=-c^2/2 .
```

At $\chi=2/3$ the scalar is $-27\pi^2/3200$. At $\chi=1$ the scalar vanishes but two eigenvalues are $\pm\pi^2/10$. A constant shear can be removed. This varying one cannot.

During reading, $C=a^2d\chi^2+du^2+dv^2+dw^2$, $a=1+10^{-10}h(\chi)H(q)\sin W$, $H=(1+\tanh q)/2$ as in Lift. Use $e_0=a^{-1}\partial_\chi$ and coordinate unit vectors for the rest. From $\Gamma^0_{0i}=a_i/a,\ \Gamma^i_{00}=-aa_i,\ \Gamma^0_{00}=a_\chi/a$ for spatial target indices $i$, only $\mathcal C_{0i,0j}=-a_{ij}/a$ contributes. Differentiation in the normalized coordinates gives the block on $(02,03)$

```math
 \mathcal C_{\rm read}=-\frac{100h}{a}
 \begin{pmatrix}H''\sin W&H'\cos W\\H'\cos W&-H\sin W\end{pmatrix},
 \qquad \mathcal S=\frac{200h}{a}(H-H'')\sin W .
```

On the plateau at $q=W=0$ the nonzero eigenvalues are $\pm50$. Any smooth even replacement for $H$ gives a zero operator there. At $W=\pi/2$ the scalar is about $240.13$ at $q=+1$ and $-40.13$ at $q=-1$. Labels can be reversed with the calibration. The difference survives relabeling.

**The complete path has no parallel product splitting.** At the write point $\chi=2/3$ the curvature rotations span all rotations of the first three axes, fixing the $w$ line. At the read point $q=W=0,h=1$ the two mixed rotations and their commutator span rotations fixing the $u$ line. In each case the only proper nonzero invariant subspaces are the fixed line and its orthogonal complement. Join these points by varying $\chi$ with $u=v=w=0$. The $w$ line is parallel up to read activation and the $u$ line is parallel during reading, so the transported first line and the second are orthogonal. A parallel distribution would have to be invariant under both sets of curvature rotations, which is impossible. This excludes a decoupled spectator within this four-field target on a neighborhood of that path.

## 4. A rank-four gravitational test

Use a separate preparation in the same theory, dropping the two spatial symmetries. On a flat initial three-torus choose Gaussian proper time $\tau$, spatial metric $\gamma_{ij}=\delta_{ij}$ and $\dot\gamma_{ij}=2\lambda\delta_{ij}$, $\lambda=1/\sqrt3$. Take smooth periodic profiles $\psi_i(x^i)$ equal to $x^i$ near the origin with $|\psi_i'|\le1$. For example integrate a smooth derivative equal to one near zero and antisymmetric under a half-period shift. At constant $\chi_b$ strictly inside a gate prescribe

```math
 u=u_b+\psi_1,\qquad v=v_b+\psi_2-l(\chi_b)\psi_1,\qquad
 w=w_b+\psi_3,\qquad
 \Pi:=\Phi_\tau=\sqrt{4-\sum_i(\psi_i')^2}\,e_0 .
```

In particular $\Pi^\chi$ compensates for the local value of $a$. The momentum constraint vanishes by orthogonality. The Hamiltonian constraint reads

```math
 R_\gamma+(\mathrm{tr}\,k_{\rm ext})^2-|k_{\rm ext}|^2
 =6\lambda^2=(|\Pi|_C^2+|d_{\rm space}\Phi|_C^2)/2=2 .
```

This admits smooth local evolution by the Einstein wave reduction used in Lift §1. Near the center initially $\Pi=e_0,\Phi_i=e_i$ and $B$ is the identity. Rank four persists locally.

Evaluate $B_{ij}=2\mathrm{Ric}(\partial_i,\partial_j)$ along the central normal geodesic, using separation vectors from the initial lattice carried in Gaussian coordinates without renormalizing. Set $S_{12}=S_{21}=c$ during writing, all other entries zero, and $S=0$ during reading. The target connection gives $D_i\Pi=\sum_j S_{ij}e_j/2$ and $\sum_iD_i\Phi_i=0$ throughout the affine patch initially. Hence $D_\tau\Pi=-3\lambda\Pi$ there by the wave map equation. Using $D_\tau\Phi_i=D_i\Pi$ and $D_\tau^2\Phi_i=D_iD_\tau\Pi+R(\Pi,\Phi_i)\Pi$, differentiate the pullback twice at zero to get

```math
 \boxed{\dot B_{ij}=S_{ij},\qquad
 \ddot B_{ij}=-3\lambda S_{ij}+(S^2)_{ij}/2-2\mathcal C_{0i,0j}.}
```

These alternatives use the same normalized preparations with normal speed recalibrated for each law.

* At $\chi_b=2/3$, $\sum_i\ddot B_{ii}=2c^2\simeq0.333099149$. At $\chi_b=1$, $\ddot B_{12}=-\pi^2/5$.
* At $\chi_b=\log(100000)+0.007$, $q=W=0$, the prediction is $\ddot B_{23}=100$. An even response gives zero.
* At the same clock phase with $W=\pi/2$ and $q=\pm1$, the derived quantity $-\ddot B_{33}/2=100H/(1+10^{-10}H)$ exceeds $87.49$ for the positive preparation and lies below $12.50$ for the negative one. An even response predicts equality.

A threshold of 50 tolerates total absolute error 35 in the last quantity. With step $r$ the forward second difference multiplied by $-1/2$ has error at most $Lr/2+2\epsilon/r^2$ if $`|B'''_{33}|\le L`$ on $[0,2r]$ and each reading has error at most $\epsilon$. This follows by averaging the second derivative over the sum of two uniform steps. Preparation and frame errors are extra. These are demanding fourth derivatives of the spacetime metric, large normalized field gradients and a controlled state. No available apparatus or achieved precision is assumed.

## 5. An invariant on the original pair of pulses

At $t=101200$ the plateau has been active for at least 1090. From [Lift §§4–5](../Local-Record/Lift.md), throughout the read interval starting at $A=99999$, $s=-1$ gives $q>1$, while $s=+1$ gives $`-2.8<q<-1`$, since $6/\pi+0.000012+275/\sqrt{99999}+0.00022<2.8$. The initial data for $W$ vanish at $A$ and

```math
 W_{tt}-W_{xx}=F-W_t/t,\qquad F=100a h H(q)\cos W\,d_+d_- .
```

Here $|W|<0.015$ and $9.7\cdot10^{-6}\le d_\pm\le1.02\cdot10^{-5}$. Thus $F\ge0$ and on the plateau its lower bounds are $8.2\cdot10^{-9}$ and $3.4\cdot10^{-11}$ respectively, using $H>7/8$ and $H>1/272$ from $e^{5.6}<271$. The characteristic estimate of Lift gives $|W_t|\le b(t-A)$ with $b=1.1\cdot10^{-8}$ and $b=1.1\cdot10^{-8}/8$ respectively. Integrating the one-dimensional wave source over the backward cone on the reflected cover gives at every position

```math
 W\ge F_{\min}1090^2/2-b\,1201^3/(6\cdot99999).
```

The respective lower bounds exceed $0.0048$ and $0.000016$. Now $H-H''=H[1+4(1-H)\tanh q]$ exceeds $7/8$ or lies below $-13/(8\cdot272)$ respectively. Since $\sin W>0.999W$, at matched area the target scalar obeys

$$
 s=-1:\ \mathcal S>0.84,\qquad
 s=+1:\ \mathcal S<-0.000018 .
$$

These are curvature bounds during the gate, distinct from the later rate bounds in Lift. No target isometry maps the two histories at these matched events. An even response would restore the exact sign-erasing symmetry. The scalar is a prediction conditional on the four-field law. The original rank-two data alone cannot identify it. The separate rank-four experiment gives a route to checking the law.

Run **python geometry.py** with NumPy. [Results](../../collection/Quantum-Write/geometry.txt) include rational checks of the bounds and 486 comparisons of the curvature formulas with coordinate Christoffel derivatives and of the gravitational derivatives with a separate coordinate Taylor expansion of the scalar equations. These local checks use the prior pulse estimates. They do not integrate the full four-dimensional evolution or establish that nature selects this action.
