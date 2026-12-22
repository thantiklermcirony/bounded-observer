[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Dynamics.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which gravity laws can evolve a record that leaves out microscopic information?

**Bounded Observer · Research note 18 · 21 December 2026**

[Guide](README.md) · [Matter preparations](Reach.md) · [Waves](Waves.md) · [Eight directions](Eight.md) · [Relation to Lovelock](Context.md)

## Abstract

Prepare matter in different ways that have identical total stress on an initial patch. Freely falling streams can realize every change in the initial rate of spatial stress, even when the individual streams agree at the chosen event. Ask whether a candidate metric theory permits those alternatives to begin evolving without changing the initial geometry. We show that this condition forces the four normal projections of its stress response to be insensitive to normal accelerations. In four spacetime dimensions, requiring it in sufficiently many orientations selects the Einstein tensor and a metric term. We give a proof by comparisons of pairs of histories, an exact finite test for the step excluding nonlinear curvature dependence and a converse construction with analytic initial data. The conclusion concerns an explicitly restricted class of local metric laws.

## 1. Starting point

Take a four-dimensional Lorentzian metric of signature $(-,+,+,+)$. At an event, the equation of gravity is a symmetric contravariant tensor relation
$$
                        T^{ab}=F^{ab}(g,R).
$$
The entire local geometric response depends only on the metric and its Riemann curvature at that event. The same law applies to all the matter preparations. We take $F$ twice continuously differentiable in curvature on a neighborhood of the states under study and equivariant under local Lorentz changes of orthonormal frame. Connected Lorentz transformations suffice. Indices on geometric tensors are raised and lowered with $g$.

These inputs exclude extra gravitational fields, a preferred reference direction, nonlocality, higher derivatives, separate dependence on the species making up $T$, and laws without such a single-valued stress description. We assume neither an action for gravity, an identity for its divergence on arbitrary metrics, linearity in curvature, nor a density rule using only spatial curvature. Four-dimensional Lorentzian geometry and covariant conservation for the specified matter are physical inputs. They have not been derived here from finite information.

Fix an initial hypersurface with unit normal and use Gaussian normal coordinates near the event. Its first and second fundamental forms are $h$ and $K=\partial_t h/2$. At the event group the 20 curvature entries as
$$
 C=(R_{ijkl},R_{0ijk}),\qquad E=(R_{0i0j}).
$$
By Gauss and Codazzi, $C$ is fixed by $h,K$ and spatial derivatives. The six entries of $E$ use the second normal derivatives of $h$. We compare *time derivatives* of curvature and stress. Matching only the values of $C,E$ at one event would be insufficient.

## 2. The physical comparison and its first consequence

**Preparation condition at an event and a normal.** At the same curvature $R$, for each of six independent changes of spatial stress rate, admit a pair of local histories with the following properties.

* The geometry $h,K,E$ agrees on a patch of the initial slice within each pair. The initial total stress agrees as well. It suffices to match the derivatives that enter the comparison, detailed in [Reach §3](Reach.md).
* At the event the difference of the normal rates $\Delta \nabla_0 T$ has zero normal row and column. The six spatial differences span all symmetric three by three matrices.

These are changes between different preparations, never an extra applied impulse. [Four geodesic streams](Reach.md) give precisely these matter variations. [Four free scalar fields](Waves.md) can also supply them. The *admission of their gravitational histories* is additional. It can fail if a law imposes further restrictions on hidden matter data, or if the geometry must change under those substitutions.

Choose a common orthonormal frame at the event and parallel transport along each normal. Differentiating Gauss and Codazzi shows $\Delta\nabla_0 C=0$. This uses the first spatial derivatives of $E$ for the mixed components. The difference of the differentiated equations is then
$$
               DF_R[\Delta\nabla_0 R]=\Delta\nabla_0 T,\qquad
               \Delta\nabla_0 R\in\mathcal E_n ,
$$
where $\mathcal E_n$ is the six-dimensional subspace of pure electric changes for normal covector $n$. The right sides span the six-dimensional subspace $\mathcal P_n$ of symmetric tensors annihilated by $n$. A linear map of a six-dimensional domain containing this subspace in its image must be an isomorphism onto it. Consequently
$$
 \boxed{DF_R(\mathcal E_n)=\mathcal P_n,\qquad n_a DF_R[D]^{ab}=0\quad(D\in\mathcal E_n).} \tag{1}
$$
In particular the differences of the actual curvature velocities span $\mathcal E_n$. Counting only density would lose three conditions. A [quadratic density control](Context.md#3-why-measuring-only-density-changes-the-answer) passes that weaker test.

## 3. Two routes to the second derivative

**Route A.** If (1) holds on an open set of physically accessible curvatures with a fixed set of normal orientations in the coframe, differentiate it in every direction $Z$. Then
$$
               n_a D^2 F_R[D,Z]^{ab}=0\quad(D\in\mathcal E_n). \tag{2}
$$
[Cone](Cone.md) describes what open sets are available in the Einstein example and the continuation condition needed for other theories.

**Route B.** A full open set of accessible curvatures can be replaced by a repeatability condition. Work at $R$ with comparison histories for each chosen normal $m$. At nearby events of each of these histories, suppose (1) also holds for every tested $n$, carried in the parallel coframe of that history. It suffices that the preparation condition can be applied anew at those nearby events. It need not be the same solution providing the fresh comparisons.

Fix $D\in\mathcal E_n$ in the parallel coframe. Differentiate the zero in (1) along the two normal curves of a comparison made for $m$ and subtract. The metric components, $n$ and $D$ are constant in these frames. We get (2) for $Z=\Delta\nabla_m R$. By §2 those differences span $\mathcal E_m$. The span over $m$ fills the whole curvature space. For an open set of normals this follows by polarization. For the eight normals below it is checked by the squares of pairs of the first seven, each square belonging to an electric subspace. This proves (2) without requiring hypothetical arbitrary metric histories. Repeatability remains an assumption about solutions.

## 4. The four-dimensional step

Here is the argument when all orientations are available. Write $D(p,q)=(p\wedge q)^{\otimes 2}$ and $H=D^2F_R$. For independent timelike covectors $p,q,r,s$, the output
$$
                        H(D(p,q),D(r,s))
$$
is annihilated by all four covectors. The first slot gives $p$ and $q$ by (2). The symmetry of second derivatives gives $r$ and $s$. It must vanish. The result extends by continuity to dependent quadruples. Polarization shows that the simple squares span all curvature, as proved in [Eight §4](Eight.md). Hence $H=0$.

Alternatively [eight specified normals](Eight.md) already give the same conclusion. The finite calculation uses no covariance to eliminate the Hessian. These tests refer to many preparations over the events in §§2–3. They are not eight data points. The finite argument and the [classical tensor classification](Context.md) give cross-checks with different hypotheses.

## 5. Recover the equation even along a chain of histories

On a connected open patch of Route A, $H=0$ gives a single affine expression. Lorentz covariance then fixes its form. The following pointwise argument also works for Route B. The covariance hypothesis on the *map* holds in a neighborhood, even if the set of realized histories fills less. Write $L=DF_R$. For a connected Lorentz change $A$ near the identity, with its natural actions on input and output, covariance gives
$$
                 DF_{AR}=A L A^{-1}.
$$
Differentiating at the identity in a Lie algebra direction $J$ gives $H[JR,\cdot]=J L-L J$. The left side vanishes, so $L$ intertwines the connected Lorentz actions. Differentiating $F(AR)=AF(R)$ once now gives $J(F(R)-L R)=0$. A symmetric invariant tensor is a multiple of the inverse metric. To see this use spatial rotations to reduce it to one time entry and three equal space entries, then one boost to fix their relative sign.

By equivariance of $L$, a single tested normal in (1) now gives all timelike normals. In particular $L(D(e^0,e^1))$ is annihilated by all timelike covectors in the $01$ plane, since the same square can be written using any orthonormal pair there. The output is supported on the perpendicular spatial two-plane. Rotations in that plane make it a scalar multiple of its inverse metric. For $R_{0101}=1$ and all other independent entries zero, direct contraction gives $G^{22}=G^{33}=1$, other components zero. Thus $L=aG$ on that square, where $G$ denotes the linear operation of forming the Einstein tensor at fixed metric. Lorentz transformations and scaling give the same coefficient on every timelike two-plane square. They span the curvature space. We have proved
$$
 \boxed{F(R)=aG(R)+b g^{-1},\qquad DF_R=aG,\qquad a\ne 0.} \tag{3}
$$
Nonzero $a$ follows from the rank in §2. This argument does not assume invariance of $R$ itself.

On any piecewise smooth path of curvature states where the hypotheses hold throughout, $d(DF)/ds=H[\dot R,\cdot]=0$ in a parallel frame. Hence $a$ is constant, and so is $b$ by differentiating (3). The constants agree also when paths meet at the same curvature up to a frame change. Disconnected sectors are not tied together by this argument. In lower-index notation the equation is
$$
                  G_{ab}+\Lambda g_{ab}=\kappa T_{ab},
            \qquad \kappa=1/a,\quad \Lambda=b/a .
$$
The sign of the matter coupling requires an attractive response or a measurement. The numerical values of both constants are free.

## 6. A way the premise could fail

A smooth covariant curvature response can have the correct weak-field derivative and still impose a restriction on microscopic initial data. For example add $`\lambda G^a{}_cG^{cb}`$ to $G^{ab}$ in normalized units. At a point with nonzero $G^{01}$ and $G^{02}=G^{03}=0$, take a change of $E$ giving only $\delta G^{11}=1$ in the spatial block. This is possible by choosing $\delta E=\mathrm{diag}(-1,1,1)/2$ in a local orthonormal frame. The normal row of $\delta G$ is zero, but $\delta F^{01}=\lambda G^{01}$. For nonzero $\lambda$ the image of the six directions cannot then contain all six independent spatial rate changes with zero normal row. Some stress-preserving substitutions must be forbidden, additional data must enter, or the response fails. This is a local incompatibility test at the specified curvature. It does not assert existence of a nonlinear development there.

The [exact initial-record pair](Mixed.md) gives a separate failure on two realizable reduced geometries. [Cone §4](Cone.md) states when the four-dimensional argument reaches the earlier plane family. Matching the analytic Einstein example establishes consistency of the hypotheses with one familiar theory. It does not turn the preparation principle into a consequence of bounded observation. A new empirical discriminator would need a realizable competing model, specified apparatus and uncertainty estimates.
