[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Directions.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the law tell which direction we called radial?

[Guide](README.md) · [Reduced family](Selection.md) · [Algebra checks](Checks.md)

The mixed response in [Selection](Selection.md) distinguishes members of a family that all work inside one plane-symmetric description. There is a separate route to the Einstein branch. It asks whether the response can be read from the curvature at a point without being told which directions were chosen as the symmetry orbits.

**This is a restricted argument in the territory of Lovelock's theorem.** The full theorem for natural divergence-free second-order tensors is much stronger. See [Navarro and Navarro](https://arxiv.org/abs/1005.2386) and [Navarro](https://arxiv.org/abs/1306.4354). In four dimensions their full hypotheses already select the Einstein tensor and metric. Here we give a direct diagonal-curvature argument to isolate which comparisons rule out the nonlinear alternative. No new classification of general gravity theories is claimed.

## 1. A limited extension requirement

Use an orthonormal frame in signature $(-,+,+,+)$. Write $A_i$ for the timelike sectional curvature of the plane $0i$, and $K_{ij}$ for the spacelike sectional curvature of $ij$. At a diagonal curvature jet these are the six eigenvalues on the coordinate two-planes. We require the following.

* The inferred total stress is a smooth local function of the metric and curvature, defined on and near diagonal jets with arbitrary values of these six numbers. Reflections and spatial permutations act tensorially. There is no supplied clock vector, chosen foliation or extra field for this inference.
* Its divergence vanishes identically for arbitrary metric tests used below, even when those metrics are not solutions for the chosen dust. In particular require the identity under a single directional variation of one incident sectional curvature at a normal-coordinate point, and on all smooth metrics with two equal directional scale factors in §2.
* On the regular plane solutions in [Selection](Selection.md) it returns their actual stress.

This demands more than conservation of matter on each realized solution. The identity for trial geometries is an independent assumption. A covariant purely metric action with a local second-order metric equation would be a reason to impose it. Observer boundedness alone has not supplied such an action.

At diagonal curvature the inferred stress is diagonal by the reflections. Its mixed diagonal entry in direction $i$ cannot depend on a sectional curvature containing $i$. Indeed fix the metric through second order in coordinates with zero first derivatives, and vary only the third derivative $\partial_i^3 g_{jj}$, $j\ne i$. The only curvature derivative that changes, up to tensor symmetries and signs, is $\partial_i R_{ijij}$. This follows immediately from the second derivative formula for the Riemann tensor. The connection is zero at the test point. The divergence identity in direction $i$ therefore forces this partial derivative of the diagonal response to vanish. One can implement the variation by a cubic metric perturbation supported in a small chart. No analyticity or interchange of imaginary space and time is needed.

It follows that the density sees only the three spatial curvatures. The pressure in any spatial direction $i$ has form $P(A_j,A_k,K_{jk})$ with $j,k$ the remaining two spatial directions. $P$ is symmetric in its first two arguments.

## 2. A short test using arbitrary anisotropic expansion

Take a local spatially flat homogeneous metric with a scale factor $a$ in direction 1 and equal factors $r$ in directions 2 and 3. Write
$$
 L=\dot a/a,\quad H=\dot r/r,\quad C=\ddot a/a,\quad A=\ddot r/r,\quad
 X=H^2,\quad Y=LH .
$$
The spatial sectional curvatures are $X,Y,Y$. Let the density be $R(X,Y)$. The longitudinal pressure is $P(A,A,X)$ and the other two pressures are $P(C,A,Y)$. Direct differentiation gives
$$
 \dot X=2H(A-X),\qquad \dot Y=HC+LA-(L+H)Y .
$$
The time component of the assumed divergence identity reads
$$
 R_X\dot X+R_Y\dot Y+L[R+P(A,A,X)]+2H[R+P(C,A,Y)]=0. \tag{1}
$$
At a point the four rates $L,H,C,A$ can be chosen independently. Work with $H>0$ so $X>0$ and $Y$ can be any real number.

Differentiate in $C$. We get $R_Y=-2P_1(C,A,Y)$. Hence $P_1$ depends on $Y$ alone. By the symmetry already established,
$$
 P(C,A,Y)=p(Y)+b(Y)(C+A),\qquad R_Y=-2b(Y).
$$
In particular $R_X$ is independent of $Y$. Differentiating (1) in $A$ now gives
$$
 X R_X+Y[b(X)-b(Y)]+X b(Y)=0 .
$$
First take $Y=X$ to get $R_X=-b(X)$. Subtracting leaves
$$
                 \boxed{(X-Y)[b(Y)-b(X)]=0.} \tag{2}
$$
Since $Y$ is arbitrary, the response coefficient $b$ is a single constant on the real line. Write it as $-c$. Then $R=c(X+2Y)+R_0$. Inserting this result into (1) gives
$$
 L[R_0+p(X)+cX]+2H[R_0+p(Y)+cY]=0 .
$$
Take $Y=X$ first and then arbitrary $Y$ to obtain $p(Y)=-R_0-cY$. These are the Einstein expressions on the tested homogeneous jets.

## 3. Back to an inhomogeneous observer

At a point of a plane solution with $J=0$ the sectional curvatures are diagonal in the material frame. The transverse timelike curvature is $A=-f(X)-h(X)Q$, where $X=(U^2-V^2)/r^2$ need not be positive. The pressure in the longitudinal direction must consequently equal
$$
 Q=P(A,A,X)=-R_0-cX+2c(f(X)+h(X)Q).
$$
Allow the local intensity $Q$ to vary at fixed $X$ by adjusting the constrained spatial derivatives. Matching the coefficient and the constant forces $2ch=1$ and $2cf=R_0+cX$. Thus $\kappa=1/c>0$ and $\Lambda=-R_0/c$ reproduce the [Einstein branch](Selection.md), including the vanishing mixed term. The nonlinear law would require $b(X)=-1/(2h(X))$ varying with curvature and violates (2). It may still be considered with extra fields, preferred structure, nonlocality or different derivative order.

The calculation separates the assumptions of total-stress universality, conservation on actual solutions and a divergence identity on trial geometries. None should be quietly substituted for another.
