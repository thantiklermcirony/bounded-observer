# Can observers fit one interaction law without sharing axes?

**Bounded Observer R587 · Written results for overlapping qubit registers**  
[Exact calculation and matrix checks](glue.py) · [Transcript](glue.txt)

Five switches form three two-step routes between the same ends. Each observer sees two routes. Their fitted interactions can agree on every overlap and still be impossible to assemble. Even when they fit, two different laws can survive. In an example below, leave all six interactions on, measure a uniformly chosen Pauli sign at one end, wait two time units and read the same sign again. The predicted mean products are **0.22422321 and 0.35652085**. No route has to be switched off.

There are two distinct questions. Did any interaction escape every observer's fit? And can the fitted coefficients be expressed in mutually consistent axes? One scalar tests the first question under a preparation promise. The second involves rotations around loops. For the three-route system the first informative power of the ordinary end return is exactly eight, for all positive bond strengths whenever two inequivalent answers survive.

## 1. Which data belong to a patch?

Let a finite set $V$ of identified qubit factors be covered by patches $C$. Assume a common time unit and direction, time-independent finite complex quantum mechanics and an oriented Pauli frame per site in each patch. No frame alignment is supplied. Across patches the same site must refer to the same factor. A finite list of possible site matchings can be tried separately, respecting all identifications and distinctions. These premises exclude changes of tensor factorization.

For each trial depolarize the **union** of sites, for example by coordinated forgotten complementary reads as in R586, *System*, §1. This assumes a common repeatable joint preparation

$$
 R=I/2^{|V|}\otimes\sigma .
$$

The unseen factor can have arbitrary finite dimension. Use $\sigma>0$ when concluding that an invisible interaction vanishes as an operator. No individual patch is assumed closed. In common coordinates write

```math
 H=\sum_P P\otimes B_P,\qquad
 h_P=\mathrm{tr}(\sigma B_P),\qquad
 w_T=\sum_{\mathrm{supp}\,P=T} h_P^2 .
```

The Hermitian Pauli words $P$ range over the union. Ignore the constant word in reporting interactions. The following tables specify the compatibility problem.

* Each observer reports **all** signed coefficients whose nonempty support lies in its patch, including zeros. For a word $P$ choose a one-site Pauli $Q$ anticommuting with it. Read the signed word $iPQ$ initially and $Q$ after a delay. The mean product is $`\mathrm{tr}(R\,iPQ\,Q(t))`$ with $Q(t)=e^{itH}Qe^{-itH}$. Its slope at zero is $2h_P$ by Pauli orthogonality. The initial word can be resolved into separate local reads.
* For each site $i$ take the mean product $F_i(t)$ of two identical reads there, choosing uniformly among the three axes. Report the curvature below.

$$
 c_i=\frac34\lim_{t\to0}\frac{1-F_i(t)}{t^2}.
$$

This is the same scalar in every oriented frame. Repeated reports must agree.

For fixed support $T$ the coefficients form a real tensor $h_T$ with one three-dimensional index per site. Frame rotations act on those indices independently. Its squared Euclidean norm is $w_T$. Call $T$ covered if contained in at least one patch. Count every covered support just once.

## 2. A compatibility test and the least unseen coupling

**Frame condition.** For each pair of intersecting patches $C,D$, choose rotations $U_{DC,i}\in SO(3)$ on their common sites mapping every common tensor reported by $C$ to the tensor reported by $D$. A site must use the same rotation in all these tensors. Choose inverses on reversed overlaps. For each site $i$, products around the loops of patches containing $i$ must be identity. It suffices to check the fundamental cycles from a spanning tree for each site.

This is a simultaneous choice among all allowed rotations. Checking one arbitrary matching on each overlap can fail if some tensors have symmetries. The conditions are finite real polynomial equations, including orthogonality and determinant one, decidable in principle for algebraic entries. Section 3 gives a smaller test using only scalars for a family with substantial symmetries.

**Proof of the frame condition.** Common frames imply the equations by composing changes of coordinates. Conversely transport each site's coordinates to a chosen root patch along its tree. The cycle constraints ensure the same identification on every extra overlap. The transported entries agree and define a unique covered tensor for this choice. All proper rotations are implementable as changes of qubit basis. Other choices can yield inequivalent laws.

For any such fit define the measured remainders and the variance within a support by

```math
 d_i=c_i-\sum_{T\ {\rm covered},\,i\in T}w_T,\qquad
 V_T=\sum_{\mathrm{supp}\,P=T}\big(\mathrm{tr}(\sigma B_P^2)-h_P^2\big).
```

**Compatibility theorem.** In addition to the frame condition, a realization allowing a hidden factor exists exactly when $d_i\ge 0$ for every site. A realization with no hidden coupling exists exactly when $d$ belongs to the nonnegative cone spanned by the indicator vectors of **uncovered** supports. These assertions concern the reported slopes and averaged curvatures. They need not reproduce any further time samples.

More precisely, let $A_{iT}=1_{i\in T}$ for uncovered nonempty $T$. The least possible hidden variance weighted by the number of affected sites is

$$
 \boxed{\min_H\sum_{T\ne\varnothing}|T|V_T
   =\sum_i d_i-\max_{\lambda\ge 0,\ A\lambda\le d}
              \sum_{T\ {\rm uncovered}}|T|\lambda_T .}
$$

**Proof.** For a one-site sign $Q$ the deficit in its return is $\mathrm{tr}(R(Q(t)-Q)^2)/2$ since $R$ commutes with $Q$. Distinct words anticommuting with $Q$ give orthogonal visible labels in $i[H,Q]$, each with factor two. Averaging over axes counts each word meeting $i$ with probability $2/3$. Thus

```math
 c_i=\sum_{T\ni i}(w_T+V_T),\qquad
 d_i=\sum_{T\ {\rm uncovered},\,i\in T}w_T+\sum_{T\ni i}V_T .
```

All summands in the remainder are nonnegative. Hence the actual uncovered masses are feasible in the displayed program and give its lower bound on hidden variance. Conversely for any feasible $\lambda$, place $\sqrt{\lambda_T}$ on a single Pauli word per uncovered support. Retain the fitted visible tensors. Take one hidden tracial qubit and add

```math
 \sum_i \sqrt{d_i-(A\lambda)_i}\;X_i\otimes Z_{\rm hidden}.
```

These additions leave every slope unchanged and supply exactly the missing variances, including when an $X_i$ field already exists. The feasible set is compact when nonempty, so the optimum is attained. Taking $\lambda=0$ proves sufficiency with an unseen factor. Taking $A\lambda=d$ proves sufficiency without one.

**One extra number.** For an actual device the sum $\sum_i d_i$ vanishes exactly when every uncovered mean and every nonconstant word's variance vanish. Faithfulness turns zero variance into $B_P=h_P I$ for each nonconstant word. Thus all couplings are in the covered tensors. Arbitrary drift of the hidden factor is still possible. One uniformly sampled site and axis suffices to define the pooled curvature, multiplied by $|V|$ to obtain $\sum_i c_i$. Slopes alone cannot certify this property because adding any zero-mean hidden coupling preserves them. This counts exact scalar statistics, with no assertion that a finite sample can establish a zero.

With an operator norm bound $`\|H-cI\|\le L`$ for some scalar $c$, the pooled finite-delay estimate using time $t>0$ and a pooled sign mean accurate to $\eta$ has error at most $|V|(L^3t+3\eta/(4t^2))$ for $\sum_i c_i$. Indeed three commutators bound the third derivative by $(2L)^3$, so Taylor's remainder gives the first term. If the reported tensors have simultaneous Euclidean errors $\epsilon_T$, add $`\sum_{T\ {\rm covered}}|T|\epsilon_T(2\|\widehat h_T\|_2+\epsilon_T)`$ for the subtracted weights, using the estimate from one designated patch per support. This bounds the pooled remainder under the common-law premises. It does not validate the frame choices.

For example take patches $12,23$ with all internal slopes zero. If $d=(1,0,4)$, the only uncovered support allowed positive mass is $13$, with mass at most one. At least three units of weighted hidden variance are necessary. Both $X_1X_3+\sqrt3 X_3 Z_{\rm hidden}$ and $(X_1+2X_3)Z_{\rm hidden}$ fit, with hidden masses three and five. For $d=(1,0,1)$ the first term $X_1X_3$ alone suffices.

## 3. What two-route observers know

Let $k\ge3$ routes have terminals $L,R$ and distinct middle sites $j$. Each patch contains the terminals and two middle sites. Every pair of routes is observed. Assume the only nonzero fitted terms are the two bonds of each route, of the form

```math
 H=\sum_{j=1}^k\left[
 a_j\,\boldsymbol\sigma_L^t A_j\boldsymbol\sigma_j+
 b_j\,\boldsymbol\sigma_j^t B_j\boldsymbol\sigma_R\right],
 \qquad A_j,B_j\in SO(3),\quad a_j,b_j>0 .
```

Here $\boldsymbol\sigma_i$ lists the three Pauli operators at site $i$ and $\hbar=1$. Check each coefficient matrix is a positive multiple of a rotation and that the strengths agree wherever repeated. For predictions from this Hamiltonian require a vanishing pooled remainder with a faithful hidden preparation or assume the model directly. A fitted bond of strength $a$ contributes $3a^2$ to each incident curvature.

The route matrix $P_j=A_jB_j$ transforms as $P_j\mapsto S_LP_jS_R^t$. Middle frames cancel and can make every $B_j=I$. For two routes the relative rotation $P_iP_j^t$ is defined up to conjugation. Its trace is complete since one route can be set to identity and any two rotations with the same angle are conjugate in $SO(3)$. A patch therefore contributes exactly the strengths and the number

$$
 u_{ij}=\tfrac12\sqrt{1+\mathrm{tr}(P_iP_j^t)}\in[0,1].
$$

**Signed Gram test.** Put ones on the diagonal of $G$. Try signs independently on the nonzero entries $G_{ij}=G_{ji}=\pm u_{ij}$. There is a common law precisely when some choice has

```math
 G\succeq0,\qquad \mathrm{rank}\,G\le4 .
```

Indeed lift each rotation to a unit quaternion $q_j$ determined up to sign. The rotation represented by a unit quaternion of real part $w$ has trace $4w^2-1$ by its axis-angle formula. Since $\mathrm{Re}(q_i\bar q_j)=q_i\cdot q_j$, the reported numbers are absolute inner products. Conversely a passing Gram matrix gives real unit vectors in four dimensions. Turn them into rotations and use $A_j=P_j$, $B_j=I$. The two-route classification just proved identifies every reported patch with the corresponding restriction.

For example $u_{12}=u_{13}=1$, $u_{23}=0$ is impossible. The first two force equality of all three rotations. Yet every pair of patches agrees on the shared route, which by itself has no angle invariant. With five routes, setting every $u_{ij}=0$ passes all four-route tests but requires five orthogonal vectors in four dimensions.

For three routes label the signed dots $g_{12},g_{13},g_{23}$ and put $\tau=g_{12}g_{13}g_{23}$. The remaining test after the two-by-two minors is

$$
 1-u_{12}^2-u_{13}^2-u_{23}^2+2\tau\ge0,
 \qquad \tau=\pm u_{12}u_{13}u_{23}.
$$

Each **distinct passing value** gives exactly one law up to local rotations for fixed labels. Within a value the signs can be matched by changing the lifts on a spanning forest of the nonzero dots. A third edge, if present, is then fixed by $\tau$. Equal Gram matrices give an orthogonal identification. The span has dimension at most three, so orient this identification properly in four dimensions using the complement. Every proper four-dimensional rotation of the quaternions is left and right multiplication by unit quaternions. Indeed after left multiplication to fix $1$, the remaining proper rotation of the imaginary subspace is quaternion conjugation. These are exactly the two terminal frame changes. For four or more routes the existence test remains valid, but a full-rank Gram matrix can retain a handedness ambiguity.

## 4. The first end return that fixes the law

Take three routes with any positive strengths. Let $F_L$ be the uninterrupted averaged return from §1. Define $m_{2r}=(-1)^r F_L^{(2r)}(0)$. With the normalized Hilbert–Schmidt norm $`\|M\|_2^2=\mathrm{tr}(M^\dagger M)/32`$ on these five qubits,

```math
 m_{2r}=\tfrac13\sum_{Q=X_L,Y_L,Z_L}
             \|(-i\,\mathrm{ad}_H)^r Q\|_2^2,\qquad
 \mathrm{ad}_H Q=[H,Q].
```

This follows by expanding in an energy eigenbasis, where the return is a weighted sum of gap cosines. Odd derivatives vanish.

**Selection theorem.** At fixed two-route data every derivative through order seven agrees. For two completions, using the same subtraction order on both sides,

```math
 \boxed{\Delta m_8=-\frac{16384}{3}\Big(\prod_j a_j b_j\Big)
 \left[19\sum_i a_i b_i+80\sum_{i<j}a_i a_j+
 20\sum_{i<j}b_i b_j+3\sum_{i\ne j}a_i b_j\right]\Delta\tau .}
```

The bracket is positive. Hence the eighth derivative of a **single end's free return** resolves every genuine ambiguity in this family.

**Why the polynomial is so short.** The moment is homogeneous of degree $2r$ in the strengths. Each coefficient of $\prod_j a_j^{p_j}b_j^{s_j}$ is frame invariant because the identity holds for independently variable strengths. The axis average at $L$ is essential. Move each route rotation onto the less frequent of its two bonds by a middle frame change. Entries of its rotation matrix are quadratic in $q_j$. The coefficient consequently has a representative polynomial of total quaternion degree at most $2\sum_j\min(p_j,s_j)\le 2r$. If either bond is absent, it is independent of that route.

The polynomial on unit triples is a polynomial in the pairwise dots of degree at most $r$. Here are details of the reduction. Terminal rotations give invariance under $SO(4)$, hence under $O(4)$ on triples by the complement argument. Average the polynomial over an orthogonal frame with rows drawn successively and uniformly on the sphere perpendicular to earlier rows. Integrate the last row first. Odd products of its projections vanish. Products of $2h$ projections are linear combinations of pairings of projected inner products, since the moment on one vector is a constant times its projected squared norm to power $h$, then polarize. Each projected dot equals the original dot minus products of earlier row coordinates. Repeat with each remaining row. Each final dot consumes two original coordinates. Diagonal dots are one. Averaging also over independent lift signs keeps only monomials of even incidence at each vertex of the triangle. Thus all three exponents on its edges have the same parity. Below dot degree five the only term sensitive to signs is $\tau$.

Its coefficient must involve every bond, hence be divisible by $\prod_j a_j b_j$. At order six this leaves a constant. At order eight it leaves a homogeneous quadratic invariant under permuting the three routes. In order, a basis is

```math
 \sum a_i^2,\quad \sum b_i^2,\quad \sum a_i b_i,\quad
 \sum_{i<j}a_i a_j,\quad \sum_{i<j}b_i b_j,\quad \sum_{i\ne j}a_i b_j .
```

**Exact finite calculation.** Use the two triples from R482, *Fixed*, §3, whose original use was a swap experiment with parallel paths. Their rows in real-first coordinates are

$$
 q_1=(2,0,0,0)/2,\quad q_2=(1,1,1,1)/2,\qquad
 q_3^+=(1,1,1,-1)/2,\quad q_3^-=(1,-1,-1,-1)/2 .
$$

Here all $u_{ij}=1/2$, and $\tau=\pm1/8$. The rotations are signed permutations. Set $A_j=P_j,B_j=I$. Starting with the coefficient one on $Q$, update a Pauli expansion for each commutator. For every bond word $P$ with coefficient $h$ and current word $W$ with coefficient $c$, skip commuting pairs. If $PW=\pm iD$ add $\pm 2hc$ to the next coefficient on $D$. Sum squared coefficients after $r$ updates and average over the three starting axes. This gives the following exact table. Digits specify the three successive strengths. The last column is $`-3(m_8^+-m_8^-)/(16384\,(\tau^+-\tau^-)\prod_j a_j b_j)`$.

| $a$ | $b$ | $m_6^+-m_6^-$ | Scaled difference |
|---|---|---:|---:|
| 111 | 111 | 0 | 375 |
| 211 | 111 | 0 | 560 |
| 111 | 211 | 0 | 440 |
| 221 | 111 | 0 | 825 |
| 111 | 221 | 0 | 525 |
| 211 | 211 | 0 | 644 |

The first row sets the degree-six constant to zero. The six quadratic rows in the displayed basis have determinant $-18$. Solving gives $(0,0,19,80,20,3)$, proving the formula. The [integer recursion and rational elimination](glue.py) are part of this finite calculation. Independent numerical diagonalizations in the [transcript](glue.txt) serve as checks.

## 5. What an observer can measure

For all strengths one, let $x,y,z$ be the three squared dots, $s=x+y+z$, $p=x^2+y^2+z^2$, $r=xy+yz+zx$. The same reduction leaves only five columns through order eight. The first five moment rows of the [transcript](glue.txt) have determinant $-27/64$ in these columns. Alongside $m_2=24$ and $m_4=1536$ they give

$$
 m_6=136192-\tfrac{7168}{3}s,\qquad
 m_8=14895104-\tfrac{1789952}{3}s+139264p+
 \tfrac{622592}{3}r-2048000\tau .
$$

For the two triples above the predictions are

| Completion | $m_6$ | $m_8$ | $F_L(2)$ |
|---|---:|---:|---:|
| $\tau=1/8$ | 134400 | 14256640 | 0.22422321 |
| $\tau=-1/8$ | 134400 | 14768640 | 0.35652085 |

The finite delay avoids estimating an eighth derivative. Each unit bond is locally equivalent to twice swap minus identity. After a scalar shift its norm is two, so every energy gap is at most 24. At time two the rational cosine sum through degree 180 has error at most $48^{182}/182!<10^{-20}$ by the degree-181 Taylor bound. The script checks the shown rounding. The chosen delay separates these examples. Other strengths can require a different delay.

**An alternative with bond control.** If individual bonds can be isolated, evolving a bond of strength $a$ for $\pi/(4a)$ gives a swap conjugated on one site, up to phase. This transports a Bloch vector from right to left by the bond rotation and backwards by its transpose. Starting at $L$, take routes $3,1,2,1$ in order, alternating direction. The averaged sign product on return is

$$
 \tfrac13\mathrm{tr}(P_1P_2^tP_1P_3^t)
 =\tfrac13\big(4(2g_{12}g_{13}-g_{23})^2-1\big).
$$

To see the scalar part inside the square, set $q_1=1$ by a frame change and multiply $\bar q_2\bar q_3$. This gives $-1/3$ and $1$ for the two examples after taking the rotation trace divided by three. A closed itinerary of fewer than four complete routes uses at most two, whose averaged return was fixed by the patches. This minimality is restricted to such transport itineraries. The uninterrupted experiment above uses no selective bond control.

**Scope and precedents.** Rotated exchange interactions appear in [Kim and Zang's spin model](https://arxiv.org/abs/1507.03963). Projective Gram reconstruction has a broader treatment in [Chien and Waldron](https://arxiv.org/abs/1312.5393). The programme already used quaternion triples in R482, *Fixed*, and tree transport in R524, *Loops*. Here the physical data are local Hamiltonian coefficients, averaged initial curvatures and a free end return. The exact tests assume stable factors, timing and controls. Very weak bonds or nearly vanishing signed products can make the distinction arbitrarily small. No experiment on hardware or general priority claim is implied.
