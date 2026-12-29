# Does the terminal record force a rotating two-level system?

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written reconstruction theorem**

[Stopping protocol](Stop.md) · [Fixed grid](Whole.md) · [Timed pairs](Inverse.md) · [Models](mode.py) · [Results](mode.txt)

Suppose we cannot trust what the apparatus does during a measurement. Can we still deduce any dynamics? The self-stopping protocol gives a way to do so **using only two probability sequences from the ends of trials**. We allow arbitrary quantum instruments, losses and hidden dimensions, subject to finite memory and the same operation every round. The conclusion concerns a normalized dynamics of continuation. A filtering ambiguity survives even exact terminal records.

## 1. Data and conclusion

Absorb all persistent memory, including controllers accessible to future responses, into a finite Hilbert space. Fix the initial reading. Let $\rho$ be the post-launch state. Let $\mathcal T$ be the completely positive trace-nonincreasing map for completing a round. Its alternatives include terminal outcomes $+,-$ with effects $E_+,E_-$ and any other failures. Write $E=E_++E_-$ and $D=E_+-E_-$. We have

```math
 -E\le D\le E,\qquad \mathcal T^*(I)+E\le I.
```

Neither the observables, their update rules, nor a Hamiltonian are prescribed. A round may include multiple internal attempts. No round index from an external log is supplied.

Let $r_n$ be the probability of an ordinary terminal reading after $n$ completed rounds, and $s_n$ the probability of its positive sign minus that of its negative sign. These are **unconditional** trial frequencies given the common launch. A timeout contributes to neither. Assume

```math
 r_n=\mathrm{Tr}\,E\mathcal T^n(\rho)=\eta a^n,\qquad
 s_n=\mathrm{Tr}\,D\mathcal T^n(\rho)=\eta a^n\mathrm{Re}(\gamma z^n)
 \tag{1}
```

for $n\ge0$, where $`0<a<1`$, $\eta>0$, $0<|\gamma|\le1$ and $z$ has modulus one and is not a root of unity. Necessarily $\eta\le1-a$. In [Stop](Stop.md) before the final cutoff, $\gamma=1$, $\eta=2^{-16}$ and $a=(1-\eta)(1-(5/8)^{48})$. The sign is the product with the initial sign. In the first-failure protocol of [Whole](Whole.md), use $\eta=1-a$ and $\gamma=a/(1-a)$.

**Conclusion.** A reduction and positive normalization of $\mathcal T/a$ gives a finite trace-preserving quantum channel with a faithful invariant state. Its observable map $\Phi$ contains matrix units $e_{ij}$, $i,j=0,1$, with
$$
 \Phi(e_{00})=e_{00},\quad\Phi(e_{11})=e_{11},\qquad
 \Phi(e_{01})=z e_{01},\quad\Phi(e_{10})=\bar z e_{10}.
$$
On their span the action is exactly a reversible two-level rotation. The sum of the diagonal units can be a proper projection, and each may have rank above one. This forces a noncommuting algebra inside the normalized model. It does not locate a physical qubit or assert that the whole unconditioned apparatus is reversible.

If a dimension bound $d$ on the whole apparatus is justified, it suffices to know (1) exactly for **$0\le n\le d^2+1$**. Each scalar sequence from the device satisfies the characteristic recurrence of its linear map on at most $d^2$ complex dimensions. The two target recurrences have degrees one and two. Each difference satisfies a product recurrence of degree at most $d^2+2$. Consecutive zero initial values through that degree minus one imply all later zeros. Each listed terminal event must be available without advance warning of the horizon. Tiny errors in rare probabilities can invalidate this exact inference.

## 2. Find the phase without assuming a stationary preparation

Let $\mathcal T(X)=\sum_i K_i X K_i^\dagger$. Remove the subspace on which no future terminal event can occur. Explicitly take the kernel of

```math
 W=\sum_{j\ge0}2^{-j}(\mathcal T^*)^j(E).
```

The series converges by positivity and trace nonincrease. Every $K_i$ preserves this kernel, since $`0\le\mathcal T^*(W)\le2W`$. Also $E_\pm$ vanish there. Thus compression to the orthogonal complement, with each $K_i$ compressed too, preserves all terminal probabilities. One must keep the compressed launch unnormalized. On this complement $W$ is strictly positive and still given by the same series.

Write $S=\mathcal T/a$ after this compression. By the first sequence in (1),
$$
 \mathrm{Tr}(W S^n\rho)=\eta/(1-a/2).
$$
Hence $S^n\rho$ has uniformly bounded trace. Restrict now to the span of the supports of all these states, invariant under the Kraus operators. A finite sum of orbit states is positive definite there and has bounded forward orbit. Every Hermitian matrix lies between two scalar multiples of this sum. Thus the powers $S^n$ are uniformly bounded on the whole remaining matrix space, by splitting into Hermitian parts.

All Cesàro limits below exist because in finite dimensions a power-bounded map has no nontrivial Jordan block on the unit circle. Define

```math
 R=\lim_N\frac1N\sum_{n=0}^{N-1} S^n\rho,\quad
 X=\lim_N\frac1N\sum_{n=0}^{N-1} z^{-n}S^n\rho,\quad
 h=\lim_N\frac1N\sum_{n=0}^{N-1}(S^*)^n I.
```

Then $SR=R$, $S X=z X$, $`S^* h=h`$. We have $R,h\ge0$, $\mathrm{Tr}(E R)=\eta$ and $\mathrm{Tr}(D X)=\eta\gamma/2\ne0$. The last equality uses $z^2\ne1$. For every phase $\lambda$ with $|\lambda|=1$,
$$
 -R\le\mathrm{Re}(\lambda X)\le R ,
$$
where the real part is the Hermitian part.

## 3. Normalize the part that continues

Let $P$ project onto the support of $h$. The kernel of $h$ is invariant under the Kraus operators of $S$. Hence $P S(Y)P=P S(PYP)P$ for every $Y$. Also $P X P\ne0$. To justify this last point take the mean of the positive forms $`\mathrm{Tr}\, S^n(|u\rangle\langle u|)`$ for $u$ in the kernel. It tends to zero by the definition of $h$. For any $v$, the trace norm of $S^n(|u\rangle\langle v|)$ is at most the geometric mean of the two diagonal traces, by expanding in Kraus operators and applying Cauchy–Schwarz. Its Cesàro mean in norm therefore tends to zero. This applies also to the adjoint block. If $P X P=0$ the mean of $`\|S^nX\|_1`$ would vanish, contradicting $S^nX=z^nX\ne0$.

Use the inverse on the support of $h$ only. The map
$$
 \mathcal N(Y)=h^{1/2} S(h^{-1/2}Y h^{-1/2})h^{1/2}
$$
is completely positive and trace preserving on $P$ by $`S^*h=h`$. It fixes $R'=h^{1/2}Rh^{1/2}$ and sends the nonzero $X'=h^{1/2}Xh^{1/2}$ to $zX'$. The two-sided inequalities in section 2 imply that $X'$ is supported on the support of $R'$. The Kraus operators preserve that support. Restrict once more to it. The resulting channel has the same eigenmode and a faithful invariant state proportional to $R'$.

## 4. Why the mode contains a matrix algebra

Let $`\Phi=\mathcal N^*`$ on this final space. It has a nonzero eigenoperator $Z$ with eigenvalue $z$ since the spectra of a map and its adjoint are conjugates and the maps preserve adjoints. It is unital. For any eigenoperator $V$ of unit-modulus eigenvalue, the Schwarz difference
$$
 \Phi(V^\dagger V)-\Phi(V)^\dagger\Phi(V)
$$
is positive with expectation zero in the faithful invariant state. Hence it vanishes. Apply the same argument to $V^\dagger$. For clarity, write $\Phi(Y)=J^\dagger(Y\otimes I)J$ for the isometry formed by stacking Kraus operators. The difference is the squared modulus of $(I-JJ^\dagger)(V\otimes I)J$. Its vanishing and the adjoint identity give $\Phi(VY)=\Phi(V)\Phi(Y)$ and $\Phi(YV)=\Phi(Y)\Phi(V)$ for every $Y$.

In particular $Z^n$ is zero or has eigenvalue $z^n$. The powers of $z$ are distinct and the operator space is finite, so $Z$ is nilpotent. Let $Q$ be the projection on its range. This is a polynomial in $ZZ^\dagger$, hence fixed by $\Phi$ using the product rule. Then $Y=Z(I-Q)$ is nonzero. Otherwise the nilpotent $Z$ would map its nonzero range onto itself. We have $\Phi(Y)=zY$.

Write the polar partial isometry $V=Y(Y^\dagger Y)^{-1/2}$ with the inverse zero on the kernel. The last factor is a polynomial in the fixed positive $Y^\dagger Y$ on its finite spectrum. Thus $\Phi(V)=zV$. The final projection $VV^\dagger$ lies under $Q$, and $V^\dagger V$ under $I-Q$. They are orthogonal and fixed. Take
$$
 e_{01}=V,\quad e_{10}=V^\dagger,\quad
 e_{00}=VV^\dagger,\quad e_{11}=V^\dagger V .
$$
These satisfy the matrix-unit identities, proving the assertion. No simplicity assumption on the eigenvalue or on the invariant state was needed.

## 5. A surviving ambiguity

For $\gamma=1$, take the real plane rotation $U$ through $\theta/2$ with $e^{i\theta}=z$. Start at the first basis vector. A continuation Kraus operator $`\sqrt a\,U`$ with terminal effects $\eta|j\rangle\langle j|$, $j=0,1$, gives (1) with positive label zero. A spare failure effect fills the difference to the identity.

If $a+\eta<1$, put $F=\mathrm{diag}(1,r)$ with $r>1$ and $ar^2+\eta\le1$. Instead take

```math
 K=\sqrt a\, F U F^{-1},\qquad
 E_j=\eta F^{-1}|j\rangle\langle j|F^{-1}.
```

These are legal since $`\|K\|^2\le ar^2`$ and $E\le\eta I$. The filters cancel exactly in both terminal sequences. But $K^\dagger K$ is nonscalar and the probability of continuing for $n$ rounds becomes $a^n[\cos^2(n\theta/2)+r^2\sin^2(n\theta/2)]$. Counting the visits as well as the ordinary stops distinguishes these examples. A positive normalization is essential when using only the two sequences specified here.

If continuation has probability $a$ on *every* input to the accessible apparatus, then $`\mathcal T^*(I)=aI`$ there. One can work directly with the trace-preserving $\mathcal T/a$, omit the removal of dark states and take $h=I$. A constant observed rate on one input alone does not supply that operator identity.

The theorem does not imply that estimated frequencies in an experiment certify this algebra. For example, follow each ideal continuation by depolarization of strength $\epsilon>0$. Then $r_n$ is unchanged and $s_n$ acquires a factor $(1-\epsilon)^n$. Any fixed finite table is approximated as $\epsilon$ tends to zero, but the normalized qubit channel contracts every traceless direction. The finite score in Stop addresses a different question with a specified classical state budget and a margin.

## 6. Relation to prior work

The argument uses established ideas about [asymptotic quantum operations](https://arxiv.org/abs/1208.0764), [multiplication preserved by quantum channels](https://arxiv.org/abs/1701.06205) and [changed measures on discrete quantum trajectories](https://arxiv.org/abs/2007.15659). The derivation above links two scalar stopping sequences to a rotating matrix corner including the case of a singular normalization. No historical priority claim is made. This is an inference inside a finite quantum model. The physical origin of that model and the uniqueness of a microscopic realization remain open.
