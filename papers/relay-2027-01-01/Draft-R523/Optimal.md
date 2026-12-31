# What does an approximate clock cost?

**R523 · Matched gate bounds in four levels**

Can an observer imitate a finer clock from a fixed menu of buttons even when no button sequence can realize the finer operation exactly? Yes. One more division by three adds only a constant to the upper bound on the length of a single step. Repeating the finer step to recover a whole tick still takes three times as many repetitions.

## Model and result

The system is an active qubit and a two-level partner. Put $S=(X+Y+Z)/\sqrt3$ for the Pauli matrices and $P_\pm=(I\pm S)/2$. The target is

$$
\theta_j=\pi/3^{j+1},\qquad U_j=\exp(-i\theta_j S)\otimes I_2.
$$

Then $U_0$ is the coarse tick $(P_++\omega P_-)\otimes I_2$ up to phase, $\omega=e^{2\pi i/3}$, and $U_{j+1}^3=U_j$. We choose this smooth motion as a target. Each primitive is an ideal unitary on these four levels. A word is a sequence from a fixed finite list, with no variable timing knob, extra quantum register, measurement or postselection.

**Claim.** A fixed finite alphabet with entries in $K=\mathbb Q(i,\sqrt2,\sqrt3)$ admits for every $j\ge1$ a word $G_j$ with

```math
L_j\le120j+52,\qquad \|G_j-U_j\|_{\rm op}<32^{-j}.
```

Include $G_0=U_0$ in the alphabet. The field degree divides eight, so $K$ contains no primitive ninth root of unity, whose degree is six. The exact arithmetic obstruction applies to this very alphabet.

For any fixed finite alphabet of algebraic matrices, words attaining this accuracy have length $\Omega(j)$ even allowing a global phase. Thus for our constructed alphabet the optimal length grows as $\Theta(j)$. Executing the same optimal word $3^j$ times costs $\Theta(j3^j)$ primitive calls. This counts literal repetitions. If only the endpoint matters, one coarse gate suffices.

## Lower bound

Choose a number field $F$ of degree $d$ containing all entries. Fix an integer $D\ge2$ clearing their denominators into the ring of integers. Choose $B\ge2$ so $`\|\sigma(DV)\|_{\rm op}\le B`$ for every primitive $V$ and embedding $\sigma$ of $F$.

For any nonscalar length-$`L`$ word $G$ choose a nonzero off-diagonal entry or difference of diagonal entries $x$. Then $D^Lx$ is a nonzero algebraic integer, and each of its other $d-1$ conjugate values, counting embeddings, has magnitude at most $2B^L$. Its absolute field norm is a positive integer. With $d_P$ denoting operator distance minimized over a global phase,

$$
d_P(G,I)\ge |x|/2\ge 2^{-d}(DB^{d-1})^{-L}.
$$

The target eigenvalues are separated by $2\sin\theta_j$, so $d_P(U_j,I)\ge\sin\theta_j\ge2/3^{j+1}>32^{-j}$. Any successful word is nonscalar and has $d_P(G_j,I)\le\theta_j+32^{-j}=O(3^{-j})$. Taking logarithms proves the bound. It applies to any nonscalar words approaching identity at this exponential rate. Arbitrary transcendental alphabets are outside the argument.

## Building a finite alphabet

Use the orthonormal Pauli directions $S$, $T=(X-Y)/\sqrt2$ and $R=(X+Y-2Z)/\sqrt6$. The five matrices

$$
\gamma=(S\otimes I,T\otimes I,R\otimes X,R\otimes Y,R\otimes Z)
$$

are pairwise anticommuting Hermitian involutions. For real six-vectors let

$$
W(v)=v_0I+i\sum_{a=1}^5 v_a\gamma_a.
$$

These coordinates label coefficients in a calibrated matrix algebra. They carry no assumption about the dimension of physical space. Direct multiplication gives $`W(v)^\dagger W(v)=\|v\|^2I`$. Thus a unit vector gives a unitary and distances between vectors equal operator distances between their matrices. The target vector is $t=(\cos\theta_j,-\sin\theta_j,0,0,0,0)$.

### Approximate the vector while preserving exact unitarity

Let $k=10j+4$, $Q=2^k$. Obtain nonnegative inward grid approximations $x/Q,y/Q$ to the two positive magnitudes $\cos\theta_j,\sin\theta_j$, each with error less than $5/Q$. An integer procedure is given below. By Lagrange's four-square theorem write

$$
M=Q^2-x^2-y^2=a^2+b^2+c^2+d^2.
$$

For $v=(x,-y,a,b,c,d)/Q$,

```math
\|v-t\|^2=2(1-t\cdot v)
\le 10\sqrt2/Q<15/Q<32^{-2j}.
```

The extra coordinates absorb the residual. Finite approximations can couple the active system and partner, so the two coarse eigenspaces need not be preserved exactly.

### Reduce the denominator

For six integers of squared norm $4^k$, $k\ge1$, the number of odd entries is zero or four by reduction modulo four. If zero, halve all numerators and the denominator. Otherwise change signs among the four odd entries to make each $1\bmod4$. Flip a spare even coordinate if needed to make the total number of sign changes even. This takes at most four flips. Apply the following matrix on the four selected positions.

```math
H=\tfrac12\begin{pmatrix}
1&1&1&1\\1&-1&1&-1\\1&1&-1&-1\\1&-1&-1&1
\end{pmatrix}.
```

Each signed row sum before division by two is divisible by four. The transformed entries are even, allowing another halving. After $k$ stages the result is a signed basis vector.

For a unit vector $a$ let $R_a x=x-2(a\cdot x)a$. A sign flip is an axis reflection. Direct multiplication gives $H=R_aR_b$ for $a=(0,1,-1,0)/\sqrt2$ and $b=(-1,1,1,1)/2$, embedded on the chosen positions. A final signed basis vector $u\ne e_0$ can be reached from $e_0$ by reflecting first in the normal proportional to $e_0-u$ and then in any coordinate normal orthogonal to $u$. Reverse the reduction stages to obtain $v$.

### Lift the reflections to a gate sequence

The Clifford identity gives

$$
W(a)W(x)^\dagger W(a)=2(a\cdot x)W(a)-W(x)=-W(R_a x).
$$

Hence

$$
W(R_aR_b x)=W(a)W(b)^\dagger W(x)W(b)^\dagger W(a).
$$

Starting with $W(e_0)=I$, each reflection pair adds four factors around the previously compiled word. The sequence is constructed in advance. It requires no reversal of an unknown physical input. Take the alphabet of $W(a)$ for the finitely many normals above, their adjoints and the coarse controls. All entries belong to $K$. At most six reflections per denominator stage and two for initialization give $12k+4=120j+52$ gates.

## Resources beyond the gate count

**Classical rounding.** Begin with lower grid approximations to $\cos(\pi/3)=1/2$ and $\sin(\pi/3)=\sqrt3/2$, using integer square root for the latter. At each stage invert $4z^3-3z$ on $[7/8,1]$ for cosine and $3z-4z^3$ on $[0,3/8]$ for sine. Round the inverse down to the grid by binary search. These polynomials are increasing there, with derivatives at least $21/16$. Their ranges include all the previous exact and approximate inputs, since the cosine inputs lie in $[1/2,1]$ and the sine inputs in $[0,\sqrt3/2]$. The finer angles beginning at $\pi/9$ lie on the chosen inverse branches. The inward error obeys $e_{\rm new}\le(16/21)e_{\rm old}+1/Q$, giving $e<5/Q$. This takes $O(jk)$ integer comparisons of polynomial values on $O(k)$-bit operands. No continuous phase input is used.

**Classical search.** A four-square witness uses $O(k)$ bits and is directly checked. Three nested integer loops and a final square root take at most $O((M+1)^{3/2})$ candidates, potentially exponential in $j$ since $M<15Q$. The sample tries large coordinates first and skips three-square residuals of the form $4^u(8v+7)$, excluded by squares modulo eight and division by four. It caps the search at 50,000 final probes per case. There is no guarantee that all depths fit this demonstration cap. The observer must supply the search time or a witness. The linear gate bound does not imply linear total classical work.

**Memory.** The rounded integers, witness, reduction history and output word can all be stored in $O(j)$ bits, as can a counter for $3^j$ repetitions. The controller can grow with $j$. A deterministic classical controller with fixed start, no further inputs and an exact halt signal cannot repeat a pre-halt state. Issuing $L3^j$ elementary gates then halting requires at least $L3^j$ pre-halt states, or $\Omega(j)$ bits. External stop signals or feedback from other systems change this accounting.

**Noise.** With additional primitive operator error at most $\delta$, telescoping bounds the additional error over the whole cycle by $L3^j\delta$ for unitary implementations. An error budget of order $32^{-j}/L$ per call suffices to preserve the decay rate below. This is a worst-case sufficient condition.

**Nesting.** We have $`\|G_j^{3^j}-U_0\|<(3/32)^j`$ for $j\ge1$. Adjacent errors are at most $32^{-j}+3\cdot32^{-j-1}$, summable even after weighting by $3^j$. The clock can imitate a smooth evolution very accurately with one finite alphabet lacking even the first required exact phase. One can use larger $k$ at any finite set of depths to meet any positive tolerance. Such finite observations alone cannot establish the exact arithmetic premise.

## Replay

[Program](optimal.py) · [Expected transcript](optimal.txt)

The program checks all 240 patterns of four odd residues among six positions, every signed final basis vector and each embedded Walsh matrix. For six depths it computes the inward coordinates, finds and checks the four-square witness, reduces the vector and reconstructs it from the identity using exact Clifford products. The five negative generators square to minus one and anticommute. The paired factors have integer squared denominators, so no floating-point comparisons enter these word checks. The general bounds are written proofs.

