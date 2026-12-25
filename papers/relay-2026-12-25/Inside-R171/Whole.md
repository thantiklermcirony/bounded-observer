# When mixing the whole fields would forbid interactions

**R171 · Scope of the exchange premise** · [Guide](README.md) · [Exact examples](whole.py) · [Results](whole.txt)

Holding the field values fixed while comparing derivative loads leaves room for interactions. A much stronger demand would be that the **same reversible operation mixes the underlying fields themselves** at arbitrary nearby values. Even an infinitesimal version of the desired mixing at one vacuum has severe consequences if the operation is an exact energy symmetry on a neighborhood.

## 1. A local rigidity result

Take a smooth target manifold $N$ of scalar values, a positive definite metric $g$ on it, a potential $U$ and a vacuum $o$ with $dU(o)=0$. In each of three independent copies the homogeneous energy is

$$
 H(u,p)=U(u)+\tfrac12 g_u^{-1}(p,p).
$$

Here $p$ is a covector and spatial gradients are zero. Every such input has zero spatial momentum, including those with $p\ne0$. Use the product target $N^3$ with metric $G=g\oplus g\oplus g$ and total potential $V=\sum_a U(u_a)$.

Assume a smooth local diffeomorphism $\Psi$ fixing $(o,o,o)$, acting pointwise on fields with no explicit dependence on the spatial coordinates. For $y=\Psi(u)$ and $A=D\Psi_u$, take the transformed momentum to be $A^{-T}(p+\alpha)$, allowing a translation independent of $p$. The translation may depend on gradients when they are present. Require energy equality on all nearby homogeneous configurations and an open set of momenta at each configuration. At the vacuum require

$$
 D\Psi=M\otimes I,\qquad M=\tfrac23\mathbf 1\mathbf 1^T-I_3,\qquad \mathbf 1=(1,1,1)^T.
$$

This is an orthogonal involution fixing the common copy direction. The result does not need $\Psi$ to be assumed involutive.

**Conclusion.** The metric of field values is locally flat. In its flat coordinates the potential is at most quadratic. This concerns curvature of $N$, independently of curvature of physical space.

**Proof.** Compare the terms quadratic, linear and constant in $p$. They give, respectively,

$$
 A^T G_y A=G_u,\qquad \alpha(u,0)=0,\qquad V(\Psi(u))=V(u).
$$

Thus $\Psi$ is a local isometry. It preserves the Levi-Civita connection by uniqueness of the torsion-free metric connection. In particular, along any path from the vacuum its differential intertwines parallel transports in the domain and image. Product parallel transport is block diagonal. Consequently for each output factor $a$ and input factor $b$,

```math
 A_{ab}=P^{\rm out}_a\, M_{ab} I \,(P^{\rm in}_b)^{-1}.
```

Every block stays invertible since every $M_{ab}$ is nonzero. Continuity alone also gives this in a sufficiently small neighborhood.

Take vectors in distinct input factors $b,c$. Their product curvature operator vanishes. An isometry preserves that operator, so for every third input vector supported in factor $d$ we get, in output factor $a$,

$$
 R_{y_a}(A_{ab}X,A_{ac}Y)A_{ad}Z=0.
$$

All three arguments can be arbitrary by block invertibility. The image contains a product neighborhood, proving local flatness. For example if $R(e_1,e_2)e_2=e_1$ at the vacuum, the factors $a=b=1,c=d=2$ would give $-4e_1/27$ where zero is required.

On a small simply connected patch, flatness gives a parallel orthonormal frame. Its vector fields commute by zero torsion, giving flat coordinates centered at $o$. In these coordinates parallel transport is the identity and $\Psi$ is precisely $M\otimes I$. Take the mixed second derivative of $V(Mu)=V(u)$ in copies one and two. With $S=D^2U$, this reads

$$
 -2S(y_1)-2S(y_2)+4S(y_3)=0.
$$

The three output values vary independently, forcing $S$ constant. The vacuum condition removes the linear term. Conversely every such quadratic and flat metric admit this exchange. A change of coordinates can obscure the conclusion. In one field the chart $z=u/(1-u)$ makes $g=(dz/du)^2$ and $U=z^2/2$ look nonlinear. The conjugated mixing in $u$ passes exactly.

## 2. The first interaction that fails

For a flat one-component target, add $\lambda u^4$ to the quadratic potential. Apply the operation to $(a,0,0)$ with zero momenta. The output is $(-a/3,2a/3,2a/3)$. The kinetic and quadratic parts obey the exchange but

$$
 \Delta V=-\tfrac{16}{27}\lambda a^4.
$$

At fixed field values even an arbitrary potential cancels from a comparison of derivative costs at those same values. The quartic therefore distinguishes the two demands even on an arbitrarily small neighborhood.

**A scale-dependent check.** If the metric is already flat and the operation is the stated linear mixer, one occupied input suffices to test the residual $W=U-U(0)-D^2U(0)[u,u]/2$. Suppose the absolute potential change of $(u,0,0)$ is bounded by $\epsilon |u|^p$ throughout a ball for $p>2$. Then

$$
 |W(u)|\le \frac{\epsilon |u|^p}{1-3^{-p}-2(2/3)^p}.
$$

Indeed $W(u)$ differs from $W(-u/3)+2W(2u/3)$ by at most that error. Iterate. The errors sum geometrically and the leaves vanish because their squared lengths sum to $|u|^2$, their maximum length tends to zero and $W(v)=o(|v|^2)$. The quartic example saturates the bound for $p=4$. Absolute errors independent of amplitude would not support the iteration.

## 3. A four-form and the role of canonical momentum

Now allow three spatial derivatives $X_i$ and a target four-form $B$. In product notation put $`\mathcal B=\sum_a \pi_a^* B`$ for the three projections. For any four-form $L$ write $`C_L(X)=L(\,\cdot\,,X_1,X_2,X_3)`$. The energy is

$$
 V(u)+\tfrac12\sum_i G(X_i,X_i)+
 \tfrac12 G^{-1}(p-C_{\mathcal B}(X),p-C_{\mathcal B}(X)).
$$

Homogeneous tests alone say nothing about $B$. Add equality on all small local gradient data with $p=C_{\mathcal B}(X)$. These are still rest inputs **in each copy** since the alternating form vanishes on a repeated argument. The new gradients are $A X_i$. The first two energy terms are already preserved. Positivity therefore forces the final shifted kinetic term to vanish. This determines the whole translation on these jets,

```math
 \alpha=C_{\Delta}(X),\qquad \Delta=\Psi^*\mathcal B-\mathcal B.
```

An arbitrary algebraic translation of this kind can always repair the pointwise energy. To implement a **canonical** map require preservation of the field symplectic form on general nearby configurations, using compactly supported variations and no boundary degrees of freedom. The induced change in the integrated canonical one-form is

```math
 \mathcal A(h)=\int \Delta(h,X_1,X_2,X_3)\,d^3x.
```

Its exterior derivative on variations $h,l$ is the integral of $d\Delta(h,l,X_1,X_2,X_3)$. This follows by differentiating both variations, integrating the spatial derivatives by parts and using antisymmetry to cancel mixed second derivatives. Thus canonicality requires $d\Delta=0$. In fact the two variations can be localized and the three gradient columns freely prescribed at a point, so a nonzero coefficient cannot be invisible to all tests.

It follows that $`\Psi^*d\mathcal B=d\mathcal B`$. Put the first two arguments of this identity in different input copies. The right side is zero. Choose the remaining three arguments to be mapped wholly into output copy $a$ using $A^{-1}$. In that copy the first two slots can independently take any values since both blocks are invertible. Hence $dB=0$ locally.

Conversely a closed $B$ allows exactly the translation above and makes it canonical. It can still change the momentum convention. Closed forms are locally exact and no claim follows about global topological effects. For a concrete obstruction take $`B=u^5\,du^1\wedge du^2\wedge du^3\wedge du^4`$ in five target coordinates. The unit volume form $dB$ evaluated after mixing on basis vectors from copies $(1,1,1,1,2)$ gives $2/27$ instead of zero.

## 4. What the comparison can establish

A universal canonical symmetry of the complete configurations would eliminate target curvature, higher potentials and the local force from the four-form in this scalar class. This is a stringent extra hypothesis. The narrower comparison with undifferentiated fields fixed need carry no such implication. A real device could also have its own modes, a nonlocal transformation or work costs excluded here. Whether a physical observer can implement the narrower operation remains an independent question.

[The replay](whole.txt) checks the mixed coefficients, the quartic deficit, the momentum shift in a constant-form example and 27 nonlinear-chart comparisons. The geometric and variational proofs are written arguments. No experimental or formal verification is claimed.
