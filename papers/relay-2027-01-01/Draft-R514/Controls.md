# When two-site controls determine a common quantum description

**Daniel John Murray · Bounded Observer R514 · Written proof for external review**

[Guide](README.md) · [Comparison theorem](Records.md) · [Frame extension](Frame.md) · [Checks](orders.txt)

The tests of the main theorem supply an inner product and nonnegative cross-comparisons. We now ask what ordinary two-qubit controls in this space can force when applied to overlapping pairs. The first part needs only the stated tables and the control properties. It derives a common representation of all the qubit controls on their generated linear span. A competing model in §4 shows why a linear span by itself falls short of a state-space theorem. [Frame](Frame.md) recovers the full set of states under the additional comparison law. This builds on earlier work on [local structure and reversible interactions](https://arxiv.org/abs/1110.5482). No priority claim is made.

## 1. Assumptions, without Jordan structure

Let $V$ be finite dimensional, with a closed generating record cone $C$, weight $t$, and a positive definite symmetric pairing $G$. Assume $G(x,y)\ge0$ for positive records and $G(x,x)\le1$ for normalized records. Nonnegativity of the sign mean is stronger than nonnegativity of the offset probability $(1+G)/2$. All gates below are reversible linear maps preserving $C,t,G$. Such invariance, or a substitute, matters.

Use a complete graph of $n\ge3$ two-level sites. Assume exact common normalized neutral $w$ and common site contrasts $A_i^a$, $a=X,Y,Z$. Put $b=G(w,w)>0$. On each pair assume a linear copy of the Hermitian two-qubit space. All density matrices there are available, the pairing equals $4b$ times the ordinary trace pairing in that chart and the full connected unitary conjugation action is available. For labeled product inputs one factor may use transposed coordinates, as in the R512 pair result. There is no presupposed joint Jordan multiplication on these images. In particular
$$
w+\epsilon A_i^a+\eta A_j^c+\epsilon\eta B_{ij}^{ac}\in C
\quad(\epsilon,\eta=\pm1)
$$
are normalized product records, $G(w\pm A_i^a,w\mp A_i^a)=0$, and the sixteen Pauli directions in each pair, including $w$, are orthogonal of squared norm $b$. A full pair control may stand for a limit of gates. It fixes $w$ and all unused single-site contrasts. Independent local rotations have the same action at a site in every pair. Controls with disjoint supports commute as transformations of the record space.

These are assumptions about the physical extensions of the pair charts. Cross-context equality is stipulated directly. R513's zero-cost argument using absolute matrices cannot be imported without its hypotheses. We assume no global tensor space, Jordan product, simultaneous product preparations, self-duality of $C$, or comparability of every pair of physical states by all effects.

## 2. A support split obtained from zero overlaps

For a fixed $i,a$, let $D_\pm$ be the spans of positive records dominated by some positive multiple of $w\pm A_i^a$, using the order from $C$. The two spans are orthogonal. Indeed for $0\le u\le r(w+A_i^a)$, $0\le v\le s(w-A_i^a)$ positivity gives $0\le G(u,v)\le rsG(w+A_i^a,w-A_i^a)=0$. Define the auxiliary linear map
$$
M_i^a=\Pi_{D_+}-\Pi_{D_-}.
$$
It is an isometry on $D_+\oplus D_-$. Every gate fixing both $w$ and $A_i^a$ preserves the two spaces in both directions and commutes with $M_i^a$. The map is a proof device, with no claim of a physical projection.

Adding or subtracting the two records with a fixed $\epsilon$ shows $A_j^c\pm B_{ij}^{ac}\in D_\pm$. Consequently
$$
M_i^a A_j^c=B_{ij}^{ac}=M_j^c A_i^a .
$$
For a set $R$ of sites write $V_R$ for the span of every $gA_j^c$ with $j\in R$ and $g$ built from controls within $R$. For $i\notin R$, all those controls commute with $M_i^a$. Therefore

```math
V_R\subseteq D_+\oplus D_-,\qquad
M_i^a(gA_j^c)=g B_{ij}^{ac}\in V_{R\cup\{i\}}.
```

The last membership follows since a two-site gate maps a single Pauli to a product Pauli. Thus adjoining a site preserves norms. Under rotations at $i$ the three images transform as a vector, because this is true on $B_{ij}$ and those rotations commute with $g$. All vectors in $V_R$ are fixed by rotations outside $R$.

**Dimension result.** For each nonempty labeled support, choose one order and apply the $M$ maps successively to a single axis at the last site. A resulting word has squared norm $b$ and transforms as the tensor of the indicated three-dimensional local rotation representations. This follows inductively by the previous paragraph and commutation with rotations at the other sites. Two different labels are orthogonal, since a half-turn at a differing site negates just one of them. The same argument gives orthogonality to $w$. There are $4^n$ such orthogonal directions including $w$. Equivalently, since $w$ and the controls' images of the single axes span them, their existence can be tested by Gram measurements. Nothing here has required agreement between different orders creating the same label.

**Orientation result.** Relabel the sites so all edges of a spanning tree have positive orientation. On such an edge $ij$ a swap acts correctly even on the known correlations with a third site, since

```math
\mathrm{SWAP}_{ij} B_{ik}^{ac}
=M_k^c \mathrm{SWAP}_{ij} A_i^a=B_{jk}^{ac}.
```

Transport a Bell state down the tree, always leaving its first endpoint fixed, using the expansion $w+B^{XX}-B^{YY}+B^{ZZ}$. At the closing edge a negative sign would make the allowed singlet $w-B^{XX}+B^{YY}-B^{ZZ}$. Its pairing with the transported state is $-2b$, impossible. Thus every sign is consistent before any higher-order test. There is no supposition that arbitrary outside records have a tensor description.

## 3. Positive cross-comparisons force all orders to agree

Take distinct sites $i,j,k$ and use $Z$ at $i,k$. The two ways to make a triple direction with label $Z,a,Z$ are
$$
u_a=M_i^Z B_{jk}^{aZ},\qquad v_a=M_k^Z B_{ij}^{Za}.
$$
They have squared norms $b$. Independent rotations imply $`G(u_a,v_c)=b\gamma\,\delta_{ac}`$ for coordinate axes, for a single real $\gamma\le1$. Half turns kill unequal entries and rotations exchanging axes equate the diagonal entries.

On $jk$ choose a controlled spin $C$. Given $k=+Z$, its axis at $j$ is $X$. Given $k=-Z$, the axis is $X/2+\sqrt3 Z/2$. On $ij$ choose $D$ with axes at $j$ equal to $-X$ and $-X/2+\sqrt3 Z/2$ for $i=+Z,-Z$. Each traceless involution has the spectrum of a single Pauli, so the pair controls can produce it from the corresponding single contrast. Use $C,D$ also for their record directions. By applying these gates to the given product preparations and commuting through the spectator map, both
$$
q=w+A_i^Z+C+M_i^Z C,\qquad p=w+A_k^Z+D+M_k^Z D
$$
are available positive records. These are two different preparations.

To compute their cross-comparison, the single and two-site coefficients of $C$ are $(3/4,\sqrt3/4)$ and $(1/4,-\sqrt3/4)$ on $X,Z$ at $j$. Those of $D$ reverse the $X$ coefficients. The four contributions below are grouped by the support shared across the two expansions. Divide by $b$.

| Matching parts | Contribution |
|---|---:|
| Neutral | $1$ |
| Single-site terms at $j$ | $-3/8$ |
| Two-site terms at $ij$ and $jk$ | $-3/8$ each |
| Three-site terms | $-\gamma/16+3\gamma/16$ |

Thus $G(q,p)/b=(\gamma-1)/8$. Positivity and Cauchy–Schwarz force $\gamma=1$. The two triple directions coincide. Rotations and permutations of the roles give the result for all triples. In an otherwise exact model allowing $G(q,p)\ge-\epsilon$ gives $`\|u_a-v_a\|^2\le16\epsilon`$. This estimate does not absorb uncalibrated errors in the pair embeddings or gate actions. The [three-qubit calculation](orders.py) checks the coefficients and includes an axis choice that gives the wrong inequality.

This three-site equality suffices at every order. Indeed, the equality $M_j^a M_k^c A_i^d=M_k^c M_j^a A_i^d$ extends to the orbit of $A_i^d$ under controls avoiding $j,k$, by commutation. By spanning, $M_j^a$ and $M_k^c$ commute on $V_R$ whenever $R$ excludes both. Adjacent exchanges now align every order of a word, with exchange of the last two sites supplied by the two-site identity itself.

Write $N=2^n$. Define $F:H_N(\mathbb C)\to V$ by sending $I/N$ to $w$ and every Pauli word divided by $N$ to its word above. Then $`G(FX,FY)=Nb\,\mathrm{Tr}(XY)`$ and $`t(FX)=\mathrm{Tr}\,X`$. The weight follows because nontrivial words are gate images of traceless single contrasts. To calculate a pair action, order the word with the one or two participating sites last. Commute the pair gate past every other $M$. Its remaining action is exactly the known single or pair action. If the word uses neither site, the gate fixes it by disjoint commutation. Thus $F$ intertwines all the given controls with ordinary unitary conjugation. Its range $W$ is precisely the span of the neutral and the generated singles' orbits.

The generated controls act on $W$ as the full connected unitary conjugation group in closure. In the Lie algebra, single- and two-site skew Pauli words are given. Commuting a word with a two-site word sharing exactly one site with anticommuting axes there extends the support by one and allows an arbitrary output axis there. This inductively supplies every traceless skew Pauli word. The representation argument does not establish positivity of $F$ on all density matrices.

## 4. All unitary controls still miss jointly sharp records

Let $n\ge5$, $N=2^n$ and $\tau=\mathrm{Tr}/N$. Use the real vector space of Hermitian $N$-by-$`N`$ matrices with

```math
t=\tau,\quad w=I,\quad b=1/16,\quad G(A,B)=b\tau(AB),\qquad
C=\{A:0\le A\le4\tau(A)I\}.
```

The cone is closed, pointed, convex and generating since $I$ is interior. All ordinary unitary gates are reversible, preserve $G$ and satisfy every gate relation above, including order alignment. The pair maps send $R$ to $4R\otimes I_{\rm rest}$, with ordinary normalization and pairing $4b\mathrm{Tr}(RS)$. They contain all pair density matrices and every site contrast is independent of partner. The factorized overlap uses each local normalized self-maximum $2\sqrt b=1/2$. On normalized records $0\le G(A,B)\le4b=1/4$. An ordinary projective qubit readout on $A/N$ is valid, including after arbitrary circuitry.

There is a single physical comparison in the ordered-vector-space sense. Take the average return $N_0(A,B)=t(A)t(B)I$ and the signed return
$$
J(A,B)=b(A\circ B),\qquad F_\pm=(N_0\pm J)/2 .
$$
For normalized inputs $`\|J\|_{\mathrm{op}}\le16b=1`$, so $0\le I\pm J\le2I$. Their weights are at least $1-4b=3/4$, placing them in $C$. Bilinearity extends branch positivity and weight normalization to all positive inputs. We have $tJ=G$, triple invariance, gate covariance, and the pairwise restriction $J(F_{ij}R,F_{ij}S)=4b F_{ij}(R\circ S)$. This comparison resets the average. It does not have arithmetic forgetting.

Here $Nb=N/16>1$. A normalized element must have rank at least $N/4$. Three predetermined independent site outcomes already contradict that rank bound, as their common eigenspace has dimension $N/8$. Thus the full tensor cone and R513's capacity conclusion fail even though the linear representation and its gate action are exact. The missing face condition is explicit. Take $A$ of weight one with one eigenvalue $4$ and all others $(N-4)/(N-1)$. Then $\tau(A^2)<4$. For any real $r$, the eigenvalue $4r+16b$ of $rA+J(A,A)$ exceeds $4t(rA+J(A,A))=4r+4b\tau(A^2)$. No choice of $r$ works.

This ordered-cone counterexample assumes no imposed completely positive extension to arbitrary outside ancillas. It even has a Jordan signed product, illustrating why classifying the algebra and identifying the accessible states are separate challenges. If joint Jordan multiplication itself is at issue and only pair probabilities and gates are specified, a non-Jordan variant keeps the same data. For $\widehat A=A-\tau(A)I$, put
$$
J_\theta(A,B)=b\big[\tau(AB)I+\tau(A)\widehat B+\tau(B)\widehat A+
\theta(\widehat A\circ\widehat B-\tau(\widehat A\widehat B)I)\big].
$$
At $\theta=1$ this is $J$. At zero its norm is at most $10b$ on normalized inputs. Convex interpolation therefore preserves the preceding positivity proof, and expansion shows that $tJ_\theta=G$ and the triple form remains symmetric. For $x$ diagonal with $(1,-1,0,0)$ repeated and $z=x^2-I/2$ in ordinary matrix notation, the fourth-power defect for $J_\theta/b$ is $\theta(1-\theta^2)z/2$. At $\theta=1/2$ it is nonzero. This variant changes the pair signed returns. The first version preserves them.

## 5. An alternative with a jointly predictable source

Keep sections 1–3. Suppose a single normalized record $x\in C$ has all $n$ local $+Z$ marginals deterministic, in the precise sense
$$
G(w,x)=b,\qquad G(w-A_i^Z,x)=0\quad\text{for all }i .
$$
The first equality is automatic for a globally neutral record with $G(w,\cdot)=b t(\cdot)$. These are separate measurements on copies of one preparation. The existence of that preparation is extra information.

Write $\Pi_Wx=F(Y)$ with $Y$ Hermitian. The neutral condition gives $`\mathrm{Tr}\,Y=1`$. Let $r=N/4$. Every $F(P/r)$ for $P$ any rank-$`r`$ orthogonal projector is a gate image in closure of a pure pair preparation with the rest neutral. Positivity of pairings gives $\mathrm{Tr}(PY)\ge0$ for all such $P$. This alone need not give $Y\ge0$.

For each $i$ let $Q_i$ project onto the $-Z$ subspace at site $i$, of rank $2r$. The deterministic test gives $\mathrm{Tr}(Q_iY)=0$. Every rank-$`r`$ subprojection $P\le Q_i$ and its complement inside $Q_i$ have nonnegative readings summing to zero. Thus each such $P$ is a global minimizer over rank-$`r`$ projectors. Varying it by arbitrary unitary conjugation gives $[Y,P]=0$ by the first derivative. The compression of $Y$ to $Q_i$ vanishes, since all its sums of $r$ eigenvalues are zero, and commutation with a complementary pair gives $[Y,Q_i]=0$. Hence $YQ_i=0$. Intersecting the kernels for all $i$ leaves only the all-zero ray, so $Y=|0\ldots0\rangle\langle0\ldots0|$.

It follows that
$$
Nb=G(FY,FY)\le G(x,x)\le1 .
$$
This proves the capacity bound even if $x$ has unseen components. If the measured self-mean is exactly $Nb$, then $x\in W$ by Pythagoras. Full unitary control and mixing now give $F(\rho)\in C$ for every density matrix. Pairing all these states against any positive record forces its $W$ projection to be positive in these matrix coordinates. Thus $C\cap W$ and $\Pi_W C$ both equal the image of the full positive matrix cone. At $Nb=1$ the self-mean equality is automatic. Hidden directions and the choice of the signed return remain separate questions.

**Status.** Section 2 needs no order alignment test and no joint Jordan hypothesis. Section 3 derives order alignment from nonnegative cross-comparisons without an independent order postulate. Section 4 disproves the stronger claim about capacity and positive records from the controls alone. Section 5 replaces that missing part with one jointly predictable source and an optional norm check. The overlap coefficient and cone example are checked numerically. Lean proves the last scalar alignment implication. The full control proof remains written mathematics.
