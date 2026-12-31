# A fixed apparatus can still hide the order

**R482 · [Main paper](Main.md) · [Three references](Three.md) · [Fixed qubits](Fixed.md) · [Exact certificates](static.py) · [Replay](static.txt)**

For local dimension $D\ge26$, **three untouched carriers are necessary and sufficient even for a fixed unitary triple**. There is no random motion in the counterexample. Two devices with the same routing, differing only in phases, agree on every allowed experiment with two references. Their reverse returns differ by two.

Yet two references suffice in every dimension if none of the three individual traces vanish. They also suffice if at least two vanish. This leaves an exceptional set with exactly one vanishing trace. The proof below narrows that set further and gives an explicit pair in it. The cutoff 26 is the size of a construction. At $D=3$ two always suffice by an additional identity below. The sharp number for each dimension from 3 through 25 remains unresolved here. The [separate qubit proof](Fixed.md) gives two at $D=2$.

## 1. Which tests does a real reader actually have?

Use the [same access assumptions](Three.md) and keep $V=A\otimes B\otimes C$ fixed across trials. Add two unchanged slots. The initial state on five slots is $I/D^5$. Real permutations and projective swap measurements with Lüders updates act before and after the single parallel use. Each adaptive transcript gives an unnormalized input and a backward effect in the real symmetric permutation algebra.

There is an additional restriction. Work formally in the real group algebra of the permutations on five letters. On a five-cycle $`(i_1\,i_2\,i_3\,i_4\,i_5)`$ put the sign of the ordering $i_1,\ldots,i_5$. Set the value to zero on all other permutations. Extend linearly to a functional $\lambda$. Rotating the list and reversing its order are even permutations, so this assignment is well defined and invariant under inversion. Conjugating by a permutation multiplies it by the sign of that permutation.

For every transposition $s$ and algebra element $X$,

$$
\lambda(sX+Xs)=0,\qquad \lambda(sXs)=-\lambda(X).
$$

The first equality holds because conjugation by $s$ exchanges the two summands. A branch of a swap test replaces $X$ by $(X+sXs\pm(sX+Xs))/4$. Thus its image lies in the kernel. The identity starts in that kernel. Permutation conjugations preserve it. This works independently on both ends of every transcript, including classically chosen branches.

There are 26 involutions including the identity. Pair each other permutation with its inverse. The real symmetric space has dimension $(120+26)/2=73$ before representation. The accessible part lies inside a **72-dimensional** hyperplane. Ignoring that one missing direction would change the answer. In small representations linear dependence can reduce the dimension further. The argument needs only an upper bound.

## 2. Two explicit fixed devices

In [the certificate](static.py), lowercase letters a, b, c denote forward matrices and uppercase letters their adjoints. Write $\tau(w)=\mathrm{Tr}(w)$ with no normalization. Each matrix has one nonzero per row, in the column given by its row permutation. The first nine strings in **blocks** specify the pair at $D=26$. The first three give the common column permutations for the three active slots. Letters a through z encode 0 through 25, then uppercase A through G extend the alphabet to 32. The next three strings give phases for the first device, the last three for the second. The symbols +, −, i, j denote $1,-1,i,-i$. The paths agree as permutations. The phases change. Every matrix is unitary by construction.

For sign $e=+1$ or $-1$ the resulting traces include

```math
\begin{aligned}
(\tau(a),\tau(b),\tau(c))&=(0,1,1),\\
(\tau(Ab),\tau(Bc),\tau(Ca))&=(1+ei,i,1),\\
\tau(AbCaBc)&=1+e.
\end{aligned}
```

Hence $K=1+e$ and $T=-e$. All three pair magnitudes agree. The memory scores differ in absolute value by $1/(D^3-D)$, and the commutator costs by $2/D$.

**Exact check of indistinguishability.** For each pair $P,Q$ in a basis of the hyperplane, compute the real trace of $PVQV^\dagger$, with identity on untouched slots understood. For a permutation $p$, use the convention that output position $j$ takes input position $p(j)$. Follow each line from slot $j$ through a forward matrix, jump to $q(j)$, pass through its adjoint matrix, then jump by $p$. Multiply the traces of the resulting closed words. Omit identity carriers, cancel adjacent inverses cyclically and replace an empty word by $D$. The routine **cycles** implements this contraction. The routine **basis** takes symmetric inverse pairs, then cancels the signed value of each five-cycle pair against one fixed five-cycle pair.

The check visits all 140 nonempty reduced cyclic words that appear. It evaluates each on both devices by following the specified rows and multiplying fourth roots of unity. The resulting **5,184 bilinear entries agree**, with coefficients of each power of the empty-loop factor checked separately. These are exact Gaussian integer calculations within the exact integer range of binary64. Equality on this basis implies equality for every transcript by linearity, and hence for every classical adaptation across fresh trials. Fewer spectators are a special case obtained by ignoring unused slots.

**All larger dimensions.** For $27$ through $33$, each subsequent group of nine strings specifies a fresh pair at the next size. The 140 traces are evaluated at every size. The values of $K$ can change, with the difference always two. For $D=26+r$ with $r\ge8$, append direct summands on $r$ sites given by cyclic shifts of 1, 2 and 4 respectively. Every word uses each oriented letter at most once. Its added trace is $r$ when each letter occurs as often as its adjoint, zero otherwise. Indeed the signed displacement has absolute value at most seven and the powers of two cannot cancel with coefficients $0,\pm1$ except trivially. In particular $K=r+1+e$ and $T=-e$. Each table entry is polynomial of degree at most five in this padding variable. Equality at six formal integer arguments proves it identically. Smaller positive interpolation arguments have no physical role.

The [three-reference protocol](Three.md) supplies the matching upper bound. The separation holds for a pair with a single fixed frame, without averaging over rotations.

## 3. Why two references usually suffice

Rephase the three matrices individually so their traces $p_a,p_b,p_c$ are real nonnegative. This leaves the entire experiment and all targets unchanged. Write

$$
 x=\tau(Ab),\quad y=\tau(Bc),\quad z=\tau(Ca),\qquad
 X=\tau(AB),\quad Y=\tau(BC),\quad Z=\tau(AC).
$$

Here $x,y,z$ are scalar traces of the relative motions. The desired product is $T=\mathrm{Re}(xyz)$. The sum $K+T$ is already available from two successive adjacent swap signs on each end, as in [the general protocol](Three.md).

Pair tests give the magnitudes of $x,y,z$ and of the three direct traces, using an idle slot where needed. The first four exact measurement recipes below, together with relabellings, give $`p_ap_b\mathrm{Re}\,x`$, $`p_ap_b\mathrm{Re}\,X`$, $|X|^2$ and the differences among

$$
 p_a p_c\mathrm{Re}(xy),\qquad
 p_a p_b\mathrm{Re}(yz),\qquad
 p_b p_c\mathrm{Re}(zx).
$$

If all $p$ are positive, each of $x,y,z$ is now known up to conjugation. Compare any two feasible sign choices for their imaginary parts. Of the three signs at least two have the same change rule, either both preserved or both reversed. A zero imaginary part may be given either rule. At least one displayed product therefore agrees. All three agree because their differences are known. This fixes

```math
 T=\mathrm{Re}\,x\mathrm{Re}(yz)
   +\mathrm{Re}\,y\mathrm{Re}(zx)
   +\mathrm{Re}\,z\mathrm{Re}(xy)
   -2\mathrm{Re}\,x\mathrm{Re}\,y\mathrm{Re}\,z.
```

If at least two traces vanish, relabel so $p_a=p_b=0$. The last recipe gives $T$ directly.

If $p_a=0$ and $p_b,p_c>0$, the five middle recipes give the real parts of $xz,Xz,Z\bar x$ after division by $p_bp_c$, and also

$$
 T+\mathrm{Re}(Xz\bar Y),\qquad
 T+\mathrm{Re}(Z\bar x\bar Y).
$$

Thus $T$ is constrained by three two-point sets. The first follows from $T=\mathrm{Re}((xz)y)$, and the others from the two displayed sums. The sets have respective half-widths

```math
 |\mathrm{Im}(xz)\mathrm{Im}\,y|,\quad
 |\mathrm{Im}(Xz)\mathrm{Im}\,Y|,\quad
 |\mathrm{Im}(Z\bar x)\mathrm{Im}\,Y|.
```

Each is computable because the real part and magnitude of every factor are known. Two distinct answers require **all three half-widths equal and positive**, with identical centres. The fixed examples in section 2 realize this ambiguity. Equality of the half-widths alone need not produce ambiguity.

## 4. Reproducing the measurement recipes

The [script](static.py) constructs accessible operators starting at the identity. Appending a swap $s$ updates the formal operator by $M\mapsto sM+Ms$, twice the sign-weighted Lüders update. It retains independent words under rational elimination. The paired trace contractions then yield linear equations over formal products of traces. A space separates factors, and the real part is taken after multiplying. For example **A Ba b** means $\mathrm{Re}[\tau(A)\tau(Ba)\tau(b)]$. If a direct trace is known to vanish, any product containing it as a separate factor is available as a known zero.

To generate short linear combinations, solve first at trial dimensions 2 and 7. Infer candidate coefficients of the form $cD^k$. Then **substitute back and check every coefficient of every trace monomial and every integer power of D exactly**, including negative powers. This final step makes the identities valid at every $D\ge2$. The two trial dimensions only guide the search.

Executing **dict(symbolic())** after importing the script gives each physical recipe. For key $(u,v)$ and value $(c,k)$, measure the swaps of $v$ in listed order before the stage and those of $u$ in reverse listed order afterwards. Multiply all outcomes, average, then multiply by $cD^k$ and add the contributions. The normalization in the returned coefficients includes the maximally mixed input and the factors of two omitted in constructing the operators. The ten verified identities are listed in the [log](static.txt).

A smaller exact pair in **small** shows one reference fails within the two-zero class at $D=4$ and every $D\ge6$. The base pair has traces $(1,0,0)$ and $K=4$ versus $0$. Append shifts $0,1,2$ on $r\ge4$ sites to reach the larger dimensions. The added trace is $r$ precisely at zero displacement. The four-slot symmetric space has a 17-element basis. Equality on its full paired table follows from the same polynomial check at degree at most four. For $r=2,3$ append identity, cyclic shift and diagonal clock with successive powers of a primitive $`r`$th root. Added traces vanish unless b and c each balance. A balanced trace is $r$ times the root to the power zero or $\pm1$, by commuting shift past clock. At most one factor in a product can use both pairs of letters. The real expression is therefore affine in the real and imaginary parts of the root. The check at three noncollinear values proves it for the physical roots. The two-zero upper bound therefore has examples requiring both references.

### An extra identity at dimension three

For $D=3$, two references suffice even in the exceptional case. Suppose $\tau(a)=0$ after relabelling. The six labels in order are $(a,b,c,A,B,C)$, with ordered indices 0 through 5. For any permutation $\pi$ of these indices form $M_\pi$ by taking a trace around each cycle and multiplying the traces. Hold $\pi(4)=0$ and $\pi(5)=4$ fixed. Then

```math
 \sum_{\sigma\in S_4}\mathrm{sgn}(\sigma)\mathrm{Re}\,M_{\pi_\sigma}=0,
```

where $\pi_\sigma(0),\ldots,\pi_\sigma(3)$ are the four values $(1,2,3,5)$ permuted by $\sigma$. Indeed the tensor contraction alternates four lines in a three-dimensional space. Equivalently the alternating operator on four copies vanishes, and composing it with the fixed permutation and taking a trace preserves zero.

The routine **dimension_three** adjoins this single relation and the vanishing direct-trace products to the accessible contraction rows, then reduces the target $T$ to zero residual by rational elimination. It returns the coefficients of the physical sign correlations. This is an upper bound at dimension three. The calculation does not resolve whether a single reference could suffice there.

## 5. What an observer can rely on

A nonzero direct trace can carry just enough phase information for exact reconstruction. That promise alone gives no uniform precision guarantee. Perturb the first carrier of each 26-dimensional example by changing the phase of one nonzero row that contributes to a diagonal entry. If that carrier has no diagonal entries, mix a row into another by a small two-level unitary with a suitable phase. More generally a traceless unitary has an eigenvalue whose phase can be perturbed in its eigenbasis. Both triples can thus be approached by triples with three nonzero traces. Their finite readout tables converge to the same table while their reverse returns stay separated. Every fixed finite trial protocol has continuous probabilities and loses uniform discrimination in this limit. A lower bound on the available signal or a third reference changes the question.

All conclusions in this note concern the specified real swap measurements, one parallel use per fresh trial and no retained quantum system between trials. The certificates are finite calculations with a written argument. No physical data are used.
