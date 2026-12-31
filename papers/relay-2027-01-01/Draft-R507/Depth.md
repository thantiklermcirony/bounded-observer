# How far must a bounded observer search for a decisive record?

[Overview](README.md) · [Singular example](Forward.md) · [Pure criterion](Complex.md) · [Replay](Reach.py)

Fix dimension $m\ge2$, one available starting ray and a finite alphabet of forward control matrices. Count steps in a successful preparation. Include every nonzero word output through depth $t$, with the seed at depth zero. A unitary inverse costs a step only when available as a letter, otherwise it must be synthesized if possible. Outcomes of singular filters must be accessible on success. We count neither retries nor the cost of retaining records.

**Two targets.** C asks whether the rays span and their nonorthogonality graph is connected. This suffices for pure tests in the real model of R506, or for a complex memory return already assumed completely positive. P additionally asks whether **some** cycle has non-real product, as required for a complex memory under positivity alone. The following worst first depths are exact, conditional on the target being reachable at all.

| Allowed forward controls | C | P |
|---|---:|---:|
| Unitary | $2m-3$ | $2m-2$ |
| General contractions | $m(m-1)/2+1$ | $m(m+1)/2$ |

After the indicated depth failure is definitive for that alphabet and seed. Success is permanent. Once a family spans, every additional ray meets at least one member. These are bounds on word length, independent of any external clock, Euclidean position or assigned propagation speed.

## 1. Reversible upper bounds

The span of the rays grows at every step until invariant. Hence if C can ever hold, full span is reached by $m-1$. At full span, components of the overlap graph give orthogonal subspaces filling the carrier. If a step leaves the number of components unchanged, their spans have not changed either. Each unitary sends each old component into a single new component by preserving nonzero overlaps. Those images cover every component span collectively, since the whole span is preserved. The induced map on the finite component list is surjective and therefore permutes it. No future merger is possible. So at least one merger occurs per remaining step if C can be reached.

If at depth $m-1$ there are $m$ components, all rays so far lie on $m$ orthogonal axes. At least $m-1$ axes were present at depth $m-2$. Each unitary sends those axes to axes. Orthogonality forces the last axis to an axis as well, precluding success. In successful cases at most $m-2$ further steps are needed, giving $2m-3$.

Once C holds, suppose the next enlarged family is simultaneously real in some orthonormal basis. For any gate, the image of each old real representative is a real vector times a phase. Adjacent representatives have a nonzero real inner product preserved by the gate. Their image phases must agree modulo sign. Connectivity and spanning make the gate real up to one scalar phase. The whole orbit then stays real. Thus P, if attainable, follows within one more step.

## 2. One pair of gates attaining both bounds

Start at $e_0$. Let $H$ be a real Hadamard on the last two axes and identity elsewhere. Let $S$ send $e_j$ to $e_{j+1}$ with $S e_{m-1}=i e_0$. Take only these two forward letters. Replacing $i$ by $1$ gives the same sharp example for C over the real field.

All axes occur by depth $m-1$. The first mixed support occurs at that depth, on the last two axes. Its successive shifts join the last axis to zero, then zero to one, and so on. For $m\ge3$, a mixed support first reaches axis $j$, $0\le j\le m-3$, at depth $m+j$. Only a shift can first bring a mixed support into these positions. Thus axis $m-3$ stays isolated until $2m-3$, when the displayed edges make a spanning tree on the axes.

Rephase axes $0$ through $m-3$ by $i$. The only non-real shift coefficient is now the step from $m-3$ to $m-2$. It acts on a nonsingleton support for the first time at $2m-2$. Until then the rays are simultaneously real. At that step the selected shifted two-coordinate rays cover the whole circle. Alternating each axis with the ray joining it to its successor gives an overlap cycle with exactly one unmatched factor of $i$ up to sign. For $m=2$ the first step gives both axes and their plus ray, and the next step gives the ray of $e_1+i e_0$. This proves sharpness.

## 3. General contractions

For C see [the symmetric-square argument](Forward.md), including an extremal complete instrument with $m$ singular outcomes. The lift there is $v\otimes v$, even in a complex space. The bound for P uses a different lift, $vv^\dagger$ in the real vector space of Hermitian matrices.

Suppose P first holds at depth $T>m(m-1)/2+1$. At $T-1$ the rays are already connected and spanning, and therefore real in a common basis since P still fails. The real span of their projectors has dimension at most $m(m+1)/2$. At each step extend that span by all $X\mapsto KXK^\dagger$. One equality would stabilize it permanently. It must grow strictly through step $T$, since the same real basis cannot work there. Starting from dimension one gives $T\le m(m+1)/2$.

For sharpness let raw letters have zero columns except as specified. Start at $e_0$.

* Allow a singleton step $e_j\mapsto e_{j+1}$ for each $`j<m-1`$, one letter per step, and a letter sending $e_{m-1}\mapsto e_0+e_1$.
* List every pair $(r,s)$ with $`0\le r<s<m`$ in lexicographic order. Give each consecutive transition its own letter, sending the two old axes to the two new ones in order.
* One final letter sends the last pair to $e_0,i e_1$ respectively.

As in [Forward](Forward.md), the raw letters $L$ give a complete instrument by scaling every letter on the right by $(\sum L^\dagger L)^{-1/2}$, positive diagonal. This preserves the support and phase argument. Before any two-coordinate ray appears, a singleton increases its index by at most one per step. The first pair appears at $m$. Only its matching letter can advance a support of size two, and the final letter can produce a relative phase only on the very last pair. Thus the first possible non-real step occurs at $m+\binom m2$. At that step the axes and all the earlier real pairs already connect the family. The first real pair, the new complex pair and $e_0$ give a non-real triangle. The result includes $m=2$.

These statements concern the information available in cumulative families of rays from a particular seed. The [quantum Wielandt problem](https://arxiv.org/abs/0909.5347) instead concerns products of Kraus matrices and primitivity. Neither length supplies a budget for finding a rare branch in the laboratory. With selectable filters, rescaling one required letter by an arbitrarily small positive scalar changes its success probability while leaving all successful rays unchanged.
