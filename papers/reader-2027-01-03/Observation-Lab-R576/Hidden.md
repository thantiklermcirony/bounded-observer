# How much dynamics can hide behind identical launches?

**R576 · A classification with a conserved qubit**  
[Setup](../Draft-R576/Realize.md) · [First comparison](Turn.md) · [Executable checks](hidden.py) · [Transcript](hidden.txt)

The [first two-tick pair](Turn.md) differs in its conserved memory. Can equally successful models hide different propagation laws when **both** preserve an independent qubit? Yes. On a three-site ring we exhibit two walks with the same one-step launched states, the same unmarked port histories, the same entire untwisted spectrum, the same four slow modes and the same leading wave equation. A single phase setting changes the two-tick site-return probability from **zero to three quarters**. Within the precise range assumption below, that contrast is maximal at the common gap. More detailed measurements at the same setting reconstruct the whole hidden operator.

## 1. What is fixed?

Use the eight-dimensional internal system and the three-dimensional family of integer-mark characters from [the construction](../Draft-R576/Realize.md). The internal factors are a branch, a spin and a record qubit. With the record identity implicit put

```math
 U(k)=\begin{pmatrix}0&W_+\\W_-&0\end{pmatrix},\qquad
 W_+=e^{\mathrm i x X} e^{\mathrm i y Y} e^{\mathrm i z Z},\quad
 W_-=e^{\mathrm i z Z} e^{\mathrm i y Y} e^{\mathrm i x X}.
```

Set $P_\pm=|\pm\rangle\langle\pm|$ on the branch, with $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$, and let $g=|+\rangle\otimes|\Phi^+\rangle$ with the spin and record in a Bell state. The ring is formed by assigning displacement $i$ to the first sign $i$ of each mark, so at an external twist the ring samples $x$ shifted by its ring momenta.

Consider **all** competing homogeneous symbols $V(k)$ satisfying the following.

* They are unitary at every character $k$ of the three-torus and use only the eight marks $(\pm1,\pm1,\pm1)$.
* They commute with the same full matrix algebra of the record. They therefore act by the identity on that factor.
* For each mark the entire complex outgoing vector on $g$ agrees with the corresponding vector of $U$. Equivalently $V(k)g=U(k)g$ at every twist. This is stronger than equality of destination probabilities.

These are specifications of a class of microscopic models. They would need independent calibration in a physical application.

## 2. Exhaustive completion

Every such competitor is exactly

$$
 V(k)=U(k)C_D,\qquad C_D=P_+\otimes I_2+P_-\otimes D,\qquad D\in U(2)
$$

with **one constant matrix** $D$ on spin. Conversely every such matrix works.

First, equality on $g$ implies equality on the entire plus-branch spin space, by independence of the two record basis vectors in the Bell sum. The unitary $U^\dagger V$ fixes this space pointwise and preserves its complement. This yields the formula with a possibly varying $D(k)$. The entries are Laurent polynomials with exponents in $`\{-2,0,2\}`$ in each variable by the shared support.

Act on a minus-branch input. The two branches of the output are $-W_+D(k)$ and $W_-D(k)$ up to normalization. Neither may contain a third harmonic in any coordinate. Fix one coordinate and a sign $s$. Stack the coefficients at frequency $s$ of $W_+$ and $W_-$ vertically. The resulting four-by-two matrix kills the coefficient at frequency $2s$ of $D$.

The stack has rank two on an open set of the other angles. For the first coordinate, put $z=0,y=\pi/2$. The two blocks are $P_s^X\mathrm iY$ and $\mathrm iY P_s^X$, whose kernels are different since $Y$ flips the $X$ sign. For the middle coordinate use $z=0,x=\pi/2$ and exchange $X,Y$. For the last use $x=0,y=\pi/2$ and the pair $Y,Z$. Continuity gives the open sets. A trigonometric polynomial vanishing on such an open set vanishes identically. This removes all six possible nonconstant coordinate frequencies, including their mixed terms. Thus $D$ is constant. The converse follows by direct multiplication.

## 3. Why an ordinary observer misses it

At $y=z=0$ the step splits into the plus block $e^{\mathrm i xX}$ and the minus block $-e^{\mathrm i xX}D$. All launches are in the first. Port-only operations keep them there forever. Thus no amount of unmarked port monitoring can infer $D$. Even arbitrary preparations of spin on the plus branch are insufficient without the twist or a branch-changing intervention.

If the minus sector has no eigenvalue one at any of the three ring momenta, the only slow states at zero external twist are the four states of the plus branch at uniform momentum. The compressed first directional derivative there is exactly $(u_x X+u_y Y+u_z Z)\otimes I_2$ independently of $D$, because the incoming plus branch is unaffected. The observed pilot, mark probabilities and reciprocal comparison are identical. Higher-order and finite-angle responses can differ.

For scalar $D=e^{\mathrm i\phi}I_2$ the minus eigenphases at zero applied twist are $\pi+\phi\pm2\pi l/3$ modulo $2\pi$. The choices $\phi=0$ and $\phi=2\pi/3$ have the same eigenvalue multiset, including the multiplicities. They have the same distance $\pi/3$ from zero to the nearest nonzero phase. The choice $\phi=\pi$ puts four more states at zero, violating the four-mode count.

## 4. Solve for the missing dynamics

Set the second mark phase $y=\pi/2$, the others externally zero. In the plus/minus basis of the branch the original symbol has spin blocks

```math
 U(x,\pi/2,0)=
 \begin{pmatrix}
 \mathrm i\cos x\,Y&\mathrm i\sin x\,Z\\
 -\mathrm i\sin x\,Z&-\mathrm i\cos x\,Y
 \end{pmatrix}.
```

On a plus launch the upper block of $V^2$ acts by $`-\cos^2 x\,I+\sin^2 x\,ZDZ`$. The lower contains only terms proportional to $\sin x\cos x$. Site return averages over the three ring frequencies. Hence the local return amplitude on the plus spin space is

$$
 F=\tfrac12(ZDZ-I),\qquad D=Z(I+2F)Z.
$$

The lower return amplitude vanishes. In the Bell launch, read the four **complex amplitudes** against the orthonormal vectors $(P\otimes I)|\Phi^+\rangle$ on the plus branch for $P=I,X,Y,Z$. They give $\mathrm{tr}(P F)/2$, the four Pauli coefficients of $F$. The complex readings require both quadratures against a phase reference, repeated trials and appropriate readout access. Four outcome frequencies alone do not give the phases. The inverse is well conditioned in the sense that an error in $F$ changes $D$ by exactly twice its size in any unitarily invariant norm.

A cheaper measurement asks only for the site. Its probability is

```math
 p=\mathrm{tr}(F^\dagger F)/2
   =1/2-\mathrm{Re}\,\mathrm{tr}\,D/4
   =\tfrac12\sum_{j=1}^2\sin^2(\phi_j/2)
```

for eigenvalues $e^{\mathrm i\phi_j}$ of $D$. This gives $p=0,3/4,1$ at the three scalar examples above. Even the scalar site probability certifies $D=I$ at zero and $D=-I$ at one. Generic interior readings leave an ambiguity.

## 5. Sharp contrast versus the spectral gap

Require exactly four slow modes and distance at least $\gamma$ from zero to every other untwisted phase, with $0<\gamma\le\pi/3$. At uniform momentum the hidden block is $-D$. Thus each eigenphase of $D$ has distance at least $\gamma$ from $\pi$ on the circle. It follows that

$$
 0\le p\le\cos^2(\gamma/2).
$$

Both endpoints are attained. Choose $D=I$ for the lower and $D=e^{\mathrm i(\pi-\gamma)}I$ for the upper. The other two momenta stay at least $\gamma$ away since $2\pi/3-\gamma\ge\gamma$. A perfect contrast of one would force precisely the extra slow modes forbidden by the count. The large response exposes a nearby hidden branch, even though the ordinary port never saw it.

For the equal-spectrum pair, three independent calibrated runs and a decision for the upper candidate on any return give false acceptance zero under $D=I$ and false rejection $(1/4)^3=1/64$ under $D=e^{2\pi\mathrm i/3}I$. These are ideal binary errors. The site comparison cannot exclude a third explanation.

For unequal successive phases $y_1,y_2$, projection onto the original internal launch for the scalar family yields amplitude $-(1-e^{\mathrm i\phi})\sin y_1\sin y_2/2$. Multiplying the two branch matrices and averaging gives this formula since the unpaired Pauli terms have zero Bell expectation. It supplies a separate check with the original launch detector.

[The implementation](hidden.py) tests the scalar family including the appearance of extra slow states, 120 general unitary completions, recovery from the four amplitudes and the gap inequality. The classification is a written proof, with finite matrix tests. No device was used. The assumptions are substantial. Relaxing the known mark support, phase access, translation rule or shared conserved algebra is a different inverse problem.
