# The two extreme numbers give the hidden curvature

**R62 · An inverse formula without a marked receiver**  
[Experiment](../Launch.md) · [Source assumptions](../Inverse.md) · [Finite readings](../Meter/README.md) · [Symbolic and numerical checks](check.py) · [Output](results.txt) · [Lean steps](Median.lean) · [Log](Lean-log.txt)

Suppose the two controls form a surface, and a third field records a direction. Moving only the direction preserves the metric of possible states, and its length scale is constant. The angle may twist across the controls in an unknown way. We do not know which combination of the measured coordinates is the angle.

Given the three-dimensional metric of these states, the intrinsic Gaussian curvature of the control surface is the **sum of the smallest and largest Ricci eigenvalues of that metric**. This works even when the twist varies. It does not need the orientation of the direction, its period, its turning rate or the coordinates of either control.

We first specify exactly which metric enters the formula. In the [three-packet experiment](../Launch.md), restrict *spacetime* Ricci to a transverse spacelike slice. Call the resulting positive metric $q$. Next compute the Ricci tensor **of $q$**. Denote its three eigenvalues relative to $q$ by $\ell\le a\le h$. They are the stationary values of $\mathrm{Ric}(q)(v,v)/q(v,v)$. The answer is
$$
 \boxed{\qquad \kappa=\ell+h .\qquad} \tag{1}
$$
One needs spatial variation of the first readings to compute the second tensor. Sorting three instantaneous components of a tidal measurement would not implement this test.

## 1. Which kinds of receiver qualify?

The local hypothesis is a **unit Killing field** $T$ for $q$. This means $q(T,T)=1$ and motion along $T$ leaves $q$ unchanged. Locally the orbits can be collapsed to a surface with the metric of the orthogonal planes. In coordinates along the flow,
$$
 q=g_B+(dz+\alpha)^2 ,
$$
with $g_B$ and the one-form $\alpha$ independent of $z$. To see this, write the unit field as $\partial_z$, take $\alpha_i=q_{zi}$ and subtract the square to obtain the positive transverse metric. Conversely this expression supplies the required field.

For example a receiver constrained to one angular variable gives
$$
 q=g_B+L^2(d\phi-A)^2,\qquad L>0 \text{ constant}.
$$
This has $z=L\phi$ and $\alpha=-L A$. There is no assumption that $A$ is the spin connection of $g_B$. The constant $L$ need not be supplied to the estimator. This is a three-dimensional matter law. The unrestricted R61 doublet has a fourth, radial degree of freedom. Freezing it by hand in that evolution need not solve its equations. The [four-dimensional results](../Rank/README.md) address the different problem.

## 2. Derivation and an additional check

Take an oriented orthonormal frame on the surface, normal at the point of interest, and its horizontal lifts $e_1,e_2$. Write $[e_1,e_2]^{\rm vert}=2\tau T$, so $`d\alpha=-2\tau\,\mathrm{vol}_B`$. The lifts commute with $T$. The metric connection formula gives the lifted base derivatives plus vertical terms $`\nabla_1e_2|_{\rm vert}=\tau T`$, $`\nabla_2e_1|_{\rm vert}=-\tau T`$, with zero diagonal terms. Also
$$
 \nabla_1T=\nabla_T e_1=-\tau e_2,\qquad
 \nabla_2T=\nabla_T e_2=\tau e_1,\qquad \nabla_T T=0 .
$$
In the horizontal curvature the derivative of the vertical terms contributes $-\tau^2$ and subtracting the vertical bracket contributes $-2\tau^2$. Each plane containing $T$ has sectional curvature $\tau^2$. The mixed terms differentiate $\tau$. With $\tau_i=e_i(\tau)$ one gets the standard Ricci matrix

```math
 \begin{pmatrix}
 A&0&-\tau_2\\
 0&A&\tau_1\\
 -\tau_2&\tau_1&B
 \end{pmatrix},
 \qquad A=\kappa-2\tau^2,\quad B=2\tau^2 .
 \tag{2}
```

For the underlying identities, including the great-circle observation used below, see [José M. Manzano, Lemma 5.1, equation (5.2) and Theorem 5.2](https://arxiv.org/pdf/1211.2115#page=21). The application here is to an observer who does not know the vertical field.

A horizontal rotation separates one eigenvalue $A$ and leaves the symmetric block with diagonal entries $A,B$ and off-diagonal magnitude $d=|\nabla\tau|$. Its two eigenvalues bracket $A$ since its characteristic polynomial at $A$ is $-d^2$. Thus $a=A$ even at ties and
$$
 \ell+h=A+B=\kappa,\qquad
 b:=\ell+h-a=2\tau^2,\qquad
 (a-\ell)(h-a)=d^2.
$$
This proves (1) and two tests requiring no choice of axis,

```math
 b\ge0,\qquad |db|_q^2=8 b(a-\ell)(h-a). \tag{3}
```

Here $b$ must be smooth in any qualifying metric, and the second test needs another derivative. For example three-dimensional constant negative sectional curvature has $b<0$. Such a measured metric cannot be a unit receiver over **any** surface. This does not rule out a negative curvature surface beneath a qualifying metric.

## 3. Can the assumed receiver itself be checked?

On an open patch of constant eigenvalue multiplicities there is a local test beyond (3). With distinct eigenvalues choose local unit eigenvectors $v_\ell,v_a,v_h$. Any candidate horizontal plane must annihilate the symmetric form $\mathrm{Ric}(q)-a q$ when restricted to it. Its quadratic form in this basis factors as

```math
 (\sqrt{h-a}\,z-\sqrt{a-\ell}\,x)
 (\sqrt{h-a}\,z+\sqrt{a-\ell}\,x).
```

A two-plane contained in this zero set must be one of the two planes. The candidate unoriented vertical lines are therefore spanned by

```math
 T_\pm=\frac{\sqrt{a-\ell}\,v_\ell\pm\sqrt{h-a}\,v_h}{\sqrt{h-\ell}}.
```

Test whether either has $\mathcal L_{T_\pm}q=0$ on a neighborhood. This is necessary and sufficient there. With a repeated but not triple eigenvalue only the simple eigendirection is possible, by the same restriction test. At either kind of regular point the candidate line fields can be chosen smoothly after shrinking the patch.

On a patch with triple eigenvalue, $\mathrm{Ric}(q)=a q$ forces $a$ to be constant by the contracted Bianchi identity. All sectional curvatures equal $a/2$ since each Ricci direction sums the two incident sectional curvatures. Local normal-coordinate metrics of a space form are fixed by the radial Jacobi equation $J''+(a/2)J=0$ for perpendicular variations. Negative $a$ fails (3). At zero use a translation in flat space. For $a>0$ use the round three-sphere of radius $\sqrt{2/a}$ in $\mathbb C^2$ with simultaneous phase rotation normalized to unit speed. At an isolated degeneracy the neighborhood argument is required. Applying different pointwise line choices without a smooth extension is insufficient.

### Even two different axes give locally isometric answers on a regular patch

For distinct eigenvalues suppose two unit Killing fields $T,S$ give different lines. On a smaller patch they are independent. Each satisfies $\nabla_X T=\tau_T X\times T$ in a common orientation, and similarly for $S$. Equation (3) fixes both squared twists. Their bracket is
$$
 [T,S]=(\tau_T+\tau_S)T\times S .
$$
The scalar $b$ is intrinsic, so both fields and their bracket annihilate it. On the dense open set where $b>0$ we have $db\neq0$ by (3). The density follows from $|\nabla\tau_T|^2=(a-\ell)(h-a)>0$. The three fields cannot span the tangent space, so the bracket vanishes there, hence everywhere by continuity.

Flow along the two commuting symmetries from a unit curve perpendicular to them. The flows are isometries and preserve both fields. Local coordinates $(r,x,y)$ therefore give

```math
 q=dr^2+dx^2+dy^2+2c(r)\,dx\,dy,\qquad |c(r)|<1 .
```

Exchanging $x,y$ interchanges the two axes isometrically, and the quotient in either case is $dr^2+(1-c(r)^2)dv^2$. In the double case the axis is unique. In the triple case the bases have the same constant curvature by (1), hence are locally isometric. These conclusions concern regular neighborhoods, not global topology or identification of physical species.

## 4. Stability, scale and failures

If the symmetric Ricci operator is measured with operator norm error at most $\eta$ in an orthonormal frame, the min and max of its Rayleigh quotients change by at most $\eta$ each. Therefore the recovered curvature error is at most $2\eta$, with no eigenvalue separation required. Individual eigenvectors need not be stable. A [sharper interval](../Demo/README.md) uses the pointwise restriction $b\ge0$. The [meter](../Meter/README.md) considers the harder problem of going from a finite set of spacetime measurements to bounds on this operator.

Multiplying the metric $q$ by an unknown positive constant divides the inferred curvature by that constant. A fixed calibration of gravitational units matters for the numerical scale. The sign survives. A base with $\kappa=-1$ is consistent with a unit hyperbolic control law. On a patch where that value is constant one obtains local hyperbolic geometry by the same Jacobi argument. A negative value at one point does not establish constant curvature or a global composition law.

Allowing the length of the direction to vary is a real loss of information, as the [helical counterexample](../Rival/README.md) demonstrates. The same data may support several interpretations if one drops the unit symmetry premise. Extra unobserved matter can also corrupt the starting pullback. The [Lean algebra](Median.lean) proves key scalar implications of the displayed formulas. The connection, local existence, distribution and measurement arguments use written proofs.
