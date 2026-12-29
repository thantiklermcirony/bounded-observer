# When one kind of clock can identify the other

**Daniel John Murray · Bounded Observer · R388 · 29 December 2026 · Written theorem with exact calculations**

[General result](Motion.md) · [Calculation](three.py) · [Output](three.txt) · [Moment identities](Score.lean)

Take two kinds of two-state system. A single isolated qubit turning under a steady field has no observable motion in an experiment that only exchanges identical, initially unpolarized copies. With a second kind turning around a different axis, **the two full traceless generators can be recovered up to a single common rotation**, including which kind is faster. A third carrier is sometimes necessary. The whole protocol uses only ordinary exchange-sector readings, with no controlled interference between routes and no preparation of a preferred spin direction.

## 1. What we have to work with

The laws are $A=\mathbf a\cdot\boldsymbol\sigma$ and $B=\mathbf b\cdot\boldsymbol\sigma$, using Pauli matrices, $\hbar=1$, and omitting scalar energies. Use $a=|\mathbf a|$, $b=|\mathbf b|$. The angular frequencies of the spin vectors are $2a,2b$. We know a positive bound $\Lambda\ge\max(a,b)$ and have common calibrated delays. Every carrier starts maximally mixed, independently. We may project on the sign of the exchange $F_{ij}$ between two slots with the same internal identification. The projectors are $(1\pm F_{ij})/2$ and the unmeasured slot is left intact.

This input is stronger than knowing the two Hilbert spaces have the same dimension. It fixes a physical way of exchanging their states across the two kinds. It allows knowing which kind was duplicated. No oriented spin measurement is included. The general [parts test](Parts.md) alone would not identify the alignment between unlike devices.

## 2. Two carriers and three delays

Use one of each kind. Read the exchange sign twice separated by time $t$. The mean of the product of the signs is

$$
R(t)=\frac{|\mathrm{Tr}(e^{itA}e^{-itB})|^2}{4}
=\left[
\frac{1+c}{2}\cos((a-b)t)+
\frac{1-c}{2}\cos((a+b)t)
\right]^2 ,
$$

where $c=\mathbf a\cdot\mathbf b/(ab)$ for nonzero rates. The first equality follows from the maximally mixed input and $F(U\otimes V)F=V\otimes U$. The second follows by expanding the two exponentials in the Pauli basis.

Choose $0<\tau<\pi/(12\Lambda)$. The expression in brackets is positive at $t=j\tau$ for $j=1,2,3$. Put

$$
x=\sqrt{R(\tau)},\qquad y=(1+\sqrt{R(2\tau)})/2,\qquad
z=(3x+\sqrt{R(3\tau)})/4 .
$$

These are the first three moments of two points $u=\cos((a-b)\tau)$ and $v=\cos((a+b)\tau)$ with weights $p=(1+c)/2$ and $1-p$. If the fields are nonparallel, $u>v$ and $y-x^2=p(1-p)(u-v)^2>0$. The two roots are specified by

$$
u+v=\frac{z-xy}{y-x^2},\qquad uv=(u+v)x-y .
$$

The inverse cosine gives $|a-b|$ and $a+b$. Also $c=2(x-v)/(u-v)-1$. [Score.lean](Score.lean) checks the three identities behind this inversion. The two possible ordered assignments are related by interchanging the kinds. If $a=b$, the two assignments already agree up to a common rotation.

This ambiguity cannot be resolved with just the pair. Interchanging the generators is conjugation by the same exchange used for every comparison. The initial state and all allowed sign operations are invariant. This remains true for adaptive use. Trials on two carriers of a single kind give no additional information. This argument assumes the laws remain attached to the same slots throughout each trial and no other reference or quantum memory interacting with those slots is supplied.

## 3. An observation that tells which rate belongs where

Use slots with laws $A,A,B$. Make these four measurements with the **same** delay $t$ between successive measurements. Register the joint event

| Time | Slots | Required sign |
|---|---|---|
| $0$ | 2 and 3 | minus |
| $t$ | 1 and 3 | plus |
| $2t$ | 2 and 3 | plus |
| $3t$ | 1 and 3 | minus |

Call its probability $P(A,B;t)$, including the probability of the first outcome. Then

$$
P(A,B;t)-P(B,A;t)=
(a^2-b^2)|\mathbf a\times\mathbf b|^2 t^6+O(t^8).
\tag{1}
$$

For unequal nonparallel fields the sign at a sufficiently short time assigns the rates. Knowing their magnitudes and dot product fixes a pair of vectors up to one proper rotation. Thus an ordinary three-carrier experiment suffices for this class, and two can fail.

**Proof by finite polynomial identity.** A common rotation places $A=r Z$ and $B=sZ+uX$ for real $r,s,u$. The projectors are real, so the event probability is even in $t$ by conjugation. Let $G=A_1+A_2+B_3$. For the four projectors in order $P_0,\ldots,P_3$, the probability is the squared Frobenius norm of

$$
P_3 e^{-itG}P_2 e^{-itG}P_1 e^{-itG}P_0
$$

divided by eight. Its coefficient at degree $k$ in time is a polynomial in $r,s,u$ of total degree at most $k$. The swapped assignment has the same property. To check through $k=6$ it therefore suffices to check the seven values $0,\ldots,6$ of each variable in all 343 combinations. A degree-six polynomial in each variable vanishing on this grid is zero by three successive univariate interpolations.

[The exact recursion](three.py) begins with $D_0=(2P_0)^2$, $D_j=0$ for $1\le j\le6$. At each subsequent reading $P$, replace the list simultaneously by

```math
D'_k=(2P)\left[\sum_{j=0}^k\binom kj
\mathrm{ad}_G^j(D_{k-j})\right] (2P),
\qquad \mathrm{ad}_G(M)=GM-MG .
```

These are derivatives with the factor $(-i)^k$ removed and projectors doubled. Multiply the final traces by $(-i)^k/(8\cdot4^4 k!)$. Using integer matrices and rational arithmetic gives difference zero through degree five and $(r^2-s^2-u^2)r^2u^2$ at degree six on the entire grid. That proves (1). The executable finite proof has not been transcribed into Lean.

**One exact choice.** At $t=\pi/6$, the event probability for $Z,Z,2X$ is $33/1024$. For $2X,2X,Z$ it is $57/1024$. The difference has magnitude $3/128$. The verifier obtains these numbers by multiplying matrices with coefficients in the basis $1,i,\sqrt3,i\sqrt3$ before restoring powers of two. Other delay choices such as $\pi/4$ can give equal answers. An arbitrary later reading can miss the difference entirely.

## 4. Precision and failures

Given the two exact candidate rates and angle, write $`D=|a^2-b^2|\,|\mathbf a\times\mathbf b|^2`$. A conservative sufficient delay satisfies

```math
0<t^2\le\frac{8!\,D}{4(18\Lambda)^8}.
```

Indeed $`\|G\|\le3\Lambda`$. Each evolved density matrix contributes commutator norm at most $6\Lambda$ per derivative in trace norm. Projections contract that norm and the product rule across three waits bounds the eighth derivative by $(18\Lambda)^8$. Taylor applied to the two probabilities gives a gap of at least $Dt^6/2$. For two specified candidates with known gap $\Delta>0$ at a chosen time, $\lceil2\log(2/\delta)/\Delta^2\rceil$ independent trials suffice using a midpoint threshold and Hoeffding's bound. Near parallelism, equal magnitudes or very weak fields can make both the moment inversion and the order test impractical. A decision about fitted parameters must propagate their uncertainty into the gap. Exact identifiability does not give a uniform precision guarantee.

When the fields are collinear, including one vanishing, the two-carrier signal reduces to a single squared cosine of the difference magnitude $|\mathbf a-\mathbf b|$. Adding a common collinear field to both leaves **all** exchange readings unchanged because the common motion commutes with both laws and all exchanges. Up to a common rotation, any two such pairs with the same difference magnitude are related this way. If both laws coincide, their entire common field is invisible. These cases exhaust the ambiguity in this model, consistent with [the general classification](Motion.md).

The tests require distinguishable kinds, fresh slots, repeatable measurements and a timing convention. They are predictions of a finite quantum model. No experimental data were used.
