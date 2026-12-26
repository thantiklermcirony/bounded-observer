# Four matching limits constrain a nonlinear action

**Daniel John Murray · The Bounded Observer · R212 · 26 December 2026 · Analytical draft**

[Guide](README.md) · [Physical inputs](Energy.md) · [The surviving four-form](Context.md)

R211 recovered how observed scalar experiments transform under assumptions on a quantum vacuum and their energy costs. Here we ask how much freedom is left in a local action if the same four directional bounds hold for **every background and every field polarization**. This paper uses a classical first-derivative Lagrangian. The R211 quantum assumptions do not imply this description.

## 1 · Precise hypotheses

Let $V$ be a real four-dimensional translation space with a fixed volume convention and $W$ a finite-dimensional real space of field components of positive dimension. Work locally in a field chart. Let $L(\phi,A)$ be a smooth real density in these units, for all first derivatives $A:V\to W$ at the chosen value $\phi$. Write $`(a\otimes p)x=a\,p(x)`$. The quadratic principal symbol is

$$
Q_A(p,q)[a,b]=\tfrac12\big(D^2 L[a\otimes p,b\otimes q]+D^2L[a\otimes q,b\otimes p]\big)
$$

where derivatives are with respect to $A$. It is symmetric in both pairs of labels. Inequalities are in the sense of real symmetric forms on $W$.

Choose a basis $u_1,\ldots,u_4$ of $V$, forms $\ell_i$ with $\ell_i(u_i)=0$, $\ell_i(u_j)>0$ for $i\ne j$, and a time form $\tau$ with $\tau(u_i)>0$. They are fixed through the field chart. **No inner product on $V$ is given.** Require for all gradients and field values

$$
 Q_A(\tau,\tau)>0,\qquad
 Q_A(\ell_i,\ell_i)\ge0,\qquad
 Q_A(p,p)\le0\quad\text{whenever }p(u_i)=0. \tag{1}
$$

These inequalities express a front bound and nonnegative energy for short disturbances in a specified sense. [Energy](Energy.md) gives the interpretation. Each direction involves an entire hyperplane of tests.

For each fixed $\phi$ also require the canonical fluxes

$$
T_i(A)=D L(A)[A(u_i)\otimes\tau]-\tau(u_i)L(A) \tag{2}
$$

to be bounded below over all $A$. The bound can depend on $\phi,i$. This concerns a particular local density. Integrated energy alone need not control changes by total derivatives.

## 2 · What remains

There is a single Lorentzian form $g$ on **covectors**, fixed by the contact data up to scale. Normalize $g(\tau,\tau)=1$. In any oriented unit-volume basis $e_\mu$ with dual basis $\theta^\mu$, put $A_\mu=A(e_\mu)$ and $g^{\mu\nu}=g(\theta^\mu,\theta^\nu)$. Then exactly the following form remains

$$
\boxed{
L(\phi,A)=\tfrac12\sum_{\mu,\nu} g^{\mu\nu} H_\phi(A_\mu,A_\nu)
-U(\phi)+\omega_\phi(A_0,A_1,A_2,A_3).
} \tag{3}
$$

Here $H_\phi$ is a smooth positive-definite target metric. The potential $U$ is arbitrary at this level. The final coefficient is an alternating target four-form, expressed in the fixed volume convention. No dependence of $H$ on the gradient $A$ is allowed. If there are fewer than four scalar components the last term is identically zero. Its effect on dynamics is discussed in [Context](Context.md).

Conversely (3) with any such target data obeys (1)–(2) for the contact geometry derived below. A bound uniform also in $\phi$ would require a lower bound on $U$. This classification treats a particular class of classical actions. Higher derivatives, constraints and gauge redundancies are outside its scope.

## 3 · From directional signs to one kinetic tensor

Hold $A,\phi$ fixed. The opposite signs at $\ell_i$ give $Q(\ell_i,\ell_i)=0$. For $p(u_i)=0$, the quadratic form $Q(\ell_i+t p,\ell_i+t p)$ is nonpositive for both signs of $t$. Test on each field polarization and use polarization again to get $Q(\ell_i,p)=0$. Hence

$$
Q(\ell_i,p)=B_i p(u_i)
$$

for symmetric matrices $B_i$. For $i\ne j$, $B_i\ell_j(u_i)=B_j\ell_i(u_j)$. Therefore either all $B_i$ vanish or they are positive multiples of one matrix. They cannot all vanish. If they did, for any $i$ we could subtract a multiple of $\ell_j$, $j\ne i$, from $\tau$ to make it vanish at $u_i$ without changing $Q(\tau,\tau)>0$. This contradicts (1).

A relation $\sum c_i\ell_i=0$ implies $\sum c_i B_i p(u_i)=0$ for every $p$. Testing on the dual basis of the $u_i$ kills the coefficients individually. Thus the $\ell_i$ themselves form a basis. It follows that

$$
Q_A(p,q)=g(p,q)H(\phi,A),\qquad
H(\phi,A)=Q_A(\tau,\tau)>0,\qquad g(\ell_i,p)=b_i p(u_i).
$$

The nonzero $b_i$ have one sign and ratios fixed by the original pair readings. The time normalization fixes their common multiplier independent of $A,\phi$. Nondegeneracy of $g$ follows since it sends one basis to nonzero multiples of the other. The sign on a codimension-one hyperplane allows at most one positive eigenvalue. The time test gives exactly one. All null $\ell_i$ have the same time orientation since $g(\ell_i,\tau)=b_i\tau(u_i)$ have one sign. Distinct null vectors of the same orientation pair positively. Thus $b_i>0$. In particular the inverse form on vectors maps $u_i$ to $\ell_i/b_i$. This is the same geometric prescription as in R211.

## 4 · Why the metric on fields cannot depend on their gradients

Use a diagonal basis of covectors for $g$. Write $T(ai,bj,ck)$ for the fully symmetric third derivative evaluated on three changes of the indicated field and spacetime labels. For different spacetime indices $i,j$, differentiation gives

$$
T(ai,bj,ck)=-T(aj,bi,ck),\qquad
T(ai,bi,cj)=g^{ii}D_{cj}H(a,b).
$$

On the second left side interchange the last two pairs, apply the first identity and permute again. This gives $D_{cj}H(a,b)=-D_{bj}H(a,c)$. The tensor on the right in the second display is symmetric in the first two field slots and antisymmetric in the last two. Cycling the transpositions returns its negative. It vanishes. For every $j$ we can choose $i\ne j$, so $H$ depends only on $\phi$. [Kinetic.lean](Kinetic.lean) checks this step.

## 5 · What could the wave equation have missed?

Let $K$ be the kinetic term of (3), $U=-L(\phi,0)$ and $R=L-K+U$. Then $R(0)=0$ and $D^2R[a\otimes p,a\otimes p]=0$ for all rank-one changes. Consequently $R$ is affine on every rank-one line. In any basis it is separately affine in each of four columns, hence a sum of terms multilinear in distinct subsets of these columns. This follows by splitting each column into its zero value and the linear increment, in succession. In particular $R$ is a polynomial of degree at most four even though $L$ was only assumed smooth.

Fix $i$, write $b=A(u_i)$ and consider $A_t=A+t b\otimes\ell_i$. Then $A_t(u_i)=b$. The kinetic contribution to (2) is constant in $t$. Its derivative is

$$
g(\tau,\ell_i)H(b,b)-\tau(u_i)b_i H(b,b)=0 .
$$

For the residual, the directions $b\otimes\tau$ and $b\otimes\ell_i$ have the **same field vector**. Every linear combination is rank at most one. The mixed Hessian on this pair therefore vanishes. Thus $D R(A_t)[b\otimes\tau]$ is constant while $R(A_t)$ is affine. The slope of the whole flux is $-\tau(u_i)D R(A)[A(u_i)\otimes\ell_i]$. Its lower bound for both signs of arbitrarily large $t$ forces

$$
D R(A)[A\circ(u_i\otimes\ell_i)]=0\quad\text{for every }A,i. \tag{4}
$$

Each flux was used only on its own family of lines. In fact a lower bound separately on each such line suffices.

## 6 · One dilation eliminates degrees one, two and three

Sum (4) and let $D=\sum_i u_i\otimes\ell_i$ on $V$. Its trace is zero. In the basis $u_i$ it is the matrix with rows $\ell_i(u_j)$. Multiplying its rows by $1/b_i$ gives the Gram matrix of the inverse Lorentz form. Thus $D$ is a positive diagonal matrix times a symmetric Lorentz matrix. Conjugating by the square root of the diagonal matrix shows it is similar to a symmetric congruence of the latter. It has a real eigenbasis and one positive and three strictly negative eigenvalues.

Equation (4) gives $R(A\exp(tD))=R(A)$ by differentiating along the orbit. In an eigenbasis each multilinear term scales by the exponential of the sum of the eigenvalues of its selected columns times $t$. The decomposition by column subsets is unique by the splitting above. Every nonempty proper subset has a nonzero sum. A subset missing the positive eigenvalue has strictly negative sum and a proper subset containing it has positive sum by taking the complement. The [finite sum lemma](Kinetic.lean) verifies this argument. Therefore only the four-column term survives after removing the constant.

This term vanishes with any two equal columns. Indeed varying two columns linearly in the same target direction is rank one, so the coefficient of the square of that variation must vanish. By multilinearity the term is alternating. This proves (3), with its coefficient smooth in $\phi$ by evaluating at fixed column choices.

## 7 · Converse

The alternating term has zero second variation along every rank-one line. Its full contribution to the canonical stress vanishes since replacing a single column in an alternating product by $A(u)$ and summing with weights given by any form $\alpha$ yields $\alpha(u)$ times that product. Hence (1) follows from $Q=gH$, with the null hyperplane nonpositive, and only the kinetic and potential energies enter (2).

Use orthonormal spacetime coordinates with $\tau$ the unit time form. In these coordinates $u_i=\tau(u_i)(1,n_i)$ for a unit spatial $n_i$. Complete $n_i$ to an orthonormal spatial basis $n_i,v,w$. The flux divided by $\tau(u_i)$ is

```math
\tfrac12\|A_0+A(n_i)\|_H^2+\tfrac12\|A(v)\|_H^2+
\tfrac12\|A(w)\|_H^2+U(\phi).
```

This proves the lower bound, attained at zero gradient. The converse is exact. There is no selection here of the number of fields, the target metric, the potential or a preferred four-form. The four contacts constrain the *form* of the local derivative law while leaving a real family of theories.
