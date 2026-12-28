# A clock, a ruler and an invisible change of coordinates

**Daniel John Murray · Bounded Observer · R314 · Mathematical argument for review**

[Guide](README.md) · [Finite algebra](Locality.lean) · [Model calculation](Metric.md) · [Independent check](null.py) · [Output](null.txt)

There is a quick way to test a family of microscopic proposals for the static gravitational response. One can eliminate all the transitions into excited states by choosing the two measurements together. The result is a restriction that persists at finite wavelength and irrespective of the number of modes or the strength of the interactions, under the hypotheses below.

## 1. The two measurements

Choose a real profile of mean square one depending on the first spatial coordinate. Use a lapse $N=1+P f$ and three spatial lengths $a_i=1-q_i f$. Denote the source directions in the four-dimensional parameter space by

$$
 P=(1,0,0,0),\quad Q=(0,1,1,1),\quad L=(0,1,0,0).
$$

The letter $P$ also denotes the lapse amplitude when used as a number. $Q$ squeezes all lengths equally. $L$ squeezes only along the direction in which the profile varies. For a zero-mean periodic profile the latter is an infinitesimal coordinate change of flat space. A continuum coordinate-invariant action about a stationary background must have zero Hessian with this variation in either slot. A lattice need not obey this symmetry at finite spacing. We will use it as a test of the leading long-wavelength response.

Let $K$ be the Hessian of the energy per site, after subtracting the corresponding uniform Hessian. The same positive normalization can be applied to the entire Hessian. For example divide by squared wave number to test a two-derivative coefficient. Set

$$
 A=K(P,Q),\quad D=K(Q,Q),\quad X=K(P,L),\quad Y=K(Q,L).
$$

Thus the quadratic energy has terms $A P Q+D Q^2/2$ on the two scalar controls. The required static Einstein polynomial for diagonal deformations along the first direction, after division by squared wave number, is

$$
 \mathcal E_B(P,q)=\frac B2[P(q_2+q_3)-q_2 q_3].
$$

For example take a spatial metric with line element $du^2+b(u)^2dy^2+c(u)^2dz^2$, $du=a_1dx$, $b=a_2,c=a_3$. The three sectional curvatures are $-b''/b,-c''/c,-b'c'/(bc)$ with derivatives in $u$. They follow directly from the connection entries $\Gamma^u_{yy}=-bb'$, $\Gamma^y_{uy}=b'/b$ and the corresponding entries for $c$. In the static curvature integral the lapse derivative divergence integrates away on a periodic domain. Integrate the spatial curvature against $Nbc$ by parts to obtain $`2\int[N'(b'c+bc')+Nb'c']\,du`$ per unit transverse area. Multiplication by $-B/4$ and expansion gives the polynomial above. This fixes the target sign convention. Geometry is a supplied comparison law in this calculation.

In particular $(A,D,X,Y)=(B,-B,0,0)$. Set $S=P-Q$ and $T=Q-3L$. The first variation scales the local lapse and lengths together. The second changes the shape without changing the volume to first order. The target reading is

$$
 K(S,T)=A-D-3(X-Y)=2B .
$$

## 2. When the reading has to vanish

**Proposition.** Assume for both the tested profile and the uniform one that the following conditions hold.

1. The reference Hamiltonian has an isolated nondegenerate ground state with a differentiable response through order two. It is enough to use finite matrices. Write $H_U$ for its first derivative in direction $U$ and $H_{UV}$ for the mixed derivative.
2. The first derivative $H_S$ has no transition from the ground state to any orthogonal state. The stronger operator condition $H_P=H_Q$ is sufficient.
3. In the direct second variation, after the specified uniform subtraction, $S$ couples equally to the three individual squeeze directions. Equivalently the three numbers obtained from the ground expectations of $H_{S q_i}$ with that subtraction agree. Section 3 gives a rule on the cells that implies this equality before doing any spectral sum.

Then $K(S,T)=0$ and

$$
 \boxed{3(X-Y)=A-D.}
$$

**Proof.** Differentiating the ground eigenvalue equation and resolving the orthogonal component of the ground vector gives the mixed derivative, before normalization,

```math
 \langle 0|H_{UV}|0\rangle-
 2\,\mathrm{Re}\sum_{j\ne0}
 \frac{\langle0|H_U|j\rangle\langle j|H_V|0\rangle}{E_j-E_0}.
```

Taking $U=S$ removes the sum by condition 2 separately for each profile. The remaining direct term vanishes against $T$ by condition 3 since $-2+1+1=0$. Bilinearity gives the identity. The argument also works for a differentiable response functional of several controls whose Hessian splits into a term linear in their second variations and a bilinear term in their first variations, provided the latter has $S$ in its kernel. Neither a Lorentz-invariant vacuum nor a limit of dense spectra was used.

**Consequence.** If the two scalar readings are exactly $A=B,D=-B$, then $\max(|X|,|Y|)\ge |B|/3$. Thus even a perfect clock and squeeze ratio leaves a longitudinal fault. More generally let $\delta=3(X-Y)-(A-D)$ and bound the four errors $|A-B|,|D+B|,|X|,|Y|$ by $\epsilon$. The triangle inequality gives

$$
 2|B|\le8\epsilon+|\delta|.
$$

With zero defect no simultaneous fit can have maximum error below $|B|/4$. The constant is sharp as algebra, attained at $(3B/4,-3B/4,B/4,-B/4)$. Existence of a given microscopic apparatus at equality is a separate question. The [formal statements](Locality.lean) check the algebra. If $\delta$ tends to zero along a family of normalized Hessians, a nonzero Einstein limit is impossible in this class. This holds also for sums of sectors obeying the same cancellation with the same controls.

## 3. Why the fixed lattice of light obeys both conditions

For each orientation $i$ let $F_i$ be a twice differentiable rule acting on the list of vertex reports in a cell. Multiply the electric energy on a link parallel to $i$ and the magnetic energy on a face normal to $i$ by the corresponding $F_i$. The following assumptions make the test particularly simple.

* For equal vertex reports the multiplier is $Na_i^2/(a_1a_2a_3)$. More generally its linear response to $S$ at the flat reference may be taken to vanish. The explicit rule here has that property.
* The list is treated symmetrically. Duplicating each entry equally does not change a result. Use the same function of the resulting empirical distribution for a link and a face. The three rules permute with the length axes. In particular they receive no separate tag saying which directions the list spans.
* Each energy term has the same expectation at the unperturbed state. For the free light system each of the six contributions equals $e/6$ per site, by cubic symmetry and equality of total electric and magnetic ground energies.

At equal inputs symmetry of the list makes the partial derivative with respect to each entry the same. The sum of those derivatives in direction $S$ is zero because the equal-input multiplier is unchanged by a common scaling. Thus $H_S=0$ for an arbitrary spatial profile. This is a statement at first order. It does not require the multiplier to remain unchanged for finite local rescalings.

For a profile along axis one, the first link sees the two consecutive values $f(x),f(x+1)$. The faces normal to two and three see the very same two values, each repeated twice. The other three cells see only one value. Under uniform subtraction the latter cells disappear, since the local Hessian at flat input is quadratic in the profile and its mean square is one. The remaining three contributions are the sum over $i=1,2,3$ of the same oriented rule evaluated on the same pair. This sum is invariant under a permutation of the length inputs, for every pair of values. Differentiating it with $S$ and each $q_i$ gives condition 3. **This uses no identification of the excited spectra at three different momenta.** All calculations concern one profile along one axis.

This proves the obstruction for every such rule, even one carrying additional moments of the vertex values. In particular it covers the inverse-volume clock and the mean directional lengths. The only geometric fact used about the web is which cells receive which duplicated inputs. That incidence pattern and the supplied common multiplier are assumptions. Changing either needs a new calculation.

## 4. Where a different rule must differ

The test gives a measurable requirement even for inequivalent link and face rules. Retain the first-variation cancellation and the cyclic orientation convention. For the direct, uniformly subtracted mixed Hessian with $S$ in one slot, let $h_E,g_E$ denote one active link's contributions with squeeze along its own axis or either other axis. Define $h_F,g_F$ in the same way for an active face with respect to its normal. Include ground weights and the common normalization in these four numbers.

The three active cells then give

$$
 X-Y=h_E+2g_F,\qquad A-D=h_E+2g_E+2h_F+4g_F .
$$

It follows that

$$
 K(S,T)=2[(h_F-g_F)-(h_E-g_E)] .
$$

For a nonzero target, the difference of the directional contrasts must approach **$B$**. Extra dependence on the cell's orientation relative to its footprint, a direct geometric term, or nonvanishing first-order transitions under $S$ can change the conclusion. Merely varying a common scalar exponent while preserving all three assumptions cannot.

The omitted terms matter. For example a coupling to a massive clock need not be silent under $S$. The fixed lattice calculation concerns the response contributed by the selected sector. A failure here does not imply that gravity is impossible. A viable proposal must predict what supplies the missing directional response and check the other coefficients with the same choices.

## 5. How large a departure is needed?

There is a signed version of the error bound. Given a fixed $\delta$, the smallest possible common error among all real quadruples is $|2B+\delta|/8$. Indeed, take $z=(2B+\delta)/8$. The residual entries $B-A,D+B,X,-Y$ have weighted sum $8z$ with weights $1,1,3,3$. Their maximum absolute value is at least $|z|$. Equality requires every entry to equal $z$, and this choice works. [Lean proof](Locality.lean)

The [rational calculation](null.py) makes the footprint assumption testable. For a vertex with volume $V$ on a cell of orientation $i$, weight the lapse by $V^p a_i^t$ and use arithmetic mean lengths. Let $t=t_E$ for a link and $t=t_F$ for a face. Direct differentiation of a raw pair with values $f_1,f_2$ gives, after subtraction, the following contribution to $K(S,q_j)$ per active cell for unit flat energy:

$$
 (1-p-(2+t)\mathbf1_{i=j})(f_1-f_2)^2/4 .
$$

Consequently $K(S,T)$ on a periodic row with unit energy assigned to each term is $2(t_E-t_F)$ times the mean of $(f_1-f_2)^2/4$ over adjacent pairs. The calculation differentiates the full rule on lists of size two and four by exact rational arithmetic. It keeps the terms in the two independent increments and their product. The test vanishes for every common tilt. Changing the two tilts separately can give either sign, but [a separate obstruction](Rods.md) survives even this change.
