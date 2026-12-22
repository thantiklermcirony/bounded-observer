[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Echo.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a reversible record can tell us about canonical mechanics

**[D] Conditional reconstruction on a finite-dimensional patch · 21 December 2026**  
[Guide](README.md) · [Exact checks](../../collection/Record-Law/echo.py) · [Output](../../collection/Record-Law/echo.txt)

The gravitational calculation starts with positions and conjugate momenta. Is there a way to detect the mathematical structure behind such pairs using the records of an apparatus? Here is one test. Put a reversible operation around a small control pulse. Run the operation, deliver the pulse and undo the operation. Check what happens to a pooled reading that uses this procedure and a second, ordinary channel.

The test isolates the Jacobi identity, which distinguishes a Poisson bracket from a general antisymmetric response. It also exposes a model in which every ordinary pair of channels passes a reciprocity test, yet a single experiment with the operation and its inverse detects the failure.

## 1. Give the observer these capabilities

* **Local state coordinates.** On a smooth patch of reproducible preparations, the yes probabilities $x^1,\ldots,x^n$ of $n$ binary questions form a coordinate chart. Different questions may be asked on different copies. There is no assumption of joint sharp outcomes. A probability is a property of a preparation and an interrogation procedure. Each actual answer occupies one bit.
* **Paired small controls.** Each question $x^i$ comes with a smooth, locally reversible pulse whose infinitesimal vector field is $X_i$. Intensities have a common calibration. For any label $f$ the notation $X_i f$ denotes the derivative of its yes probability under the pulse. The apparatus can pool two questions by a fair random choice. Its paired pulse uses half the dose of each control in sequence. To first order this has vector field $(X_i+X_j)/2$ even when the pulses fail to commute. The choice of which question to ask is independent of the paired pulse.
* **Echo access.** For a reversible operation $T$ on the patch, the new question is $f_i=x^i\circ T$. Its paired pulse consists of $T$, the original pulse, then $T^{-1}$. Its vector field is $Y_i=(DT)^{-1}X_i(Tx)$ in the original chart. Reading $f_i$ after this pulse means applying $T$ again before asking the question. The inverse only needs to work on the tested subsystem with all control records relevant to its state accounted for. A generic measurement with an irreversible output need not admit this operation.

These are physical assumptions about access and calibration. A finite memory does not imply a continuous family of preparations, a smooth reversible operation or control over the whole system. If internal apparatus variables can affect the responses but are missing from the chart, the state description needs revision. Nothing requires an ambient Euclidean metric.

## 2. From paired stationarity to a skew response

Test that each question is stationary to first order under its own pulse, $X_i x^i=0$ without a sum. Also test stationarity of the pooled question under the pooled pulse for every distinct basic pair. Put
$$P^{ij}(x)=X_j x^i.$$
The derivative of a pooled reading is $(P^{ii}+P^{ij}+P^{ji}+P^{jj})/4$. Thus $P^{ij}=-P^{ji}$. The order of the two indices matters. Use $`\{f,g\}=df^T P\,dg`$ and regard differentials as covector columns, with no length or angle assigned. The bracket obeys the product rule in either argument. At this stage Jacobi is open.

This is stronger than the ability to maintain a robust bit. Conservation of an observable under its assigned generator is related to the energy-observability postulate of [Barnum, Müller and Ududec, Definition 30](https://arxiv.org/pdf/1403.4147#page=16). Their assignment is a linear injective map on the Lie algebra of reversible transformations in a different framework. Here we pair selected questions with pulses and impose separately testable conditions on the pooled and transported channels. No uniqueness of a quantum theory is inferred.

## 3. The echo measures the missing identity

Let $A=DT(x)$. Pool $x^j$ and $f_i$ as in section 1. Denote the resulting infinitesimal change by
$$R_{ji}(T,x)=\frac14(X_j+Y_i)(x^j+f_i).$$
Each individual contribution vanishes. For the echo this follows from $Y_i f_i=(X_i x^i)\circ T=0$. The remaining two are the ordinary pulse on the echo reading and the echo pulse on the ordinary reading. Explicitly
$$4R_{ji}=(A^{-1}P(Tx))^{ji}+(AP(x))^{ij},\qquad
\boxed{4A R=P(Tx)-A P(x)A^T.}$$
The echo comparison therefore tests whether a given operation transports the response tensor correctly. This equation requires only elementary questions and their echoes. No rule associating a generator with every differentiable function was assumed.

For $T_t$ the local flow of $X_k$, the derivative of $A$ at zero is $\partial_a P^{ik}$ in row $i$, column $a$. Differentiate the boxed equation, using $R(T_0,x)=0$. One obtains

```math
4\,\partial_t R_{ji}(T_t,x)|_0=-J^{jik},\qquad
J^{jik}=\sum_a\left(P^{ja}\partial_aP^{ik}+P^{ia}\partial_aP^{kj}+P^{ka}\partial_aP^{ji}\right).
```

Here $J$ is alternating. On expanding the cyclic sum of $`\{f,\{g,h\}\}`$ all terms involving second derivatives cancel by the symmetry of those derivatives and antisymmetry of $P$. The remaining terms are $J$ contracted with $df,dg,dh$.

**Theorem.** Under sections 1 and 2, the bracket is Poisson on the patch if and only if the first echo derivatives vanish throughout that patch for one ordering of each triple of distinct channels. There are $\binom n3$ such scalar tests per preparation. In dimensions one and two there are none. Once Jacobi holds, the infinitesimal preservation equation for $P$ integrates along each elementary pulse, so all the corresponding finite echoes have $R=0$ wherever the flows remain in the patch.

**Can one leave a triple out?** In even dimension at least four, start with a constant block diagonal skew tensor made of two-by-two blocks with upper entry 1. For a chosen triple $i,j,k$ let $m$ be the partner of $k$ in those blocks. Increase $P^{ij}$ by $`x^m-x^m_*`$ and lower $P^{ji}$ by the same amount. The tensor stays invertible near the centre. The only derivatives involve this pair of entries and the $m$ direction. Their contraction with column $m$ affects only the triple $i,j,k$ and permutations. Other possible contributions repeat an index and cancel. Thus that omitted coordinate test can fail while all other coordinate triples pass. This addresses this particular list of tests, without claiming an optimal count for more general measurement designs.

## 4. When do canonical pairs follow?

Let $`X_f=P\,df`$ be the derived mathematical vector field for any smooth $f$. Then $X_{x^i}=X_i$. Jacobi gives $`[X_f,X_g]=X_{\{g,f\}}`$, as one sees by applying both sides to a third function. All iterated commutators of the elementary pulses therefore lie in the image of $P$. If these pulses and their commutators span the tangent space at a point, $P$ must be invertible there, and stays invertible on a sufficiently small neighbourhood. Its dimension is even. Without this access, hidden or conserved coordinates may lie transverse to the motion.

On this full-rank patch set $\omega(u,v)=(P^{-1}u)^T v$. It is nondegenerate and skew, with $\omega(X_f,\cdot)=df$. Differentiating the inverse matrix by $\partial P^{-1}=-P^{-1}(\partial P)P^{-1}$, the cyclic closedness equation for $\omega$ reduces to Jacobi after contraction by three copies of $P$. This supplies a symplectic form. The local existence of canonical coordinates follows from Darboux's theorem, with further control of the coordinates as follows.

**Preserving actual configuration readings.** Suppose $m$ independent functions $q^1,\ldots,q^m$ on a $2m$-dimensional patch commute pairwise. For basic readings, immediate mutual non-disturbance is precisely this condition. Subtract their values at the centre. Since $P$ is invertible, the corresponding vector fields are independent. The [Carathéodory–Jacobi–Lie theorem, Laurent-Gengoux, Miranda and Vanhaecke, Theorem 2.1](https://arxiv.org/pdf/0805.1679#page=6) supplies local partner coordinates. Choosing the signs of the partners appropriately, the result is $`\{q^i,p_j\}=\delta^i_j`$ and all other same-type brackets vanish. The subtracted constants can be restored. Thus one can keep the actual configuration readings if they pass these extra tests.

**Several cells.** Assume the chart is built from cell channels and all cross-cell responses vanish throughout the patch. Then $P$ is block diagonal and each block is invertible on a full-rank patch. In a Jacobi triple with two indices in one cell and a third outside, the only term left differentiates the first cell's block in the outside pulse direction. It vanishes. Outside pulses span their cells. Thus each block depends locally only on the variables of its own cell. On a small product neighbourhood one can take canonical coordinates separately in every cell. The evolution can still couple cells.

In particular, six independent commuting configuration readings for a spatial metric in a cell would require at least twelve dimensions in a full-rank chart. Indeed their Hamiltonian span is isotropic and hence at most half-dimensional. At saturation the six can be retained as canonical configuration variables. Neither the interpretation as a spatial metric nor the saturation is a consequence of the echo test.

### An obstruction from random mixtures

There is a sharp limitation on the full-rank hypothesis. Suppose all mixtures of preparations are included and are completely identified by their $n$ probabilities. Let these probability vectors form a **compact convex set** $K$ with nonempty interior. Suppose also that each elementary pulse is globally reversible on $K$ and respects statistical mixing. Then every pulse is an affine automorphism of $K$. Indeed it preserves convex combinations, so on a full-dimensional simplex it agrees with an affine map. A short segment from an interior point of that simplex toward any other point of $K$ gives the same formula there.

Every such affine map $x\mapsto Ax+b$ has $|\det A|=1$ by conservation of the volume of the set. It therefore preserves the normalized uniform volume of $K$, its centroid $c$ and its positive-definite covariance matrix $\Sigma$ in the sense $Ac+b=c$ and $A\Sigma A^T=\Sigma$. This argument uses a volume for calculation, with the scale cancelling. The covariance is determined by the set. No physical distance is supplied. All pulses preserve the scalar
$$I(x)=(x-c)^T\Sigma^{-1}(x-c).$$
Consequently $X_i I=0$ for every channel. Away from $c$ the gradient of $I$ is nonzero. At $c$ all the pulses vanish. **Full rank is impossible anywhere on this entire state space**, even if every echo test passes. For example, put $r=x-(1/2,1/2,1/2)$ in a ball of radius $1/2$. Let $P^{12}=r_3$, $P^{23}=r_1$, $P^{31}=r_2$, with the other entries fixed by skew symmetry. The pulses are rotations, Jacobi holds and the rank is two on each sphere of nonzero radius. The canonical coordinates can cover a patch of one sphere, with two independent coordinates there. Mixing states on that sphere generally leaves it.

The same assumptions give a useful converse about test size. Affine pulses make $P$ affine, so every $J^{ijk}$ is affine too. With those assumptions independently established, testing each coefficient exactly on $n+1$ affinely independent preparations would determine it everywhere in $K$. The exact derivatives still require calibration. The full-rank argument in the preceding paragraphs concerns local charts or fixed sectors where the global mixture assumptions need not hold.

### Why three is the smallest active dimension in this class

An additional conclusion follows already from these global mixture assumptions and the basic paired stationarity tests. Centre the set and write $r=B(x-c)$ where $B\Sigma B^T=I$. In these coordinates every pulse acts by an orthogonal transformation. Thus its infinitesimal field is a skew matrix times $r$. Transform the response by $\widetilde P(r)=B P(x) B^T$. Each transformed column is a constant linear combination of those infinitesimal fields. This is an algebraic change of basis. The transformed readings need not be probabilities.

Write $\widetilde P^{ij}=\sum_k T_{ijk}r^k$. The coefficients are antisymmetric in $i,j$ by paired stationarity, and in $i,k$ by skewness of the generator for each fixed column. Hence $T$ is totally alternating. In dimension one or two all pulses must vanish. In dimension three the only possibility is $T_{ijk}=\lambda\varepsilon_{ijk}$ for a choice of orientation. If any pulse acts, $\lambda\ne0$. The three generators span all infinitesimal rotations, since $B$ is invertible. Products of their flows cover a neighbourhood of the identity by the inverse function theorem, and thus generate the connected rotation group. The transformed set contains the entire sphere through a point of maximal radius. Convexity fills that ball and maximality excludes anything outside it.

**At the smallest dimension admitting a nonzero response, the state space is a ball up to affine coordinates.** The example above shows existence and also passes the echo tests. Rescaling to unit radius gives the state-space shape of a qubit. This argument assumes global reversible control respecting mixtures, pairing a pulse with every coordinate, and minimal nontrivial state dimension. It does not identify the number of dimensions of physical space, the full set of allowed measurements, quantum composition or a quantum gravitational law. For a distinct reconstruction including assumptions about composite systems, see [Masanes and Müller](https://iopscience.iop.org/article/10.1088/1367-2630/13/6/063001).

## 5. Which physical evolution has been identified?

There are two separate further tests.

1. **An actual reversible advance.** Suppose a smooth family of physical advances $T_t$ from the identity passes all the pooled echo tests $R_{ji}(T_t,x)=0$ for small $t$ throughout the patch. On a full-rank patch this family preserves $\omega$. Its possibly time-dependent velocity $V_t=\partial_t T_t\circ T_t^{-1}$ satisfies $\mathcal L_{V_t}\omega=0$. Since $d\omega=0$, the one-form $\iota_{V_t}\omega$ is closed and locally equals $dH_t$. Thus $`V_t=P\,dH_t`$. Pulses by themselves give no such claim about a different physical advance.
2. **An identified energy label.** Alternatively, take a candidate observable $E$ paired with an actual drift $V$. Use a fixed local affine normalization to put the reading in a probability range, rescaling the paired dose consistently. Work in those units. Suppose $V E=0$ and all pooled self-responses with the basic questions vanish. Then $V x^i=-X_i E$, which gives $`V=P\,dE`$ including on a degenerate patch. This tests a proposed identification. It does not produce an energy reading for free.

These distinctions matter in gravity. A constraint that vanishes identically on the physical state chart has zero differential along that chart. A test on those records cannot recover the flow of a constraint defined before restricting the states. One needs an extended description that carries the relevant variables, or an explicit map between relational evolution on physically accessible states and the constrained system. A finite collection of cell pairs also supplies no proof of the field limit, the volume scaling of the momenta, the gravitational energy functional or the freedom to deform a spatial slice at will.

## 6. A counterexample with only four binary channels

Take $x\in(0,1)^4$, $`J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)`$, and
$$P(x)=\mathrm{diag}(J_2,(1+2x^1)J_2).$$
Use the columns of $P$ as the pulse vector fields. They are full rank. Each generates a local translation or shear of unit Jacobian determinant. They are locally reversible and preserve coordinate volume. Each basic question is stationary under its own pulse. Every pooled basic pair is stationary. Neither cell immediately disturbs a question in the other cell.

Nevertheless $J^{342}=-2$. The second pulse translates $x^1$ by $t$. The fourth echo pulse now moves $x^3$ at speed $1+2(x^1+t)$, whereas the third basic pulse moves $x^4$ at speed $-(1+2x^1)$. The pooled derivative $R_{34}$ equals $t/2$. Thus the echo detects a remote change in *sensitivity* even though there is no immediate remote change of reading under the original pulse.

For a positive control, let the two blocks instead have coefficients $1+x^1$ and $1+2x^3$. Each depends only on its own cell and the triple tests pass. Explicit conjugate pairs are $(x^1,x^2/(1+x^1))$ and $(x^3,x^4/(1+2x^3))$.

### An exact finite contrast

Start at $x=(0.4,0.5,0.5,0.5)$. Compare the failed law with the same two blocks but the second coefficient fixed at $1.8$. Their full elementary response matrices agree here. Apply half a dose $u/2$ of pulse 3, pulse 2 for time $t$, pulse 4 for $u/2$, then pulse 2 for $-t$. Read question 3 or 4 by a fair coin. This is the pooled test because the fourth reading is unchanged by pulse 2. The answer probabilities at $u=0.2$ are exact even for these finite doses.

| Echo duration | Constant coefficient | Cross-cell coefficient |
|---|---:|---:|
| $+0.2$ | 0.50 | 0.52 |
| $-0.2$ | 0.50 | 0.48 |

Use 12,000 independent preparations of each sign, counting yes on the positive sign and no on the negative sign. A threshold of 12,240 or more selects the cross-cell model. For either model, a one-sided [Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) bounds the wrong choice by $\exp[-2(24000)(0.01)^2]<0.0083$. This requires accurate pulses, identical preparations and independent sampling. The count fits in 15 binary digits. The preparation and reset costs have not been supplied. These are two explicit mathematical alternatives, with no actual laboratory data.

### Accuracy of a derivative test

For general smooth pulses let $m(t,u)$ be the probability after the two pooled half-doses at signed duration $u$ and echo duration $t$. The target is $m_{tu}(0,0)=\partial_t R_{ji}(0,x)$. The alternating sum of the four corner values at $(\pm t,\pm u)$ divided by $4tu$, for $t,u>0$, is the average of $m_{tu}$ over the rectangle. If each reported corner probability has absolute error at most $\eta$, the inferred Jacobi entry has error at most

```math
4\left[\frac{\eta}{tu}+
\sup_{|s|\le t,\,|v|\le u}|m_{tu}(s,v)-m_{tu}(0,0)|\right]
```

when primary skew response holds exactly. This estimate separates measurement error and the unknown variation of the response within the rectangle. Decreasing both doses at fixed precision eventually destroys the measurement. A finite set of passing trials cannot establish a smooth identity throughout a patch.

The [program](../../collection/Record-Law/echo.py) checks the echo derivative by two calculations, isolates every triple in dimensions four, six and eight, and evaluates the finite pulses with rational arithmetic. The tail bound is printed numerically in the [output](../../collection/Record-Law/echo.txt). The full patch theorem and its physical assumptions remain available for mathematical and experimental review.
