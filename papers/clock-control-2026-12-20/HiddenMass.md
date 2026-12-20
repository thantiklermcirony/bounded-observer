# The exact clocks that finite collisions can miss

[Construction](Realize.md) · [Mass bundles and obstruction](OnShell.md) · [Smooth alternative](Reversal.md) · [Algebra](Balances.lean) · [Checks](Realize.txt)

A clock that advances by the same amount for every second carried by one particle species can be invisible in *every* exact comparison of straight paths. How many such freedoms are there? The answer depends on the relations among the masses. A uniform error requirement removes the extra freedom.

## 1. Classification

**[P]** Use at least three spatial coordinates, the supplied Minkowski form $\eta$ with signs $(+,-,\ldots,-)$ and a neutral unit mass as the mass standard. For each species $s$ allow every future momentum $p$ on $p^2=m_s^2$. Along $\ell p$ it carries $(p,q_s)$ with integer charge $q_s$ and costs $\ell f_s(p)$ for arbitrary positive real $\ell$. The frozen rate on the unit shell is continuous. Use every exact finite comparison in [Realize](Realize.md), including unrestricted integer multiplicities and all equal-load switches. This is a large ideal kinematic class. Additional species counts or restrictions on which reactions can occur change it.

Every finite comparison cancels **if and only if** the rates on the available shells have the form

$$
 \boxed{f_s(p)=\tfrac12 h(p,p)+q_s A(p)+m_s D(m_s)} . \tag{1}
$$

Here $h$ is one real symmetric bilinear form, $A$ is a real covector and $D$ is a single additive function on the real numbers with $D(xy)=xD(y)+yD(x)$. Such a function is called a field derivation. The last term means $D(m_s)$ per unit proper time. The derivation is a mathematical description of the possible offsets. There is no claim that a detector computes a discontinuous real function. On each fixed species the extra rate is simply constant.

**Consequences.** $D$ kills rational and algebraic numbers. It kills 1 by the product rule, then rational numbers by additivity. Apply it to the minimal polynomial of a real algebraic number. The derivative of the polynomial at the root is nonzero in characteristic zero. Thus the ordinary quadratic and charge terms suffice for **every algebraic mass ratio**. This includes the cases treated constructively in [OnShell](OnShell.md) and, for example, a mass whose cube is two. No rational approximation to an unknown physical mass establishes this condition.

For a finite list of massive species the number of independent additional proper-time offsets equals the largest number of algebraically independent masses in the list, in units of the neutral standard. Assign arbitrary values on a maximal independent sublist and extend by the product and quotient rules and implicit differentiation of the remaining algebraic relations. Extend further to the reals by the same procedure on a transcendence basis. The finite construction is detailed in [OnShell, section 4](OnShell.md). Conversely the sublist fixes all the other values. For example if $m_2=m_1^2$ then $D(m_2)=2m_1D(m_1)$. These offsets are distinguishable as functions from the ordinary terms. The neutral shell fixes the quadratic form and a covector constant on an entire positive massive shell must be zero. A null shell has no extra term. Zero or dependent charge labels may make the coefficient $A$ itself unidentifiable.

## 2. Proof

The neutral unit shell determines one quadratic by the integer-bundle and density argument in [OnShell, section 2](OnShell.md). Subtract this form from all rates. It cancels by momentum balance. By [Realize, section 3](Realize.md), the remaining rates can be written $F(p,q_s)(p)$ with $F$ additive into covectors. Extend $F$ over the rationals to all real momentum labels and rational charge by a basis. Split off $q_s A$ by additivity. We need to classify an additive map into covectors $U$ such that

$$
 U(p)(p)=0\quad\text{for all future }p^2=1.
$$

Write $U(p)(p)=\sum_{ij}p_i U_{ij}(p_j)$ in coordinate notation. The $U_{ij}$ are additive functions of real arguments with no regularity assumed. Average the expression over independent signs on spatial components at fixed time $a>0$. Weighting by one or two signs isolates each off-diagonal pair.

For spatial $i\ne j$ we have $x U_{ij}(y)+y U_{ji}(x)=0$ for arbitrary $x,y$ by choosing the time to fit. For a time-space pair we have $a U_{0j}(y)+y U_{j0}(a)=0$ whenever $a^2>1+y^2$, filling the leftover square in another spatial direction. For any two nonzero $y$ choose one large enough $a$. The ratio $U_{0j}(y)/y$ is constant. The companion relation then holds for $a>1$, hence for all arguments by additivity. Every off-diagonal pair therefore drops out of the scalar for arbitrary $p$.

For the diagonal terms choose $a=5/4$ and spatial radius $r=3/4$. We have $U_{00}(1)=0$ at rest. Using a single spatial component $r$ proves $U_{ii}(1)=0$ for every spatial $i$ by rational linearity. The quantities $xU_{ii}(x)$ are the same for all spatial slots when $`|x|<r`$. To see this, put $x$ in either of two slots and put the same remainder $\sqrt{r^2-x^2}$ in a third slot. Subtract the two unit-shell equations and extend by rational scaling. Call the common spatial function $U_{ii}=V$.

Define $T(x^2)=x V(x)$. This is well defined because $V$ is odd. For $`x^2+y^2<r^2`$, compare the two spatial components $x,y$ to one component $\sqrt{x^2+y^2}$, keeping the same filler in the third slot. We get $T(x^2+y^2)=T(x^2)+T(y^2)$. Rational scaling removes the bound, and odd extension gives additivity on the line. Expand the square of $x+y$,

$$
 2T(xy)=x V(y)+y V(x).
$$

Taking $y=1$ shows $V=2T$ since $V(1)=0$. Therefore $T$ is a derivation. The unit-shell condition at time $a\ge1$ gives $aU_{00}(a)=-T(a^2-1)=-2aT(a)$. Extend by additivity. For any $p$ the diagonal contribution is now $-T(p^2)$. Put $D=-2T$ to obtain (1). The product and scalar steps are checked in [Balances.lean](Balances.lean). Related additive-function methods are discussed by [Gselmann, Kiss and Vincze](https://arxiv.org/abs/1709.03038).

Conversely the last term equals $\eta(Dp,p)$ with $D$ applied coordinate by coordinate. The additive reassignment $p\mapsto\eta(Dp,\cdot)$ preserves every integer balance, so its total phase is zero by [Realize, equation (3)](Realize.md). This proves the exact classification.

A [varying-load test](Drift.md) uses the mass ratios themselves to tell which of these exact freedoms can survive as the surroundings change.

## 3. Finite precision changes the result

**[P]** Under the uniform bound of [Realize, section 4](Realize.md), the factorization is bilinear over the reals and the extra offsets vanish for all masses. There is a shorter argument for a fixed species. Work after subtracting the common neutral quadratic. If needed use the following directly on the original rates and retain that subtraction explicitly. Replacing $N$ co-moving particles of mass $m$ by the nearest integer to $Nm$ unit neutrals leaves an energy mismatch of at most half a mass unit in their rest frame. The phase offset grows like $N$. This comparison alone would leave charge unmatched.

Instead use the same signed replacement on a triangle with two forward unit-proper-time displacements $u=(5/4,3/4)$, $v=(5/4,-3/4)$, and the direct $u+v$. Add zeros for the other coordinates. Take broken minus direct for the species, reversing the signs for neutrals. Charge balances exactly. At each vertex only a residual proportional to $Nm-\mathrm{round}(Nm)$ remains. With origin at launch and coordinate maximum norms, $R=5/2$ and the three load residual norms are $3/4,3/2,3/4$ times the absolute rounding residual. Thus $D_{\rm cost}\le15/4$. The charge term telescopes. The universal quadratic contributes a known amount proportional to the same rounding residual. After subtracting it the remaining phase is

$$
 N D(m)(1+1-5/2)=-N D(m)/2.
$$

If the remaining tolerable phase per unit imbalance is $K$, the inferred offset satisfies $|D(m)|\le15 K/(2N)$. Additional measurement errors must be added before dividing by $N/2$. For a single neutral-calibrated real bilinear term its bound is absorbed into $K$ by the triangle inequality. This rules out any nonzero offset in the uniform limit. Even restricting to near matches with **absolute** mismatch tending to zero suffices if arbitrarily accurate rational matches are accessible. For irrational $m$, the pigeonhole principle applied to the fractional parts of $0,m,\ldots,Lm$ gives a nonzero $N\le L$ within $1/L$ of an integer multiple in the sense $|Nm-k|\le1/L$, with unbounded such $N$ as $L$ increases.

This is a cost bound for a proposed experiment. High occupation, loss of overlap, field energy, reaction products or a vanishing conversion amplitude could invalidate the uniform access assumption. Nothing here measures the arithmetic type of a physical constant. A smooth common reassignment of momentum across collisions as in [Reversal](Reversal.md) is a second, independent way to remove the ambiguity. Both conditions require more than exact vertex conservation.
