# When two carriers have to agree

**Daniel John Murray · Bounded Observer · R340 · A conditional finite reconstruction**

[Guide](README.md) · [Error bounds](Accuracy.md) · [Tests](words.py) · [Formal component](Contact.lean)

Two systems meet. They can change together either before or after meeting. Does their interaction care which came first? In a specified finite setting, exact indifference to that order forces an entire shared table of returns. The systems are not assumed in advance to have the same dimension, spectrum, geometry or group of motions.

## 1. What the reader can actually ask

Let $A,B$ have finite dimensions $d,e\ge2$. The same labels $s$ name respective unitary operations $U_s,W_s$. A label may name one tick or a more general change. There are no relations required among the labels. Write $w$ for a word in these letters and their reversible inverses. The empty word is $1$. Products are in matrix order. Fix one unitary contact $V$ on the two carriers. On any matrix space use the normalized trace $\tau$ and norm $`\|M\|_2^2=\tau(M^\dagger M)`$.

For unitaries $L,M$ measure

```math
d(L,M)=\tfrac14\|LM-ML\|_2^2 .
```

Here $d(L,M)$ denotes a probability, distinguished by its arguments from the integer $d$. Start the carriers maximally mixed and a binary route in the plus superposition. Send one route through $LM$ and the other through $ML$, then count the minus outcome. This yields exactly the displayed probability. Each physical operation appears once on either route, so unknown **common** scalar phases cancel. Relative path phases still require calibration. Coherent alternatives, full mixed preparation and access to these operations are substantive requirements. Compare [Araújo, Costa and Brukner](https://arxiv.org/abs/1401.8127) on interference of gate orders. No assumption about an indefinite physical order of events is needed here.

All readings in the main theorem can use this one comparison.

* **Joint change.** $D(w,v)=d(V,U_w\otimes W_v)$. In particular $D(s,s)$ tests a common change before versus after the contact.
* **Self comparison.** Supply one spare identical carrier. For its swap $S_A$ and the tested carrier,
$$
2d(S_A,U_w\otimes I)=1-P_A(w),\qquad P_A(w)=|\tau_A(U_w)|^2 .
$$
Indeed conjugation by the swap moves the operation to the other copy. Expanding the norm gives the product of its normalized trace and its conjugate. The same construction reads $P_B$.
* **Contact strength.** With a spare A and a contact acting only on the original pair, let $s_A=d(S_A,V\otimes I_{A'})$ with factors placed accordingly. If $V_0=I_A\otimes\tau_A(V)$ is the component independent of A, put $`\kappa_A=\|V-V_0\|_2^2`$. Then $s_A=\kappa_A/2$. Swapping A to the spare leaves $V_0$ unchanged and moves the traceless part into an orthogonal space. This is an observable normalization. Require $s_A>0$.

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) gives a finite matrix realization for the appropriate loop weights. At that level the order comparison is a positive squared norm of a difference of journeys. Physical tensor copies, the chosen operations and a real instrument to sample this norm remain inputs.

## 2. A finite check that the changes mix all traceless directions

For A, choose any finite distribution of calibration words with probabilities $p_u$. Form the number

$$
F_A=\sum_{u,v}p_u p_v\left(d^2P_A(u^{-1}v)-1\right)^2.
$$

**Use the threshold $F_A<2$.** This is a sufficient certificate that conjugation by the letters on the complex space of traceless A matrices is irreducible. In plain terms, there is no proper nonzero linear set of traceless signals preserved by all the changes. This is stronger than irreducibility on state vectors. A failed threshold alone is inconclusive for a particular distribution.

To see it, put $n=d^2-1$ and denote that conjugation representation by $R_u$. Its ordinary trace is $`|\mathrm{Tr}\,U_u|^2-1`$, by diagonalizing $U_u$ and removing the identity direction. On matrices of size $n$ consider the average $\mathcal M(X)=\sum_u p_u R_u X R_u^\dagger$. As a linear operator its **unnormalized** squared Frobenius norm is $F_A$, by expanding the double sum. It fixes the identity and preserves the trace. The restriction to traceless $X$ thus has squared Frobenius norm $F_A-1$. If $F_A<2$ it has operator norm strictly below one. A common invariant proper subspace of the $R_u$ would give a nonzero fixed traceless matrix by subtracting the scalar part of its orthogonal projection. This is impossible. The words are built out of the letters, so the conclusion holds for the latter.

For a qubit one can use the twelve rotations obtained by combining the four Pauli conjugations and the three cyclic permutations of the axes. The former eliminate off-diagonal matrix entries in the three-coordinate representation. The latter equalize its diagonal, giving $F_A=1$. This argument uses familiar ideas from [Gross, Audenaert and Eisert on unitary designs](https://arxiv.org/abs/quant-ph/0611002). Exact design symmetry is more than the strict threshold requires.

## 3. One small carrier suffices to calibrate an accessible part of the other

**Theorem.** Suppose $D(s,s)=0$ for every generator, $s_A>0$ and $F_A<2$. For **all words** on the two sides,

$$
\boxed{\frac{D(w,v)}{s_A}=\frac{d^2}{d^2-1}\left(1-P_A(wv^{-1})\right).}
$$

In particular the contact sees the very same discrepancy if either side performs the word alone. The target B can contain hidden degrees of freedom. Its dimension must satisfy $e\ge d$.

**Argument.** A zero squared norm in a faithful trace is an exact operator identity. If $V$ commutes with every $U_s\otimes W_s$, it commutes with their products and inverses. Factor out the common change $U_v\otimes W_v$ on the right of $U_w\otimes W_v$. Unitary invariance gives $D(w,v)=D(wv^{-1},1)$. Factoring out $U_w\otimes W_w$ instead gives $D(w,v)=D(1,vw^{-1})$. [Contact.lean](Contact.lean) treats this group step. It uses no background time or distance.

View $V$ as a unit vector in the tensor product of the two matrix spaces with normalized trace inner products. Decompose it into scalar and traceless components on A. Let $T=V-V_0$. On the traceless space of A form the Gram operator $`G_A=\mathrm{Tr}_B |T\rangle\langle T|`$, the ordinary partial trace over an orthonormal basis of the **operator space** on B. It is positive with ordinary trace $\kappa_A$. Joint invariance implies $R_w G_A R_w^\dagger=G_A$. Its eigenspaces would be invariant, so $G_A=(\kappa_A/n)I$.

Conjugation changes only $T$ on this side. Consequently

```math
D(z,1)=\frac12(\kappa_A-\mathrm{Re}\,\mathrm{Tr}(R_z G_A)).
```

Insert the trace of $R_z$ above and divide by $s_A$ to obtain the formula. The component of $T$ scalar on B would give an invariant traceless A vector, which must vanish. Thus $T$ has matrix rank $n$ across the two traceless operator spaces. This requires $e^2-1\ge n$. In an orthonormal Hermitian basis on A, write $T=\sum_i F_i\otimes T_i$. The $T_i$ are mutually orthogonal of equal nonzero length. Since $R_w$ is real orthogonal in this basis, joint invariance says that the $T_i$ rotate under $W_w$ by exactly this same matrix. The target really has an accessible copy of the response, regardless of how large its other sectors are.

## 4. If both carriers pass

If the B operations have the analogous certificate $F_B<2$, the same argument with roles reversed gives $d=e$. Both one-sided scalar components except the common identity vanish and $s_A=s_B$. Thus

$$
P_A(w)=P_B(w)\qquad\text{for every word }w .
$$

This transfers **all normalized trace return probabilities**, including untested products and commutators. The complex trace phases and absolute energy origins need not agree. A common change of basis, a scalar phase per letter and a simultaneous complex conjugation can all escape this comparison. In dimensions above two no general identification of finite group representations up to only these possibilities is asserted.

A connected graph of such fully tested carriers inherits one dimension and return table by chaining edge equalities, provided the **same** labelled operations act at a vertex in every incident test. The [relay counterexample](Network.md) shows what goes wrong without the full condition.

## 5. What distance has appeared?

Under the one-sided hypotheses the calibrated reading

$$
\sqrt{\frac{d^2-1}{d^2}\frac{D(w,v)}{s_A}}=
\sqrt{1-|\tau_A(U_w U_v^\dagger)|^2}
$$

is the trace distance between the two pure rays represented by the normalized vectors $U_w,U_v$ in operator space. It is a bi-invariant distance on the represented operations modulo phase, and a pseudometric on command names. This follows by diagonalizing the difference of the two rank-one projections in their span. The experiment compares operations directly without coordinates on a spatial stage.

In a differentiable family through identity with Hermitian tangent $H(x)$ linear in $x$, the squared distance at small displacement $tx$ is

$$
t^2[\tau_A(H(x)^2)-\tau_A(H(x))^2]+o(t^2).
$$

Expand the component of the unitary orthogonal to the identity to first order and square its norm. This is an operational quadratic form. It can be degenerate. In a two-level signal it is precisely the square of the centered splitting. An ordinary higher-dimensional signal can have several splittings with the same variance. [The exchange algebra](Exchange.md) and [the clock result](Clock.md) specify what extra structure travels with the comparison.

The continuum conclusion needs jointly respected changes on the relevant curves or a justified continuation from the generators. Discrete words alone allow frequency aliases. Only relative timing enters. There is no derivation of space, particle content or a universal time standard from the fact that two objects interact.
