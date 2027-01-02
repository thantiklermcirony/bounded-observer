# A shared speed geometry from one exchange

**R579 · A moving reference and the directional generators**  
[Matrix lemmas in Lean](Moving.lean) · [Compiler transcript](Moving-log.txt) · [Independent checks](moving.py) · [Output](moving.txt) · [Momentum-selective devices](Slopes.md)

A reference can take part in the motion being measured. It can keep exactly the same local statistics and end up correlated with the message. In two or more dimensions, a sufficiently local energy-conserving exchange still forces two **individually quadratic** propagation sectors to have the same quadratic form. An initial correlation can break the result. We give an example with ordinary massive Dirac matrices in three spatial directions.

## 1. Assumptions and conclusion

1. The momentum labels form a real vector space of finite dimension $d\ge2$. The record and the reference have finite complex internal spaces. At the endpoints their joint generator at one common label $p$ is
   $$
   T(p)=M\otimes I+I\otimes N+B(p)\otimes I+I\otimes D(p),
   $$
   with Hermitian matrices and real-linear $B,D$. No common spatial metric is given. The record and reference share a momentum parameter. A collision exchanging independent incoming momenta would require another model. Any common drift proportional to the identity may be removed. Species-dependent drift has to be resolved separately.
2. Two fixed nonempty record sectors $P,Q$ reduce every $B(v)$. On these sectors the respective squares of $B(v)$ are $q_P(v,v)I$ and $q_Q(v,v)I$, with **positive definite** forms. These forms may have different shapes, axes and scales. There can be additional sectors. No square law, invertibility or rest-gap assumption is made on the moving reference. The sector-wise hypothesis is substantial, for example it might be obtained separately by the [clock tests](../Draft-R578/Rates.md).
3. The exchange unitary $U$ for the tested transfer commutes with **each** total kinetic matrix $B(v)\otimes I+I\otimes D(v)$. Section 3 derives this from energy conservation for an on-site operation or a finite set of exact translations. A different unrestricted unitary chosen for each momentum need not do it.
4. One joint input $\rho\otimes\tau$ has its record supported in $P$. The output $\xi=U(\rho\otimes\tau)U^\dagger$ has its record supported in $Q$ and the same reference marginal $\tau$. Output correlations are unrestricted. A fresh independent input matters. Section 5 shows the consequence of changing it.

**Conclusion.** $q_P=q_Q$. The statement concerns a single successful transfer of support with probability one. Neither an inverse exchange, a measurement of the individual speeds, full-rank record states nor an uncorrelated output is required. It does not prove that such transfers exist. A connected graph of successful exchanges on sectors satisfying these premises propagates the same form through the graph. The equality does not fix the rest matrices or select the particle content.

## 2. The separating observable

Choose a $q_P$-orthonormal basis. In that basis diagonalize the real symmetric matrix of $q_Q$ by an orthogonal change of basis. This is a consequence of the two positive forms. Write $q_P(e_j,e_j)=1$ and $q_Q(e_j,e_j)=t_j$. On each of the two sectors, $B_i=B(e_i)$ and $B_j=B(e_j)$ anticommute for $i\ne j$ by polarizing the square. Put $D_i=D(e_i)$.

If the forms differ, choose $j$ with $t_j\ne1$ and any $i\ne j$. Write $[A,B]=AB-BA$ and define

$$
 X=[B_j,[B_j,B_i]]-4t_j B_i,\qquad
 Y=[D_j,[D_j,D_i]]-4t_j D_i .
$$

The total observable $Z=X\otimes I+I\otimes Y$ commutes with $U$. Indeed commutators of additive matrices split into the sum of their two commutators, and any polynomial in conserved matrices is conserved. Both $X,Y$ are Hermitian. In either sector the identity

$$
 [B_j,[B_j,B_i]]=4 q(e_j,e_j) B_i
$$

follows by expanding both brackets, moving $B_i$ past $B_j$ and replacing $B_j^2$ by its scalar. Thus $`X|_Q=0`$ and $`X^2|_P=16(1-t_j)^2 I`$.

Support of the output marginal in $Q$ puts the entire positive joint state in $Q\otimes\mathcal H_{\rm ref}$. For instance the squared Hilbert–Schmidt norm of $((I-Q)\otimes I)\sqrt{\xi}$ is zero. Consequently the output has zero expectation of $X$, $X^2$ and $X\otimes Y$ with the unused identities understood. The marginal return preserves both moments of $Y$. Conservation of $Z$ gives $\mathrm{tr}(\rho X)=0$. Independence at the input therefore gives zero input expectation of $X\otimes Y$ as well. Conservation of $Z^2$ now forces

$$
 16(1-t_j)^2=\mathrm{tr}(\rho X^2)=0 .
$$

This contradicts the choice of $j$. Returning the *marginal* is sufficient because the constructed signal vanishes on the entire destination sector. The scalar variance argument using the original kinetic generator would miss this point.

In fact the reference need only return the first two moments of the relevant $Y$ for each comparison. Input independence can be weakened to zero covariance of this particular pair $X,Y$. The argument works for finite-dimensional internal matrices with arbitrarily large reference motion.

## 3. Where simultaneous conservation comes from

An on-site exchange acts by the same internal unitary at each $p$. If $[T(p),U]=0$ at $d+1$ affinely independent settings, subtract one equation from the others. The differences span the kinetic directions, as required.

More generally suppose that in physical space the operation is a fixed finite sum of translations with internal coefficients. Its Fourier matrix is
$$
 U(p)=\sum_{r\in F} e^{i r\cdot p} U_r
$$
for distinct labels $r$ in the dual space. If $[T(p),U(p)]=0$ on an open patch, every $U_r$ separately commutes with every total kinetic generator. Fix an interior point $p_0$ and a direction $v$ for which the real frequencies $r\cdot v$ are distinct. Along the line $p_0+sv$ we have an exponential sum with degree-at-most-one polynomial coefficients. For the term indexed by $r$, apply the product of $(d/ds-i r'\cdot v)^2$ over $r'\ne r$. This annihilates every other term and acts invertibly on its degree-one coefficient space after removing the $r$ exponential. The coefficient of $s$ therefore vanishes for each term separately. Such $v$ span the space since one need only avoid finitely many hyperplanes. Hence every $U(p)$ commutes with the entire generator family, and the result applies even if just one $p$ actually performs the transfer.

This condition specifies the **whole operation** and the affine conserved energy. A continuous local Hamiltonian run for finite time can have infinitely many translations in its propagator. Finite interaction range of that Hamiltonian does not imply the finite-translation assumption here. Likewise a smooth choice of momentum-dependent gates on a punctured patch need not obey simultaneous conservation. [The companion study](Slopes.md) treats that weaker setting.

## 4. What if the input was already correlated?

Even for a correlated input the first moments of all the additive Lie polynomials are conserved whenever the reference marginal returns. In the same diagonal basis suppose the input has $\beta_i=\langle B_i\rangle\ne0$ for some $i$. Every nonzero mean functional has such an index since the basis spans the space. Conservation of the total linear generator gives the same $\beta_i$ at output. Conservation of the total double bracket gives $4\beta_i=4t_j\beta_i$ for **every** $j\ne i$. To compare the one remaining direction pick any $j\ne i$. The quintic identity on each sector is

$$
 [B_j,[B_i,[B_i,[B_j,B_i]]]]
 =16q(e_i,e_i)q(e_j,e_j) B_i .
$$

Indeed $[B_j,B_i]$ anticommutes with $B_i$. Applying the double bracket first with $B_i$ and then the remaining outer $B_j$ yields the formula. Its additive first moment fixes $t_i t_j=1$, hence $t_i=1$. Thus unequal speeds with a returned reference require vanishing first kinetic moments in **every** direction as well as initial correlations.

## 5. A fixed three-direction interaction defeating marginal return alone

Write $g(p)=m\Gamma_0+\sum_j p_j\Gamma_j$ with $\Gamma_0=Z\otimes I_2$, $\Gamma_j=X\otimes\sigma_j$ and the three Pauli matrices. Let the record have two four-state sectors $a,b$ with generators $a g$ and $b g$, $`0<a<b`$. Their squared speeds are $a^2$ and $b^2$ in every unit direction. The same ordinary Euclidean coordinates are used here to give a concrete example.

Take the reference to be a one-dimensional empty sector of energy zero and a populated sector $A\otimes B$ with generator $a g_A+b g_B$. Each factor has dimension four. Use the normalized pair
$$
 |\Omega\rangle=\tfrac12\mathrm{vec}(X\otimes iY).
$$
The matrix inside the vectorization is unitary and satisfies $\Gamma_k J+J\Gamma_k^{\mathsf T}=0$ for $J=X\otimes iY$ and all four indices. Thus the pair is maximally entangled and the sum of the two identical generators annihilates it at **all** momenta, including the mass term.

Use the following swaps of orthogonal four-state subspaces, with identity on the remainder. The label on the first factor denotes the system sector.

* Interchange $|a,v\rangle|\emptyset\rangle$ with a state in sector $b$ paired by $\Omega$ to reference $B$, carrying $v$ in reference $A$.
* Interchange the sector $a$ paired by $\Omega$ to reference $A$, carrying $v$ in reference $B$, with $|b,v\rangle|\emptyset\rangle$.

These maps act linearly for any spinor $v$. The paired part contributes zero energy, and the unpaired part has precisely the same generator before and after. Each of the four subspaces is invariant under the full generator. The resulting single involution commutes with $T(p)$ for every $p$. A fixed on-site interaction $\pi(I-U)/2$ for one unit of time implements the involution in the interaction picture.

At input use half weight on each of the two sector-$`a`$ subspaces above, with $v$ maximally mixed in each. At output the same holds in sector $b$. Both have the identical reference marginal
$$
 \tau=\tfrac12|\emptyset\rangle\langle\emptyset|
       \oplus \tfrac12 I_{16}/16.
$$
The record is maximally mixed inside its respective sector and has zero mean kinetic signal. The input is correlated with the reference whenever it is populated. For $a=1$, $b=2$ the speed-square changes from 1 to 4. The same involution runs backwards on the correlated output. Thus even a reversible, exact, two-way exchange can conceal the difference when its pre-existing correlations are omitted from the comparison. Supplying a fresh independent record is a materially different requirement.

## Checks and scope

[Moving.lean](Moving.lean) formalizes nine declarations. They cover commutation, additivity of the separating observable, the cubic and quintic sector identities, its square and the last moment comparison assuming the indicated linear-functional equalities. The physical assumptions, simultaneous diagonalization, support argument, finite translation reduction and explicit construction are written arguments. [The script](moving.py) verifies them on examples including the correlated exchange. No apparatus was run. No universal sector or interaction choice is inferred from these tests.
