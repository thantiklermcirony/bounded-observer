# What if the receiver keeps intervening?

**R168 · A limit on observation during reversed motion**

[Overview](README.md) · [Notation and budgets](Front.md) · [Lean steps](Echo.lean) · [Matrix replay](propagate.py)

The fastest example in [Front](Front.md) orders different reflectors along the route. At the other extreme, the same balanced evolution repeated twice can undo the part of the motion which was most reliable. We give a bound for exact reverse pairs even when a receiver intervenes between the two halves. The proof needs a local implementation of the reduced step. We first give a bound without that assumption for a fixed step observed only at the end.

## 1. No interventions

For a fixed self-adjoint contraction $Q$ moving support by at most one layer, let $S_n$ sum $n$ independent fair signs. Define the Chebyshev polynomials by $T_j(\cos x)=\cos(jx)$. The scalar identity $(\cos x)^n=\mathbb E\cos(S_n x)$ gives

```math
Q^n=\mathbb E\, T_{|S_n|}(Q).
```

Each polynomial in the sum has norm at most one and range at most its degree. The sender difference annihilates all terms of degree less than $d$. Thus the bias is at most

$$
K\Pr(|S_n|\ge d)\le 2K e^{-d^2/(2n)}.
$$

Use $\mathbb E e^{sS_n}=(\cosh s)^n\le e^{ns^2/2}$ and optimize. This is the classical [Carne method](https://www.normalesup.org/~rpeyre/pro/research/carne.pdf) applied to observable layers. It includes spectrum reaching $-1$. A stationary unitary channel is generally not self-adjoint. The distinction matters in [Carrier](Carrier.md).

## 2. A local reader between successive steps

Keep the real observable Hilbert space and costs of [Front](Front.md). Assume a full-rank product reference over sites including local memory. Enlarge the receiver region by one layer for the analysis. The distance becomes $d'=\max(0,d-1)$. The reader operations stay in the original region.

Suppose the backwards evolution applies $Q$ and then its Hilbert adjoint $`Q^*`$ with a local control $M$ between. They can be the same map if balanced. Impose the following implementation hypothesis for each pair.

* Enlarge the sites by ancillary systems with a product reference. $J$ tensors an observable with ancillary identity. Its adjoint $`J^*`$ averages out the ancillas in their reference state.
* An orthogonal motion $U$ on enlarged observables and its inverse both expand support by at most one layer. One realization is conjugation by a unitary preserving the joint reference with locality in both directions. Use $`Q=J^*UJ`$ and a fresh reference for each reduced step. The reverse is the corresponding reduced adjoint.
* For a reader control $M$ of norm at most one, its extension $L$ to the enlarged space has norm at most one, acts on the original reader only and commutes with $`JJ^*`$. Require $LJ=JM$. These properties hold for a local reference-preserving quantum channel extended by identity. One can divide by an upper norm bound valid on the extended space and include the bound in $C$.
* The map $`D=J^*U^* L UJ`$ acts on the enlarged receiver region only. In the unitary implementation this follows by conjugating each local control Kraus operator through one step and then averaging the ancillas.

The assumptions include a finite random choice of local unitaries which individually preserve the same product reference and are causal both ways. Use a weighted direct sum of copies of the observable space, with $J$ the constant tuple, $U$ block diagonal and $L$ the same control in each summand. The map $D$ averages the conjugated local maps. Here the branch is unobserved and resampled independently. Correlated selections that persist must be part of the model, including any record available to the reader.

Put $`F=(I-JJ^*)UJ`$. Orthogonality and the control identities give

```math
\|Qx\|^2+\|Fx\|^2=\|x\|^2,\qquad P=Q^* M Q=D-F^*L F.
\tag{1}
```

Split $UJ=JQ+F$ and use the two orthogonal subspaces preserved by $L$. The product reference makes $D$ block diagonal in distance layers because conditional averaging beyond each layer acts on disjoint sites. Thus $D$ commutes with $W=e^{\theta N}$. The enlarged layers for $F$ include the ancillary systems at each site. $F$ has only three block diagonals because both $U$ and $`U^*`$ are local and $`J,J^*`$ preserve the layers.

## 3. Information left in the discarded systems

For any three-diagonal map $F$ of norm at most one between the graded spaces,

```math
\|W F W^{-1}-F\|\le e^\theta-1=:\delta ,
\qquad \|W^{-1}F W-F\|\le\delta .
```

Each weight uses the corresponding space. Apply the same sign changes as in [Front](Front.md) to isolate the off-diagonal sum and difference. Both have norm at most one. Their coefficients are $\cosh\theta-1$ and $\pm\sinh\theta$. No self-adjointness of $F$ is needed.

For unit vectors $x,y$ put $`f=\|Fx\|`$, $`g=\|Fy\|`$. Before tilting,

$$
\langle y,Px\rangle\le\sqrt{(1-f^2)(1-g^2)}\le1-(f^2+g^2)/2.
$$

In (1) only the term containing $F$ can change upon tilting. Each of its factors applied to a unit vector changes by at most $\delta$. Hence

$$
\langle y,WPW^{-1}x\rangle
\le1-\tfrac12(f^2+g^2)+\delta(f+g)+\delta^2
\le1+2\delta^2.
\tag{2}
$$

[Echo.lean](Echo.lean) checks the orthogonal splitting, insertion, slack, perturbation bound and final quadratic estimate. The implementation and support arguments are separate.

Combine $m$ such pairs, allowing the forward map and the reader to change each time. Controls between pairs have the usual weighted bound. Then

```math
\eta\le KC\,e^{-d'\theta}[1+2(e^\theta-1)^2]^m.
\tag{3}
```

A single unpaired range-one end step costs at most $e^\theta$ and can be handled by reducing $d'$ by one. For $0\le\theta\le1$ use $e^\theta-1\le2\theta$. At $`0<d'\le 2m`$ choose $\theta=d'/(16m)$ to obtain $\eta\le KC\exp[-(d')^2/(32m)]$. The entropy substitution of [Front](Front.md) applies to the same weighted operator bound. For bounded resources the scale remains diffusive even if the unmeasured reverse is an exact unitary inverse.

## 4. Inexact reversal

Keep the first step and replace the reverse by a stationary contraction $B$ with at most one layer of propagation in both Hilbert directions. Put $`e=\|B-Q^*\|`$. For the correction $`(B-Q^*) M Q`$, the weighted norm is at most $e^{2\theta} e$ by submultiplicativity, the range-one bound and locality of $M$. Thus one can replace each factor in (3) by

$$
1+2(e^\theta-1)^2+e^{2\theta} e_i .
$$

Along a sequence with $d'/(2m)\to v>0$ and $\log(KC)=o(m)$, a strictly positive lower bound on bias for all sufficiently large $m$ requires

$$
\liminf_m \frac1m\sum_i e_i\ \ge\
e^{-2\theta}\left(2v\theta-2(e^\theta-1)^2\right)
$$

for each fixed $\theta>0$, by $\log(1+x)\le x$. The right side is strictly positive for sufficiently small $\theta$. This is a necessary condition on reduced dynamics. It places no demand for fundamental time asymmetry.

The [four-qubit calculation](propagate.txt) uses two different nearest-neighbor layers of random complex unitaries, an exact reduced adjoint, independent branches and local controls. It checks (1), commutation of $D$ with the layers and (2) on the full 256-dimensional operator space. The conclusion need not hold for a hidden controller feeding past route choices into later moves unless that controller satisfies the assumptions as part of the channel.
