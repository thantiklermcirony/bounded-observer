# Which resting fields must the laboratory be able to prepare?

**R171 · An exact threshold for scalar fields in three spatial dimensions** · [Guide](README.md) · [Calculation](rank.py) · [Output](rank.txt)

A stationary gradient and a field changing uniformly in time can both have zero spatial momentum. Does calibrating just the gradients determine both?

* With **one to three real scalar fields**, exact gradient data on an open patch suffice to identify the free energy law within the real analytic flux class below.
* With **four or more**, a positive analytic energy with an interaction can evade every energy and first derivative test using any three independent field combinations. One wave in a resting background can still travel at half the reference speed.
* Even for **one field**, the first inference can be extremely unstable. An analytic example has energy error below $10^{-14}$ for every pure gradient in a ball, yet exceeds $0.00249$ at another resting point inside the ball.
* A [twelve-copy comparison](#6-a-comparison-that-builds-the-missing-rest-states) tests all higher ranks using inputs with just one occupied row apiece. It conserves every additive linear total and spatial momentum. Its physical work cost is an extra premise.

These are constructed laws in normalized units. The threshold counts independent derivative vectors. It makes no prediction for the number of particles in nature.

## 1. What is being compared?

Fix undifferentiated field values. Let $q,k_1,k_2,k_3$ be vectors in the same $m$-dimensional space of field labels. They are canonical momenta per volume and spatial derivatives in a calibrated frame. Write $x=(q,k_1,k_2,k_3)$ and $k=(k_1,k_2,k_3)$. Use

$$
 E(x)=\tfrac12 |x|^2,\qquad j_i(x)=q\cdot k_i,\qquad j_i(\nabla F)=j_i(x).
$$

The flux identities and the choice of reference energy are supplied. Rest means $j=0$. A **static test** below means $q=0$, with all three gradients freely varied. This is only part of the rest set. A **rank** is the dimension of the span of the four rows of $x$. Arbitrary coherent combinations of field labels are allowed.

## 2. Open rest patches and exact analytic continuation

Let $F$ be real analytic on a connected open domain. Suppose $F=E$ on a relatively open patch of $j=0$ where the three derivatives of $j_i$ are independent. Then $F=E$ throughout the domain.

To see why, let $K_i$ swap $q$ and $k_i$ and annihilate the other rows. Put $K=\sum_i \eta_i K_i$. Then $j_i=x^TK_i x/2$ and $K^3=|\eta|^2 K$. At a point in the patch, equality of tangential derivatives gives $d=\nabla F-x=Kx$ for some $\eta$. Contracting the three flux equations with $\eta$ gives

$$
 0=d\cdot Kx+\tfrac12 d\cdot Kd
   =|d|^2+\tfrac12|\eta|^2 x^T K x=|d|^2.
$$

So the full gradient is fixed there. Differentiating the flux identity gives $F''K\nabla F=Kx$. Along $X'=KX$ the residual $\nabla F(X)-X$ therefore solves a homogeneous linear equation with coefficient $-F''(X)K$. It stays zero for a short interval. The energy difference stays zero as well.

The map $(x,\eta)\mapsto\exp(K)x$ for $x$ on the patch has derivative at $\eta=0$ covering the tangent space together with its three normals $K_i x$. Thus the equality extends to an open set by the inverse function theorem. Real analyticity gives the rest. This calculation also works for other symmetric momentum matrices with the same cubic identity.

**Why static data suffice up to three fields.** At $q=0$ on an open static patch, differentiation in $k_i$ gives $F_{k_i}=k_i$. Flux forces $F_q$ perpendicular to all $k_i$. When $m\le3$ the gradients span the whole label space on an open dense subset, so $F_q=0$. The same propagation argument applies directly. Variations of $k$ cover $3m$ coordinates and the three parameters $\eta_i$ span all $m$ missing momentum variations. For $m<3$ use an independent subset of these parameters. No species symmetry is needed.

For more fields the static argument leaves a missing direction. The next example shows that the obstruction is real. Conversely, any open patch of the full rest surface with $q\ne0$ is regular because the three $K_i x$ have independent gradient slots.

## 3. A four-field interaction invisible on every lower rank

Take $m\ge4$, $\lambda>0$ and let $D(x)$ and $Z(k)$ be the Gram determinants of all four rows and of the three gradients respectively. Define

$$
 \boxed{F(x)=E(x)-\frac{\lambda D(x)}{2(1+\lambda Z(k))}.} \tag{1}
$$

This is real analytic and positive away from zero. Indeed, for independent gradients let $q_\perp$ be the component orthogonal to their span. Then $D=Z|q_\perp|^2$. Only the contribution of $q_\perp$ is diminished, by the factor $1/(1+\lambda Z)$. For dependent gradients both determinants vanish.

**Flux check.** Start with a temporal derivative $v$ in place of $q$ and the Lagrangian

$$
 L(v,k)=\tfrac12\big(|v|^2-\sum_i |k_i|^2\big)+\tfrac{\lambda}{2}D(v,k).
$$

Since $D(v,k)=Z|v_\perp|^2$ for independent gradients, $q=L_v$ scales the normal component by $1+\lambda Z$. The ordinary Legendre transform gives (1), including the dependent case by continuity. The simultaneous variation $\delta v=k_i$, $\delta k_i=v$ preserves both terms to first order. For the determinant this follows from a row change of trace zero. Thus $q\cdot k_i+L_{k_i}\cdot v=0$, giving the full flux identity because $F_q=v$ and $F_{k_i}=-L_{k_i}$. This constructs an admissible competing law. The symmetry used to build it is explicit.

**When can it first be detected?** The Gram determinant is the sum of squares of four-row minors. At rank $r<4$, each minor requires at least $4-r$ increments by multilinearity. All derivatives of $F-E$ of order below $2(4-r)$ vanish, even for increments outside the original span. The bound is sharp. Start with $r$ distinct unit gradient rows, complete the three gradients by independent rows of size $h$, and set $q$ to an orthogonal fourth row of size $h$. This whole path is at rest, and

$$
 E-F=\frac{\lambda h^{2(4-r)}}{2(1+\lambda h^{2(3-r)})}.
$$

| Initial rank | First possible difference in the energy expansion |
| --- | ---: |
| 0 | Eighth order |
| 1 | Sixth order |
| 2 | Fourth order |
| 3 | Second order |

For instance take $k_i=e_i$, $q=0$, $\lambda=3$. In direction three the Hessian in $(q,k_3)$ has blocks $\mathrm{diag}(1,1,1,1/4)$ and $I$ for four fields, with zero mixed block. The canonical principal matrix exchanges the two blocks after applying that Hessian. The squared speeds are $1,1,1,1/4$. The extra polarization probes the missing fourth direction. Restricting the perturbations themselves to a fixed three-dimensional span hides the interaction at every amplitude.

The threshold for finite derivative measurements can be pushed further. Replace the added term in $L$ by $\lambda D(v,k)^p$ for any positive integer $p$. This is convex in $v$, so the velocity Hessian of $L$ remains positive definite and the coercive Legendre problem gives a unique real analytic branch. The energy deficit is the minimum of $|v-q|^2/2+\lambda D(v,k)^p$. Evaluating at $v=q$ bounds it above by $\lambda D(x)^p$. At rank $r<4$ all derivatives below order $2p(4-r)$ thus agree with the free law, while at rank four the deficit is strictly positive.

**Largest discrepancy on a bounded ball.** For $E\le R$ put $t=\sum_i|k_i|^2/3$. The Gram determinant bound $Z\le t^3$ gives

$$
 E-F\le\frac{\lambda t^3(2R-3t)}{2(1+\lambda t^3)}.
$$

Equality is attainable with orthogonal equal-length gradients and orthogonal $q$ filling the energy budget. The maximum occurs at the unique positive root of $4t+\lambda t^4=2R$, giving $\lambda t^4/2$. For $\lambda=3$, $R=7/2$ it is $3/2$, attained at $k_i=e_i$, $q=2e_4$. These fields are at rest. The model need not be stable under every transfer on arbitrarily large loads. On any prescribed bounded ball its full Hessian is positive for sufficiently small positive $\lambda$ by continuity from the free case.

## 4. Analytic uniqueness can be unstable even for one field

Let $s=|v|^2-\sum_i|k_i|^2$ and $L=s/2+\lambda P(s)$. The same infinitesimal variation proves flux. Define

$$
 f(u)=\frac{u+\sqrt{u^2+\varepsilon^2}}{2},\qquad
 \psi(u)=f(u)^2,\qquad P(s)=\psi(s-1)-\psi(-1)-s\psi'(-1).
$$

Use $\lambda=1/100$, $\varepsilon=1/1000$, $E\le7/2$. The vacuum response is normalized. We have $0\le\psi''\le3$ by differentiating $f$, using $`0<f'<1`$ and $f(u)\le\sqrt{u^2+\varepsilon^2}$. Also $\psi(-1)\le\varepsilon^4/16$ and $\psi'(-1)\le\varepsilon^4/8$. Thus $P$ is convex and $P'\ge-\varepsilon^4/8$. The velocity Hessian of $L$ has a uniform positive lower bound. Its Legendre transform $F$ is real analytic. The full Hamiltonian Hessian is positive on this ball since the Schur complement after the momentum block is $-L_{kk}$, bounded below by $(1-2\lambda\varepsilon^4/8-4\lambda\cdot3\cdot7)I>0$.

At $q=0$ the solution is $v=0$. For all $-7\le s\le0$ the discrepancy satisfies

$$
 0\le E-F=\lambda P(s)\le\lambda\varepsilon^4(1/16+7/8)<10^{-14}.
$$

At $k=0$, $|q|^2=2$, the deficit instead equals

$$
 \min_v\left(\tfrac12 |v-q|^2+\lambda P(|v|^2)\right).
$$

If $|v|^2\le3/2$ the first term is at least $7/4-\sqrt3$. Otherwise the second is at least $\lambda P(3/2)\ge\lambda(1-\varepsilon^4)/4$. Both exceed $0.00249$. Both tests have exactly zero momentum. Decreasing $\varepsilon$ sends the entire static error to zero without removing the other deficit. Hence there is no uniform stability estimate tending to zero with static error under these analytic and convexity conditions alone.

## 5. A sufficient and necessary coverage test for smooth symmetric laws

Suppose $m\ge4$ and add invariance under orthogonal mixing of field labels and proper rotations of space. This is a strong extra assumption. At rest rotate to diagonalize the gradient Gram matrix and rotate the field labels to put

$$
 q=a e_4,\qquad k_i=b_i e_i,\qquad
 a\ge0,\quad b_1\ge b_2\ge b_3\ge0,\quad a^2+\sum_i b_i^2\le2R.
$$

**Four amplitudes suffice**, regardless of $m$. Dense readings here give all rest values by continuity. For the two-sided comparison with $E$, assume $\nabla F\ne-x$ away from rest, automatic for strictly convex $F$ with zero vacuum gradient. Then the largest absolute energy discrepancy in the ball occurs at rest. To see this, maximize either signed discrepancy minus $\alpha E$ for $\alpha>0$. At a maximum off rest, the energy response must be a multiple $1\pm(\alpha+c)$ of $x$, with $c\ge0$ from the outward normal to the ball, including $c=0$ in its interior. Flux requires the multiplier to be $1$ or $-1$, impossible. Send $\alpha$ to zero. A grid rounded down with step $h$ in the four amplitudes preserves order and membership in the ball. With known discrepancy Lipschitz bound $M$ it adds at most $2Mh$ to the maximum measured error.

**No open hole is harmless for smooth laws.** If the closure of tested shapes misses an open patch, choose an interior point in it with distinct positive $b_i$ and $a>0$. Put $B=vv^T-\sum_i k_i k_i^T$. On the free rest configurations $v=q$, the four numbers $\mathrm{tr}(B^j)$ for $j=1,2,3,4$ determine the shape. They determine the four possibly nonzero eigenvalues $a^2,-b_1^2,-b_2^2,-b_3^2$ by the elementary symmetric polynomial identities. The remaining eigenvalues are zero.

By compactness, a smooth function of those four traces can equal one near the omitted point and zero near the entire tested set and the vacuum. Add a small positive multiple of this function to the free Lagrangian. The variation in §3 preserves $B$, so flux is unchanged. On a fixed larger bounded region a sufficiently small coefficient keeps the velocity Hessian positive and the map $v\mapsto L_v$ close to identity. To solve for each tested $q$, take a velocity ball of radius $\sqrt{2R}+1$ and bound the perturbation gradient by $1/2$ and its velocity derivative norm by $1/2$ there. Then $v=q-\nabla_v(L-s/2)$ is a contraction into that ball for the whole range. Full Hamiltonian convexity also persists on the smaller ball by continuity. In the two flat neighborhoods the solution remains $v=q$. The energy is unchanged to every order at tested points but differs by the chosen coefficient at the omitted one.

This last construction uses smooth functions. Exact analytic continuation in §2 requires an open patch of accurate values. Its sensitivity in §4 is why the distinction matters. A bounded experiment should report which independent combinations and nonzero temporal loads were actually prepared.

## 6. A comparison that builds the missing rest states

Can apparatus using simple inputs expose the missing interaction without measuring every mixed energy independently? Assume independent copies with additive energies, spatial rotation invariance, $F(0)=0$, $DF(0)=0$ and $F''(0)=I$. No analyticity or label symmetry is needed here. Write $x_i$ for the load with only row $i$ of $x$ retained, where row zero is $q$. A single row always has zero momentum.

Apply the following matrix to the copy index of four loads $(2x_0,2x_1,2x_2,2x_3)$.

```math
 H=\tfrac12\begin{pmatrix}
 1&1&1&1\\
 1&1&-1&-1\\
 1&-1&1&-1\\
 1&-1&-1&1
 \end{pmatrix}.
```

The outputs are $x$ and its three proper spatial half turns. If $x$ is at rest, every input and output is individually at rest. The energy change is $`D_*(x)=4F(x)-\sum_{i=0}^3 F(2x_i)`$. A bare application of $H$ can change the summed linear labels.

**Repair of the linear totals.** Prepare three such quartets at relative amplitudes $(1,-1/2,-1/2)$. Let $P$ be the three by three matrix with all entries $1/3$. Use the fixed twelve-copy transformation

$$
 T=P\otimes I_4+(I_3-P)\otimes H .
$$

It is symmetric, orthogonal and involutive. It fixes the all-ones vector, preserving the sum of each coordinate. Orthogonality also preserves the total of every quadratic form, including each momentum component. Since the three amplitudes sum to zero, the operation acts as $H$ in each quartet. The energy change is exactly

```math
 C(x)=D_*(x)+2D_*(-x/2).
```

Opposite copies of equal magnitude could hide odd contributions to the energy. The unequal amplitudes avoid that problem. At the rank-four example in §3 the change is $-414/67$ with zero net linear totals and every copy at rest. A free quadratic law predicts zero.

**Conditional selection.** Suppose the comparison in both directions requires zero net energy from outside the copies, $C(x)=0$, for every rest target $E(x)\le R$. One sufficient operational premise is that the same apparatus can implement a direction on arbitrarily many fresh groups, with its total energy change bounded independently of the count and no other energy channel. Conservation then bounds $n|C(x)|$ uniformly in $n$. These requirements are strong. The matrix alone supplies no such device.

Iteration gives $`D_*(x)=(-2)^n D_*((-1/2)^n x)`$. This tends to zero by the vacuum expansion. For a single row $y$, $`D_*(y)=0`$ implies $F(2y)=4F(y)$. Halving repeatedly and using the normalized vacuum Hessian gives $F(y)=E(y)$. Returning to $`D_*(x)=0`$ now gives $F(x)=\sum_i F(x_i)=E(x)$ for every rest target. By the comparison in §5 with the same orientation condition this extends to the entire ball. The inputs can require twice the target amplitude in one copy. The selection uses a continuum of target settings and access to arbitrarily small loads. It only uses one transformation design.

**A tolerance allowing the iteration.** If $|C(x)|\le\tau |x|^{2+\alpha}$ at every tested scale with $\alpha>0$, summing the preceding geometric series gives $`|D_*(x)|\le c|x|^{2+\alpha}`$ with $c=\tau/(1-2^{-1-\alpha})$. Iterating the single-row comparison down from $2x_i$ bounds $|F(2x_i)-E(2x_i)|$ by $c|x_i|^{2+\alpha}/(1-2^{-\alpha})$. Therefore

$$
 |F(x)-E(x)|\le \tfrac c4\big(1+(1-2^{-\alpha})^{-1}\big)|x|^{2+\alpha}
$$

on rest targets. A fixed instrument noise floor cannot justify this all-scale hypothesis.

The same construction works for scalar and source-free Abelian gauge loads if each spatial row also contains the corresponding electric and magnetic entries. Rows with just one spatial direction have parallel electric and magnetic vectors. Proper rotations of the outputs and the quadratic momentum argument still hold. Additional nonlinear charges, access to the coupled data, fixed background values, interface work and the implementation of $T$ remain independent questions. Failure of the zero-work condition would distinguish a material interaction from a free calibrated law if the apparatus budget were known.

[The exact replay](rank.txt) checks the static tangent ranks, rational flux and derivative examples, the four-field wave Hessian, the sharp example, the twelve-copy transformation and the precision bounds. General proofs above are written arguments. No physical data or formal proof is claimed.
