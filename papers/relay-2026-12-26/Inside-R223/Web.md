# A finite collision pattern that one world cannot reproduce

**R223 · A discriminator using only two-particle exchanges**

[Guide](README.md) · [The two alternatives](Product.md) · [All recorded events](events.csv) · [Exact and numerical checks](web.py)

Suppose the weaker comparison assumptions of [Product](Product.md) are in force. They leave two kinds of energy surface in three momentum dimensions. We can tell them apart **without** measuring an absolute energy, estimating a third derivative or recognizing any preferred axes. The test asks which named particle states can exchange in pairs with the same additive totals.

A complete positive pattern suffices to exclude the product branch. Missing a reaction is inconclusive. Rates, selection rules and detector sensitivity can suppress kinematically possible events. The following is a prediction about the support of a reaction table, conditional on the classification. It is not a claim that 25 observed collisions by themselves prove relativity.

## 1 · The records

Each letter denotes the additive energy and momentum vector of a reproducible state of the same species. A row $A-B=C-D$ means precisely the pair event $A+D=B+C$. No auxiliary participant may change its net readings without being counted. Specify ten distinct preparations $X_j^+,X_j^-$ for $j=0,\ldots,4$. Record four pair events identifying all five sums $X_j^++X_j^-$ with $X_0^++X_0^-$. Write $M$ for half the common sum, $w_j=X_j^+-X_j^-$.

For each $j=1,2,3$ use nine fresh auxiliary labels $A,\ldots,I$ and the following seven pair events. Write $u=w_{j-1}, v=w_{j+1}$.

| Auxiliary triangle | First record | Second record | Closing record |
| --- | --- | --- | --- |
| $A,B,C$ | $A-B=u$ | $B-C=v$ | |
| $D,E,F$ | $D-E=A-C$ | $E-F=u$ | |
| $G,H,I$ | $G-H=D-F$ | $H-I=v$ | $G-I=w_j$ |

Adding the differences gives $2u+2v=w_j$. This is bookkeeping from the records. It does not require the laboratory to measure the differences in calibrated units. There are $4+3\cdot7=25$ pair equalities.

## 2 · What the equalities force

Put $P_j=w_j/2$. The recurrence $P_{j+1}=P_j/2-P_{j-1}$ has solutions

$$
 X_j^\pm=M\pm(A_0\cos(j\theta)+B_0\sin(j\theta)),\quad
 \cos\theta=1/4,\quad 0<\theta<\pi,
$$

where $A_0=P_0$, $B_0=(P_1-A_0/4)/\sin\theta$. The ten angles including the antipodes are distinct. For example the cosines at steps one to four are $1/4,-7/8,-11/16,17/32$, all strictly between minus and plus one. Strict convexity prevents ten distinct points on a line. This construction of a planar ellipse occurs in the additive ledger. It does not assume a circle of velocities or a Euclidean momentum norm.

In the positive product model, transform the ledger to the four coordinates with product one. On this ellipse each coordinate is a Laurent polynomial $c_i+a_i z+b_i z^{-1}$ with $z=e^{i\phi}$. Their product minus one has powers from $-4$ to $4$. Multiplying by $z^4$ gives a polynomial of degree at most eight with ten distinct roots. It must vanish identically. The highest and lowest exponents of a product add, so each factor of a nonzero constant is a monomial. A monomial real and positive on the unit circle is constant. All ten points would coincide. This contradiction excludes every invertible linear presentation of the product model. The proof even tolerates constant offsets in the coordinate forms.

## 3 · Why the massive world can realize the records

Use units with mass one and untilted energy $\sqrt{1+|p|^2}$. Put the ten primary momenta on a circle of radius $3/4$ in the first two spatial coordinates, at the stated angles, so each energy is $5/4$. Every $w_j$ is purely spatial and all centre records hold.

For any two linearly independent prescribed differences $s,t$ in this plane, choose a point $b$ with $b\cdot s=-|s|^2/2$ and $b\cdot t=|t|^2/2$. Then $b+s,b,b-t$ have equal lengths. Adding the same third spatial component to all three gives a triple on the mass surface with the required two differences. Use successively $(s,t)=(u,v),(u+v,u),(2u+v,v)$. Independence follows from $\sin(2\theta)\ne0$. Give each auxiliary triangle its own third coordinate. This keeps the labels distinct. Each row is an allowed two-body kinematic exchange. [The generator](web.py) constructs the complete list and tests all totals, including the auxiliary energies.

This is not a single simultaneous many-particle event. Each row can be recorded on a separate trial provided state labels can be reproduced. Exact consistency across trials is the resource.

## 4 · How precise must a finite match be?

Here is a conservative quantitative exclusion in case the proposed product world fits the data only approximately. Take $M=(X_0^++X_0^-)/2$ exactly. In a proposed product model let $`\|Z\|_M=\max_i |Z_i|/M_i`$ in its positive coordinates. This equals the least $\lambda$ such that $\lambda M\pm Z$ both lie in the closed cone. This last definition avoids naming the product axes.

Suppose every recorded pair equality has residual at most $\eta$ in this norm and

```math
 0<\rho\le\|A_0\|_M\le r<1 .
```

Use true on-shell states in a suggested fit, with measurement and state-reproduction errors propagated into these inequalities. Every recurrence error for $P$ is at most $7\eta/4$ by adding the seven rows. The ideal sinusoidal prediction from $P_0,P_1$ has zero initial errors. The next three errors are at most $7\eta/4,21\eta/8,77\eta/16$ by the recurrence and the triangle inequality. Each centre differs by at most $\eta/2$. Thus the individual predicted states differ from the true states by at most $\epsilon=6\eta$.

Divide each coordinate by $M_i$. On the predicted ellipse the factors are $1+a_i\cos\phi+b_i\sin\phi$. At the ten nodes true coordinates are positive and at most $2+\eta$ since the pair sums differ from $2M$ by at most $\eta$. The product of the predicted factors differs from $c=1/\prod_i M_i$ there by at most $4(2+3\epsilon)^3\epsilon$. Moreover the first pair gives
$c=\prod_i\sqrt{1-a_i^2}\ge(1-r^2)^2$.

The ten by nine matrix of powers $z^{-4},\ldots,z^4$ on these nodes has smallest singular value greater than two. [web.py](web.py) verifies this exactly by leading principal minors of the Gram matrix minus $4I$ after centring the angles. Hence the sum of absolute coefficients of the Laurent residual is at most $3\sqrt{10}/2$ times its maximum node error by Cauchy–Schwarz.

At least one factor has amplitude $R=\sqrt{a_i^2+b_i^2}\ge\rho$. Rotating the variable reduces its zeros to $R z^2+2z+R=0$. There is a root with $\rho/2\le |z|\le1$, using $R/(1+\sqrt{1-R^2})$ for $R\le1$ and unit modulus otherwise. The residual there is $-c$. Therefore every approximate product fit obeys

```math
 \boxed{(1-r^2)^2\le
 (2/\rho)^4\,\frac{3\sqrt{10}}2\,4(2+3\epsilon)^3\epsilon.}
```

For $\rho=1/2$, $r=3/5$, residuals at most one part per million contradict this inequality. This is a sufficient condition, without an optimality claim. To certify a norm upper bound it suffices to express both cone inequalities as nonnegative sums of certified preparation vectors. A known nonnegative linear functional gives a lower bound $|\ell(A_0)|/\ell(M)$ for $\ell(M)>0$. If the scale brackets or the errors have not been independently justified the numerical exclusion does not follow. The exact argument requires only the named equalities and distinctness.

## 5 · A failure test for the wider theory

The record pattern also has an immediate negative control. In any strictly convex model even a single unequal conserved total on a proposed edge invalidates the exact construction. If the entire pattern is established, yet a second independently established observation is incompatible with the massive shell, at least one premise of this two-world classification fails. A new band could then be admitted only by revisiting those premises.
